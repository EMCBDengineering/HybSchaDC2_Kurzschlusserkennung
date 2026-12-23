import pyvisa

rm = pyvisa.ResourceManager()

print("Verfügbare Geräte:", rm.list_resources())

lecroy = rm.open_resource("TCPIP0::169.254.247.122::INSTR")

lecroy.timeout = 5000

print("Geräteidentifikation:", lecroy.query("*IDN?"))

lecroy.close()

rm.close()