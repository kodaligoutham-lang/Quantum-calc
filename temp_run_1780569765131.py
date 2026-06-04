import numpy as np
from qiskit_nature.units import DistanceUnit
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit_nature.second_q.problems import ElectronicStructureProblem
from qiskit_nature.second_q.algorithms import ExcitedStatesEigensolver
from qiskit_algorithms import NumPyEigensolver

# 1. Define the molecule based on the Gaussian Log extraction
driver = PySCFDriver(
    atom="N -2.512294 -1.265573 0.002280; C -2.594358 0.087832 -0.004749; N -1.569343 0.957547 -0.000300; C -0.383425 0.361126 -0.001603; C -0.157451 -1.031142 -0.001423; C -1.301451 -1.823732 0.004041; N 0.858775 0.937820 0.001451; C 1.777806 -0.117110 0.001885; N 1.194305 -1.299016 0.000966; N -3.858392 0.613560 -0.058523; C 3.213684 0.128701 0.002564; C 4.136591 -0.839107 -0.002471; C 1.128746 2.371340 0.000900; H -1.252285 -2.908867 0.012210; H -3.963934 1.585648 0.185938; H -4.616962 -0.003168 0.186205; H 3.527453 1.166926 0.007168; H 5.192465 -0.598677 -0.001681; H 3.856457 -1.885715 -0.007582; H 0.170197 2.886886 -0.003794; H 1.690764 2.658401 -0.889182; H 1.683646 2.660746 0.894737",
    basis="sto3g",
    charge=0,
    spin=0, # PySCF spin is multiplicity - 1
    unit=DistanceUnit.ANGSTROM,
)

# 2. Get the electronic structure problem
problem = driver.run()

# 3. Setup the Exact Eigensolver for excited states
# Note: For near-term quantum algorithms, one would use QEOM with VQE here
numpy_solver = NumPyEigensolver(k=4) # Calculate ground state + 3 excited states

# 4. Map the fermionic operators to qubit operators
mapper = JordanWignerMapper()

# 5. Define the ExcitedStatesEigensolver
calc = ExcitedStatesEigensolver(mapper, numpy_solver)

# 6. Solve for the states
res = calc.solve(problem)

print(f"=== Excited States Results ===")
print(res)

# You can extract specific excitation energies
for i, energy in enumerate(res.computed_energies):
    print(f"State {i} energy: {energy:.6f} Hartree")
