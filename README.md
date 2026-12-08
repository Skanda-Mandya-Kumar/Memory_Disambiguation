# Memory Disambiguation
## Motivation
While exploring register renaming and speculative execution, I became curious about a dependency that cannot be resolved just by looking at register names: two instructions might access the same memory location without knowing it at dispatch. I wanted to understand how a CPU can keep independent loads moving without sacrificing correctness.
## Problem Statement
Waiting for every older store address wastes parallelism, but bypassing an unresolved store can expose stale data. The challenge is to predict dependencies, forward the youngest older store's bytes, and recover when speculation fails.
## Architecture
```mermaid
flowchart LR
 Trace --> LSQ --> Predictor --> Load
 LSQ --> Forwarding --> Load
 Load --> Validate --> Replay
 Validate --> Retire --> Memory
```
Educational single-core trace model; not a full RISC-V CPU or RVWMO implementation.
## Reference
Chrysos and Emer, Memory Dependence Prediction Using Store Sets, ISCA 1998, https://doi.org/10.1109/ISCA.1998.694770

## Project objectives
- Compare conservative, aggressive, two-bit dependence and bounded store-set policies.
- Track byte-level forwarding and recover from late address conflicts.
- Explore width and queue capacity with independent C++17 and Python models.
## Run
```sh
git clone https://github.com/Skanda-Mandya-Kumar/Memory_Disambiguation.git
cd Memory_Disambiguation
cmake -S . -B build
cmake --build build
ctest --test-dir build --output-on-failure
./build/simulator
python3 python/demo.py
python3 python/test_engine.py
python3 python/test_random.py
```
## Example
An older store writes 42 to address 100 after four cycles. A younger load may initially read zero; when the store address resolves, byte provenance detects the stale result and the load replays. Retirement must return 42.
## Layout
- cpp/: independent C++17 model, demo and tests.
- python/: reference model, policy experiments and randomized differential tests.
- rtl/: standalone byte overlap and dependence counter modules.
- docs/: architecture and metric definitions.
## Scope
This is a bounded trace-driven memory-operation model, not a complete CPU. The store-set predictor uses bounded SSIT and reconstructed LFST rather than literal dispatch-time tracking. Replay does not model dependent ALU instructions or pipeline penalties. Cache timing, TLB, fences, committed store buffer, separate queues and dependent ROB replay are implemented as standalone Python and C++ components; integration and full RTL LSQ remain future work. Tests and CI are provided but execution and synthesis have not been verified.

## Extended architecture
```mermaid
flowchart TD
 AGU[AGU helper] -.-> TLB[Translation model]
 TLB -.-> Q[Separate queue models]
 Q -.-> E[Integrated trace engine]
 E --> P[Bounded SSIT / reconstructed LFST]
 E --> F[Byte forwarding and replay]
 F -.-> R[Dependent ROB model]
 E -.-> B[Committed store buffer]
 B -.-> C[Nonblocking cache timing]
```
Solid links are integrated; dashed links show proposed integration of standalone modules.
## Experiments
```sh
python3 python/evaluate.py --count 100 --width 4 --capacity 32 > results.csv
python3 python/visualize.py results.csv > results.svg
python3 -m unittest discover -s python -v
```
See [component scope](docs/components.md), [RTL tests](docs/rtl.md) and [metric definitions](docs/experiments.md). No measured results are claimed before running these commands.
