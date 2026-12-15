"""Regressions reported during artifact evaluation."""
import gzip
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from mlirbench.ae import readiness, source_fingerprint
from mlirbench.evaluation.recorded import summarize
from mlirbench.pipeline import run_pipeline, score_components
from mlirbench.stage_artifacts import load_run
from tests.unit.test_pipeline import fixture
from release_tools.refresh_source_manifest import refresh
from release_tools import verify_distribution


class MissingPredictions(unittest.TestCase):
    def test_legacy_normalized_checkpoints_cannot_reintroduce_false_credit(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            stages = {'mutation': [], 'reasoning': [{'data': {
                'predicted_label': 'ERROR', 'archived_predicted_label': None,
                'normalization': 'original _row_for_model failure-to-ERROR rule; raw null preserved'}}]}
            with patch('mlirbench.pipeline.load_run', return_value=(stages, {})):
                with self.assertRaisesRegex(ValueError, 'Legacy null-to-ERROR checkpoint'):
                    run_pipeline(root, root / 'out', stage='metrics', input_run=root / 'old')

    def test_invalid_predictions_never_earn_error_label_credit(self):
        for prediction in (None, '', 'INVALID', 'error'):
            with self.subTest(prediction=prediction):
                result = score_components(prediction, 'ERROR', 10, 0)
                self.assertEqual(result['hard_label_accuracy'], 0)
                self.assertEqual(result['weighted_hard_label_score'], 0)
                self.assertEqual(result['total_score'], 33.33)
        self.assertEqual(score_components('ERROR', 'ERROR', 10, 0)['hard_label_accuracy'], 1)

    def test_unknown_ground_truth_still_cannot_be_scored(self):
        with self.assertRaises(ValueError):
            score_components('ERROR', None, 10, 0)

    def test_recorded_accuracy_uses_raw_response_instead_of_normalized_error(self):
        master = [{'program_id': 'a', 'judge__outputs_diverge': 'N/A'}]
        evaluations = [{'program_id': 'a', 'evaluated_model': 'm',
                        'ground_truth_label': 'ERROR', 'predicted_label': 'ERROR', 'total_score': 66.67}]
        reasoning = [{'program_id': 'a', 'model_key': 'm', 'predicted_label': None}]
        result = summarize(master, evaluations, reasoning)['models'][0]
        self.assertEqual(result['hard_label_accuracy_percent_all_pairs'], 0)
        self.assertEqual(result['mean_recorded_judge_score_available_rows'], 66.67)

    def test_replay_retains_null_and_its_historical_judge_record(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            fixture(root)
            manifest_path = root / 'data/bundle/manifest.json'
            manifest = json.loads(manifest_path.read_text())
            for name, updates in [
                ('MLIRBench/reasoning/reasoning.jsonl', {'predicted_label': None}),
                ('MLIRBench/evaluation/evaluation.jsonl', {'predicted_label': 'ERROR'}),
            ]:
                path = root / 'data/bundle' / (name + '.gz')
                row = json.loads(gzip.decompress(path.read_bytes()))
                raw = (json.dumps({**row, **updates}) + '\n').encode()
                packed = gzip.compress(raw, mtime=0)
                path.write_bytes(packed)
                manifest[name] = {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
                                  'gzip_sha256': hashlib.sha256(packed).hexdigest()}
            manifest_path.write_text(json.dumps(manifest))
            run_pipeline(root, root / 'out', stage='judge')
            stages, report = load_run(root / 'out')
            self.assertIsNone(stages['reasoning'][0]['data']['predicted_label'])
            score = stages['judge'][0]['data']
            self.assertIsNone(score['predicted_label'])
            self.assertEqual(score['hard_label_accuracy'], 0)
            self.assertEqual(score['archived_score_record']['predicted_label'], 'ERROR')
            self.assertEqual(report['reasoning_null_to_error_normalizations'], 0)


class OfflineReadiness(unittest.TestCase):
    def test_release_followups_do_not_mask_successful_offline_reproduction(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'experiments').mkdir()
            claims = [{'id': name, 'status': 'open', 'remaining': 'Separate scientific evidence.'}
                      for name in ('gpu_checkpoint_evaluation', 'native_amd64',
                                   'dependency_freeze', 'compiler_backend_experiments')]
            (root / 'experiments/claims.json').write_text(json.dumps({'claims': claims}))
            output = root / 'out'
            output.mkdir()
            for filename in ('data_integrity.json', 'environment.json', 'tests.json',
                             'preservation.json', 'compiler_metrics.json'):
                value = {'passed': True, 'tests_run': 1, 'skipped': 0,
                         'source_fingerprint': source_fingerprint(root), 'baseline_sha256': 'baseline',
                         'cpu_execution': {'emulated': False}}
                (output / filename).write_text(json.dumps(value))
            for name, value in [
                ('pipeline/manifest.json', {}),
                ('pipeline/metrics/paper_comparison.json',
                 {'matched': 61, 'mismatched': 0, 'reference_status': 'fixture'}),
                ('downstream_metrics/summary.json', {'comparisons': 76, 'mismatches': 0}),
            ]:
                path = output / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps(value))
            stages = {'execution': [{'mode': 'fresh', 'data': {'ground_truth_label': 'EQUIV'}}]}
            metadata = {'status': 'COMPLETE', 'source_fingerprint': source_fingerprint(root),
                        'metrics': {'scope': 'full_published_archive'}}
            with patch('mlirbench.stage_artifacts.load_run', return_value=(stages, metadata)), \
                 patch('mlirbench.pipeline.verify_archived_executions'), \
                 patch('mlirbench.preservation.verify_preservation', return_value={'passed': True, 'baseline_sha256': 'baseline'}), \
                 patch('mlirbench.evaluation.numeric_agreement.paper_agreement_passes', return_value=True):
                report = readiness(root, output)
                self.assertEqual(report['status'], 'OFFLINE_REPRODUCTION_READY')
                self.assertIn('execution_label_provenance', report['release_followups'])
                self.assertIn('gpu_checkpoint_evaluation', report['release_followups'])
                (output / 'compiler_metrics.json').unlink()
                self.assertEqual(readiness(root, output)['status'], 'OFFLINE_REPRODUCTION_INCOMPLETE')


class SourceChecksums(unittest.TestCase):
    def source_tree(self, root):
        (root / 'experiments').mkdir()
        (root / 'release').mkdir()
        (root / 'frozen').write_bytes(b'published data')
        (root / 'code.py').write_text('before\n')
        baseline = {'frozen_inputs': {'frozen': hashlib.sha256(b'published data').hexdigest()}}
        (root / 'experiments/release_invariants.json').write_text(json.dumps(baseline))
        for name in ('scientific-files.sha256', 'scientific-reference.sha256'):
            (root / 'release' / name).write_text(hashlib.sha256(b'before\n').hexdigest() + '  code.py\n')
        for name in ('release_tools/refresh_source_manifest.py', 'release_tools/verify_distribution.py',
                     'tests/unit/test_review_fixes.py', 'release/scoring-correction.json'):
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('{}\n')

    def test_reviewed_source_refresh_passes_but_later_tampering_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.source_tree(root)
            (root / 'code.py').write_text('reviewed fix\n')
            self.assertTrue(refresh(root, write=True))
            with patch.object(verify_distribution, 'ROOT', root):
                verify_distribution.verify(root / 'release/scientific-files.sha256')
                (root / 'code.py').write_text('unexpected change\n')
                with self.assertRaisesRegex(ValueError, 'Missing or changed file'):
                    verify_distribution.verify(root / 'release/scientific-files.sha256')

    def test_refresh_cannot_accept_changed_scientific_data(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.source_tree(root)
            manifest = root / 'release/scientific-files.sha256'
            original = manifest.read_bytes()
            (root / 'frozen').write_bytes(b'changed data')
            with self.assertRaisesRegex(ValueError, 'Frozen scientific input changed'):
                refresh(root, write=True)
            self.assertEqual(manifest.read_bytes(), original)

