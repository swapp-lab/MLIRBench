# Publish v1.0.1 in the existing Zenodo version series

1. Sign in and open https://zenodo.org/records/24597202 . Select New version. Do not create an unrelated new upload or edit the published v1.0.0 files.
2. Set Version to 1.0.1. Preserve the existing creators (including affiliations), grants and other established metadata. Use the supplied updated description. The existing record license field is retained; software Apache-2.0, author dataset CC BY 4.0 and third-party notices remain separately documented in the archive.
3. Upload MLIRBench-CGO2027-AE-v1.0.1.tar.gz and its .sha256 sidecar. Do not import the older v1.0.0 archive into the new version. If automatically imported, remove it from this new draft only; do not alter the old record.
4. Preview the draft and verify the two filenames, actual version, creators, licensing statement and description. Publish when ready. Zenodo assigns the new version DOI; no new DOI is invented in these files.
5. Download the two published files without maintainer credentials, verify their SHA-256, extract, run the complete-distribution verifier and follow README.md. Update the reviewer response and artifact appendix with the new version-specific DOI.

Current version series: https://doi.org/10.5281/zenodo.24309674 . Previous version: https://doi.org/10.5281/zenodo.24597202 .

Official guidance: https://help.zenodo.org/docs/deposit/manage-versions/ . The local upload package and metadata preparation do not create or publish a Zenodo record.
