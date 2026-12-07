from pathlib import Path
import numpy as np
import xarray as xr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
# File paths
GROUP_DIR = Path(__file__).resolve().parent
DATA_DIR = GROUP_DIR / "data"
OUTPUT_DIR = GROUP_DIR / "website" / "images"

PRIMARY_CASE = DATA_DIR / "primary_event.nc"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def calculate_index(temp_f, precip_rate, cape, gusts, dpt, visi, clo, w_speed):
    """Use eight same-shape NumPy arrays to return one index array."""

    temp_f = np.asarray(temp_f, dtype=float)
    precip_rate = np.asarray(precip_rate, dtype=float)
    cape = np.asarray(cape, dtype=float)
    gusts = np.asarray(gusts, dtype=float)
    dpt = np.asarray(dpt, dtype=float)
    visi = np.asarray(visi, dtype=float)
    clo = np.asarray(clo, dtype=float)
    w_speed = np.asarray(w_speed, dtype=float)

    # Temperature
    temp_contribution = np.zeros_like(temp_f)

    mask = (temp_f >= 45)
    temp_contribution[mask] = 0.0

    mask = (temp_f >= 32) & (temp_f < 45)
    temp_contribution[mask] = (temp_f[mask] - 45) / -13

    mask = (temp_f <= 32)
    temp_contribution[mask] = 1.0

    # Precipitation
    prate_contribution = np.zeros_like(precip_rate)

    mask = (precip_rate <= .0007)
    prate_contribution[mask] = 0.0

    mask = (precip_rate > .0007) & (precip_rate < .003)
    prate_contribution[mask] = (precip_rate[mask] - .0007) / .0023

    mask = (precip_rate >= .003)
    prate_contribution[mask] = 1.0

    # CAPE
    cape_contribution = np.zeros_like(cape)

    mask = (cape <= 0)
    cape_contribution[mask] = 0.0

    mask = (cape >= 0) & (cape < 50)
    cape_contribution[mask] = (cape[mask] - 0) / 50

    mask = (cape > 50)
    cape_contribution[mask] = 1.0

    # Wind gusts
    gust_contribution = np.zeros_like(gusts)

    mask = (gusts <= 7)
    gust_contribution[mask] = 0.0

    mask = (gusts > 7) & (gusts < 14)
    gust_contribution[mask] = (gusts[mask] - 7) / 7

    mask = (gusts >= 14)
    gust_contribution[mask] = 1.0

    # Dew point
    dpt_contribution = np.zeros_like(dpt)

    mask = (dpt <= 10)
    dpt_contribution[mask] = 0.0

    mask = (dpt > 10) & (dpt < 29)
    dpt_contribution[mask] = (dpt[mask] - 10) / 19

    mask = (dpt >= 29)
    dpt_contribution[mask] = 1.0

    # Visibility
    vis_contribution = np.zeros_like(visi)

    mask = (visi >= 800)
    vis_contribution[mask] = 0.0

    mask = (visi >= 400) & (visi < 800)
    vis_contribution[mask] = (visi[mask] - 800) / -400

    mask = (visi <= 400)
    vis_contribution[mask] = 1.0

    # Cloud cover
    clo_contribution = np.zeros_like(clo)

    mask = (clo < 50)
    clo_contribution[mask] = 0.0

    mask = (clo >= 50) & (clo < 100)
    clo_contribution[mask] = (clo[mask] - 50) / 50

    mask = (clo >= 100)
    clo_contribution[mask] = 1.0

    # Wind speed
    speed_contribution = np.zeros_like(w_speed)

    mask = (w_speed <= 4)
    speed_contribution[mask] = 0.0

    mask = (w_speed > 4) & (w_speed < 10)
    speed_contribution[mask] = (w_speed[mask] - 4) / 6

    mask = (w_speed >= 10)
    speed_contribution[mask] = 1.0

    index_values = (
        temp_contribution * 0.3
        + prate_contribution * 0.2
        + cape_contribution * 0.05
        + gust_contribution * 0.1
        + dpt_contribution * 0.05
        + vis_contribution * 0.2
        + clo_contribution * 0.05
        + speed_contribution * 0.05
    ) * 100

    return index_values

# Map creation
import cartopy.crs as ccrs
import cartopy.feature as cfeature


