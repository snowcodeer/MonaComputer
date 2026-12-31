# MonaMini V1 · Work in progress (WIP)

> **Untested prototype.** The printed assembly, electronics, cooling and cable fit have yet to be verified on physical hardware. Check one set before ordering a batch.

V1 puts the Raspberry Pi 5 behind a 4-inch square touchscreen. The keyboard base houses eight mechanical keys, a rotary dial and a Pico 2. A removable vented cover hides the side ports when they’re idle.

![V1 concept render with a pink base, cream shell, pixel flower and vented port cover](retro-pink.png)

[View the original CAD preview](preview.jpg) for the model geometry. The pink image above is an AI-assisted concept render.

## Files

- [Enclosure STLs](CAD/) · Print 01 base, 02 keyboard deck and neck, 03 bezel, 04 side-port housing and 05 removable cover. For a two-colour bezel, replace 03 with both [Dual parts](CAD/Dual/) imported together as a single multipart object. Keep their relative positions.
- [K1 keyboard](keyboard/) · Editable KiCad PCB, footprints and pad list. The [plastic fit gauge](source/N12/source/K1-fit-only.stl) is for checking alignment only. Check the actual switches, Pico headers and dial against the deck before fabrication. No standalone schematic or validated V1 firmware is included.
- [Bezel clips](tests/bezel/) and [vent snap test](tests/vent/Mona%20N13%20snap%20test.3mf) · Small test prints to try before making the full shell. The 3MF includes the cover and a short section of the housing. It contains geometry only.
- [Design source](source/) · Python geometry scripts, reference meshes and cable paths in millimetres.

## First fit check

Slice at 100% scale. For the vent test, start with a 0.4 mm nozzle, 0.16 mm layers, three walls and build-plate-only supports. Inspect the toolpaths before printing. Seat the two top hooks, then gently press the sides in. Use the recess at the bottom to lift the cover out. Stop if the rails bind. The estimated gap over the keyboard cable elbow is only 0.6 mm. Check the real plug and temperatures under load.

With the display off the neck, engage the two front deck tabs under the base lip. Keep wires clear as you lower the rear. The hidden M3 × 8 mm screw goes in from above into a brass insert in the base. Fit the display last. The four bezel clips are separate from the LCD mounting.

## Rebuild

From this folder, in a fresh Python 3.12 environment, run

```sh
python -m pip install numpy==2.5.5 trimesh==5.2.6 manifold3d==4.0.0 scipy==1.18.1
cd source/N12
python export.py
python verify.py
python ../N13/export_n13.py
```

Keep N12 parts 01–03 and use N13 parts 04–05 in place of the intermediate N12 housing. The scripts write into their own revision folders. The simulations impose clip movement and check for collisions. Spring force, durability and print tolerances still need bench tests.

[Build v0 · Classic Four](../v0/README.md#build-the-classic-four)
