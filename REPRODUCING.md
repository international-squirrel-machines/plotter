# Reproducing the ISM Plotter

The source baseline is [monorepo revision 1e7f6c93](https://github.com/squirelworks/international-squirrel-machines/tree/1e7f6c93bb9fa88a6060b67d5cb8532861da5914/plotter). The standalone generator lives in `scripts/build_plotter.py`. It consumes the shared KiCad library (`ism-kicad-library`) and Python build helpers (`ism-hardware-build-tools`).

Local reproduction:

1. Check out `ism-kicad-library` and `ism-hardware-build-tools` beside this tree (or under `.deps/`).
2. `python3 scripts/build_plotter.py` — expects ERC 0 / DRC 0.
3. Firmware: `cd firmware && mkdir -p build && cd build && cmake .. && make -j`
4. Mechanical: `cd shell && ./export.sh` (OpenSCAD). The export preserves the STL geometry and STEP placeholders from the source baseline.
