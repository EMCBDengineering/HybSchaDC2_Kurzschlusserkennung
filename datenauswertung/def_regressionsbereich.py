import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider


def select_data_range(x, y, save: bool = True):
    """
    Ermöglicht die interaktive Auswahl eines Datenbereichs
    über zwei Slider.

    Parameters
    ----------
    x : array
        x-Daten
    y : array
        y-Daten

    Returns
    -------
    start_idx : int
        Anfangsindex des ausgewählten Bereichs (inklusive)
    end_idx : int
        Endindex des ausgewählten Bereichs (inklusive)
    """

    x = np.asarray(x)
    y = np.asarray(y)

    if x.ndim != 1 or y.ndim != 1:
        raise ValueError("x und y müssen eindimensionale Arrays sein.")

    if len(x) != len(y):
        raise ValueError("x und y müssen gleich viele Datenpunkte enthalten.")

    if len(x) < 2:
        raise ValueError("Mindestens zwei Datenpunkte erforderlich.")

    n = len(x)

    # Figure und Plot
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.subplots_adjust(bottom=0.28)

    ax.plot(x, y, color="0.75", linewidth=1, label="Gesamtdatensatz")

    selected_line, = ax.plot(
        x, y,
        color="tab:orange",
        linewidth=2,
        label="Ausgewählter Bereich"
    )

    start_marker, = ax.plot([], [], "o", color="tab:green", label="Start")
    end_marker, = ax.plot([], [], "o", color="tab:red", label="Ende")

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Datenbereich auswählen")
    ax.legend()
    ax.grid()

    # Slider
    ax_start = fig.add_axes([0.20, 0.16, 0.72, 0.03])
    ax_end = fig.add_axes([0.20, 0.08, 0.72, 0.03])

    slider_start = Slider(
        ax_start, "Startindex",
        0, n - 2,
        valinit=0,
        valstep=1
    )

    slider_end = Slider(
        ax_end, "Endindex",
        1, n - 1,
        valinit=n - 1,
        valstep=1
    )

    updating = [False]

    # Aktualisierung der grafischen Darstellung
    def update_plot(start, end):
        selected_line.set_data(x[start:end + 1], y[start:end + 1])

        start_marker.set_data([x[start]], [y[start]])
        end_marker.set_data([x[end]], [y[end]])

        ax.set_title(f"Ausgewählter Bereich: {start} bis {end}")

        fig.canvas.draw_idle()

        return

    # Callback für den Start-Slider
    def update_start(value):
        if updating[0]:
            return

        updating[0] = True

        start = int(value)
        end = int(slider_end.val)

        if start >= end:
            end = start + 1
            slider_end.set_val(end)

        updating[0] = False

        update_plot(start, end)

        return

    # Callback für den End-Slider
    def update_end(value):
        if updating[0]:
            return

        updating[0] = True

        start = int(slider_start.val)
        end = int(value)

        if end <= start:
            start = end - 1
            slider_start.set_val(start)

        updating[0] = False

        update_plot(start, end)

        return

    slider_start.on_changed(update_start)
    slider_end.on_changed(update_end)

    # Initiale Darstellung
    update_plot(0, n - 1)

    plt.show(block=True)

    if save:
        np.save("slider_range.npy", np.array([slider_start.val, slider_end.val]))
    return int(slider_start.val), int(slider_end.val)