# Neurons · internal/store/storetest

recorded by runs; a refresh will fold these into the area's neurons

## Learned in runs
- storetest.go installs a trigger that turns on shield, books, blueprint, atlas and agentops for every workspace a test inserts, so a test about an add-on being off must DELETE FROM workspace_addons first; DB tests skip unless TANK_TEST_DATABASE_URL is set (a local /usr/lib/postgresql/17 initdb works). (learned 2026-12-14, run 390991486049251579)
