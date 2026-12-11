from pathlib import Path


entry = Path('/output/entry.txt')
entry.write_text(
    "Restart required to install updates. Payroll is half uploaded. Your coworkers will learn which half on Friday.",
    encoding='utf-8',
)
