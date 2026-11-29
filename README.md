<div align="center">

<img src="assets/aegis-hero.svg" alt="AEGIS AI — Predictive Maintenance" width="100%">

<br>

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

**An intelligent predictive-maintenance prototype for anticipating machine failure risk from sensor signals.**

[Explore the repository](https://github.com/sharau09/AEGIS-AI) · [View architecture](#-system-architecture) · [Run locally](#-get-started)

</div>

---

## ✦ The idea

Industrial machines leave clues before a breakdown. Temperature, rotational speed, torque, and tool wear can reveal unusual operating patterns.

**AEGIS AI** turns those sensor readings into a machine-learning risk estimate, a clear risk band, and practical inspection prompts—inside a simple dashboard and API.

> **Prototype notice:** This repository is an educational engineering project. The included data and labels are synthetic. AEGIS AI is not a certified industrial safety system and must not be used to make real maintenance or shutdown decisions without rigorous validation by qualified engineers.

## ◈ At a glance

<table>
<tr>
<td width="33%" align="center">
<strong>01 · OBSERVE</strong><br>
Sensor readings<br><sub>Temperature · RPM · Torque · Wear</sub>
</td>
<td width="33%" align="center">
<strong>02 · PREDICT</strong><br>
Random Forest model<br><sub>Failure probability estimate</sub>
</td>
<td width="33%" align="center">
<strong>03 · RESPOND</strong><br>
Risk & inspection guidance<br><sub>Healthy · Warning · Critical</sub>
</td>
</tr>
</table>

## ✧ Visual tour

### System architecture

<img src="assets/architecture.svg" alt="AEGIS AI system architecture" width="100%">

### Dashboard direction

<img src="assets/dashboard-preview.svg" alt="AEGIS AI dashboard concept preview" width="100%">

<sub>The dashboard preview is a design illustration. The working Streamlit UI is implemented in <code>dashboard/app.py</code>.</sub>

## ⚙️ What is implemented

| Module | What it does | Location |
|---|---|---|
| Synthetic data generator | Creates reproducible industrial-style sensor rows | `aegis/generate.py` |
| Data validation | Checks columns, missing values, and binary target labels | `aegis/data.py` |
| Exploratory analysis | Writes summary statistics and feature correlations | `aegis/eda.py` |
| Model training | Trains a class-balanced Random Forest classifier | `aegis/train.py` |
| Inference | Returns probability, risk band, and inspection prompts | `aegis/predict.py` |
| REST API | Exposes health and prediction endpoints | `aegis/api.py` |
| Dashboard | Displays dataset overview and interactive predictions | `dashboard/app.py` |
| Quality checks | Runs lightweight unit tests in GitHub Actions | `tests/`, `.github/workflows/` |

## ◇ Risk bands

| Risk band | Current demo threshold | Interpretation |
|---|---:|---|
| 🟢 Healthy | Below 35% | Lower estimated risk |
| 🟡 Warning | 35% to below 70% | Review the reading and operating context |
| 🔴 Critical | 70% or above | Prioritize qualified inspection |

These are **prototype display thresholds**, not validated industrial alarm limits. Calibrate them against real operating data, false-alarm costs, missed failures, and engineering review before any operational use.

## 🚀 Get started

### 1 · Clone the project

```bash
git clone https://github.com/sharau09/AEGIS-AI.git
cd AEGIS-AI
```

### 2 · Create an environment

**Windows PowerShell**
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3 · Install dependencies and prepare the data

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
python scripts/generate_data.py
```

The repository includes a 5,000-row synthetic CSV at `data/raw/machine_sensor_data.csv`. Run the generator again to reproduce the demo dataset.

### 4 · Run analysis and train the model

```bash
python -m aegis.eda
python -m aegis.train
```

The trained artifact is saved locally to `models/failure_model.joblib`; evaluation output is written to `reports/`.

### 5 · Start the API

```bash
uvicorn aegis.api:app --reload
```

- API health: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)
- Interactive API docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 6 · Launch the dashboard

Open a **second terminal**, activate the same virtual environment, then run:

```bash
streamlit run dashboard/app.py
```

## ⇄ Try the prediction API

Send a `POST` request to `/predict`:

```json
{
  "air_temperature_k": 300.0,
  "process_temperature_k": 310.0,
  "rotational_speed_rpm": 1500,
  "torque_nm": 40.0,
  "tool_wear_min": 120
}
```

The response includes:
- `failure_probability` — model-estimated probability for the positive class
- `risk_level` — Healthy, Warning, or Critical
- `predicted_failure` — binary prediction using the current 0.5 cutoff
- `recommendations` — rule-based inspection prompts

## 🧪 Tests

```bash
pytest -q
```

A GitHub Actions workflow runs the test suite on pushes and pull requests. See the [Actions tab](https://github.com/sharau09/AEGIS-AI/actions).

## 🐳 Docker

Build and start the services:

```bash
docker compose up --build
```

| Service | Local address |
|---|---|
| FastAPI | [http://localhost:8000/docs](http://localhost:8000/docs) |
| Streamlit | [http://localhost:8501](http://localhost:8501) |

## 🗂️ Project structure

```text
AEGIS-AI/
├── .github/
│   └── workflows/
│       └── tests.yml            # Continuous integration
├── aegis/
│   ├── config.py                # Paths and feature definitions
│   ├── data.py                  # Dataset validation and loading
│   ├── generate.py              # Synthetic sensor data generator
│   ├── eda.py                   # Exploratory data analysis
│   ├── train.py                 # Model training and evaluation
│   ├── predict.py               # Inference and risk mapping
│   └── api.py                   # FastAPI endpoints
├── assets/
│   ├── aegis-hero.svg            # Repository hero artwork
│   ├── aegis-mark.svg            # Shield identity mark
│   ├── architecture.svg          # System architecture illustration
│   └── dashboard-preview.svg     # Dashboard concept visual
├── dashboard/
│   └── app.py                   # Streamlit dashboard
├── data/
│   ├── raw/
│   │   └── machine_sensor_data.csv
│   └── sample_sensor_data.csv
├── docs/
│   ├── DATASET.md
│   ├── MODEL_CARD.md
│   ├── PROJECT_MODULES.md
│   └── ROADMAP.md
├── models/
│   └── README.md                # Local model artifact instructions
├── reports/                     # Generated analysis and metrics
├── scripts/
│   └── generate_data.py
├── tests/
│   ├── test_generate.py
│   └── test_predict.py
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── requirements.txt
```

## 🧭 Project notes & next milestones

- [Project modules](docs/PROJECT_MODULES.md) — responsibilities of each component
- [Dataset notes](docs/DATASET.md) — schema and synthetic-data limitations
- [Model card](docs/MODEL_CARD.md) — intended use, evaluation, and risks
- [Roadmap](docs/ROADMAP.md) — planned engineering upgrades

## 🌱 Roadmap

- [x] Reproducible synthetic dataset and data pipeline
- [x] Random Forest training and evaluation
- [x] FastAPI prediction service
- [x] Streamlit prototype dashboard
- [x] Docker and automated test workflow
- [ ] Validate with a real, appropriately licensed industrial dataset
- [ ] Probability calibration and cost-aware threshold selection
- [ ] Time-series / sequence-based failure forecasting
- [ ] Sensor streaming and machine-level history
- [ ] Authentication, audit trail, and monitored deployment

## 🤝 Contributing

See the [contribution guide](docs/CONTRIBUTING.md) before opening a pull request. Issues, bug reports, and thoughtful improvements are welcome. Please include reproduction steps, expected behaviour, and relevant logs when reporting a problem. Do not upload credentials, private telemetry, or sensitive operational data.

## 📜 License

No license has been added yet. Until a license is selected, the repository remains under the default copyright rules. Add a license file before encouraging reuse or redistribution.

---

<div align="center">

<img src="assets/aegis-mark.svg" alt="AEGIS AI shield" width="76">

**AEGIS AI**  
*See the signal. Understand the risk. Plan the response.*

<sub>Built as an educational AI / ML engineering portfolio project.</sub>

</div>
