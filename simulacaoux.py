import numpy as np

class Memristor:
    def __init__(self, r_min=100.0, r_max=10000.0, initial_r=5000.0):
        self.r_min = r_min
        self.r_max = r_max
        self.resistance = initial_r
        self.mobility = 1e-13

    def apply_voltage(self, voltage: float, dt: float) -> float:
        delta_r = self.mobility * voltage * dt
        self.resistance -= delta_r
        self.resistance = max(self.r_min, min(self.r_max, self.resistance))
        return voltage / self.resistance

class CrossbarArray:
    def __init__(self, input_size: int, output_size: int):
        self.input_size = input_size
        self.output_size = output_size
        self.grid = [[Memristor(initial_r=np.random.uniform(1000.0, 9000.0)) 
                      for _ in range(output_size)] for _ in range(input_size)]

    def forward_pass(self, voltages: list, dt: float = 0.01) -> list:
        currents = [0.0] * self.output_size
        for i in range(self.input_size):
            for j in range(self.output_size):
                currents[j] += self.grid[i][j].apply_voltage(voltages[i], dt)
        return currents

def ignite_simulation():
    inputs = 3
    outputs = 2
    array = CrossbarArray(input_size=inputs, output_size=outputs)
    
    input_voltages = [1.2, -0.8, 2.5]
    
    print("--- NEUROMORPHIC FABRICATION COMPLETE ---")
    current_outputs = array.forward_pass(input_voltages)
    
    print("\n[PHYSICAL COMPUTE CYCLE 1]")
    print(f"Input Voltages: {input_voltages}")
    print(f"Output Currents (Dot Product): {current_outputs}")

if __name__ == "__main__":
    ignite_simulation()
