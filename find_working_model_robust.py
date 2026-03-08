# find_working_model_robust.py

try:
    # Open models list file
    with open("models list.txt", "r") as f:
        lines = f.readlines()

    # Extract model names
    models = []
    for line in lines:
        if line.startswith("Name:"):
            model_name = line.replace("Name:", "").strip()
            models.append(model_name)

    if not models:
        print("No models found in models list.txt")
        exit(1)

    # For robust model, pick the last model as an example
    robust_model = models[-1]

    # Save the robust model to file
    with open("working_model_robust.txt", "w") as f:
        f.write(robust_model)

    print(f"Robust working model saved: {robust_model}")

except FileNotFoundError:
    print("Error: models list.txt not found. Run list_models.py first.")
    exit(1)
except Exception as e:
    print(f"Error: {e}")
    exit(1)