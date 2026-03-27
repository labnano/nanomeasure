## Example 1
##
##
from nanomeasure import measurement, instruments

source_drain = instruments.K2400("Source/Drain", "GPIB0::26::INSTR")
source_drain.voltage.set(0.5)
Isd = source_drain.current.read()



## Example 2
##
##
from nanomeasure import measurement, instruments

backgate = instruments.K2400("Back gate", "GPIB0::24::INSTR")
topgate = instruments.K2400("Top gate", "GPIB0::25::INSTR")
source_drain = instruments.K2400("Source/Drain", "GPIB0::26::INSTR")

with measurement() as m:
    source_drain.voltage.set(0.5)

    for Vbg in m.sweep(start=0, stop=10, steps=10):
        for Vtg in m.sweep(start=0, stop=5, steps=5):
            backgate.voltage.set(Vbg)
            topgate.voltage.set(Vtg)

            Isd = source_drain.current.read()

            m.add(Vbg=Vbg, Vtg=Vtg, Isd=Isd)
           
    m.plot()


## Example 3
##
##
from nanomeasure import measurement, instruments

source_drain = instruments.K2400("Source/Drain", "GPIB0::26::INSTR")


with measurement() as m:
    source_drain.voltage.set(0.5)

    for time in m.sweep(start=0, stop=10, steps=10, step_time=1):
      Isd = source_drain.current.read()

      m.add(Isd=Isd, time=time)
           
    m.plot()





## Driver example
###
###
class K2400(VisaInstrument):
    """
    Driver for Keithley 2400 SourceMeter.
    
    Provides a voltage source with current measurement capability.
    """

    voltage = Channel("Voltage")
    current = Channel("Current")

    #
    # --- Voltage channel ---
    #
    @voltage.getter
    def read_voltage(self):
        """Read the actual voltage applied by the K2400."""
        resp = self.query("MEAS:VOLT?")
        return float(resp)

    @voltage.setter
    def set_voltage(self, value: float):
        """Set the source voltage in volts."""
        self.write(f"SOUR:VOLT {value}")

    #
    # --- Current channel ---
    #
    @current.getter
    def read_current(self):
        """Measure the current flowing through the device."""
        resp = self.query("MEAS:CURR?")
        return float(resp)

    #
    # --- Initialization ---
    #
    def __init__(self):
        """Reset and prepare the instrument for voltage sourcing."""
        self.write("*RST")
        self.write("SOUR:FUNC VOLT")   # Voltage source mode
        self.write(f"OUTP ON") # Enable output
