# Optional mini-experiments

Run `python -m demos.run` from the root directory. The program generates three original figures, CSV data and metadata; no cloud credentials or hardware access are needed.

## 1. Interference: superposition is not a mixture

Prepare a single qubit with equal magnitudes, varying only the relative phase. The Z measurement probabilities stay equal. Apply H, then measure: P(0)=cos²(phase/2). In contrast, an incoherent equal mixture gives 0.5 regardless of phase. The seeded 512-shot sample per phase is drawn from the calculated probabilities, not a quantum device.

**Predict:** phase zero gives P(0)=1; phase pi gives P(0)=0. Verify these and compare simulated sampling noise with analytic output. This is why phases can matter even if immediate probabilities do not.

## 2. Ramsey-style sensing

Use P(0) = [1 + exp(−t/T2) cos(2πft)]/2 in a simplified model, with detuning f, interrogation time t and illustrative coherence time T2 = 15 ms. Longer time produces more rapid oscillations versus frequency, but the contrast decays. Real sensing precision also depends on measurement strategy, noise, timing, repetition and calibration. This is a teaching model, not measured sensor sensitivity or a hardware recommendation.

**Predict:** at zero detuning, signal contrast drops as t grows. Inspect the CSV and explain why choosing a sensing time requires balancing multiple factors.

## 3. Quantum features and a classical equivalent

Encode a scalar angle x using Ry(x)|0⟩. The pure-state fidelity of two inputs is cos²((x−y)/2). A direct quantum-state overlap and a classical trigonometric calculation therefore produce the same kernel. The plots illustrate that an interesting quantum representation need not offer computational advantage.

**Predict:** the kernel diagonal is 1, matrix symmetric, and orthogonal inputs x=0,y=π have zero similarity. Test and compare. A real QML study must choose a task and matched classical baselines, include data-loading costs, and measure generalization.

## Evidence limits

All calculations are local; generated counts are synthetic and the sensing curve is analytic. No QPU, sensor hardware, device characterization, clinical evaluation, or production machine-learning benchmark was run. Numerical tests cover the mathematical examples only.
