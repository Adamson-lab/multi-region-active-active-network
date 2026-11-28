$ErrorActionPreference = "Stop"
$env:PYTHONPATH = "$PWD\src"
python -m activemeshctl.cli validate
python -m activemeshctl.cli run
python -m activemeshctl.cli compile
python scripts\doctor.py
python -m unittest discover -s tests -p "test_*.py" -v
