# Engineering Practices

## Code Style

- Follow [PEP 8](https://pep8.org/) for all Python code
- Use type hints for function parameters and return types where it aids clarity
- Keep functions small and focused—aim for one responsibility per function
- Use meaningful variable names; avoid abbreviations except for loop counters

## Linting & Formatting

- Run `ruff check --fix` before committing to fix and report style issues
- Fix any warnings or errors reported by Ruff
- Line length limit: 100 characters

## Testing

- Add tests for new features or bug fixes
- Run `pytest` before committing
- Aim for tests that verify behavior, not implementation details
- Keep tests simple and readable

## Git Hygiene

### Commits

- Write clear, concise commit messages in the imperative mood
- Example: "Add sales calculation function" not "Added function"
- One logical change per commit—avoid mixing unrelated fixes
- If you're confused by your own commit message, it needs rewriting

### Branches

- Create feature branches for new work: `git checkout -b feature/description`
- Keep branches small and short-lived (aim to merge within a day or two)
- Delete branches after merging to keep the repo tidy

### Pull Requests

- Keep PRs focused on a single feature or fix
- Write a clear PR description explaining *why*, not just *what*
- Request review from a teammate if available
- Squash commits before merging if they're all part of one feature

## When to Ship vs. Refactor

- **Ship it**: If the code is clear, tested, and solves the problem, it's done
- **Refactor**: Only if you're about to add new code to a messy area
- Don't refactor "for cleanliness"—refactor when it unblocks the next feature
- Three nearly-identical lines of code is better than a premature abstraction

## Debugging

- Use `print()` or logging for quick debugging
- For complex issues, write a minimal test case that reproduces the problem
- Once fixed, keep the test case to prevent regression
