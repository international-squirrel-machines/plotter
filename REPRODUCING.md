# Reproducing the ISM Plotter

The source baseline is [monorepo revision 1e7f6c93](https://github.com/squirelworks/international-squirrel-machines/tree/1e7f6c93bb9fa88a6060b67d5cb8532861da5914/plotter). The standalone generator lives in `scripts/build_plotter.py`. It consumes the shared KiCad library (`ism-kicad-library`) and Python build helpers (`ism-hardware-build-tools`).

Pinned tips used by CI:

- `ism-kicad-library` → `03ef1296e7b5082cb1ba091fed146666599f1cbb`
- `ism-hardware-build-tools` → `c3c0c61636a2f96c0ee50e68ff98bfe933381b8f`
- `ism-cad-verifier` → `69b12c03051669784ef25d67d9bab177906ffdce`

Local reproduction:

1. Check out the pins above under `.deps/library`, `.deps/build-tools`, and `.deps/cad-verifier`.
2. Relative links (required for KiCad container mounts):
   - `ln -sfn .deps/library common`
   - `ln -sfn library .deps/common`
   - keep device `scripts/build_plotter.py`; overlay helpers via `ln -sfn .deps/build-tools scripts` (then copy the generator back into `scripts/`)
   - `ln -sfn .deps/cad-verifier tools` when running `tools/cad_verify.py`
3. `python3 scripts/build_plotter.py` — expects ERC 0 / DRC 0.
4. Firmware: `cd firmware && mkdir -p build && cd build && cmake .. && make -j`
5. Mechanical: `cd shell && ./export.sh` (OpenSCAD). The export preserves the STL geometry and STEP placeholders from the source baseline.
