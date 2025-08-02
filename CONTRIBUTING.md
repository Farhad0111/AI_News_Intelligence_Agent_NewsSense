# Contributing to NewsSense

Thank you for your interest in contributing to NewsSense! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally
3. Create a new branch for your feature or bugfix
4. Make your changes
5. Test your changes thoroughly
6. Submit a pull request

## 📋 Development Setup

### Prerequisites
- Python 3.8 or higher
- Git

### Setup Steps
```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/AI_News_Intelligence_Agent_NewsSense.git
cd AI_News_Intelligence_Agent_NewsSense

# Create virtual environment
python -m venv newssense_env

# Activate virtual environment
# Windows:
newssense_env\Scripts\activate
# macOS/Linux:
source newssense_env/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with your API keys
cp .env.example .env
# Edit .env with your API keys
```

## 🔧 Making Changes

### Code Style
- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions small and focused on a single task

### Testing
- Test your changes locally before submitting
- Ensure all agents work correctly
- Test both with and without API keys (fallback to mock data)

### Commit Messages
Use clear and descriptive commit messages:
```
feat: add new summarization algorithm
fix: resolve fact checker API timeout issue
docs: update installation instructions
style: format code according to PEP 8
```

## 🐛 Bug Reports

When reporting bugs, please include:
- Python version
- Operating system
- Error message (full traceback)
- Steps to reproduce
- Expected vs. actual behavior

## 💡 Feature Requests

When suggesting features:
- Explain the use case
- Describe the expected behavior
- Consider how it fits with the existing architecture
- Provide examples if possible

## 📝 Pull Request Process

1. **Create a branch**: Use a descriptive name
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make changes**: Implement your feature or fix

3. **Test locally**: Ensure everything works

4. **Commit changes**: Use clear commit messages
   ```bash
   git add .
   git commit -m "feat: add your feature description"
   ```

5. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create Pull Request**: Go to GitHub and create a PR

### Pull Request Guidelines
- Provide a clear description of changes
- Reference any related issues
- Include screenshots for UI changes
- Ensure your branch is up-to-date with main

## 🏗️ Architecture Guidelines

### Adding New Agents
1. Inherit from `BaseAgent`
2. Implement the `process()` method
3. Add appropriate request/response models in `simple_models.py`
4. Update the conversation agent to route to your new agent
5. Add UI interface in `app.py`

### Adding New Features
- Follow the existing code structure
- Add configuration options to `config.py`
- Update the README with new features
- Consider backward compatibility

## 🤝 Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Maintain a positive environment

## 📞 Getting Help

- Open an issue for questions
- Check existing issues and documentation first
- Be specific about your question or problem

## 🎯 Areas for Contribution

We're especially looking for help with:

### High Priority
- [ ] Performance optimization
- [ ] Additional news sources integration
- [ ] Enhanced fact-checking algorithms
- [ ] Mobile-responsive UI improvements

### Medium Priority
- [ ] Multi-language support
- [ ] Real-time news streaming
- [ ] Custom news source integration
- [ ] Advanced sentiment analysis

### Documentation
- [ ] API documentation
- [ ] Video tutorials
- [ ] Use case examples
- [ ] Deployment guides

### Testing
- [ ] Unit tests for agents
- [ ] Integration tests
- [ ] Performance benchmarks
- [ ] Error handling tests

## 📊 Development Workflow

1. **Issue First**: For major changes, create an issue first to discuss
2. **Small PRs**: Keep pull requests focused and small
3. **Documentation**: Update docs for any new features
4. **Testing**: Test edge cases and error conditions

## 🔍 Review Process

All submissions require review. We look for:
- Code quality and style
- Test coverage
- Documentation updates
- Performance impact
- Security considerations

Thank you for contributing to NewsSense! 🚀
