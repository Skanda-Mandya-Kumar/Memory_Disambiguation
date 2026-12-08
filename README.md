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
- Compare conservative, aggressive, two-bit dependence and idealized store-set policies.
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
This is a bounded trace-driven memory-operation model, not a complete CPU. The store-set predictor uses unbounded PC pairs rather than SSIT/LFST. Replay does not model dependent ALU instructions or pipeline penalties. Cache timing, TLB, fences, separate committed store buffer and full RTL LSQ are future work. Tests and CI are provided but execution and synthesis have not been verified.
