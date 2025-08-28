# Import required libraries
import ast
import subprocess
import tempfile
import os

# Check for syntax errors using Python AST parser
def analyze_syntax(code):
    """Check for syntax errors using Python AST parser."""
    try:
        ast.parse(code)
        return {"status": "ok", "error": None}
    except SyntaxError as e:
        return {
            "status": "error",
            "error": {
                "type": "SyntaxError",
                "message": e.msg,
                "line": e.lineno,
                "offset": e.offset,
                "text": e.text.strip() if e.text else ""
            }
        }

# Run flake8 for linting and style issues  
def run_flake8(code):
    """Run flake8 for linting and style issues."""
    with tempfile.NamedTemporaryFile(mode='w+', suffix='.py', delete=False) as temp_file:
        temp_file.write(code)
        temp_file.flush()
        temp_file_path = temp_file.name

    try:
        result = subprocess.run(
            ["flake8", temp_file_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        issues = result.stdout.strip().split("\n") if result.stdout else []
        return issues
    finally:
        os.remove(temp_file_path)  # Clean up


# Static code analyzer
def static_code_analysis(code):
    print("🔍 Running Static Code Analysis...\n")

    syntax_result = analyze_syntax(code)
    if syntax_result["status"] == "ok":
        print("Syntax Check: Passed")
        # If syntax is valid, continue with linting
        flake8_issues = run_flake8(code)
        if flake8_issues:
            print("Linting Issues Found:")
            for issue in flake8_issues:
                print("  -", issue)
                return f"Syntax Check: Passed \nlint/style issue:{issue}"
        else:
            print("No Syntax and linting/style issues detected.")

        # return "Syntax Check: Passed"
    else:
        err = syntax_result["error"]
        print("Syntax Error:")
        print(f"  Line {err['line']}, Offset {err['offset']}: {err['message']}")
        print(f"  Code: {err['text']}\n")
        # Stop further analysis if syntax is invalid
        return  f"Syntax Error: /nLine {err['line']}, Offset {err['offset']}: {err['message']} /nCode: {err['text']}\n"
    

    
# sample_code = input("Enter the code:")

if __name__ == "__main__":
    static_code_result=static_code_analysis(user_code)
    print(static_code_result)