# Copilot Instructions for 100 Days of Code - Python Bootcamp

## Project Context
This is a learning repository for the "100 Days of Code™: The Complete Python Pro Bootcamp" Udemy course. Each day contains a self-contained Python project.

## Coding Guidelines

### General
- Write clean, readable Python code with meaningful variable names
- Include comments explaining key concepts (this is a learning project)
- Follow PEP 8 style guidelines
- Use type hints where appropriate for learning purposes

### Project Structure
- Each day's project should be in its own `day-XXX` folder
- Main entry point should be `main.py`
- Additional modules can be added as needed
- Include a brief README.md in each day's folder explaining the project

### Code Style
- Use snake_case for variables and functions
- Use PascalCase for class names
- Keep functions focused and single-purpose
- Add docstrings to functions and classes

### Learning Focus
- Prioritize understanding over complexity
- Suggest simpler solutions first, then show advanced alternatives
- Explain Python concepts when introducing new features
- Encourage best practices even in simple projects

### Common Patterns
```python
# Standard main block
if __name__ == "__main__":
    main()

# Input validation example
def get_user_input(prompt: str) -> str:
    """Get and validate user input."""
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        print("Please enter a valid input.")
```

## Folder Naming Convention
- Use `day-001`, `day-002`, etc. (three-digit padding)
- Keep folder names lowercase with hyphens

## Testing
- Simple print statements for basic verification in early days
- Introduce unittest/pytest concepts in later projects
- Test edge cases and user input validation
