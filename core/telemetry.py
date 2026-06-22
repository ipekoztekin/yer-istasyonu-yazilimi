from core.simulator import TelemetrySimulator



class Telemetry:


    def __init__(self):

        self.simulator = TelemetrySimulator()



    def get_data(self):

        return self.simulator.generate()