<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Pedro Milla. Ingeniería mecánica + ciencia de datos para que vehículos y máquinas paren menos. Operar: EnergyLens, mantener: FleetHealth, abastecer: PartsPlanner, detectar: FieldSignal." src="assets/banner-light.svg" width="100%">
</picture>

Ingeniero en Maquinaria y Vehículos Automotrices (INACAP) y Magíster en Data Science
(Universidad del Desarrollo), con 15 años entre la postventa automotriz y los datos. Construyo
productos de datos para vehículos, máquinas y repuestos, y cada modelo se compara contra un
baseline honesto.

Busco roles de Data Analyst, Data & Operations Analyst o Analytics Engineer.

**Portafolio** [Español](https://pedromilla.github.io/) · [English](https://pedromilla.github.io/en/)
&nbsp;|&nbsp; **CV (PDF)** [Español](https://pedromilla.github.io/cv/pedro-milla-cv-es.pdf) · [English](https://pedromilla.github.io/en/cv/pedro-milla-cv-en.pdf)
&nbsp;|&nbsp; [LinkedIn](https://www.linkedin.com/in/pedromilla/) · [Email](mailto:pedmilla@gmail.com)

## Proyectos

Un ciclo de vida del activo: operar → mantener → abastecer → detectar. Cada proyecto parte de un
dolor, compara un modelo contra un baseline honesto y sin fuga de información, y termina en una
decisión recomendada, con demo en vivo y respaldo estático.

| Proyecto | Decisión que apoya | Resultado clave | Enlaces |
|---|---|---|---|
| **EnergyLens**<br>operar | A quién capacitar y qué autos electrificar | Consumo esperado por viaje con un error de 0,88 L/100 km en viajes posteriores, 38 % menos que el promedio de cada auto (1,42), separando manejo de ruta, clima y vehículo | [![Demo en vivo](https://img.shields.io/badge/demo-en%20vivo-A4521B)](https://energylens.streamlit.app/)<br>[![Respaldo estático](https://img.shields.io/badge/respaldo-est%C3%A1tico-46595A)](https://pedromilla.github.io/fleet-energy-efficiency/)<br>[![Código](https://img.shields.io/badge/c%C3%B3digo-GitHub-0E5A5C?logo=github)](https://github.com/pedromilla/fleet-energy-efficiency) |
| **FleetHealth**<br>mantener | Qué camiones revisar antes de que falle un componente, al menor costo esperado | Costo de mantenimiento 34,3 % menor que no revisar en 5.045 camiones nunca vistos (36.867 frente a 56.100), al nivel del mejor resultado publicado | [![Demo en vivo](https://img.shields.io/badge/demo-en%20vivo-A4521B)](https://fleethealth.streamlit.app/)<br>[![Respaldo estático](https://img.shields.io/badge/respaldo-est%C3%A1tico-46595A)](https://pedromilla.github.io/truck-component-failure-risk/)<br>[![Código](https://img.shields.io/badge/c%C3%B3digo-GitHub-0E5A5C?logo=github)](https://github.com/pedromilla/truck-component-failure-risk) |
| **PartsPlanner**<br>abastecer | Pronóstico de repuestos y política de stock con demanda intermitente | Fill rate 88,8 % frente a 80,1 % del stock de seguridad normal, con un costo total 7,3 % menor, en demanda real fuera de muestra (2001-01 a 2002-03). | [![Demo en vivo](https://img.shields.io/badge/demo-en%20vivo-A4521B)](https://partsplanner.streamlit.app/)<br>[![Respaldo estático](https://img.shields.io/badge/respaldo-est%C3%A1tico-46595A)](https://pedromilla.github.io/spare-parts-demand-inventory/)<br>[![Código](https://img.shields.io/badge/c%C3%B3digo-GitHub-0E5A5C?logo=github)](https://github.com/pedromilla/spare-parts-demand-inventory) |
| **FieldSignal**<br>detectar | Qué combinaciones de marca, modelo, año y sistema revisar primero cada mes | Revisando 25 combinaciones al mes, 12,8 % tuvieron recall en 6 meses frente a 7,8 % del baseline de volumen (recalls 2022–2026) | [![Demo en vivo](https://img.shields.io/badge/demo-en%20vivo-A4521B)](https://fieldsignal.streamlit.app/)<br>[![Respaldo estático](https://img.shields.io/badge/respaldo-est%C3%A1tico-46595A)](https://pedromilla.github.io/field-defect-early-warning/)<br>[![Código](https://img.shields.io/badge/c%C3%B3digo-GitHub-0E5A5C?logo=github)](https://github.com/pedromilla/field-defect-early-warning) |

Cada repo se reproduce de punta a punta con `make all` (fuentes y licencias en cada
`data/README.md`) y tiene CI (ruff, pytest y Streamlit AppTest), contratos de datos con pandera
y model card.

## Herramientas

Solo lo que usan estos proyectos ([dónde se usa cada una](https://pedromilla.github.io/herramientas.html)):

- **Datos:** Python, pandas, Polars, pandera, H3
- **Modelado:** statsforecast, scikit-learn, LightGBM, XGBoost, lifelines, scikit-survival, BERTopic
- **Apps e informes:** Plotly, Streamlit, stlite, Quarto
- **Entrega:** pytest, ruff, GitHub Actions, Make
