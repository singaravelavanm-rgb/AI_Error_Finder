from services.error_detector import run_file
from services.auto_fixer import backup_file
from agent import get_fixed_code

file_path = input("Enter file path: ")

backup_file(file_path)

MAX_RETRIES = 5

for attempt in range(MAX_RETRIES):

    output, error = run_file(file_path)

    if not error:
        print("All errors fixed successfully!")
        print(output)
        break

    with open(file_path, "r", encoding="utf-8") as f:
        code = f.read()

    fixed_code = get_fixed_code(code, error)

    fixed_code = fixed_code.replace("```python", "")
    fixed_code = fixed_code.replace("```", "")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(fixed_code)

else:
    print("Could not fix all errors.")
    