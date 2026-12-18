# Zen garden solver – genetic algorithm

A genetic algorithm that finds how a monk should rake a Zen garden with stones so that every free tile is covered. The project also compares selection methods, population sizes and mutation rates.

Built in Python as an assignment for the *Artificial Intelligence* course at FIIT STU Bratislava.

## Problem

The garden is a grid with stones, loaded from `mapa.txt` (12×10 with 6 stones by default). The monk enters from a tile on the edge and walks straight until he hits a stone or raked sand. There he turns left or right, and if he cannot turn, he is trapped. The goal is to rake all 114 free tiles without getting trapped.

## How it works

- **Chromosome:** a list of moves. Each gene is an entry point on the perimeter plus a left/right turn preference.
- **Fitness:** the number of raked tiles. A solution where the monk ends up trapped is not counted as a success.
- **Selection:** roulette wheel or tournament (size 3).
- **Operators:** crossover (85 %), per-gene mutation, elitism (best 2 individuals carried over).
- **Map validation:** clear errors for bad dimensions, stones outside the garden and malformed lines.

## Results

5 runs per setting (seeds 42–46), at most 150 generations. Success means full coverage without getting trapped.

| Setting | Success rate | Avg. generations to success |
|---|---:|---:|
| Roulette selection | 40 % | 17.5 |
| Tournament selection | 80 % | 18.0 |
| Population 30 / 100 / 200 | 80 % / 80 % / 80 % | 38.2 / 18.0 / 12.5 |
| Mutation 2 % / 8 % / 25 % | 80 % / 80 % / 80 % | 22.5 / 18.0 / 52.8 |

Full output: [experiment_results.txt](experiment_results.txt).

![Selection comparison](porovnanie_vyberu.png)

## Running

```
pip install matplotlib
python main.py
```

The garden can be changed in `mapa.txt`. The first line is the width and height, then one stone per line as `row column`.

## Structure

```
main.py        experiments, summary tables, charts
ga.py          genetic algorithm (genes, selection, crossover, mutation)
prostredie.py  garden loading, validation and raking simulation
```
