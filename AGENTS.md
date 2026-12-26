<!-- cadence: remember -->

# AGENTS.md

Linux CLI (`typer` + `rich` + `hidapi` + `pydantic` + `Pillow`, Python 3.14+, `hatchling`) for controlling the Ajazz AK820 Pro keyboard over USB HID (Interface 3, Usage Page `0xFF13`). Source lives under `src/ak820ctl/`.

Run `uv run ak820ctl --help` (and `<subcommand> --help`) for the live CLI surface rather than relying on static command lists.

## Commands

```bash
uv sync                                   # install dependencies
uv run ak820ctl --help                    # CLI help
uv run pytest                             # tests + coverage
uv run ruff check --fix src/ tests/       # lint
uv run ruff format src/ tests/            # format
uv run ty check                           # type check (ty)
uv run mypy src/                          # type check (strict mypy; uses stubs/typer/)
uv run basedpyright src/                  # type check (recommended)
uv run pre-commit run --all-files         # full pre-commit suite
uv run python scripts/audit.py            # supply-chain audit (pip-audit + SBOM)
```

## Protocol & Hardware Gotchas

- **SET_REPORT → GET_REPORT handshake:** Every 64-byte feature-report write on Interface 3 (`0xFF13`) must be followed by a `GET_REPORT` to advance the firmware state machine (`hid.py::send_command`).
- **35 ms minimum inter-command delay:** Firmware silently drops faster packets (`FW_DELAY` in `hid.py`).
- **LCD session teardown:** LCD uploads (`display.py::upload_image`) must finish with `SAVE (0x02) → END (0xF0)`. Omitting `END` leaves the session open and silently drops subsequent commands (e.g. `perkey --load`).
- **V1.14 LCD chunk size is 4097 B, not 4123 B:** `image`/`gif` use 128×128 RGB565-LE (max 141 frames) sent as report-ID prefix + 4096-byte payload on Interface 2 (`0xFF68`). The 4123-byte trailer form from V1.13 RE garbles V1.14 renders (see `docs/PROTOCOL.md`).
- **Per-key visibility:** `perkey` writes only display while global lighting mode is `custom` (`0x80`, `ak820ctl light custom`).
- **Known `read_data` ACK-ordering bug:** `hid.read_data` discards the first feature report as ACK and treats the next N as data. After a state-changing command on the same handle, stale ACK echoes (`[0x04, <cmd>, ...]`) can shift the offset (e.g. `info` reporting `v0.01` on a second call). Until ACK classification lands, open a fresh handle per multi-step probe.

## Key Invariants & Repo Layout

- **`src/ak820ctl/keys.py` & `data/keymap.json`:** `Key(StrEnum)` defines all 144 LED slots in index order (`idx_<N>` for unmapped slots), built from `src/ak820ctl/data/keymap.json` and guarded against drift at import. Not user-overridable at runtime.
- **Themes & layouts (`src/ak820ctl/data/`):** `groups-*` themes use `layouts/simple.json` (default); `rows-*` themes require `--layout src/ak820ctl/data/layouts/perrow.json`. Format documented in `src/ak820ctl/data/README.md`.
- **`examples/perkey/*.json` & `examples/lcd/*.png`:** Pre-compiled theme fixtures verified by a byte-identical regen test. After editing themes, layouts, or keymap, regenerate fixtures and run `uv run python scripts/generate_smileys.py` if LCD smileys changed.
- **`uv.lock` is the sole dependency lock:** `scripts/regen_requirements.py` exports `requirements*.txt` on demand for `audit.py`/CI; never commit generated requirements files.
- **Docs (`docs/`):**
  - `docs/PROTOCOL.md` — wire format for every HID command (read before editing `hid.py`, `commands.py`, `display.py`, `perkey.py`, `keymap.py`).
  - `docs/STATUS.md` — canonical RE state (known vs. debunked vs. open; check before scoping new protocol features).
  - `docs/unknown-commands.md` — unmapped/destructive firmware opcodes (check before probing any new CMD).
  - `docs/firmware-analysis-helpers.md`, `docs/windows-driver-analysis.md` — V1.13 firmware & vendor driver RE.
  - `docs/MANUAL.md`, `docs/FN-SHORTCUTS.md` — AK820 Pro user manual and `Fn` shortcut reference.
  - `docs/RESEARCH.md`, `docs/FIRMWARE-HACKING.md` — chipset, bootloader, and ecosystem background.

## Scope & Project Conventions

- **Scope:** USB-wired only (no 2.4 GHz / Bluetooth transport), CLI-only (no GUI), no QMK firmware work. Keymap read (`keymap`, CMD `0x15`) is implemented; keymap writes (CMDs `0x11` / `0x27`) are documented in `docs/STATUS.md` but not yet exposed.
- **Tooling:** Ruff (`line-length = 100`, security rules enabled), `ty` + strict `mypy` (`stubs/typer/__init__.pyi` for vendored typer stubs) + `basedpyright`, pytest coverage threshold in `pyproject.toml`, meson targets in `meson.build`.
- **Branches & commits:** `pre-commit` enforces Conventional Commits (`commit-msg`) and `no-commit-to-branch` on `main`.
- **Changelog guard:** `.agents/hooks/check_changelog.py` (`Stop` hook via `.agents/hooks.json`) reminds/blocks when a feature branch commits changes under `src/` or `scripts/` without an `[Unreleased]` entry in `CHANGELOG.md`.
