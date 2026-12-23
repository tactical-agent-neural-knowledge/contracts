# Neurons · internal/control

recorded by runs; a refresh will fold these into the area's neurons

## Learned in runs
- Tests using testStore (internal/control/boundary_test.go) silently SKIP without TANK_TEST_DATABASE_URL; in a sandbox start Postgres 17 from /usr/lib/postgresql/17/bin and use a TCP URL (postgres://user@127.0.0.1:PORT/db?sslmode=disable), since unix sockets fail with "protocol not available". (learned 2026-12-23, run 394131299139766693)
