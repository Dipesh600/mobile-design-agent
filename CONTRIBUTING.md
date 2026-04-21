# Contributing to Mobile Design Pro

Thank you for your interest in contributing! 🎉

## How to Contribute

### 🐛 Report Bugs

Found a bug? Please create an issue with:
- Clear title describing the bug
- Steps to reproduce
- Expected vs actual behavior
- Screenshots if applicable
- Your environment (OS, Python version, etc.)

### ✨ Suggest Features

Have an idea? Open an issue with:
- Clear description of the feature
- Use case / problem it solves
- Example of how it would work
- Any alternatives you've considered

### 🔧 Submit Code

1. **Fork the repository**
   ```bash
   git clone https://github.com/Dipesh600/mobile-design.git
   cd mobile-design
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clean, readable code
   - Follow existing code style
   - Add comments for complex logic
   - Update documentation if needed

4. **Test your changes**
   ```bash
   # Run tests
   pytest

   # Test with real workflow
   python -c "from phase3.optimized_workflow import run_optimized_design; ..."
   ```

5. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: Brief description of your changes"
   ```

6. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   # Then open a Pull Request on GitHub
   ```

### 📝 Code Style

- Use **black** for formatting: `black .`
- Use **flake8** for linting: `flake8 .`
- Write clear variable names (no single letters except counters)
- Add docstrings to functions and classes
- Keep functions focused (single responsibility)

### ✅ Pull Request Guidelines

Your PR should:
- Have a clear title and description
- Reference any related issues (#123)
- Include tests if adding features
- Update documentation if changing behavior
- Pass all existing tests
- Not include unrelated changes

### 🧪 Testing

Before submitting:
- All existing tests pass
- New features have tests
- Manual testing completed
- No breaking changes (or clearly documented)

### 📖 Documentation

Please update:
- README.md if changing features/usage
- Docstrings if changing function signatures
- TESTING_VALIDATION_GUIDE.md if adding tests
- Examples if adding new use cases

## Development Setup

```bash
# Clone repository
git clone https://github.com/Dipesh600/mobile-design.git
cd mobile-design

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install pytest black flake8  # Dev dependencies

# Install Google Stitch MCP (requires Node.js)
npm install -g @_davideast/stitch-mcp

# Run tests
pytest

# Format code
black .

# Lint code
flake8 .
```

## Questions?

- Open a [GitHub Discussion](https://github.com/Dipesh600/mobile-design/discussions)
- Check existing [Issues](https://github.com/Dipesh600/mobile-design/issues)
- Read the [documentation](docs/)

## Code of Conduct

Be respectful, constructive, and helpful. We're all here to build something great together.

---

Thank you for contributing! 🙏
