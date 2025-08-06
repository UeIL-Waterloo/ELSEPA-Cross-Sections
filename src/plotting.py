import matplotlib.pyplot as plt

def plot_cross_sections_vs_energy(energies_keV, eff_curves, total_curve, eff_labels=None, total_label="Total", outpath=None):
    """
    Plot effective and total cross sections vs energy.
    eff_curves: list of arrays, each shape (len(energies_keV), 2) or (len(energies_keV),)
    total_curve: array, shape (len(energies_keV),) or (len(energies_keV), 2)
    eff_labels: list of str, labels for each effective curve
    """
    plt.figure(figsize=(7, 5))
    # Plot effective curves
    for i, curve in enumerate(eff_curves):
        label = eff_labels[i] if eff_labels else f"Eff {i+1}"
        plt.plot(energies_keV, curve[:, 1], label=label)
    # Plot total cross section as solid red line
    plt.plot(energies_keV, total_curve[:, 1], color='red', label=total_label)
    plt.xlabel("E (keV)", fontsize=14)
    plt.ylabel("σ_eff (a₀²)", fontsize=14)
    plt.legend(fontsize=12)
    plt.tight_layout()
    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()

def plot_cross_section_ratios(energies_keV, ratio_curves, total_curve=None, labels=None, ylabel="σ_eff / σ_total", outpath=None):
    """
    Plot ratios of effective to total cross section vs energy.
    ratio_curves: list of arrays, each shape (len(energies_keV),)
    total_curve: array, shape (len(energies_keV), 2) or (len(energies_keV),)
    labels: list of str, labels for each ratio curve
    """
    plt.figure(figsize=(7, 5))
    # Plot ratio curves
    for i, curve in enumerate(ratio_curves):
        label = labels[i] if labels else f"Eff {i+1}"
        plt.plot(energies_keV, curve, label=label)
    # Plot total/total = 1 as a solid red line, matching the domain
    if total_curve is not None:
        if total_curve.ndim == 2:
            total_vals = total_curve[:, 1]
        else:
            total_vals = total_curve
        total_ratio = total_vals / total_vals  # array of ones, same domain as data
        plt.plot(energies_keV, total_ratio, color='red', linestyle='-', linewidth=2, label="Total")
    plt.xlabel("E (keV)", fontsize=14)
    plt.ylabel(ylabel, fontsize=14)
    plt.legend(fontsize=12)
    plt.tight_layout()
    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()

def plot_cumulative_curves(curves, s_list, energies_to_plot, xlabel="q (Å⁻¹)", ylabel="σ_eff (a₀²)", outpath=None):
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
    plt.xlabel(xlabel, fontsize=14)
    plt.ylabel(ylabel, fontsize=14)
    plt.legend(title="Energy", fontsize=12)
    plt.tight_layout()
    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()

def plot_ratio_curves(ratio_curves, s_list, energies_to_plot, ref_energy, xlabel="q (Å⁻¹)", ylabel=None, outpath=None):
    """
    Plot ratios of effective cross sections to a reference energy.
    Drops the first s_list value (usually s=0) to avoid 0/0.
    Legend shows only numerator energy in keV.
    """
    plt.figure(figsize=(7, 5))
    # Drop the first point (s=0) from all curves and s_list
    s_list_pos = s_list[1:]
    for curve, energy in zip(ratio_curves, energies_to_plot):
        plt.plot(s_list_pos, curve[1:], label=f"{energy/1000:.1f} keV")
    plt.xlabel(xlabel, fontsize=14)
    if ylabel:
        plt.ylabel(ylabel, fontsize=14)
    plt.legend(title="Energy", fontsize=12)
    plt.tight_layout()
    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()

def plot_theory_scaling(energies_keV, scaled_curves, labels=None, ylabel="σ × β²", outpath=None):
    """
    Plot cross sections multiplied by a scaling factor (e.g., β²) vs energy.
    scaled_curves: list of arrays, each shape (len(energies_keV),)
    labels: list of str, labels for each curve
    """
    plt.figure(figsize=(7, 5))
    for i, curve in enumerate(scaled_curves):
        label = labels[i] if labels else f"Curve {i+1}"
        plt.plot(energies_keV, curve, label=label)
    plt.xlabel("E (keV)", fontsize=14)
    plt.ylabel(ylabel, fontsize=14)
    plt.legend(fontsize=12)
    plt.tight_layout()
    if outpath:
        plt.savefig(outpath, dpi=300)
    plt.show()
