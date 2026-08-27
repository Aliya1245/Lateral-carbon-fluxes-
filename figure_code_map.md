# Figure code map

All student scripts are at the project root. They read the listed panel tables
through `src/aliya_sampling/figure_workflow.py`. Each figure now has its own
plotting module; shared style and export helpers live in
`src/aliya_sampling/figure_common.py`.

| Figure | Student script | Plotting function | Accepted panel directory |
| --- | --- | --- | --- |
| 2 | `figure_2.py` | `plot_figure_2.py::make_figure_2` | `data/figure_data/figure_2/` |
| S1 | `figure_s1.py` | `plot_figure_s1.py::make_figure_s1` | `data/figure_data/figure_S1/` |
| S2 | `figure_s2.py` | `plot_figure_s2.py::make_figure_s2` | `data/figure_data/figure_S2/` |
| S3 | `figure_s3.py` | `plot_figure_s3.py::make_figure_s3` | `data/figure_data/figure_S3/` |
| S4 | `figure_s4.py` | `plot_figure_s4.py::make_figure_s4` | `data/figure_data/figure_S4/` |

## Processing map

| Figure | Main processing functions | Source input |
| --- | --- | --- |
| 2 | `build_benchmark_products`, `run_subsampling` | Mallard raw data |
| S1 | `periodogram_for_site` | Sage and Mallard raw data |
| S2 | `smoothing_stats_for_site` | Sage and Mallard raw data |
| S3 | `fixed_window_filter_products_for_site`, benchmark coverage | Sage and Mallard raw data |
| S4 | `build_benchmark_products`, `run_subsampling` | Sage raw data |

`src/aliya_sampling/manuscript_pipeline.py::run_manuscript_pipeline` is the
single complete rebuild orchestrator. `run_all_figures.py` calls it only when
the advanced rebuild setting is enabled.

`docs/figure_manifest.csv` records every current panel, source function,
accepted panel path, output path, units/sign metadata, and analysis version.
It contains 40 rows: Figure 2 (2), S1 (10), S2 (8), S3 (10), and S4 (10).
