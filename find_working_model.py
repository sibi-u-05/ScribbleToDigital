# find_working_model.py

# This script reads models list.txt and selects a working model
# Then it saves it to working_model.txt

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

    # For simplicity, choose the first model as the working model
    working_model = models[0]

    # Save the working model to file
    with open("working_model.txt", "w") as f:
        f.write(working_model)

    print(f"Working model saved: {working_model}")

except FileNotFoundError:
    print("Error: models list.txt not found. Run list_models.py first.")
    exit(1)
except Exception as e:
    print(f"Error: {e}")
    exit(1)