# Experimentation 101

A practical learning path for designing, analyzing, and interpreting online experiments. Work through the notebooks in order; examples use simulated data so the underlying effects are known.

## Learning path

### Foundations

- [`01_randomization.ipynb`](01_foundations/01_randomization.ipynb) — Assignment methods, reproducibility, and randomization checks.
- [`02_bootstrapping.ipynb`](01_foundations/02_bootstrapping.ipynb) — Bootstrap confidence intervals and permutation testing.
- [`03_hypothesis_testing.ipynb`](01_foundations/03_hypothesis_testing.ipynb) — Test selection, inference, and practical significance.

### Design and power

- [`04_statistical_power.ipynb`](02_design_and_power/04_statistical_power.ipynb) — Sample size, power, MDE, runtime, and allocation.
- [`05_metrics_and_health_checks.ipynb`](02_design_and_power/05_metrics_and_health_checks.ipynb) — Metric planning, guardrails, A/A calibration, SRM diagnosis, and exposure dilution.

### Variance reduction and modeling

- [`06_cuped.ipynb`](03_variance_reduction_and_modeling/06_cuped.ipynb) — CUPED, ratio metrics, and variance reduction.
- [`07_regression_adjustment.ipynb`](03_variance_reduction_and_modeling/07_regression_adjustment.ipynb) — Regression adjustment, confounding, CUPED, and CUPAC.

### Advanced designs

- [`08_multivariate_testing.ipynb`](04_advanced_designs/08_multivariate_testing.ipynb) — Factorial tests, interaction effects, and robust ANOVA.
- [`09_abn_shared_control.ipynb`](04_advanced_designs/09_abn_shared_control.ipynb) — A/B/n tests with a shared control and multiplicity adjustments.
- [`10_sequential_testing.ipynb`](04_advanced_designs/10_sequential_testing.ipynb) — Sequential boundaries, always-valid testing, and novelty effects.
- [`11_interference_and_switchback.ipynb`](04_advanced_designs/11_interference_and_switchback.ipynb) — Marketplace spillovers, cluster randomization, and switchback carryover/washout.

### Causal and Bayesian methods

- [`12_heterogeneous_effects.ipynb`](05_causal_and_bayesian/12_heterogeneous_effects.ipynb) — Segment interactions, multiple testing, T/X-learners, uplift, and targeting.
- [`13_quasi_experiments.ipynb`](05_causal_and_bayesian/13_quasi_experiments.ipynb) — DiD, synthetic control, and sharp RDD with assumption checks and failure simulations.
- [`14_bayesian_ab_testing.ipynb`](05_causal_and_bayesian/14_bayesian_ab_testing.ipynb) — Bayesian conversion and continuous metrics, expected loss, prior sensitivity, and stopping.

### Case study

- [`15_end_to_end_experiment.ipynb`](06_case_study/15_end_to_end_experiment.ipynb) — A product hypothesis from design and assignment through CUPED analysis and a ship/iterate/stop decision.

## Prerequisites

- Python 3.10 or later
- Basic Python, pandas, and statistics knowledge
- Jupyter Notebook or JupyterLab

## Setup

From the repository root, create an environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
jupyter notebook
```

Open a notebook and run its cells from top to bottom. The notebooks import the shared palette and plotting helpers from [`utils/plotting.py`](utils/plotting.py). Their setup searches parent folders for the repository root, so a notebook can be launched from its own folder, but copying a notebook out of this repository will not be fully self-contained.
