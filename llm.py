import subprocess

def ask_llm(prompt):
    result = subprocess.run(
        ["./main", "-m", "model.gguf", "-p", prompt, "-n", "100"],
        capture_output=True,
        text=True
    )
    return result.stdout