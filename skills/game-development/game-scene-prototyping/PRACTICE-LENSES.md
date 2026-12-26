# Practice lenses for a playable slice

Choose only relevant lenses and convert each into an observable acceptance
criterion. Record what was actually run; a proposed test is not a passed test.

| Lens | Practical question or check |
| --- | --- |
| Basic slice | Can the player trigger the mechanic, observe its effect and reset it? |
| Timing | Are anticipation, action and recovery distinct and measurable? |
| Camera | Can the player see the important target and action without obstruction? |
| Onboarding | Can an actionable cue be removed after the player learns it? |
| Feedback | Can the player distinguish a successful action from interruption? |
| Controller | Are controls and dead zones usable, including reconnection? |
| Touch | Are targets reachable and layouts usable across relevant orientations? |
| Keyboard | Can the interaction be completed without a pointer, with visible focus? |
| Replay | Are seed, initial state and inputs sufficient to reproduce an outcome? |
| Checkpoint | Does restoring state avoid duplicated actions or rewards? |
| Particles | Are count, lifetimes and reset cleanup bounded? |
| Lighting | Does the intended target remain visually legible? |
| Sound | Are cues appropriately timed, mutable, and backed by visual equivalents? |
| Contrast | Can important states be distinguished on relevant backgrounds? |
| Reduced motion | Can the same information be conveyed without uncomfortable motion? |
| Tutorial | Can players practice safely and understand why an attempt failed? |
| Difficulty | Are adjustable challenge levels meaningful and measurable? |
| Performance | What is the slowest observed part of a representative interaction? |
| Lower-spec mode | Does a cheaper rendering preserve required gameplay behavior? |
| Debug | Can state and transition problems be inspected without shipping debug UI? |
| Metrics | If authorized and needed, can local, non-identifying outcomes be measured? |
| Stress | Do repeated interactions leak resources or duplicate events? |
| Pause | Does resuming preserve state without jumps or duplicate input? |
| Capture | Can a reproducible representative moment be captured with permission? |
| Tests | Are success, interruption and reset covered at suitable test layers? |

## Starting ideas observed in the source

The inspected source describes flight close to terrain, a boat wake, a convoy on
bends, a village layout, a dome approach, growing paper trees, lighted routes,
a timed claw release, rail movement, spark impacts and a cave-revealing pulse.
These are ideas to adapt, not finished implementations, licensed assets or proof
that any referenced video was made from these exercises. Use original work or
properly licensed inputs. See [source notes](SOURCE-NOTES.md).

## Specific checks inspired by the source

When relevant, make the lens measurable: compare timing in milliseconds; check
controller disconnect/reconnect; exercise portrait and landscape touch layouts;
replay the same seed and input twice; verify checkpoint restores do not duplicate
rewards; cap and clean up particle pools; test contrast against multiple
backgrounds; check pause/resume without duplicate input; and test success,
interruption and reset. A 100-cycle stress run is one useful starting point,
not proof of long-term stability. Collect only authorized, local, minimal
metrics; a source suggestion to measure is not consent to collect data.
