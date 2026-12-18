# Campus Route Optimizer

Accessibility-aware shortest paths on a configurable indoor campus graph.

**Python 3.10+ · No runtime dependencies · Offline-first · JSON / CSV / Markdown / HTML**

## Why use it?

Load a custom graph, exclude closed corridors and inaccessible edges, route by distance, include estimated travel time, and return a step-by-step itinerary.

## Quick start

```bash
git clone https://github.com/Madi007234/campus-route-optimizer.git
cd campus-route-optimizer
python app.py examples/sample.json
python app.py examples/sample.json --format html --output report.html
```

Open `report.html` in any browser. The report includes summary metrics and a searchable table; it requires no server or JavaScript libraries.

## Example input

```json
{
  "nodes": [
    "A101",
    "Hall",
    "Library",
    "Stairs",
    "Lab"
  ],
  "edges": [
    {
      "from": "A101",
      "to": "Hall",
      "meters": 30,
      "accessible": true
    },
    {
      "from": "Hall",
      "to": "Library",
      "meters": 50,
      "accessible": true
    },
    {
      "from": "A101",
      "to": "Stairs",
      "meters": 10,
      "accessible": false
    },
    {
      "from": "Stairs",
      "to": "Library",
      "meters": 20,
      "accessible": false
    }
  ],
  "start": "A101",
  "end": "Library",
  "accessible": true,
  "walking_mps": 1.2,
  "closed": []
}
```

## CLI reference

| Option | Purpose |
| --- | --- |
| `FILE` | JSON input with the structure shown above |
| `--format json\|csv\|markdown\|html` | Select format (default JSON) |
| `--output PATH` | Write locally instead of printing |
| `--strict` | Exit 2 when actionable findings exist; invalid input exits 1 |

## Architecture

```mermaid
flowchart LR
    A[JSON input] --> B[Domain validation]
    B --> C[Analysis engine]
    C --> D[Structured result]
    D --> E[JSON / CSV / Markdown / HTML]
```

`app.py` handles arguments, `campus_route_optimizer/engine.py` owns domain rules, `reporting.py` renders results, and `tests/` exercises correctness and failure cases.

## Example report

[Open the generated demonstration report](examples/demo.html) (download and open locally). All example data is synthetic.

## Development

```bash
python -m unittest discover -s tests -v
```

## Assumptions and limitations

Graph and distances are synthetic and not surveyed SDU campus data. Accessibility must be confirmed locally. Uses undirected edges and estimated constant walking speed.

## Contributing

Open an issue describing a reproducible example, expected result, and actual result. Add a test for domain changes; never include credentials or private data.

## Project status

Version 0.2.0 is an educational, AI-assisted portfolio prototype. It is not a certified or production-grade product. Test on representative inputs before use.
