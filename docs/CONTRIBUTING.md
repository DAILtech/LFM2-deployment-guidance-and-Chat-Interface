# 🤝 Contributing to LFM2-350M Chat Interface

Thank you for your interest in contributing to the LFM2-350M Chat Interface project! We welcome contributions from developers around the world.

## 📋 Table of Contents
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Contribution Guidelines](#contribution-guidelines)
- [Code Style](#code-style)
- [Testing](#testing)
- [Documentation](#documentation)
- [Submitting Changes](#submitting-changes)
- [Community](#community)

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Git
- Basic understanding of Python and web development

### Quick Setup
1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/your-username/lfm2-chat-interface.git
   cd lfm2-chat-interface
   ```
3. Run the installation script:
   ```bash
   python install.py
   ```

## 🔧 Development Setup

### Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/macOS)
source venv/bin/activate
```

### Install Development Dependencies
```bash
pip install -r requirements.txt
pip install -e .[dev]
```

### Pre-commit Hooks (Recommended)
```bash
pip install pre-commit
pre-commit install
```

## 📝 Contribution Guidelines

### Types of Contributions
We welcome various types of contributions:

1. **🐛 Bug Reports**
   - Use the GitHub issue tracker
   - Include detailed reproduction steps
   - Provide system information

2. **✨ Feature Requests**
   - Describe the feature clearly
   - Explain the use case
   - Consider implementation complexity

3. **📖 Documentation**
   - Fix typos and grammatical errors
   - Improve clarity and completeness
   - Add examples and use cases
   - Translate to additional languages

4. **🔧 Code Contributions**
   - Bug fixes
   - New features
   - Performance improvements
   - Code refactoring

### Language Support
We especially welcome contributions for:
- New language translations for documentation
- Improving existing translations
- Adding language-specific examples
- Cultural localization improvements

## 🎨 Code Style

### Python Code Style
We follow PEP 8 with some modifications:
- Maximum line length: 88 characters
- Use `black` for code formatting
- Use `isort` for import sorting
- Use `flake8` for linting

### Format Your Code
```bash
# Format code
black .

# Sort imports
isort .

# Check linting
flake8 .
```

### Commit Message Format
Use conventional commit format:
```
type(scope): description

[optional body]

[optional footer]
```

Examples:
- `feat(ui): add dark mode toggle`
- `fix(model): resolve memory leak in generation`
- `docs(readme): update installation instructions`
- `refactor(chat): improve message handling logic`

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

## 🧪 Testing

### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Test specific file
pytest test_gradio_chat.py
```

### Writing Tests
- Write tests for new features
- Ensure existing tests pass
- Aim for good test coverage
- Use descriptive test names

### Manual Testing
Before submitting:
1. Test the chat interface
2. Verify all parameters work
3. Check different model configurations
4. Test on different Python versions

## 📚 Documentation

### Documentation Standards
- Use clear, concise language
- Include code examples
- Keep multilingual docs synchronized
- Update relevant README files

### Building Documentation
```bash
# Install documentation dependencies
pip install -e .[docs]

# Build documentation (if applicable)
mkdocs build
```

### Translating Documentation
1. Copy an existing README file (e.g., `README_EN.md`)
2. Rename to your language code (e.g., `README_DE.md`)
3. Translate all content
4. Update the main `README.md` with your language link
5. Test all links and references

## 📤 Submitting Changes

### Pull Request Process
1. **Fork and Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Changes**
   - Follow code style guidelines
   - Add tests if applicable
   - Update documentation

3. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat(feature): add your feature"
   ```

4. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   ```
   - Create pull request on GitHub
   - Fill out the PR template
   - Link related issues

### Pull Request Requirements
- [ ] Code follows style guidelines
- [ ] Tests pass locally
- [ ] Documentation updated
- [ ] Changes are backward compatible
- [ ] No breaking changes without discussion

### Code Review Process
1. Maintainers will review your PR
2. Address feedback and requested changes
3. Once approved, your PR will be merged
4. Your contribution will be credited

## 🌟 Recognition

Contributors are recognized in:
- GitHub contributors page
- Release notes for significant contributions
- Special mentions for major features

## 🏷️ Issue Labels

We use these labels to categorize issues:
- `bug`: Something isn't working
- `enhancement`: New feature or improvement
- `documentation`: Documentation improvements
- `translation`: Translation-related work
- `good first issue`: Good for newcomers
- `help wanted`: Extra attention needed
- `question`: Question or discussion

## 🤔 Need Help?

- **GitHub Discussions**: Ask questions and discuss ideas
- **Issues**: Report bugs or request features  
- **Discord/Chat**: Join our community chat (if available)
- **Email**: Contact maintainers directly

## 📄 Code of Conduct

Please note that this project follows a [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to abide by its terms.

## 🙏 Thank You

Thank you for contributing to make LFM2-350M Chat Interface better for everyone! Every contribution, no matter how small, is valuable and appreciated.

---

**Happy Contributing! 🎉**

