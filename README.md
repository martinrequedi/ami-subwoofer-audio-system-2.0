# Ami Subwoofer Audio System 2.0

A DIY car audio system for my Citroën Ami, version 2. The [first attempt](https://github.com/martinrequedi/ami-subwoofer-box) was a single-sub box fitted to a 3D scan. This one is the full plan: two 8" subs in a 3D-printed sealed box, coaxials in the glovebox, a Musway M5 EVO amp with DSP and Bluetooth from the phone. The goal was to sound at least as good as a JBL PartyBox 310 inside the car without draining the Ami's small 12 V battery.

Status: planning. The amp is bought; the box isn't designed yet and the rest isn't ordered.

![Box layout with two subs](media/box-layout-2-subs-v2.png)

## How it works

- Subs: 2× Musway MWS822 (20 cm, 2+2 Ω) in one sealed printed box of about 13 L (5.6–6.4 L per sub), 12 mm walls, filled with fibre. Ported was ruled out: the port air speed would hit 45–60 m/s.
- Front: Hertz CX 100 coaxials, high-passed at 180 Hz so they stay within their excursion.
- Amp: Musway M5 EVO (5 channels, DSP), powered straight from the auxiliary 12 V battery with 10 mm² cable and a 40 A fuse within 30 cm of the battery.
- Turn-on: REM through an add-a-fuse in fuse slot F18 with a 3 A fuse, so it only plays with the car on.
- Expected draw: around 5 A with loud music, 10 A flat out with heavy bass.

## What's here

- `01_Resumen/`: full write-up of decisions, measurements, power plan, simulations and sources (Spanish, also as PDF).
- `02_Lista_de_componentes/`: current shopping list with prices.
- `04_Escaneo_3D_hueco_sub/`: Scaniverse scan of the space (STL and OBJ).
- `05_Calculos_y_scripts/`: my own Thiele-Small simulator for sealed and ported boxes (`sim/`), the runs comparing subs and box sizes, and drawing scripts (`tools/`).
- `media/`: box layout, renders of the scan and photos of the fuse box.

## Usage

```
cd 05_Calculos_y_scripts/sim
python3 run4.py
```

Needs Python 3 with numpy; the drawing scripts also use matplotlib and scipy.

## Built with

Python, numpy, matplotlib, Scaniverse.
