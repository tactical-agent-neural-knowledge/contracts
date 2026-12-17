# Neurons · ci

recorded by runs; a refresh will fold these into the area's neurons

## Learned in runs
- TANK's prove_fix job has only the Postgres 16 client (no initdb, no server, no docker), so ci/pgtest.sh and every storetest-backed test fail there with 'no initdb'; DB-backed reproductions only run in the TANK checks job (postgres service) or a sandbox Postgres started from /usr/lib/postgresql/17/bin. (learned 2026-12-17, run 391958500464840768)
