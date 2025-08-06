import numpy as np

# === File Paths ===
DATA_DIR = r"C:\Users\gbras\OneDrive\PhD Files\Electron Imaging Lab\Software\Python\ELSEPA Cross Sections\data\S DCS Data"
PLOTS_DIR = r"C:\Users\gbras\OneDrive\PhD Files\Electron Imaging Lab\Software\Python\ELSEPA Cross Sections\plots"

# === Physical Constants ===
H = 4.135667696e-15      # eV*s
C = 299792458            # m/s
MC2 = 0.51099895e6       # eV
E_CHARGE = 1.602176634e-19  # C
A0 = 2.8002852e-21       # m^2

# === Energy Grid Parameters ===
E_MIN = 50_000           # eV
E_BREAK = 1_000_000      # eV
E_MAX = 5_000_000        # eV
GEOM_STEP = 0.06         # log step for geometric energies
LIN_STEP = 50_000        # linear step for linear energies

# === Energy Grids ===
GEOM_ENERGIES = np.exp(np.arange(np.log(E_MIN), np.log(E_BREAK), GEOM_STEP))
LIN_ENERGIES = np.arange(E_BREAK, E_MAX + 1, LIN_STEP)
ENERGIES = np.unique(np.concatenate([GEOM_ENERGIES, LIN_ENERGIES]))
ENERGIES_KEV = ENERGIES / 1_000

# === sRanges for Effective Cross Section Calculations ===
SRANGES = np.array([
    (0, 5),
    (0, 10),
    (0, 20),
])

__all__ = [
    "DATA_DIR", "PLOTS_DIR",
    "H", "C", "MC2", "E_CHARGE", "A0",
    "E_MIN", "E_BREAK", "E_MAX", "GEOM_STEP", "LIN_STEP",
    "GEOM_ENERGIES", "LIN_ENERGIES", "ENERGIES", "ENERGIES_KEV",
    "SRANGES"
]
