pytest
python -m pytest --junit-xml report.xml
python -m pytest --maxfail=1
python -m pytest --exitfirst
python -m pytest --quiet
python -m pytest --verbose
python -m pytest -k one
python -m pytest tests/test_math.py::test_one_plus_one
python -m pytest tests/test_accum.py
python -m pytest stuff
python -m pytest --html=report.html
python -m pytest --cov=stuff
python -m pytest --cov=stuff --cov=tests
python -m pytest --cov=stuff --cov-report html
python -m pytest --cov=stuff --cov-branch
python -m pytest -n 3
