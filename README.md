# Creature Survival Simulation

A small grid-based survival simulation built with **Python** and
**PyTorch**. The simulation models a 4×4 population whose life is
affected by accumulating poison and limited healing energy. It records
the number of living creatures after each round and plots the population
history with Matplotlib.

## Features

-   4×4 grid of creatures.
-   Random initial life, poison strength, and healing energy.
-   Poison reduces life each round.
-   Life cannot fall below zero or exceed `MAXLIFE`.
-   Healing is limited by available healer energy and the creature's
    missing life.
-   Creatures that reach zero life cannot be healed.
-   Healing also reduces poison strength.
-   Additional poison is generated each round.
-   Healing energy regenerates every five rounds, up to `SHEILD_LIFE`.
-   Simulation continues until every creature has zero life.
-   A line graph displays the number of living creatures per round.
-   Uses CUDA when PyTorch detects a compatible CUDA setup; otherwise,
    it uses the CPU.

## Requirements

-   Python 3.9 or newer
-   PyTorch
-   Matplotlib

See [`requirements.txt`](requirements.txt) for the Python packages.

## Setup

### 1. Create and activate a virtual environment

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

``` bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Install a CUDA-enabled PyTorch build (optional)

The standard `requirements.txt` installation may install a CPU build of
PyTorch, depending on your platform and package index. If you want GPU
acceleration, install the PyTorch build that matches your CUDA
environment using the official selector:

https://pytorch.org/get-started/locally/

Verify CUDA availability:

``` bash
python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('Device:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU')"
```

## Run

Save the simulation code in a file such as `simulation.py`, then run:

``` bash
python simulation.py
```

The simulation prints the living population after each round. When all
creatures have zero life, it prints the total number of rounds and
displays the survival graph.

## Configuration

The main constants control the simulation:

  Constant        Purpose
  --------------- -------------------------------------------------
  `MAXLIFE`       Maximum life value for a creature
  `SHEILD_LIFE`   Maximum stored healer energy after regeneration
  `COUNT`         Number of completed simulation rounds

The grid size is currently fixed at `4 × 4` in the tensor creation and
random-generation functions.

## Notes

-   The random values mean that each run can produce a different result.
-   The simulation has no maximum-round cutoff. It runs until all life
    values become zero. If the healing and poison mechanics allow a
    creature to survive indefinitely, the simulation may also continue
    indefinitely.
-   The graph is shown after the simulation ends. Matplotlib may require
    a graphical desktop session to display the plot.
-   The name `SHEILD_LIFE` is retained to match the current source code.

## Project files

``` text
.
├── simulation.py
├── README.md
└── requirements.txt
```

## License

No license has been specified yet. Add a `LICENSE` file if you intend to
distribute the project.
