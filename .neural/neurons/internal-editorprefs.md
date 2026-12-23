# Neurons · internal/editorprefs

recorded by runs; a refresh will fold these into the area's neurons

## Learned in runs
- Open VSX's version JSON lists files.signature (a .sigzip holding .signature.sig: a raw 64-byte Ed25519 signature over the whole .vsix) and files.publicKey (/api/-/public-key/<id>, PEM SPKI). The Go stdlib (archive/zip, crypto/ed25519, crypto/x509) verifies it, and downloads redirect to openvsxorg.blob.core.windows.net (see signature.go). (learned 2026-12-23, run 394131255917366163)
