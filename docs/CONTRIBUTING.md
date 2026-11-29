# Contributing to AEGIS AI

Thanks for considering a contribution.

## Local setup
1. Create and activate a Python 3.11 virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Generate demo data with `python scripts/generate_data.py`.
4. Run tests with `pytest -q`.

## Pull request checklist
- Keep changes focused and explain the motivation.
- Add or update tests for changed behaviour.
- Document new configuration and commands.
- Do not commit credentials, private sensor data, or generated environment folders.
- Clearly label synthetic data and unvalidated assumptions.
- Avoid describing prototype functionality as production-certified.

## Reporting issues
Include the operating system, Python version, commands run, full error output, and expected behaviour. Remove secrets and sensitive operational data before posting logs.
