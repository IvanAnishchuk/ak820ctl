# Ajazz AK820 Pro — User Manual

Reference compiled from the published Ajazz / Epomaker AK820 Pro user manuals, cross-checked against the [fpb/ajazz-ak820-pro](https://github.com/fpb/ajazz-ak820-pro) hardware teardown, vendor driver assets ([`windows-driver-analysis.md`](windows-driver-analysis.md)), and reverse-engineered protocol notes ([`PROTOCOL.md`](PROTOCOL.md), [`RESEARCH.md`](RESEARCH.md)).

For a dedicated quick-reference sheet of all `Fn` key combinations, see [`FN-SHORTCUTS.md`](FN-SHORTCUTS.md).

---

## 1. Specifications

| Property | Value |
|---|---|
| Model | Ajazz AK820 Pro (Tri-Mode, TFT Screen Edition) |
| Layout | 75% — 81 keys + metal rotary knob + 0.85" color TFT screen |
| Connectivity | Wired USB-C, 2.4 GHz wireless (USB-A dongle), Bluetooth 5.1 (3 channels) |
| Battery | 4000 mAh rechargeable Li-Po |
| Structure | Gasket-mounted, hot-swap PCB (3-pin and 5-pin mechanical switches) |
| Keycaps | Double-shot PBT (OEM / MOA profile depending on colorway) |
| Case | ABS injection-molded |
| Dimensions | 327 × 136 × 40 mm |
| Weight | ~790–810 g |
| Cable | Detachable USB-C (1.6 m PVC) |
| Backlight | South-facing per-key RGB, 20 built-in effects + per-key custom mode |
| Polling Rate | 1000 Hz (USB wired & 2.4 GHz), 125 Hz (Bluetooth) |
| Rollover | Full N-key rollover (NKRO) |
| OS Support | Windows (XP/Vista/7/8/10/11), macOS, Linux (HID + [`ak820ctl`](../README.md)), Android, iOS |

### Internal Hardware (from teardown)

| Component | Part |
|---|---|
| Main MCU | HFD80CP100 (Sonix SN32F299 clone, ARM Cortex-M) |
| Wireless / BT SoC | WCH CH582F |
| External SPI Flash | PY25Q128HA (16 MB — stores keymaps, lighting, LCD animations) |
| TFT Display | 0.85" 128 × 128 TFT LCD, GC9107 controller |
| USB ID (normal) | `0x0C45:0x8009` |
| USB ID (bootloader) | `0x0C45:0x7140` (see [`FIRMWARE-HACKING.md`](FIRMWARE-HACKING.md)) |

---

## 2. Physical Switches, Ports & Controls

Located on the back edge / top-right corner of the keyboard:

- **USB-C port:** Wired data connection and battery charging.
- **Mode toggle switch (3-position):**
  - **BT** — Bluetooth wireless mode (MCU pin `36 / P1.12`, active high)
  - **USB (center)** — Wired USB-C mode (also turns off wireless radios when unplugged)
  - **2.4G** — 2.4 GHz wireless dongle mode (MCU pin `37 / P1.13`, active high)
- **OS toggle switch (2-position):**
  - **Win** — Windows / Android layout (`Win` and `Alt` in standard positions; `Fn + Win` Win Lock enabled)
  - **Mac** — macOS / iOS layout (swaps `Option`/`Command`, switches `Fn + F1`–`F12` to macOS media/brightness keys; MCU pin `70 / P1.1`)
- **2.4 GHz dongle slot:** Magnetic / recessed storage bay for the USB-A receiver.
- **Multi-function rotary knob (top right):**
  - **Volume mode (default):** Rotate clockwise / counter-clockwise for Volume Up / Down; press to Mute / Unmute.
  - **Screen menu mode:** Rotate to scroll TFT settings; press to select/confirm.
  - **Switch between Volume mode and Screen menu mode:** Hold **`Fn`** and **press (click) the knob inward** once. (Note: `Fn + turning` does not switch modes — you have to press/click the knob with `Fn` held.)

---

## 3. Status Indicator LEDs

Three status LEDs are stacked vertically between the main cluster (`Backspace` / `\` / `Enter`) and the navigation column (`Home` / `PgUp` / `PgDn`).

| Position | Label | Function | Color | Behavior | MCU Pin |
|---|---|---|---|---|---|
| Top | `C` | Caps Lock | White | Solid white when Caps Lock is active; off otherwise. Driven by host HID LED reports. | `65 / P3.15` |
| Middle | `W` | Win Lock | White | Solid white when the Windows key is locked; off when unlocked. | `28 / P2.15` |
| Bottom | `BAT` | Battery / Charging | Red | Slow flashing red = low battery; solid red = charging; off = fully charged. | `68 / P1.18` |

Each LED is driven directly by its MCU GPIO pin through a 1 kΩ series resistor (`MCU pin → 1 kΩ → LED → GND`), independent of the RGB key matrix.

### Win Lock Details

- **What it does:** Disables the left `Win` (`Super`/`Meta`) key inside the keyboard firmware so pressing it emits no HID keycode at all. Purely internal to the keyboard — the OS has no Win Lock HID status bit.
- **How to toggle:** Press **`Fn + Win`** while the back OS switch is set to **Win**.
- **Software option:** The vendor Windows driver also stores a `disable_win` profile flag; `ak820ctl` does not currently expose a host command for it.

---

## 4. Connection Modes

### Wired (USB-C)
1. Set the back mode switch to **USB**.
2. Connect the USB-C cable to the host.
3. The keyboard switches to wired mode immediately and charges the internal battery. Wired mode is required for TFT GIF uploads and recommended for configuration tools.

### 2.4 GHz Wireless
1. Set the back mode switch to **2.4G**.
2. Plug the 2.4 GHz USB-A dongle into the host — the keyboard pairs automatically at the factory.
3. **Manual re-pairing:** Hold **`Fn + R`** for 3–5 seconds until the indicator / `R` key flashes green rapidly, then plug in (or re-insert) the USB dongle.

### Bluetooth (3 Channels)
1. Set the back mode switch to **BT**.
2. **Pair a device:** Press and hold **`Fn + Q`** (BT1, blue), **`Fn + W`** (BT2, cyan), or **`Fn + E`** (BT3, violet) for 3–5 seconds until that key's backlight flashes rapidly.
3. On your host device, scan for **`AK820 Pro-BT`** (or **`Ajazz AK820 Pro`**) and pair.
4. **Switch paired devices:** Short-press `Fn + Q`, `Fn + W`, or `Fn + E` to reconnect to the paired device on that channel.

### Software Connectivity Limits
Per the vendor driver configuration (`rgb-keyboard.xml` and English localization strings):
- **USB wired:** Full configuration + TFT screen / GIF upload.
- **2.4 GHz dongle:** Configuration supported (keymaps, macros, lighting, sleep), **TFT screen upload disabled**.
- **Bluetooth:** Configuration software not supported.

---

## 5. Battery, Charging & Sleep Modes

### Power-Saving Sleep (Wireless Modes)
- **Stage 1 — Backlight sleep (5 minutes default):** After 5 minutes of inactivity, the RGB backlight turns off. Press any key to wake the backlight and resume typing immediately.
- **Stage 2 — Deep sleep (30 minutes default):** After 30 minutes of inactivity, the keyboard drops the BT / 2.4G link to conserve power. Press any key to wake and reconnect.
- **Adjusting sleep timeout:** Configurable via the vendor driver or `ak820ctl sleep` (`CMD 0x17`: `0` = never, `1` = 1 min, `2` = 5 min, `3` = 30 min; see [`PROTOCOL.md`](PROTOCOL.md#sleep-timer-packet-command-0x17)).

### Low Battery, Level Check & Charging
- **Quick battery check (wireless):** Press **`Fn + Backspace`** in 2.4 GHz or BT mode — the backlight temporarily clears and keys **`1`–`0`** light up in 10% steps (`1` = 10%, `1`–`5` = 50%, `1`–`0` = 100%).
- **Low battery:** The bottom red LED (`BAT`) flashes slowly and the TFT battery icon drops to zero bars.
- **Charging:** Plug in USB-C (charges in wired or wireless switch positions). The `BAT` LED glows **solid red** and the TFT battery icon shows a lightning bolt.
- **Fully charged:** The `BAT` LED turns **off** and the TFT screen shows a full 5-bar battery icon.
- **Power supply warning:** Charge from a computer USB port or a standard **5 V DC** adapter. Avoid fast chargers (high-voltage QC/PD bricks), which can damage the charging circuit or battery.

---

## 6. RGB Backlight & Lighting Modes

Basic controls via keyboard shortcuts (full table in [`FN-SHORTCUTS.md`](FN-SHORTCUTS.md)):

- **`Fn + |\`** — Cycle through the 20 built-in effects.
- **`Fn + X`** — Toggle backlight on / off.
- **`Fn + ↑` / `↓`** — Brightness up / down (6 levels, `0`–`5`).
- **`Fn + + =` / `_ -`** — Effect speed up / down (6 levels, `0`–`5`).
- **`Fn + ←` / `→`** — Change effect direction / cycle color (varies slightly by firmware batch; see [`FN-SHORTCUTS.md`](FN-SHORTCUTS.md#rgb-backlight)).
- **`Fn + 1!` / `2@` / `3#`** — Recall custom game-lighting slots:
  - `Fn + 1!`: Default **FPS** (`W/A/S/D`, arrows)
  - `Fn + 2@`: Default **LOL / MOBA** (`Q/W/E/R/D/G/F/B/V`, `1`–`6`, `Esc`, `Tab`, `L-Ctrl`, `L-Alt`, `Space`)
  - `Fn + 3#`: Default **Office** (37 keys: `A`–`Z` + punctuation/nav)
- **Recording custom per-key lighting (`Fn + ~`):**
  1. Pick a slot (`Fn + 1!`, `Fn + 2@`, or `Fn + 3#`).
  2. Press **`Fn + ~`** to enter recording mode.
  3. Tap any key repeatedly to cycle through 8 colors (or off).
  4. Press **`Fn + ~`** again to save and exit. *(On some firmware batches `Fn + ~` cycles backlight color instead.)*

### Built-in Lighting Modes (Protocol IDs)

Matches `CMD 0x13` in [`PROTOCOL.md`](PROTOCOL.md#lighting-mode-values):

| ID | Mode | ID | Mode |
|---|---|---|---|
| `0x00` | Off | `0x0B` | Rolling |
| `0x01` | Static | `0x0C` | Rotating |
| `0x02` | Single On | `0x0D` | Explode |
| `0x03` | Single Off | `0x0E` | Launch |
| `0x04` | Glittering | `0x0F` | Ripples |
| `0x05` | Falling | `0x10` | Flowing |
| `0x06` | Colourful | `0x11` | Pulsating |
| `0x07` | Breath | `0x12` | Tilt |
| `0x08` | Spectrum | `0x13` | Shuttle |
| `0x09` | Outward | `0x80` | Per-key custom RGB |
| `0x0A` | Scrolling | | |

---

## 7. 0.85" TFT Screen & Knob Menu

### Default Display Page
Shows real-time status:
- Date and time (synced over USB via driver or `ak820ctl time`, `CMD 0x28`)
- Connection mode (`USB` / `2.4G` / `BT1`–`BT3`)
- OS mode (`WIN` / `MAC`)
- Battery level bars and charging bolt
- Active indicator icons (`Caps`, `Win Lock`)

### Settings Menu Navigation
1. Hold **`Fn`** and **press (click) the knob inward** to toggle the knob from Volume mode into TFT Screen Settings mode.
2. **Rotate the knob** left/right to move through menu items.
3. **Press the knob** to enter an item or confirm a selection.
4. Hold **`Fn`** and **press the knob inward** again to toggle back to Volume mode (or select Return/Exit; if the screen ever stays stuck in menu mode, `Fn + Home` can also return to the main page).

Menu categories:
- **Light Effect** — Choose any of the built-in RGB effects
- **Light Color** — Pick static/accent color or rainbow
- **Light Brightness** — Adjust brightness level
- **Light Rate** — Adjust animation speed
- **Language** — Switch screen UI between English and Chinese
- **GIF / Animation** — Switch between the main status page and uploaded custom animation

### Screen Shortcuts
- **`Fn + Del` / `Fn + Home`** — Toggle the TFT screen display on/off and switch between the main status page and custom GIF animation. *(Published manuals disagree on which of `Del` vs `Home` does display-off vs animation toggle; test on your unit.)*

### Uploading Custom Images / GIFs
- **Resolution & format:** 128 × 128 pixels, RGB565 little-endian, stored in external 16 MB SPI flash.
- **Frame limits:** Up to **140 frames** (vendor driver cap; protocol notes up to 141), with per-frame delay configurable from **30 to 500 ms**.
- **Wired USB required.** Use either the official Ajazz Windows driver or `ak820ctl image` / `ak820ctl gif` (see [`PROTOCOL.md`](PROTOCOL.md#lcd-image-upload)).
- During upload, the firmware intentionally mutes the RGB backlight while SPI0 is busy writing to flash/LCD.

---

## 8. Driver-Only Settings (Debounce & System Locks)

Exposed in the vendor Windows driver (`AK820Pro_V1.0.0.5`):

- **Key Response Time (Debounce, Levels 1–5):** Lower values reduce latency but can cause switch chatter on some switches; raise the level if double-typing occurs.

| Level | Wired | 2.4 GHz | Bluetooth |
|---|---|---|---|
| 1 | ~2–3 ms | ~5–6 ms | ~12–13 ms |
| 2 | ~5–6 ms | ~7–9 ms | ~15–16 ms |
| 3 | ~8–9 ms | ~10–12 ms | ~18–19 ms |
| 4 | ~13–14 ms | ~15–17 ms | ~23–24 ms |
| 5 | ~17–18 ms | ~19–21 ms | ~27–28 ms |

- **System shortcut locks:** `Disable Windows Key`, `Disable Alt + F4`, `Disable Alt + Tab`.
- **Fn layer mode:** Can be configured as **Momentary** (hold `Fn`) or **Toggle** in the driver.

---

## 9. Hot-Swap Switch Replacement

The PCB accepts both **3-pin** and **5-pin** MX-style mechanical switches.

1. Unplug the keyboard (or set the mode switch to **USB** while unplugged) so switches aren't actuated live.
2. Pull the keycap straight up with a wire keycap puller.
3. Use a switch puller to grip the top and bottom plastic clips of the switch housing and pull straight up.
4. Inspect the replacement switch pins — straighten any bent metal pins before inserting.
5. Align the switch pins with the hot-swap socket holes and press straight down until the switch seats flush in the plate.
6. Reinstall the keycap and verify actuation.

---

## 10. Factory Reset & Troubleshooting

- **Factory reset:** Press and hold **`Fn + Spacebar`** for **3–5 seconds** until the backlight flashes. Restores default lighting, keymaps, and settings.
- **`Win` and `Alt` keys are swapped / `Fn + Win` doesn't lock:** Check the physical **Win / Mac** switch on the back edge and make sure it is set to **Win**.
- **Knob stuck changing screen settings instead of volume:** Hold **`Fn`** and **press (click) the knob inward** once to toggle back to Volume mode.
- **Clock on TFT screen is wrong:** The RTC resets if the battery drains completely or after some resets. Sync it over USB via `ak820ctl time` (`CMD 0x28`) or the vendor app.
- **2.4 GHz dongle won't connect:** Confirm the switch is on **2.4G**, hold `Fn + R` for 3–5 s until fast green blink, then replug the dongle close to the keyboard.
- **Bluetooth won't pair:** Confirm the switch is on **BT**, hold `Fn + Q`/`W`/`E` for 3–5 s (short-press only switches channels, it does not enter pairing mode).

---

## 11. Related Docs

- [`FN-SHORTCUTS.md`](FN-SHORTCUTS.md) — Quick-reference table of all `Fn` combinations
- [`PROTOCOL.md`](PROTOCOL.md) — USB HID command protocol (lighting, clock sync, sleep timer, LCD upload, keymaps)
- [`RESEARCH.md`](RESEARCH.md) — Hardware overview and Linux tooling landscape
- [`FIRMWARE-HACKING.md`](FIRMWARE-HACKING.md) — Bootloader entry (spacebar pads), flash layout, QMK notes
- [`COMMANDS.md`](../COMMANDS.md) — `ak820ctl` CLI command reference
