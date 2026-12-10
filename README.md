# Measurement-Based Remotization of PLC Tasks over an Emulated 5G Network

Master's thesis in Telecommunications Engineering, University of Bologna (research at WiLab, CNIT).
Author: Sahelsadat Bouriabaf. Supervisor: Prof. Roberto Verdone. Academic year 2025/2026.

## What this is
A testbed, a measurement-based classification rule and a run-time monitor that decide which PLC tasks can run
remotely over an emulated 5G link (OpenAirInterface, Docker, RabbitMQ).

Main results (emulated radio, one virtual machine):
- Without 5G, 19–20 of 25 tasks qualify for remote execution; on 5G only 3–6.
- A start-up calibration is a filter, not a guarantee: 4 of 10 runs missed more than 5% of deadlines (worst 28.6%).
- Under a 6 s outage, a run-time monitor with local fallback cut the mean miss rate from 27.5% to 3.3%, at the cost of 32–56% local execution.

## Contents
| Folder | Content |
|---|---|
| `thesis/` | Final thesis (PDF and Word) |
| `thesis/build/` | Python scripts and Markdown sources that generate the thesis document and its figures |
| `thesis/figures/` | Figures used in the thesis |
| `slides/` | Defence presentation, speaking script, and the scripts that build them |

## Rebuild the thesis
```bash
cd thesis/build
pip install python-docx matplotlib
bash run_all.sh      # regenerates the content files
python3 paginate.py  # computes page numbers (needs LibreOffice and poppler-utils)
```

## Not included
The testbed code (OAI configuration, PLC programs, MiR replay, channel controller) and the raw experiment logs
live on the author's virtual machine and are not part of this repository yet.

## Licence
Text and figures: all rights reserved by the author unless stated otherwise.
