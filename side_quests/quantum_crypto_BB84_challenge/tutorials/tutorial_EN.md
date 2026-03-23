# Essential Quantum Computing Concepts for the BB84 Protocol

**BB84** is a quantum key distribution (QKD) protocol.

Modern classical cryptography often relies on hard mathematical problems. Quantum key distribution (QKD) is different: it secures keys using the laws of quantum physics. If an eavesdropper (Eve) tries to observe, the very act of measurement disturbs the quantum states and reveals her presence.

Welcome to this tutorial designed to prepare you for the BB84 quantum computing challenge. This guide provides the foundational knowledge you need to understand key quantum computing concepts—qubit, superposition, measurement and collapse, no-cloning theorem—and helps you get familiar with the tools and techniques used in BB84.

This tutorial is accompanied by the notebook `tutorial.ipynb`, where you can practice these concepts step by step using short, reusable examples.

---

## Qubit & Superposition

A qubit is the fundamental unit of quantum information, analogous to a classical bit but with unique properties. Unlike a classical bit, which can be either 0 or 1, a qubit can exist in a **superposition** of both states simultaneously.

A qubit state $|\psi\rangle$ is described by a complex vector,

$$
|\psi\rangle = \begin{bmatrix}\alpha \\ \beta\end{bmatrix}
$$

