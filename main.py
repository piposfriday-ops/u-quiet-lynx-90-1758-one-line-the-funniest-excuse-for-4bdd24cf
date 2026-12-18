import os

# One Line: The Funniest Excuse for Being Late to Work.
# Mechanism: blame a machine everyone has argued with -- the GPS
# recalculating -- and make the detour sound like a joint decision.
LINE = "My GPS said 'recalculating' so often I assumed we were both lost, so we took the scenic route to work."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
