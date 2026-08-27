# Data directories

`raw/` contains the two authoritative site inputs configured in
`config/analysis.yml`. `figure_data/` contains the accepted panel tables used
for fast figure redraws. `fixtures/` contains one small synthetic test input.

`derived/` is intentionally absent from the handoff. It is fully regenerated
when `REBUILD_SCIENTIFIC_PRODUCTS = True` in `run_all_figures.py`.

Raw and panel-data redistribution has not been authorized. Keep both local.
They are included only in the explicitly authorized private owner handoff for
Aliya and must remain private.
