# Contributing to the Harmonic Text Mapping System

We welcome contributions from developers, linguists, and spiritual practitioners. By contributing, you help expand the coherence and impact of this system.

## How to Contribute

### 1. Fork the Repository
Click the "Fork" button at the top right of the GitHub page to create your own copy of the repository.

### 2. Clone Your Fork
```bash
git clone https://github.com/your-username/harmonic-text-mapping-system.git
cd harmonic-text-mapping-system
```

### 3. Create a New Branch
```bash
git checkout -b feature/your-feature-name
```

Use descriptive branch names:
- `feature/add-new-language-map` — For new features
- `bugfix/coherence-score-calc` — For bug fixes
- `docs/improve-readme` — For documentation

### 4. Make Your Changes

Possible contribution areas:
- ✨ Improve existing code
- 🌍 Add new language mappings
- 🔬 Enhance the coherence algorithm
- 🎨 Improve the Streamlit UI/UX
- 📚 Enhance documentation
- 🧪 Add test cases
- 💡 Suggest and implement new features

### 5. Test Your Changes
Ensure your modifications work correctly:

```bash
# Run the core module tests
python harmonic_text_mapping.py

# Test the Streamlit app locally
streamlit run app.py
```

### 6. Commit Your Changes
Write clear, concise commit messages:

```bash
git add .
git commit -m "feat: added new language map for Spanish"
```

Commit message format:
- `feat:` — New feature
- `fix:` — Bug fix
- `docs:` — Documentation
- `refactor:` — Code refactoring
- `test:` — Adding tests

### 7. Push to Your Fork
```bash
git push origin feature/your-feature-name
```

### 8. Create a Pull Request
1. Go to your forked repository on GitHub
2. Click "New Pull Request"
3. Select your feature branch
4. Provide a clear description of your changes
5. Submit the PR

## Contribution Guidelines

### Code Style
- Follow **PEP 8** guidelines for Python code
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and modular

### Documentation
- Update `README.md` if you add new features
- Add docstrings to new functions
- Update `CONTRIBUTING.md` if needed
- Provide examples for new functionality

### Testing
- Test your changes thoroughly before submitting
- Test with multiple languages (English, Hebrew, Chinese, etc.)
- Verify the Streamlit UI works correctly
- Handle edge cases (empty text, special characters, etc.)

### Harmonic Alignment
- Ensure contributions align with the core principles:
  - **Coherence** — Code should be clear and harmonious
  - **Symbolic Resonance** — Features should promote conscious communication
  - **Balance** — Solutions should be balanced and ethical
  - **Service** — Contributions should serve the community

## Code of Conduct

Please adhere to these principles:

- 🤝 **Respectful Communication** — Treat all contributors with respect
- 🎯 **Constructive Feedback** — Provide helpful, actionable suggestions
- 🌍 **Inclusive Spirit** — Welcome diverse perspectives and backgrounds
- 💡 **Collaborative Mindset** — Work together toward shared goals
- 🔐 **Ethical Development** — Prioritize ethics and transparency

## Adding a New Language Mapping

To add support for a new language:

1. **Edit `harmonic_text_mapping.py`**:
   ```python
   'es': {  # Spanish
       'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6,
       'g': 7, 'h': 8, 'i': 9, 'j': 1, 'k': 2, 'l': 3,
       'm': 4, 'n': 5, 'ñ': 6, 'o': 7, 'p': 8, 'q': 9,
       'r': 1, 's': 2, 't': 3, 'u': 4, 'v': 5, 'w': 6,
       'x': 7, 'y': 8, 'z': 9
   }
   ```

2. **Test with examples** in multiple languages
3. **Document** your additions in commit messages
4. **Submit a PR** with your changes

## Questions or Ideas?

Feel free to:
- Open an **Issue** for bugs or feature requests
- Start a **Discussion** for ideas and feedback
- Email: **corexpression11@gmail.com**

## Thank You!

Thank you for contributing to the Harmonic Text Mapping System! Together, we're building a more coherent, conscious future. ✨

---

*"In harmony, we find clarity. In clarity, we find consciousness. In consciousness, we find community."*