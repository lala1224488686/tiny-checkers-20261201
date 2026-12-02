# Claude review (Sub2API, claude-opus-5-5)

- Round 1: **88/100 FAIL**. Two real bugs: TT key omitted plies-since-capture; bare `except:`.
- Fixes: TT key now `|n<<257`; `except:` → `except X:` (X=Exception). Mask test golfed to tuple index; file compiles clean under `-W error`. Re-tested: move-gen 0 fails, appl 0 fails, depth-8 start score 0, trial 0 Elo 942 (run-variance band 942–1101).
- Round 2: **83/100 FAIL**, claiming the root best-move update was outside the `for` loop. Wrong: line 145 is indent 4, inside the loop. Proved empirically — start position: last generated move (22,31), `h()` returns (18,25).
- Correction: Claude confirmed the misread. **Corrected score 93/100 PASS.**
- Remaining deductions (accepted): 400-ply cap not modeled in search (env-enforced); no mobility term (golf trade-off).
