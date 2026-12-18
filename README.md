# Campus Route Optimizer

Find the shortest indoor route on a graph you supply. You can require accessible edges, close corridors, and exclude nodes such as a locked room or a crowded hall.

Python 3.10 or newer. No `pip install` step or external services are needed.

## Run it

Clone the repository or select **Code > Download ZIP** on GitHub and extract it. Open the directory containing `app.py`. If using Git, run:

```text
git clone https://github.com/Madi007234/campus-route-optimizer.git
cd campus-route-optimizer
```

**Windows, PowerShell**

```powershell
py -3 --version
py -3 app.py examples/sample.json
py -3 app.py examples/sample.json --format html --output report.html
py -3 -m unittest discover -s tests -v
```

If `py` is unavailable but `python --version` shows Python 3.10 or newer, use `python` in place of `py -3`.

**Linux and macOS, Terminal**

```bash
python3 --version
python3 app.py examples/sample.json
python3 app.py examples/sample.json --format html --output report.html
python3 -m unittest discover -s tests -v
```

Open `report.html` directly in a browser. For the other exports, use `--format csv` or `--format markdown`. Without `--output`, the program prints the report. With `--strict`, it exits 2 for actionable findings. Invalid input exits 1.

## Try the sample

The sample excludes `Hall` through `avoid_nodes`. With accessible routing on, the result goes through `Lab`, covers 90 m and takes an estimated 75 s. If you also close the corridor from `Lab` to `Library`, the report shows that no route remains. It counts excluded edges by reason, in order: closures, inaccessible edges, then avoided nodes. The start and destination must stay in the graph.

See [sample input](examples/sample.json) and [example HTML output](examples/demo.html). To use your own data, copy the sample JSON and edit the copy.

## Limits

The bundled map is synthetic and does not represent surveyed SDU campus data. Confirm actual corridors, accessibility and opening hours before using a route.

## Запуск на русском

Ищет кратчайший маршрут по заданной схеме здания. Можно учитывать доступность, закрытые коридоры и обходить отдельные помещения.

1. Установи Python 3.10 или новее. Скачай репозиторий через **Code > Download ZIP**, распакуй его и открой терминал в папке с `app.py`.
2. В Windows выполни `py -3 app.py examples/sample.json`. В Linux и macOS выполни `python3 app.py examples/sample.json`.
3. Для отчёта в браузере допиши `--format html --output report.html` и открой файл `report.html`. Интернет и отдельный сервер не нужны.
4. Для тестов в Windows выполни `py -3 -m unittest discover -s tests -v`. В Linux и macOS выполни `python3 -m unittest discover -s tests -v`.

В примере `avoid_nodes` исключает `Hall`. Доступный маршрут через `Lab` составляет 90 м и занимает около 75 секунд. Если перекрыть и коридор между `Lab` и `Library`, отчёт покажет, что пути нет, и перечислит, сколько рёбер исключено по каждой причине.

Схема учебная и не заменяет план кампуса. Уточняй доступность и состояние маршрута на месте.