def create_index_map(ds, forecast_index, init_time):
    """Create and save a nine-panel weather and threat-index map."""

    LEAD_DIM = "step"

    # Select this forecast time
    frame = ds.isel({LEAD_DIM: forecast_index})

    # Convert weather variables (keeping the original notebook conversions)
    temp_f = (frame["t2m"] - 273.15) * 9 / 5 + 32
    precip_rate = frame["prate"] * 3600
    cape = frame["cape"]
    gusts = frame["gust"]
    dpt = (frame["d2m"] - 273.15) * 9 / 5 + 32
    visi = frame["vis"]
    clo = frame["tcc"] * 100

    if "max_10si" in frame:
        w_speed = frame["max_10si"]
    else:
        w_speed = np.hypot(frame["u10"], frame["v10"])

    # Calculate the threat index using the original function
    index_values = calculate_index(
        temp_f.values,
        precip_rate.values,
        cape.values,
        gusts.values,
        dpt.values,
        visi.values,
        clo.values,
        w_speed.values
    )

    # Fields displayed in the nine panels
    fields = [
        index_values,
        temp_f.values,
        precip_rate.values,
        cape.values,
        gusts.values,
        dpt.values,
        visi.values,
        clo.values,
        w_speed.values
    ]

    field_titles = [
        "Snow Squall Threat Index (0-100)",
        "Temperature (°F)",
        "Precipitation Rate (mm/hr)",
        "CAPE (J/kg)",
        "Wind Gust (m/s)",
        "Dew Point (°F)",
        "Visibility (m)",
        "Cloud Cover (%)",
        "Wind Speed (m/s)"
    ]

    # Get latitude and longitude
    lat = ds["latitude"].values
    lon = ds["longitude"].values

    # Get forecast hour and valid time
    lead_hr = int(
        frame[LEAD_DIM].values / np.timedelta64(1, "h")
    )

    if "valid_time" in frame.coords:
        valid_time = pd.Timestamp(frame["valid_time"].values)
    else:
        valid_time = pd.Timestamp(init_time) + pd.Timedelta(hours=lead_hr)

    # Set up the nine-panel figure
    fig, axes = plt.subplots(
        3, 3,
        figsize=(24, 20),
        subplot_kw={"projection": ccrs.PlateCarree()},
        constrained_layout=True
    )

    axes = axes.ravel()

    # Plot settings for each panel
    color_maps = [
        "YlOrRd", "coolwarm", "turbo",
        "YlOrRd", "plasma", "coolwarm",
        "viridis", "Greys", "plasma"
    ]

    color_min = [
        0, None, 0, 0, 0, 0, 0, 0, 0
    ]

    color_max = [
        100, None, 10, 160, 35, 65, 90000, 100, 50
    ]

    # Create each panel
    for i, ax in enumerate(axes):

        mesh = ax.pcolormesh(
            lon,
            lat,
            fields[i],
            cmap=color_maps[i],
            vmin=color_min[i],
            vmax=color_max[i],
            shading="auto",
            transform=ccrs.PlateCarree()
        )

        ax.set_extent(
            [
                np.nanmin(lon),
                np.nanmax(lon),
                np.nanmin(lat),
                np.nanmax(lat)
            ],
            crs=ccrs.PlateCarree()
        )

        # Geographic features from the original notebook
        ax.add_feature(cfeature.LAKES.with_scale("50m"))
        ax.add_feature(cfeature.RIVERS.with_scale("50m"))
        ax.add_feature(cfeature.STATES.with_scale("50m"))
        ax.add_feature(cfeature.BORDERS.with_scale("50m"))
        ax.coastlines(resolution="50m")

        ax.gridlines(
            draw_labels=True,
            linewidth=0.5,
            alpha=0.5,
            linestyle="--"
        )

        ax.set_title(field_titles[i], fontsize=12)

        fig.colorbar(
            mesh,
            ax=ax,
            orientation="vertical",
            pad=0.02,
            shrink=0.8
        )

    # Overall figure title
    fig.suptitle(
        f"Snow Squall Threat Index | "
        f"Initialization: {pd.Timestamp(init_time)} | "
        f"Forecast Hour: {lead_hr} | "
        f"Valid Time: {valid_time}",
        fontsize=16
    )

    # Save instead of displaying
    output_file = OUTPUT_DIR / f"threat_{lead_hr:03d}.png"

    fig.savefig(
        output_file,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Saved: {output_file}")

# Main processing pipeline
def main():

    print("Opening forecast dataset...")

    ds = xr.open_dataset(PRIMARY_CASE)

    init_time = ds["time"].values

    forecast_count = ds.sizes["step"]

    print(f"Found {forecast_count} forecast times.")

    for forecast_index in range(forecast_count):

        print(
            f"Processing forecast "
            f"{forecast_index + 1} of {forecast_count}..."
        )

        create_index_map(
            ds,
            forecast_index,
            init_time
        )

    ds.close()

    print("All forecast maps have been saved.")


if __name__ == "__main__":
    main()
