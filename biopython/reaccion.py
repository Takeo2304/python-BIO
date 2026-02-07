import copasi
import matplotlib.pyplot as plt

# Crear un nuevo modelo
model = copasi.CModel("ReaccionSimple")

# Agregar compartimento
compartimento = model.add_compartment("compartimento1")
compartimento.volume = 1.0

# Agregar especies
A = model.add_species("A", compartimento, 1.0)
B = model.add_species("B", compartimento, 1.0)
C = model.add_species("C", compartimento, 0.0)

# Agregar reacción
reaccion = model.add_reaction("Reaccion1")
reaccion.add_substrate(A)
reaccion.add_substrate(B)
reaccion.add_product(C)
reaccion.rate_law = "k1 * A * B"
reaccion.set_parameter("k1", 0.1)

# Guardar modelo
model.save("reaccion_simple.cps")

# Configurar simulación
simulation = model.simulation
simulation.set_duration(100)  # Duración en segundos
simulation.set_output_interval(1)

# Ejecutar simulación
results = simulation.run()

# Graficar resultados
time = results["time"]
A_conc = results["A"]
B_conc = results["B"]
C_conc = results["C"]

plt.plot(time, A_conc, label="A")
plt.plot(time, B_conc, label="B")
plt.plot(time, C_conc, label="C")
plt.xlabel("Tiempo")
plt.ylabel("Concentración")
plt.legend()
plt.title("Simulación de la Reacción")
plt.show()

# Ajuste de parámetros
experimental_data = {
    "time": [0, 10, 20, 30, 40, 50],
    "C": [0.0, 0.2, 0.5, 0.7, 0.85, 1.0]
}

parameter_estimation = model.parameter_estimation
parameter_estimation.add_data(experimental_data, target="C")
parameter_estimation.set_parameter_to_estimate("Reaccion1", "k1")

# Ejecutar ajuste
best_fit_params = parameter_estimation.run()
print("Mejor ajuste para k1:", best_fit_params["k1"])

