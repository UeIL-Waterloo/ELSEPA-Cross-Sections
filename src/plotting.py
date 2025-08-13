import matplotlib.pyplot as plt
from utils import (make_square)

def plot_cross_sections_vs_energy(energies_keV, eff_curves, total_curve, eff_labels=None, total_label="Total", outpath=None,
                                   square=False, show_legend=True, font=14):
    """
    Plot effective and total cross sections vs energy.
    eff_curves: list of arrays, each shape (len(energies_keV), 2) or (len(energies_keV),)
    total_curve: array, shape (len(energies_keV),) or (len(energies_keV), 2)
    eff_labels: list of str, labels for each effective curve
    """
    plt.figure(figsize=(7, 5))
    for i, curve in enumerate(eff_curves):
        label = eff_labels[i] if eff_labels else f"Eff {i+1}"
        plt.plot(energies_keV, curve[:, 1], label=label)
    plt.plot(energies_keV, total_curve[:, 1], color='red', label=total_label)
    plt.xlabel(r"$\mathit{E}$ /keV", fontsize=font)
    plt.ylabel( r"$\mathit{σ}_\mathrm{eff,q}$ /a₀²", fontsize=font)
    plt.gca().tick_params(axis='both', which='major', labelsize=font-2)
    if show_legend:
        plt.legend(fontsize=12)

    make_square(enabled=square)

    plt.tight_layout()
    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()

def plot_cross_section_ratios(energies_keV, ratio_curves, labels=None, outpath=None,
                               square=False, show_legend=True, font=14):
    """
    Plot ratios of effective to total cross section vs energy.
    ratio_curves: list of arrays, each shape (len(energies_keV),)
    total_curve: array, shape (len(energies_keV), 2) or (len(energies_keV),)
    labels: list of str, labels for each ratio curve
    """
    plt.figure(figsize=(7, 5))
    labels.append("Total")
    for i, curve in enumerate(ratio_curves):
        label = labels[i] if labels else f"Eff {i+1}"
        plt.plot(energies_keV, curve, label=label)
    plt.xlabel(r"$\mathit{E}$ /keV", fontsize=font)
    plt.ylabel(r"$\mathit{σ}_\mathrm{eff,q}$/ $\mathit{σ}_\mathrm{total}$", fontsize=font)
    plt.gca().tick_params(axis='both', which='major', labelsize=font-2)
    if show_legend:
        plt.legend(fontsize=12)
    ax = plt.gca()

    make_square(enabled=square)

    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()

def plot_cumulative_curves(curves, s_list, energies_to_plot, outpath=None,
                            square=False, show_legend=True, font=14):
    """
    curves: list of arrays, each shape (len(s_list), 2) or (len(s_list),)
    s_list: array of s values (Å⁻¹)
    energies_to_plot: list of energies (eV) corresponding to each curve
    """
    plt.figure(figsize=(7, 5))
    for curve, energy in zip(curves, energies_to_plot):
        if curve.ndim == 2:
            plt.plot(curve[:, 0], curve[:, 1], label=f"{energy/1000:.1f} keV")
        else:
            plt.plot(s_list, curve, label=f"{energy/1000:.1f} keV")
    plt.xlabel(r"$\mathit{q}_\mathrm{max}$ /Å⁻¹", fontsize=font)
    plt.ylabel(r"$\mathit{σ}_\mathrm{eff,E}$ /a₀²", fontsize=font)
    plt.gca().tick_params(axis='both', which='major', labelsize=font-2)
    if show_legend:
        plt.legend(title="Energy", fontsize=12)

    make_square(enabled=square)

    plt.tight_layout()
    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()

def plot_ratio_curves(ratio_curves, s_list, energies_to_plot, ref_energy, outpath=None,
                       square=False, show_legend=True, font=14):
    """
    Plot ratios of effective cross sections to a reference energy.
    Drops the first s_list value (usually s=0) to avoid 0/0.
    Legend shows only numerator energy in keV.
    """
    plt.figure(figsize=(7, 5))
    s_list_pos = s_list[1:]
    for curve, energy in zip(ratio_curves, energies_to_plot):
        plt.plot(s_list_pos, curve[1:], label=f"{energy/1000:.1f} keV")
    plt.xlabel(r"$\mathit{q}_\mathrm{max}$ /Å⁻¹", fontsize=font)
    plt.ylabel(r"$\mathit{σ}_\mathrm{eff,E}$ / $\mathit{σ}_\mathrm{eff,5 MeV}$", fontsize=font)
    plt.gca().tick_params(axis='both', which='major', labelsize=font-2)
    if show_legend:
        plt.legend(title="Energy", fontsize=12)

    make_square(enabled=square)

    plt.tight_layout()
    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()

def plot_theory_scaling(energies_keV, scaled_curves, labels=None, outpath=None,
                         square=False, show_legend=True, font=14):
    """
    Plot cross sections multiplied by a scaling factor (e.g., β²) vs energy.
    scaled_curves: list of arrays, each shape (len(energies_keV),)
    labels: list of str, labels for each curve
    """
    plt.figure(figsize=(7, 5))
    for i, curve in enumerate(scaled_curves):
        label = labels[i] if labels else f"Curve {i+1}"
        plt.plot(energies_keV, curve, label=label)
    plt.xlabel(r"$\mathit{E}$ /keV", fontsize=font)
    plt.ylabel(r"$\mathit{β²σ}_\mathrm{eff,q}$", fontsize=font)
    plt.gca().tick_params(axis='both', which='major', labelsize=font-2)
    if show_legend:
        plt.legend(fontsize=12)

    make_square(enabled=square)

    plt.tight_layout()
    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()
