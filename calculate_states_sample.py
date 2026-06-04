import numpy as np
from qiskit_nature.units import DistanceUnit
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit_nature.second_q.problems import ElectronicStructureProblem
from qiskit_nature.second_q.algorithms import ExcitedStatesEigensolver
from qiskit_algorithms import NumPyEigensolver

# 1. Define the molecule (H2 for example)
driver = PySCFDriver(
    atom="H 0.0 0.0 0.0; H 0.0 0.0 0.735",
    basis="sto3g",
    charge=0,
    spin=0, 
    unit=DistanceUnit.ANGSTROM,
)

# 2. Get the electronic structure problem
problem = driver.run()

# 3. Setup the Exact Eigensolver for excited states
numpy_solver = NumPyEigensolver(k=4) # Calculate ground state + 3 excited states

# 4. Map the fermionic operators to qubit operators
mapper = JordanWignerMapper()

# 5. Define the ExcitedStatesEigensolver
calc = ExcitedStatesEigensolver(mapper, numpy_solver)

# 6. Solve for the states
res = calc.solve(problem)

print("\n" + "="*40)
print("     Excited States Results (H2)     ")
print("="*40)

# Extract specific excitation energies
for i, energy in enumerate(res.computed_energies):
    print(f"State {i} energy: {energy:.6f} Hartree")

print("="*40 + "\n")
