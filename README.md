# An optimal schedule for 100,000 operations

**Corey R. Ptaszenski · Slid Phi Labs, Inc.**

The job-shop instance `dct-short-1000-100000-1` has an optimal completion time of **600,000**. This repository provides an independently constructed schedule and a standalone verifier.

[Download the complete verification package](https://github.com/ceedot-rock/dct-600000/releases/download/v1.0.0/DCT-600000.zip) · [View the schedule](schedule.csv) · [Read the verifier](verify_optimum.py)

## Why the schedule is optimal

Each of the 1,000 machines has exactly 600,000 time units of assigned work. A machine can process only one operation at a time, so every feasible schedule needs at least 600,000 time units.

The supplied machine orders start at time zero and leave no gaps. Every machine finishes at 600,000. The verifier checks that every operation appears exactly once on its designated machine and that all 78,720 precedence constraints across 21,280 jobs hold. This feasible schedule attains the lower bound.

## Check the result

Extract the release archive and run the following command in its directory with Python 3. The package contains the input data and uses only the standard library. Leave assertions enabled.

```sh
python verify_optimum.py
```

The verifier checks the original input digest, reconstructs start and finish times from [the machine orders](boost-order.txt) and compares each row with the CSV. Each line in the order file corresponds to one machine, starting at machine zero. Entries are zero-based operation IDs.

## Reproduce the search

In a separate working copy, use Python 3 and GCC on Linux.

```sh
python3 prepare_optimum.py
g++ -O3 -std=c++17 boost.cpp -o boost
./boost < replay.in
python3 verify_optimum.py
```

The solver dispatches ready operations on the earliest available machine. It favors operations that have successors and jobs with more processing time remaining. After each trial it removes machine idle time, checks which job dependencies that would violate and increases those jobs' priorities for the next trial. With seed 42 the solver reached the optimum on attempt 39. The schedule itself suffices to prove the result.

## Prior work and attribution

The [ScheduleOpt benchmark snapshot](https://github.com/ScheduleOpt/benchmarks/blob/68e5de6ecf1627425f3e3cbf896341aa053c4846/jobshop/README.md#L704-L707) lists 600,000 to 600,019. Its maintainers credit Da Col and Teppan with an earlier report of optimality that they had been unable to reproduce. This release provides an independently checkable solution and makes no claim of first discovery.

The [original instance](https://github.com/ScheduleOpt/benchmarks/tree/68e5de6ecf1627425f3e3cbf896341aa053c4846/jobshop/instances/json) is by Da Col and Teppan, distributed by ScheduleOpt. The input archive is unchanged. We generated new machine orders and a schedule with explicit start and finish times. The benchmark data and derived schedules are distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). No endorsement is implied.
