# Ajazz AK820 Pro — Fn Shortcuts Reference

Quick reference for all `Fn` key combinations and rotary knob controls on the **Ajazz AK820 Pro** (81-key + knob + 0.85" TFT screen). For full device documentation (LEDs, switches, sleep modes, hot-swap, troubleshooting), see [`MANUAL.md`](MANUAL.md).

---

## Wireless & Pairing

| Shortcut | Action | Notes |
|---|---|---|
| `Fn + Q` | Bluetooth channel 1 (`BT1`, **blue**) | Short-press to switch; hold 3–5 s to enter pairing mode |
| `Fn + W` | Bluetooth channel 2 (`BT2`, **cyan**) | Short-press to switch; hold 3–5 s to enter pairing mode |
| `Fn + E` | Bluetooth channel 3 (`BT3`, **violet**) | Short-press to switch; hold 3–5 s to enter pairing mode |
| `Fn + R` | 2.4 GHz wireless mode (**green**) | Hold 3–5 s to force-pair with the USB receiver |

*(The physical mode toggle on the back must be set to **BT** or **2.4G** respectively.)*

---

## RGB Backlight

| Shortcut | Action | Notes |
|---|---|---|
| `Fn + \|` | Cycle RGB lighting effects | 20 built-in modes (see [`MANUAL.md`](MANUAL.md#built-in-lighting-modes-protocol-ids)) |
| `Fn + X` | Toggle backlight on / off | — |
| `Fn + ↑` | Backlight brightness + | 6 levels (`0`–`5`) |
| `Fn + ↓` | Backlight brightness − | 6 levels (`0`–`5`) |
| `Fn + + =` | Lighting effect speed + | 6 levels (`0`–`5`) |
| `Fn + _ -` | Lighting effect speed − | 6 levels (`0`–`5`) |
| `Fn + ←` | Change effect direction | On some firmware batches both `←`/`→` flip direction |
| `Fn + →` | Cycle effect color / direction | On some firmware batches `Fn + ~` or `Fn + Backspace` cycles color instead |
| `Fn + 1!` / `2@` / `3#` | Custom game lighting presets | `1!` = FPS, `2@` = LOL/MOBA, `3#` = Office (37 keys) |
| `Fn + ~` | Record / save custom lighting | Select slot `1`/`2`/`3` → `Fn + ~` → tap keys to cycle 8 colors → `Fn + ~` to save (cycles color on some batches) |

---

## TFT Screen & Rotary Knob

| Control | Action | Notes |
|---|---|---|
| `Knob` (rotate) | Volume up / down | In Screen Menu mode, scrolls TFT menu options instead |
| `Knob` (press) | Mute / unmute | In Screen Menu mode, confirms/selects the highlighted option |
| `Fn + Knob` (**press/click**) | Toggle knob between **Volume mode** and **TFT Screen Menu mode** | Hold `Fn` and push the knob straight down once to switch modes (indicators/screen may flash) |
| `Fn + Del` / `Fn + Home` | TFT display on/off & animation toggle | Published AK820 Pro manuals swap which of `Del` vs `Home` turns the screen off vs switches between main page and custom GIF |

---

## System, Locks & Navigation

| Shortcut | Action | Notes |
|---|---|---|
| `Fn + Backspace` | **Battery level indicator** | In 2.4 GHz / BT mode, lights number keys `1`–`0` in 10% steps (`1` = 10%, `1`–`0` = 100%) |
| `Fn + Win` | Toggle **Win Lock** | Disables left `Win` key in firmware; lights middle white `W` LED. Requires back OS switch on **Win**. |
| `Fn + Spacebar` | **Factory reset** | Hold **3–5 seconds** until backlight flashes. Resets custom lighting, macros, and keymaps. |
| `Fn + PgUp` | `PrtSc` (Print Screen) | — |
| `Fn + PgDn` | `Pause` / `Break` | — |
| `Fn + A` / `Fn + S` | Mac / Win mode (sibling boards) | Some sibling firmware blobs use `Fn + A`/`S` for OS switching; the AK820 Pro uses the physical Win/Mac switch on the back |

---

## Multimedia & Function Row (`Fn + F1`–`F12`)

Behavior follows the physical **Win / Mac** toggle switch on the back of the keyboard:

| Shortcut | Windows Mode | Mac Mode |
|---|---|---|
| `Fn + F1` | Media player | Screen brightness − |
| `Fn + F2` | Volume − | Screen brightness + |
| `Fn + F3` | Volume + | Mission Control |
| `Fn + F4` | Mute | Launchpad / Spotlight |
| `Fn + F5` | Stop | Keyboard backlight − |
| `Fn + F6` | Previous track | Keyboard backlight + |
| `Fn + F7` | Play / Pause | Previous track |
| `Fn + F8` | Next track | Play / Pause |
| `Fn + F9` | Email | Next track |
| `Fn + F10` | Web browser | Mute |
| `Fn + F11` | My Computer / File Explorer | Volume − |
| `Fn + F12` | Calculator | Volume + |

---

## Firmware-Reserved Fn Keys

In the vendor Windows driver layout (`rgb-keyboard.xml` from `AK820Pro_V1.0.0.5`), six keys are flagged `fnlayer_disable="1"` — the driver locks them out of custom Fn-layer remapping because the firmware handles them directly:

- `Esc`
- `Backspace`
- `Home`
- `|\`
- `Win_L`
- `Fn`

> **Note on manual/firmware batch variations:** Where published AK820 Pro manuals disagree slightly (`Fn + Del` vs `Fn + Home`, and `Fn + ←/→` vs `Fn + ~` / `Fn + Backspace`), verify directly on the keyboard or against the stock V1.13 firmware binary.
