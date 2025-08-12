import numpy as np
from scipy.interpolate import interp1d
from scipy.integrate import quad
import os
import re
from config import H, C, MC2

def get_header_lines(K):
    """
    Return the number of header lines to skip for a given energy K (eV).
    """
    return 38 if K <= 1_000_000 else 31

def load_data(path: str, K: float):
    """
    Load DCS data from a file, skipping the appropriate number of header lines.
    Returns: theta (radians), dcs (same units as file)
    """
    header_lines = get_header_lines(K)
    # Load columns: 1 = angle (deg), 4 = DCS value (assuming 0-based indexing)
    data = np.loadtxt(path, skiprows=header_lines, usecols=(0, 3))
    theta_deg = data[:, 0]
    dcs = data[:, 1]
    theta_rad = np.deg2rad(theta_deg)
    return theta_rad, dcs

def interpolate_dcs(theta: np.ndarray, dcs: np.ndarray):
    return interp1d(theta, dcs, kind="cubic", bounds_error=False, fill_value=0)

def get_file_association(data_dir):
    files = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if os.path.isfile(os.path.join(data_dir, f))]
    assoc = {}
    for fname in files:
        base = os.path.splitext(os.path.basename(fname))[0]
        match = re.search(r'\d+', base)
        if match:
            keV = int(match.group())
            assoc[keV] = fname
    return assoc

def lambda_SI(K):
    """Relativistic electron wavelength in meters for kinetic energy K (eV)."""
    return H * C / np.sqrt(K * (K + 2 * MC2))

def lambda_A(K):
    """Relativistic electron wavelength in Angstroms for kinetic energy K (eV)."""
    return lambda_SI(K) * 1e10

def theta_rad(s, K):
    """Scattering angle (radians) for momentum transfer s (1/Angstrom) and energy K (eV)."""
    lam = lambda_A(K)
    arg = s * lam / (4 * np.pi)
    # Clip to [-1, 1] to avoid invalid arcsin
    arg = np.clip(arg, -1, 1)
    return 2 * np.arcsin(arg)

def get_nearest_file(assoc, K):
    """
    Given a dict assoc mapping keV energies to file paths,
    and a desired energy K (in eV), return the file path with the closest energy.
    """
    target_keV = int(round(K / 1000))
    available_keV = np.array(list(assoc.keys()))
    idx = (np.abs(available_keV - target_keV)).argmin()
    nearest_keV = available_keV[idx]
    return assoc[nearest_keV]

def integrate_dcs(dcs_interp, theta_min, theta_max):
    """
    Numerically integrate 2*pi*dcs(theta)*sin(theta) dtheta from theta_min to theta_max.
    dcs_interp: callable, interpolated DCS function of theta (radians)
    """
    integrand = lambda theta: 2 * np.pi * dcs_interp(theta) * np.sin(theta)
    result, _ = quad(integrand, theta_min, theta_max, limit=100)
    return result

def effective_sigma(K, s_range, dcs_interp):
    """
    Compute effective cross section for energy K (eV) and s_range = (s_min, s_max).
    dcs_interp: interpolated DCS function of theta (radians)
    """
    s_min, s_max = s_range
    theta_min = theta_rad(s_min, K)
    theta_max = theta_rad(s_max, K)
    return integrate_dcs(dcs_interp, theta_min, theta_max)

def total_sigma(K, dcs_interp):
    """
    Compute total cross section for energy K (eV) over all angles.
    dcs_interp: interpolated DCS function of theta (radians)
    """
    return integrate_dcs(dcs_interp, 0, np.pi)

# utils/plotting_helpers.py (or anywhere on your path)
import matplotlib.pyplot as plt

def make_square(ax=None, enabled=True):
    """
    Make the axes' drawing box square without changing data scaling.
    - Call AFTER plotting and BEFORE tight_layout()/savefig() if Matplotlib >= 3.3.
    - On older Matplotlib (no set_box_aspect), call AFTER tight_layout().

    Parameters
    ----------
    ax : matplotlib.axes.Axes or None
        Target axes; defaults to current axes.
    enabled : bool
        If False, no-op (useful for easy toggling).

    Returns
    -------
    matplotlib.axes.Axes
        The axes (unchanged if disabled).
    """
    if not enabled:
        return ax if ax is not None else plt.gca()

    ax = ax if ax is not None else plt.gca()

    # Ensure data aspect is normal — we only want the box square.
    ax.set_aspect('auto', adjustable='box')

    # Preferred (Matplotlib >= 3.3)
    try:
        ax.set_box_aspect(1)  # square axes box, independent of data scale
        return ax
    except Exception:
        pass


# Usage:
# data_dir = r"C:\Users\gbras\pyelsepa\Output\S DCS Data"
# assoc = get_file_association(data_dir)
