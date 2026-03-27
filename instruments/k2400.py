class K2400(VisaInstrument):
    voltage = Channel("Voltage")

    @voltage.getter
    def voltage(self):
        print("Reading voltage from K2400")
        return 5.0