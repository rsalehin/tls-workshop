"""Draw the data figures of the lecture notes from the rmpipe code.

Every curve in these figures is computed by the package itself, so the
figures always show what the released code does. Run from the repository
root:

    python scripts/make_figures.py

Output: figures/fig-*.pdf (vector) for the notes; the hand-drawn diagrams
in figures/ are SVG sources and are not touched by this script.
"""

import sys, pathlib
import numpy as np
import astropy.units as u
import matplotlib

matplotlib.use("Agg")  # no display needed (cluster, CI)
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rmpipe import (  # noqa: E402
    freq_to_lambda_sq,
    polarization_angle,
    simulate_faraday_thin,
    rmsynth_1d,
    rmsf,
    peak_rm,
)
from rmpipe.rmsynth import rmsynth_parameters  # noqa: E402

FIG = ROOT / "figures"

# Colours of the notes (Direction B).
NAVY, OCHRE, MUTED, RULE, ERR = (
    "#043882",
    "#8A6D2F",
    "#6B675E",
    "#DDD6C6",
    "#A12C2C",
)

# Use the notes' sans-serif face, so figure text matches the captions.
for f in (ROOT / "notes" / "fonts").glob("SourceSans3-*.otf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update(
    {
        "font.family": "Source Sans 3",
        "font.size": 9,
        "mathtext.fontset": "custom",
        "mathtext.rm": "Source Sans 3",
        "mathtext.it": "Source Sans 3:italic",
        "axes.edgecolor": MUTED,
        "axes.labelcolor": "#222222",
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.frameon": False,
        "pdf.fonttype": 3,  # the OpenType (CFF) fonts embed as Type 3
    }
)

# The reference set-up of the notes: 1-2 GHz in 300 channels.
FREQ = np.linspace(1.0e9, 2.0e9, 300) * u.Hz  # (300,)
L2 = freq_to_lambda_sq(FREQ)  # (300,) m^2
L2V = L2.to_value(u.m**2)  # (300,) plain values for plotting
W = 16.0 / 2.54  # text width of the notes in inches (16 cm)


def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight")
    plt.close(fig)
    print("wrote", f"figures/{name}.pdf")


