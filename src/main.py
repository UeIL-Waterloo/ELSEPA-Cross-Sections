import numpy as np
import argparse
from config import DATA_DIR, ENERGIES, ENERGIES_KEV, SRANGES, SQUARE_PLOTS, SHOW_LEGEND,FONT_SIZE
from utils import (
    get_file_association, get_nearest_file, load_data, interpolate_dcs,
    effective_sigma, total_sigma
)
import plotting

def main():
    parser = argparse.ArgumentParser(description="ELSEPA Cross Section Analysis")
    parser.add_argument('-d', '--data-dir', type=str, default=DATA_DIR, help='Path to data directory')
    args = parser.parse_args()

    data_dir = args.data_dir

    assoc = get_file_association(data_dir)
    eff_curves = [[] for _ in SRANGES]
    total_curve = []

    # Loop over all energies
    for K, K_keV in zip(ENERGIES, ENERGIES_KEV):
        path = get_nearest_file(assoc, K)
        theta, dcs = load_data(path, K)
        dcs_interp = interpolate_dcs(theta, dcs)

        # Effective cross sections for each sRange
        for i, s_range in enumerate(SRANGES):
            sigma_eff = effective_sigma(K, s_range, dcs_interp)
            eff_curves[i].append([K_keV, sigma_eff])

        # Total cross section
        sigma_tot = total_sigma(K, dcs_interp)
        total_curve.append([K_keV, sigma_tot])

    # Convert to numpy arrays for plotting
    eff_curves = [np.array(curve) for curve in eff_curves]
    total_curve = np.array(total_curve)
    complete_curves = eff_curves + [total_curve]

    # Plot effective and total cross sections
    eff_labels = [f"Eff (0→{s[1]} Å⁻¹)" for s in SRANGES]
    plotting.plot_cross_sections_vs_energy(
        ENERGIES_KEV, eff_curves, total_curve, eff_labels=eff_labels, total_label="Total",
          square=SQUARE_PLOTS, show_legend=SHOW_LEGEND, font=FONT_SIZE
    )

    # Plot ratios (effective/total)
    """     total_vals = total_curve[:, 1]
    ratio_curves = [curve[:, 1] / total_vals for curve in complete_curves]
    plotting.plot_cross_section_ratios(
        ENERGIES_KEV, ratio_curves, labels=eff_labels,
          square=SQUARE_PLOTS, show_legend=SHOW_LEGEND, font=FONT_SIZE
    ) """

    # --- Cumulative curves ---
    # Define s_list (q values in Å⁻¹)
    s_min = 0
    s_max = 20
    n_points = 100
    s_list = np.linspace(s_min, s_max, n_points + 1)

    # Choose energies to plot cumulative curves for (e.g., a subset)
    energies_to_plot = [100_000, 200_000, 300_000, 500_000, 1_000_000, 3_000_000, 5_000_000]
    cumul_curves = []

    for K in energies_to_plot:
        path = get_nearest_file(assoc, K)
        theta, dcs = load_data(path, K)
        dcs_interp = interpolate_dcs(theta, dcs)
        curve = []
        for s in s_list:
            # Compute upper integration limit for theta
            from utils import theta_rad, integrate_dcs
            theta_max = theta_rad(s, K)
            sigma = integrate_dcs(dcs_interp, 0, theta_max)
            curve.append([s, sigma])
        cumul_curves.append(np.array(curve))

    # Plot cumulative curves
    plotting.plot_cumulative_curves(
        cumul_curves, s_list, energies_to_plot,
          square=SQUARE_PLOTS, show_legend=SHOW_LEGEND, font = FONT_SIZE
    )

    # --- Cumulative curve ratios ---
    # Use the last energy as reference
    ref_curve = cumul_curves[-1][:, 1]
    ratio_curves = []
    for curve in cumul_curves:
        # Avoid division by zero
        ratio = np.divide(curve[:, 1], ref_curve, out=np.zeros_like(curve[:, 1]), where=ref_curve!=0)
        ratio_curves.append(ratio)

    plotting.plot_ratio_curves(
        ratio_curves, s_list, energies_to_plot, ref_energy=energies_to_plot[-1],
          square=SQUARE_PLOTS, show_legend=SHOW_LEGEND, font = FONT_SIZE
    )
 
    # --- Theory scaling (e.g., multiply by β²) ---
    # Define the scaling factor (β²)
    def gamma_rel(K):
        from config import MC2
        return 1 + K / MC2

    def beta_squared(K):
        g = gamma_rel(K)
        return 1 - 1 / (g * g)

    # Compute scaling for each energy
    scaling = np.array([beta_squared(K * 1_000) for K in ENERGIES_KEV])  # K in eV

    # Scale effective and total curves
    scaled_eff_curves = [curve[:, 1] * scaling for curve in eff_curves]
    scaled_total_curve = total_curve[:, 1] * scaling

    # Combine for plotting
    all_scaled_curves = scaled_eff_curves + [scaled_total_curve]
    all_labels = eff_labels + ["Total × β²"]

    plotting.plot_theory_scaling(
        ENERGIES_KEV, all_scaled_curves, labels=all_labels,
          square=SQUARE_PLOTS, show_legend=SHOW_LEGEND, font = FONT_SIZE
    )

if __name__ == "__main__":
    main() 