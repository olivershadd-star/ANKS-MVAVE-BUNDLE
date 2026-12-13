# ANKS MV Bundle

**ANKS LABS — Alternative firmware collection for M-VAVE FM-1**

Development prototype v0.1. Not flashable releases.

| Firmware | Focus | Status |
|---|---|---|
| IMPACT | Industrial percussion and broken rhythms | Factory recipe prototype |
| CORROSION | EBM / industrial bass | Factory recipe prototype |
| ABYSS | Drones and textures | Factory recipe prototype |

All three derive from [FM1 Open V14](https://github.com/m-vave/fm1_open/tree/4c7496daac04a95ff10d1afdcc8f9ead2dbabc41). Existing DSP and hardware services are retained. The planned common Android Companion uses USB only; no phone audio processing or mandatory phone connection. Bluetooth disabling, new DSP and Companion are not implemented.

## Build preparation

Clone the pinned upstream tree, including its SDK, then run `python prepare.py path/to/fm1_open path/to/output`. This generates three independent source trees. Follow upstream Windows build and simulator documentation. No hardware binaries have been built or tested. Do not flash unvalidated builds. Back up user data first.

Keep upstream license notices and SDK terms intact. This is an independent project, not an official M-VAVE release.
