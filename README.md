# Mona Computer

Mona Computer is a tiny Raspberry Pi computer with eight mechanical keys, a voice assistant and stereo speakers. The case, keyboard and screen bezel are 3D printable.

## [V1 · Work in progress](v1/)

**WIP · Physically untested.** The CAD checks passed, but the first full build still needs fit, cooling and electronics tests.

[![Mona Computer V1 Blender render with a pink base, cream shell, pixel flower and vented side cover](v1/retro-pink-cad.png)](v1/)

The Raspberry Pi 5 sits behind a 4-inch square touchscreen. A removable vented cover hides the side ports, and a Pico 2 sits under the keyboard alongside the custom K1 board.

[Enclosure STLs](v1/CAD/) · [Keyboard PCB](v1/keyboard/) · [Snap-fit tests](v1/tests/) · [Design source](v1/source/) · [Build notes](v1/)

## [v0 · Classic Four](v0/)

![Mona in cream with a pink bezel and orange flower](<v0/outputs/Mona 3.5-inch retro case/Mona - Bloom CRT - oblong M3/Tilt/Screen centred/Classic Four/Preview/01 Classic Four Mona.png>)

The original build uses a 3.5-inch landscape LCD. Keep the enclosure, wiring and firmware from the same version together.

[Build guide](v0/README.md#build-the-classic-four) · [Parts list](v0/outputs/Mona-BOM.xlsx)

- [Enclosure guide](<v0/outputs/Mona 3.5-inch retro case/Mona - Bloom CRT - oblong M3/Tilt/Screen centred/Classic Four/Inset back/README.md>) covers the printable shell, speaker mounts and assembly sequence.
- [Pico 2 firmware](v0/work/pico-mic/README.md) handles the switches, dial, stereo output and microphone over one USB connection.
- [Mona Desk](v0/work/project-desk/README.md) runs the project terminal, music controls, games and voice assistant on the Pi.

Desk uses your own accounts. Read the [local configuration guide](v0/work/project-desk/README.md#local-configuration) before enabling agent access. The included terminal launchers enable automatic approvals.

## Licences

The original hardware uses CERN-OHL-P-2.0, software uses MIT, and documentation and artwork use CC BY 4.0. See the [licence scope](LICENSE), [licence texts](LICENSES/) and [third-party notices](THIRD_PARTY.md).
