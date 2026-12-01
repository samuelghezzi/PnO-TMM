
# Design and Optimization of Broadband Multilayer Reflectors

## Project Overview

This repository contains the work developed during a group project at KU Leuven in collaboration with imec (2025).

The aim of the project was to design and optimize multilayer thin-film structures to achieve specific optical responses using the Transfer Matrix Method (TMM).

The project makes extensive use of the `tmm_fast` Python library to simulate the reflectance and transmittance of multilayer optical structures as a function of wavelength, angle of incidence, polarization, material composition, and layer thickness.

NOTE: A report, a presentation, and a poster were part of the final evaluation. 
Most of the project is not available due to copyright.

## Applications

Three main optical applications were investigated:

- **Optical band-pass filters:** design of wavelength-selective filters for silicon photomultipliers (SiPMs).
- **Phase-change optical switches:** optimization of reflectance contrast between the amorphous and crystalline phases of antimony trisulfide (Sb₂S₃).
- **Beam splitters:** design of broadband polarizing and non-polarizing beam splitters.

## Methodology

- Optical simulations using the Transfer Matrix Method.
- Global optimization using evolutionary algorithms.
- Local optimization using L-BFGS-B and PyTorch automatic differentiation.
- Optimization of material combinations and layer thicknesses.
- Robustness analysis against thickness variations and changes in the angle of incidence.

## Tools and Libraries

- Python
- TMM_fast
- PyTorch
- NumPy
- SciPy
- Matplotlib
- Jupyter Notebook

## Repository Structure

| File | Description |
| --- | --- |
| `example1.py` | Basic TMM simulation example |
| `Simple_Optimization.ipynb` | Thin-film stack optimization |
| `Phase_change_optimization.ipynb` | Phase-change material optimization |
| `plot_stacks.ipynb` | Visualization of multilayer structures |
| `variation_tester.ipynb` | Robustness and sensitivity analysis |

## Contributors

- Akhil Bonagiri
- Anupam Chauhan
- Samuel Ghezzi
- Jasper Dhondt

**Project mentor:** Christian Valencia Campoverde

**Institutions:** KU Leuven and imec

## Acknowledgements

This project was developed for academic and research purposes using the open-source `tmm_fast` library.
