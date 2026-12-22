# PantryPilot

Christmas Collection 2026 — Built with Appy.py

## Run
Python 3.12 with Tkinter (no third-party Python packages). Run `python appy.py` from this folder, or use the launch script with Python on PATH. Optional Conda: `conda env create -f environment.yml`, then `conda activate pantrypilot`. No Docker or network required after runtime installation.

## Use
Select sample_inventory.json or your own JSON list of ingredient names. To create a new inventory, enter a new path and comma-separated ingredients, then Inventory. Match recipes ranks by ingredient presence. Plan meals chooses the highest matches and lists missing ingredients. Export creates a new JSON file. No quantity tracking, nutrition or allergy verification.

## Release status
Development candidate. Local functional and Linux GUI smoke tests; Windows/macOS not independently qualified. Python/Tk runtime not bundled. MIT license.

## Egg-Nogg & Appy.py
Minimal Space — Maximum Results. Independent modules, local execution, no Docker.
