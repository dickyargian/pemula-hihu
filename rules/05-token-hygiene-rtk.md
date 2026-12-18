# Token Hygiene & RTK Acceleration Protocol

## 1. Global RTK Priority
- Always prefix standard shell commands with `rtk` (e.g. `rtk git`, `rtk npm`, `rtk pytest`, `rtk ruff`).
- Use `rtk gain` to review accumulated token savings.

## 2. Context Window Discipline
- Avoid dumping large, verbose logs into context.
- Use targeted flags (e.g. `-q`, `--tb=short`, line range slices) to maintain context hygiene.
- Keep the working context clean for deep analytical reasoning.
