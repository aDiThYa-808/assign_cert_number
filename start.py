import subprocess
import sys

print("=" * 50)
print("Running All Scripts in Order")
print("=" * 50)

# List of scripts to run in order
scripts = [
    "convert_names.py",
    "assign_certificates.py",
    "csv_to_json.py",
    "csv_to_xlsx.py",
]

# Run each script
for i, script in enumerate(scripts, 1):
    print(f"\nStep {i}: Running {script}...")
    print("-" * 50)

    try:
        result = subprocess.run([sys.executable, script], check=True)
        print(f"✓ {script} completed successfully")
    except subprocess.CalledProcessError as e:
        print(f"✗ Error running {script}")
        print(f"Exit code: {e.returncode}")
        sys.exit(1)
    except FileNotFoundError:
        print(f"✗ Error: {script} not found")
        sys.exit(1)

print("\n" + "=" * 50)
print("All scripts completed successfully!")
print("=" * 50)