def fig_angle_vs_lambda_sq():
    """Chapter 0: the angle wraps, and two components bend the line."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(W, 2.5))

    # (a) One Faraday-thin source: measured angles wrap into (-pi/2, pi/2].
    q, u_ = simulate_faraday_thin(FREQ, 1.0, 0.3, 123.4)
    chi = polarization_angle(q, u_)  # (300,) rad, wrapped
    x = np.linspace(0, L2V.max(), 100)
    a.plot(x, 0.3 + 123.4 * x, color=MUTED, lw=1, ls="--", label="true angle")
    a.plot(L2V, chi, ".", ms=2.5, color=NAVY, label="measured angle")
    a.set_xlabel(r"$\lambda^2$ (m$^2$)")
    a.set_ylabel(r"$\chi$ (rad)")
    a.set_title("(a) one source, RM = 123.4 rad m$^{-2}$", loc="left")
    a.legend(loc="upper left", fontsize=8)

    # (b) Two sources along the line of sight: chi is not linear in lambda^2.
    q1, u1 = simulate_faraday_thin(FREQ, 1.0, 0.3, 20.0)
    q2, u2 = simulate_faraday_thin(FREQ, 0.7, 1.2, 120.0)
    q, u_ = q1 + q2, u1 + u2
    chi = np.unwrap(2 * polarization_angle(q, u_)) / 2  # remove the jumps
    b.plot(L2V, chi, color=NAVY, lw=1.2, label=r"$\chi$ (unwrapped)")
    b.set_xlabel(r"$\lambda^2$ (m$^2$)")
    b.set_ylabel(r"$\chi$ (rad)")
    b2 = b.twinx()
    b2.plot(L2V, np.hypot(q, u_), color=OCHRE, lw=1.2)
    b2.set_ylabel("|P|", color=OCHRE)
    b2.tick_params(axis="y", colors=OCHRE)
    b2.spines["right"].set_visible(True)
    b2.spines["right"].set_color(OCHRE)
    b.set_title("(b) two sources, RM = 20 and 120 rad m$^{-2}$", loc="left")
    fig.tight_layout(w_pad=2.5)
    save(fig, "fig-0-1-angle-vs-lambda-sq")


def fig_rmsf():
    """Chapter 0: the RMSF of the reference set-up and its width."""
    phi = np.arange(-300.0, 300.01, 0.25)  # (2401,) rad m^-2
    r = rmsf(L2, phi)  # (2401,) complex
    par = rmsynth_parameters(L2)
    half = np.abs(r) >= 0.5  # samples above half maximum
    fwhm_measured = phi[half].max() - phi[half].min()

    fig, ax = plt.subplots(figsize=(W, 2.4))
    ax.plot(phi, r.real, color=RULE, lw=1, label="real part")
    ax.plot(phi, r.imag, color=OCHRE, lw=0.8, ls=":", label="imaginary part")
    ax.plot(phi, np.abs(r), color=NAVY, lw=1.4, label="|R(φ)|")
    ax.hlines(0.5, phi[half].min(), phi[half].max(), color=ERR, lw=1)
    ax.annotate(
        f"FWHM = {fwhm_measured:.1f} rad m$^{{-2}}$ (measured)\n"
        f"2√3/Δλ² = {par['fwhm']:.1f} rad m$^{{-2}}$",
        xy=(phi[half].max(), 0.5),
        xytext=(60, 0.62),
        fontsize=8,
        color=ERR,
        arrowprops=dict(arrowstyle="-", color=ERR, lw=0.6),
    )
    ax.set_xlabel(r"Faraday depth $\phi$ (rad m$^{-2}$)")
    ax.set_ylabel("RMSF")
    ax.set_xlim(phi[0], phi[-1])
    ax.legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    save(fig, "fig-0-2-rmsf")
    return fwhm_measured


def fig_fdf_two_sources():
    """Chapter 0: two sources resolved (left) and unresolved (right)."""
    phi = np.arange(-200.0, 250.01, 0.5)  # (901,) rad m^-2
    rng = np.random.default_rng(4)  # fixed seed: the figure is reproducible
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.4), sharey=True)
    peaks = []
    for ax, rm2, title in (
        (axes[0], 120.0, "(a) separation 100 rad m$^{-2}$ > FWHM"),
        (axes[1], 60.0, "(b) separation 40 rad m$^{-2}$ < FWHM"),
    ):
        q1, u1 = simulate_faraday_thin(FREQ, 1.0, 0.3, 20.0)
        q2, u2 = simulate_faraday_thin(FREQ, 0.7, 1.2, rm2)
        q = q1 + q2 + rng.normal(0, 0.1, 300)  # (300,)
        u_ = u1 + u2 + rng.normal(0, 0.1, 300)  # (300,)
        fdf, _ = rmsynth_1d(q, u_, L2, phi)  # (901,)
        ax.plot(phi, np.abs(fdf), color=NAVY, lw=1.3, label="|F(φ)|")
        ax.vlines([20.0, rm2], 0, [1.0, 0.7], color=OCHRE, lw=1.6)
        ax.plot([], [], color=OCHRE, lw=1.6, label="true sources")
        ax.set_xlabel(r"Faraday depth $\phi$ (rad m$^{-2}$)")
        ax.set_xlim(phi[0], phi[-1])
        ax.set_title(title, loc="left")
        peaks.append(peak_rm(phi, fdf))
    axes[0].set_ylabel("|F|")
    axes[0].legend(loc="upper left", fontsize=8)
    fig.tight_layout(w_pad=2)
    save(fig, "fig-0-3-fdf-two-sources")
    return peaks


if __name__ == "__main__":
    FIG.mkdir(exist_ok=True)
    fig_angle_vs_lambda_sq()
    fwhm = fig_rmsf()
    peaks = fig_fdf_two_sources()
    print(f"measured RMSF FWHM {fwhm:.1f}; two-source peaks {peaks}")
