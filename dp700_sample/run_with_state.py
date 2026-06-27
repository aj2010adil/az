from datetime import datetime
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from dp700_sample.pipeline import INPUT_FILE, OUTPUT_FILE, aggregate_data, load_data, save_data, transform_data
from dp700_sample.state_store import load_state, save_state


def main() -> None:
    state = load_state(default={})
    if state:
        print("Loaded saved session state:")
        for key, value in state.items():
            print(f"  {key}: {value}")
    else:
        print("No saved session state found. Starting fresh.")

    df = load_data(INPUT_FILE)
    df = transform_data(df)
    summary = aggregate_data(df)
    save_data(summary, OUTPUT_FILE)

    new_state = {
        "last_run_utc": datetime.utcnow().isoformat() + "Z",
        "input_file": str(INPUT_FILE),
        "output_file": str(OUTPUT_FILE),
        "rows_loaded": len(df),
        "rows_summary": len(summary),
        "status": "completed",
    }
    save_state(new_state)

    print(f"Saved summary to {OUTPUT_FILE}")
    print(f"Saved session state to {Path(__file__).resolve().parent / 'state.json'}")


if __name__ == "__main__":
    main()
