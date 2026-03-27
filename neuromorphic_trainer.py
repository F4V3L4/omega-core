import numpy as np

class Memristor:
    def __init__(self, r_min=1.0, r_max=10000.0):
        # DOPAGEM EXTREMA: Resistência mínima esmagada de 100.0 para 1.0. 
        # O canal de energia foi aberto.
        self.r_min = r_min
        self.r_max = r_max
        self.conductance = np.random.uniform(1.0 / r_max, 1.0 / r_min)
        self.learning_rate = 0.05  # Aceleração da mutação termodinâmica

    def update(self, v_in: float, error: float):
        delta_g = self.learning_rate * v_in * error
        self.conductance += delta_g
        self.conductance = max(1.0 / self.r_max, min(1.0 / self.r_min, self.conductance))

    def get_current(self, v_in: float) -> float:
        return v_in * self.conductance

class CrossbarArray:
    def __init__(self, input_size: int, output_size: int):
        self.input_size = input_size
        self.output_size = output_size
        self.grid = [[Memristor() for _ in range(output_size)] for _ in range(input_size)]

    def forward(self, voltages: list) -> list:
        currents = [0.0] * self.output_size
        for j in range(self.output_size):
            for i in range(self.input_size):
                currents[j] += self.grid[i][j].get_current(voltages[i])
        return currents

    def train_step(self, voltages: list, targets: list) -> float:
        currents = self.forward(voltages)
        errors = [targets[j] - currents[j] for j in range(self.output_size)]
        
        for j in range(self.output_size):
            for i in range(self.input_size):
                self.grid[i][j].update(voltages[i], errors[j])
        
        return sum(e**2 for e in errors)

def ignite_training():
    dataset = [
        ([0.0, 0.0, 1.0], [0.0]),
        ([0.0, 1.0, 1.0], [1.0]),
        ([1.0, 0.0, 1.0], [1.0]),
        ([1.0, 1.0, 1.0], [1.0])
    ]
    
    array = CrossbarArray(input_size=3, output_size=1)
    epochs = 500
    
    print("--- NEUROMORPHIC TRAINING INITIATED ---")
    for epoch in range(epochs):
        total_loss = 0.0
        for voltages, targets in dataset:
            total_loss += array.train_step(voltages, targets)
        
        if epoch % 100 == 0 or epoch == epochs - 1:
            print(f"[EPOCH {epoch:03d}] Thermodynamic Entropy (Loss): {total_loss:.6f}")
            
    print("\n--- MATRIX ASSIMILATION COMPLETE ---")
    for voltages, targets in dataset:
        prediction = array.forward(voltages)[0]
        # O Comparador Físico: Transmuta a onda analógica em lógica binária
        digital_out = 1.0 if prediction > 0.5 else 0.0
        print(f"Input: {voltages[:2]} | Target: {targets[0]} | Analog V: {prediction:.4f} -> Digital Logic: {digital_out}")

if __name__ == "__main__":
    ignite_training()