such that $|\alpha|^2 + |\beta|^2 = 1$. In Dirac notation (or [bra-ket notation](https://en.wikipedia.org/wiki/Bra%E2%80%93ket_notation)), we have $|\psi\rangle = \alpha |0\rangle + \beta |1\rangle$.

Examples:
- $|\psi\rangle = 1 |0\rangle + 0 |1\rangle = |0\rangle$: the qubit is 100% in state |0⟩
  
- $|\psi\rangle = 0 |0\rangle + 1 |1\rangle = |1\rangle$: the qubit is 100% in state |1⟩
  
- $|\psi\rangle = \frac{1}{\sqrt{2}} |0\rangle + \frac{1}{\sqrt{2}} |1\rangle$. This is called state $|+\rangle$, an equal superposition of |0⟩ and |1⟩, meaning a 50% chance to measure 0 and a 50% chance to measure 1.
  
- $|\psi\rangle = \frac{1}{\sqrt{2}} |0\rangle - \frac{1}{\sqrt{2}} |1\rangle$. This is called state $|-\rangle$. Likewise, it is an equal superposition, with an opposite sign for the |1⟩ component.

- ...and many others.

### Bloch Sphere (intuition)

The [Bloch sphere](https://en.wikipedia.org/wiki/Bloch_sphere) is an excellent visual reference: each pure qubit state corresponds to a point on the sphere. Therefore, a qubit has infinitely many possible pure states.

<p align="center">
  <img src="images/sphere_bloch.png" alt="Bloch Sphere" width="65%">
</p>

---
## Quantum Gates

By analogy, just as classical logic gates (NOT, AND, OR, XOR) transform bits, quantum gates transform qubits. The key difference: they act on complex amplitudes and phases, and they are reversible.

Examples:

### Basic single-qubit gates (X, H, Z)
- X: quantum “NOT” — swaps |0⟩ and |1⟩.
  - $X|0\rangle = |1\rangle$
  - $X|1\rangle = |0\rangle$.
- H (Hadamard): creates/removes superposition — maps |0⟩ to |+⟩ and |1⟩ to |−⟩.
  - $H|0\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle) = |+\rangle$
  - $H|1\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle) = |-\rangle$
- Z: flips the phase of |1⟩ — essential for interference.
  - $Z|0\rangle = |0\rangle$
  - $Z|1\rangle = -|1\rangle$

### Two-qubit gate (CNOT)
CNOT (Controlled-NOT): a two-qubit gate, analogous to a controlled XOR. It acts on a control qubit and a target qubit: if the control qubit is |1⟩, it applies an X gate to the target qubit (flips it); otherwise, it does nothing.

**Notation convention:**
1. **Qiskit convention (least significant bit on the right)**: in |ab⟩, read **right to left** → b = qubit 0, a = qubit 1.
2. **Control/target choice**: in the examples below, assume **qubit 0 = control** and **qubit 1 = target** (notation: $\text{CNOT}_{0 \rightarrow 1}$). In practice, this choice can vary depending on the circuit.

Examples with $\text{CNOT}_{0 \rightarrow 1}$:
  - $\text{CNOT}|00\rangle = |00\rangle$ (q₀=0 → no flip on q₁)
  - $\text{CNOT}|01\rangle = |11\rangle$ (q₀=1 → flip q₁: 0→1)
  - $\text{CNOT}|10\rangle = |10\rangle$ (q₀=0 → no flip on q₁)
  - $\text{CNOT}|11\rangle = |01\rangle$ (q₀=1 → flip q₁: 1→0)

### Mathematical formulation:

A quantum gate is a unitary transformation represented by a complex matrix.

$$\begin{equation}U = \begin{bmatrix}u_{00} & u_{01} \\ u_{10} & u_{11}\end{bmatrix}\end{equation}$$

with $U^{\dagger} U = I$ (unitary property: the transformation is reversible and preserves probabilities).

**Applying a gate = matrix multiplication**

Applying a quantum gate to a qubit means multiplying the gate matrix by the state vector:

$$|\psi'\rangle = U|\psi\rangle = \begin{bmatrix}u_{00} & u_{01} \\ u_{10} & u_{11}\end{bmatrix} \begin{bmatrix}\alpha \\ \beta\end{bmatrix} = \begin{bmatrix}u_{00}\alpha + u_{01}\beta \\ u_{10}\alpha + u_{11}\beta\end{bmatrix}$$

The result is a new state (new vector) that represents the transformed qubit state.

**Important note — Why quantum?**

Even though this looks like standard matrix multiplication, the state-space dimension grows **exponentially**: for *n* qubits, we handle vectors of dimension $2^n$ and matrices of size $2^n \times 2^n$.

- 10 qubits → 1024-dimensional vectors
- 50 qubits → vectors of dimension $\sim 10^{15}$ (impossible to simulate classically)

A quantum computer performs these transformations **naturally** in parallel over all states in superposition, which is beyond classical machines after a few dozen qubits.

---

## Quantum Circuits

A **quantum circuit** is the visual and operational representation of a quantum algorithm. It is a sequence of quantum gates applied to one or more qubits, usually followed by one or more measurements.

### Circuit structure

A circuit contains:
- **One or more quantum registers**: set(s) of qubits on which gates are applied
- **One or more classical registers** (optional): set(s) of classical bits that store measurement results

### Graphical representation

In a quantum circuit diagram:
- **One horizontal line = one qubit**
- **Read left to right** (time order)
- **Gates** are shown as symbols on lines
- **A gate may act on one or more qubits** (e.g., CNOT connects two lines)

**Simple example:**

```
     ┌───┐┌─┐
q_0: ┤ H ├┤M├
     └───┘└╥┘
c: 1/══════╩═
```

- `q_0`: qubit 0
- `H`: Hadamard gate
- `M`: measurement
- `c: 1/`: 1-bit classical register
- The measurement result is stored in classical bit 0

---

## Measurement and state collapse

A classical bit is read directly: 0 or 1. For a qubit, reading is subtler. You never directly read the qubit’s full continuous state—you only read a binary measurement outcome 0/1 in a chosen basis.

You first choose a measurement basis (for example the Z or X axis on the Bloch sphere), then the device projects the state onto that axis and returns a binary result, 0 or 1.

The act of measurement projects the quantum state onto one basis state and destroys superposition: this is collapse.

Born’s rule gives the probabilities of outcomes: if the state is $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$, then $P(0)=|\alpha|^2$, $P(1)=|\beta|^2$.

A single measurement is intrinsically random, but by repeating the experiment over many identically prepared qubits, these probabilities emerge.

**Important note:** measurement is a non-reversible operation that destroys superposition and any quantum information contained in the qubit state. Therefore, **it is impossible, with a single measurement, to determine a qubit’s initial state before measurement**.

### No-cloning theorem
The no-cloning theorem states that it is impossible to create a perfect copy of an unknown quantum state. This has profound implications for security in quantum cryptography, because an eavesdropper cannot simply copy transmitted qubits without disturbing their state.

## Measurement bases — choosing your “viewing angle”

So far, we mainly discussed states |0⟩ and |1⟩, because they are the two possible outcomes in the **computational basis** (also called the **Z basis**, since it corresponds to the Z axis on the Bloch sphere). But there are infinitely many ways to “look at” a qubit. Each choice is called a **measurement basis**.

### What is a measurement basis?

A measurement basis is the “reference frame” or “axis” along which you interrogate the qubit. The question is always the same: **“Which side of the axis are you on? Positive or negative?”** — and the answer is always binary: **0 (positive) or 1 (negative)**.

**Bloch sphere intuition:**
Each basis corresponds to an axis (Z, X, Y, or any other axis). Measuring in a basis means projecting the qubit state onto that axis and reading which side it lands on:
- Positive side of the axis → outcome **0**
- Negative side of the axis → outcome **1**

### The two main bases in BB84: Z and X

**Z basis (computational)**: { |0⟩, |1⟩ }
- **Vertical axis** on the Bloch sphere
- |0⟩ = north pole (Z+) → measurement gives **0** with certainty
- |1⟩ = south pole (Z−) → measurement gives **1** with certainty
- Question: “Are you on the positive side (|0⟩) or negative side (|1⟩) of the Z axis?”

**X basis (diagonal)**: { |+⟩, |−⟩ }
- **Horizontal axis** (equator) on the Bloch sphere
- |+⟩ = X+ direction → measurement gives **0** with certainty
- |−⟩ = X− direction → measurement gives **1** with certainty
- Question: “Are you on the positive side (|+⟩) or negative side (|−⟩) of the X axis?”

### Visual example: state |+⟩ on the Bloch sphere

Imagine a qubit prepared in state |+⟩ (on the equator, X+ direction):

<p align="center">
  <img src="images/sphere_bloch_x_basis.png" alt="Bloch Sphere - X Basis (|ψ⟩ = |+⟩)" width="65%">
</p>

- **Measured in X basis**: the qubit is perfectly aligned with X+
  → Outcome = |+⟩ (**0**), 100% certain, because |+⟩ = positive side of X

- **Measured in Z basis**: the qubit is exactly on the equator, equally distant from Z+ and Z− poles
  → Outcome = **0 or 1** (≈50/50, random!)

### General rule: same basis vs different bases

- **Same basis**: if the state is prepared in the same basis as the measurement → **deterministic** result (you recover the encoded bit)
- **Different bases**: if the state is prepared in a different basis than the measurement (e.g., prepared in X and measured in Z, or vice versa) → **random** result (≈50/50)

**Technical note:** In BB84, Z and X bases are orthogonal (perpendicular on the Bloch sphere). This property guarantees the 50/50 random outcome.

### How do we measure in X basis if machines measure in Z basis?

**Practical trick**: Applying an H gate before measuring in Z is equivalent to measuring in X basis!

Why? Because H “rotates” the Bloch sphere by 90° and aligns X with Z. So:
- |+⟩ becomes |0⟩ → Z-measurement gives 0
- |−⟩ becomes |1⟩ → Z-measurement gives 1

--------------------------------------------------

## Encoding bits in different bases

Now that we understand what a measurement basis is and how to measure in different bases (Z by default, X with an H gate), let’s move to the next step: **how to prepare (encode) a bit of information in a specific basis**.

This is exactly what Alice does in the BB84 protocol: she encodes bits 0 or 1 either in the Z basis or the X basis, randomly.

### General principle

To encode a bit in a basis:
1. Always start from initial state |0⟩
2. Apply quantum gates to reach the target state
3. Gate choices depend on the basis (Z or X) and bit value (0 or 1)

### Encoding in Z basis

**Z basis**: states are |0⟩ and |1⟩ (north and south poles of the Bloch sphere)

- **Encode 0 in Z basis** → state |0⟩
  - No gate needed (default state): `|0⟩` (do nothing)

- **Encode 1 in Z basis** → state |1⟩
  - Apply X gate (quantum NOT): `X|0⟩ = |1⟩`

**Z basis summary:**
| Bit to encode | Target state | Gates to apply |
|---------------|------------|-------------------|
| 0             | \|0⟩       | (none)          |
| 1             | \|1⟩       | X                 |

### Encoding in X basis

**X basis**: states are |+⟩ and |−⟩ (equator of the Bloch sphere)

- **Encode 0 in X basis** → state |+⟩
  - Apply H gate: `H|0⟩ = |+⟩`
  - Reminder: $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$

- **Encode 1 in X basis** → state |−⟩
  - Apply H then Z: `Z(H|0⟩) = Z|+⟩ = |−⟩`
  - Reminder: $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$

**X basis summary:**
| Bit to encode | Target state | Gates to apply |
|---------------|------------|-------------------|
| 0             | \|+⟩       | H                 |
| 1             | \|−⟩       | H then Z          |

### Full example: encoding a bit sequence

Suppose Alice wants to encode sequence `0 1 0 1` in bases `Z Z X X`:

| Position | Bit | Basis | Target state | Gates to apply | Transformation       |
|----------|-----|------|------------|-------------------|-----------------------|
| 0        | 0   | Z    | \|0⟩       | (none)          | \|0⟩ (initial state)   |
| 1        | 1   | Z    | \|1⟩       | X                 | X\|0⟩ → \|1⟩          |
| 2        | 0   | X    | \|+⟩       | H                 | H\|0⟩ → \|+⟩          |
| 3        | 1   | X    | \|−⟩       | H then Z          | ZH\|0⟩ → \|−⟩         |

---

## 6) BB84 — in brief (details in `bb84_challenge.py`)

- Alice encodes bits in random bases (Z/X) and sends the qubits.
- Bob measures each qubit in random bases (Z/X).
- They publicly compare bases and keep only positions where bases match (sifting).
- A small revealed subset is used to estimate error rate and detect possible interception (Eve).

Why this is secure (intuition): measuring in the wrong basis disturbs states (detectable errors), and the no-cloning theorem prevents Eve from spying without leaving traces.

For the complete description, follow the steps and logic already documented in `bb84_challenge.py`.

## 9) Suggested learning path

1) Read this page once quickly. 2) Open `tutorial.ipynb` and run examples in order. 3) Open `bb84_challenge.py` and complete the TODOs by reusing the toolbox above. 4) Test “without Eve”, then “with Eve”.

---

## Quantum entanglement — a fundamental concept

**Important note:** This concept is **not used in the BB84 protocol** you will implement, but it is a **fundamental** concept in quantum computing that every quantum developer should know. Other protocols like **E91** (entanglement-based quantum cryptography) use it extensively.

### What is entanglement?

**Entanglement** is a quantum phenomenon where two (or more) qubits become **correlated** so deeply that they can no longer be described independently, even if they are separated by arbitrarily large distances.

**Simple intuition:** perfect correlation. Once entangled, qubit outcomes are linked. If you measure one and get a result (for example, 0), you instantly know what the other will return (also 0 in this example), regardless of the distance between them.

### Example: Bell states

**Bell states** are the most famous entangled states. For example, the Bell state $|\Phi^+\rangle$:

$$|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$$

**What this means:**
- The two qubits are in superposition: either **both in |0⟩**, or **both in |1⟩**
- If we measure the first qubit and obtain 0 → the second will **always** be 0
- If we measure the first qubit and obtain 1 → the second will **always** be 1
- **Before measurement**, neither qubit has a definite individual state!

Good luck with the challenge!