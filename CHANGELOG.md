# Changelog

## 0.5.2 — Node 26 / Homebridge 2.5 compatibility

- Fixes `Could not locate the bindings file` on Node 26 (bundled with recent
  Homebridge releases): upstream `node-libgpiod@0.6.0` failed to compile because
  V8 removed `v8::Context::GetIsolate()`.
- `node-libgpiod` is now **vendored** under `vendor/node-libgpiod/` with a
  one-line patch (`v8::Isolate::GetCurrent()`), and compiled by this plugin's own
  `binding.gyp`. This also drops upstream's pinned `node-gyp@9.4.1` in favour of
  the `node-gyp` bundled with npm.
- Verified build + load on Node 22, 24 and 26 against libgpiod 1.6.3.
- No configuration or behaviour changes.

## 0.5.1 — Auto-detect the RP1 gpiochip

- The 40-pin header chip is now **auto-detected** by locating the gpiochip
  labelled `pinctrl-rp1`. Works whether that is `gpiochip4` (Ubuntu 24.04) or
  `gpiochip0` (patched Raspberry Pi OS), with no configuration. `GPIO_CHIP`
  still overrides when set. Resolution is lazy + memoised.


## 0.5.0 — Raspberry Pi 5 port

- **GPIO backend swapped from `onoff` (sysfs) to `node-libgpiod` (libgpiod v1
  character device).** Required for the Raspberry Pi 5 / RP1 controller, which
  removed `/sys/class/gpio`. Verified against Ubuntu 24.04 LTS (libgpiod 1.6.3).
- Added `lib/gpio-pi5.js`, a drop-in onoff-compatible `Gpio` shim
  (`new Gpio`, `readSync`, `writeSync`, `watch`, `unwatch`, `unexport`,
  `HIGH`/`LOW`). `index.js` changes only its one `require` line.
- Inputs are watched via non-blocking polling at the debounce interval
  (default 10 ms), since `node-libgpiod` 0.6.0 has no async edge callback.
- Chip defaults to `gpiochip0`; override with the `GPIO_CHIP` env var.
- Updated install docs: `libgpiod-dev`/`gpiod` prerequisites, `gpio` group +
  udev rule, hardware verification with `gpiodetect`/`gpioget`/`gpioset`.
- `engines.node` raised to `>=18`; package marked `linux`-only.

Pin numbering (BCM) and all device configuration are unchanged from upstream.
