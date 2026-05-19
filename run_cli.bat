@echo off
set PYTHONPATH=%PYTHONPATH%;%CD%
py -m AI-Network-Anomaly-Detection.cli.main %*
