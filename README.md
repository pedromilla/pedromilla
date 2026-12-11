<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Pedro Milla. Mechanical engineering + data science so that vehicles and machines stop less. Operate: EnergyLens, maintain: FleetHealth, supply: PartsPlanner, serve: FieldSignal." src="assets/banner-light.svg" width="100%">
</picture>

Engineer in Automotive Machinery and Vehicles (INACAP) with a Master's in Data
Science (Universidad del Desarrollo) and 15 years between automotive after-sales and
data. I build data products for vehicles, machines and spare parts, and every model is tested
against an honest baseline.

Looking for Data Analyst, Data & Operations Analyst or Analytics Engineer roles in Santiago, Chile.

**Portfolio** [English](https://pedromilla.github.io/en/) · [Español](https://pedromilla.github.io/)
&nbsp;|&nbsp; **CV (PDF)** [English](https://pedromilla.github.io/en/cv/pedro-milla-cv-en.pdf) · [Español](https://pedromilla.github.io/cv/pedro-milla-cv-es.pdf)
&nbsp;|&nbsp; [LinkedIn](https://www.linkedin.com/in/pedromilla/) · [Email](mailto:pedmilla@gmail.com)

## Projects

One asset life cycle: operate → maintain → supply → serve. Each project starts from a cost,
compares a model against an honest, leak-free baseline and ends in a recommended decision, with a
live demo and a static backup.

| Project | Decision it supports | Key result | Links |
|---|---|---|---|
| **EnergyLens**<br>operate | Who to coach and which cars to electrify | Expected trip fuel use within 0.88 L/100 km on later trips, 38% below each car's own average (1.42), separating driving from route, weather and vehicle | [![Live demo](https://img.shields.io/badge/demo-live-A4521B)](https://energylens.streamlit.app/)<br>[![Static backup](https://img.shields.io/badge/backup-static-46595A)](https://pedromilla.github.io/fleet-energy-efficiency/)<br>[![Code](https://img.shields.io/badge/code-GitHub-0E5A5C?logo=github)](https://github.com/pedromilla/fleet-energy-efficiency) |
| **FleetHealth**<br>maintain | Which trucks to inspect before a component fails, at minimum expected cost | Maintenance cost 34.3% below never inspecting on 5,045 unseen trucks (36,867 vs 56,100), on par with the best published result | [![Live demo](https://img.shields.io/badge/demo-live-A4521B)](https://fleethealth.streamlit.app/)<br>[![Static backup](https://img.shields.io/badge/backup-static-46595A)](https://pedromilla.github.io/truck-component-failure-risk/)<br>[![Code](https://img.shields.io/badge/code-GitHub-0E5A5C?logo=github)](https://github.com/pedromilla/truck-component-failure-risk) |
| **PartsPlanner**<br>supply | Spare-parts forecast and stock policy under intermittent demand | Fill rate 88.8% vs 80.1% for the normal safety stock at 7.3% lower total cost, on real out-of-sample demand (2001-01 to 2002-03). | [![Live demo](https://img.shields.io/badge/demo-live-A4521B)](https://partsplanner.streamlit.app/)<br>[![Static backup](https://img.shields.io/badge/backup-static-46595A)](https://pedromilla.github.io/spare-parts-demand-inventory/)<br>[![Code](https://img.shields.io/badge/code-GitHub-0E5A5C?logo=github)](https://github.com/pedromilla/spare-parts-demand-inventory) |
| **FieldSignal**<br>serve | Which vehicle-component cells quality engineers review first | Reviewing 25 combinations a month, 12.8% had a recall within 6 months vs 7.8% for the volume baseline (recalls 2022–2026) | [![Live demo](https://img.shields.io/badge/demo-live-A4521B)](https://fieldsignal.streamlit.app/)<br>[![Static backup](https://img.shields.io/badge/backup-static-46595A)](https://pedromilla.github.io/field-defect-early-warning/)<br>[![Code](https://img.shields.io/badge/code-GitHub-0E5A5C?logo=github)](https://github.com/pedromilla/field-defect-early-warning) |

Every repo reproduces end to end with `make all` (sources and licenses in each
`data/README.md`) and has CI (ruff, pytest and Streamlit AppTest), data contracts with pandera
and a model card.

## Toolbox

Only what these projects use ([where each tool is used](https://pedromilla.github.io/en/tools.html)):

- **Data:** Python, pandas, Polars, pandera, H3
- **Modeling:** statsforecast, scikit-learn, LightGBM, XGBoost, lifelines, scikit-survival, BERTopic
- **Apps and reports:** Plotly, Streamlit, stlite, Quarto
- **Delivery:** pytest, ruff, GitHub Actions, Make
