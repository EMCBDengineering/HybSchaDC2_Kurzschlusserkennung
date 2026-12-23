
import pyvisa
import numpy as np
import matplotlib.pyplot as plt
import re

# Configuration
RESOURCE = "TCPIP::169.254.247.122::INSTR"
CHANNEL = "C1"


def inspect(scope, parameter):
    response = scope.query(
        f"{CHANNEL}:INSP? '{parameter}'"
    )
    numbers = re.findall(
        r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?",
        response
    )
    return float(numbers[-1])


rm = pyvisa.ResourceManager("@py")
scope = None

try:
    # Connect
    scope = rm.open_resource(RESOURCE)
    scope.timeout = 120000
    scope.chunk_size = 1024 * 1024

    print(scope.query("*IDN?"))

    # Configure binary transfer
    scope.write("COMM_HEADER OFF")
    scope.write("COMM_FORMAT DEF9,WORD,BIN")
    scope.write("COMM_ORDER LO")

    # Read scaling parameters
    gain = inspect(scope, "VERTICAL_GAIN")
    offset = inspect(scope, "VERTICAL_OFFSET")
    dt = inspect(scope, "HORIZ_INTERVAL")
    trigger_time = inspect(scope, "TRIGGER_TIME")


    # Read waveform directly as signed 16-bit integers
    adc = scope.query_binary_values(
        f"{CHANNEL}:WF? DAT1",
        datatype="h",
        is_big_endian=False,
        container=np.array
    )

    # Convert ADC values into physical values
    voltage = adc * gain - offset

    # Generate time axis
    time_ms = np.arange(len(adc)) * dt * 1e3

    print(f"Samples: {len(adc):,}")
    print(f"Sampling rate: {1/dt/1e6:.2f} MS/s")

    # Plot
    plt.figure(figsize=(12, 5))
    plt.plot(time_ms, voltage, linewidth=0.7)

    plt.xlabel("Time [ms]")
    plt.ylabel("Signal")
    plt.title(f"LeCroy HDO4054A - {CHANNEL}")
    plt.grid()
    plt.tight_layout()
    plt.show()

except Exception as e:
    print("Error:", e)

finally:
    if scope is not None:
        scope.close()
    rm.close()
