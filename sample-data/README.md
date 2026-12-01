# Sample data

Everything here is made up. The business ("Harbor Lane Supplies"), the apps and every key are invented for practice. No value in this folder works with any vendor. Fake keys all contain the words EXAMPLE and NOT A REAL KEY, and none matches the real format of any vendor's key.

Practice run:

```text
python3 tools/scan_for_ai_keys.py sample-data/sample-project
```

The scanner is expected to find 7 things in this folder and to stay quiet about the safe files. `examples/01-harbor-lane-supplies.md` shows the real output and what it caught and missed.
