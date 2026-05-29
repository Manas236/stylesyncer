# StyleSyncer

A command-line Python utility designed to enforce stylistic consistency across text documents. Users define a 'style guide' using a simple flat file (e.g., JSON or YAML), specifying preferred spellings (e.g., "e-mail" vs. "email"), capitalization rules (e.g., "GitHub" vs. "github"), hyphenation preferences, and specific phrase usage. StyleSyncer then scans target text files (e.g., plain text, Markdown files) and reports all deviations from the defined style guide. It can highlight exact locations of inconsistencies, and optionally suggest or even automatically apply basic corrections, making it an invaluable tool for authors, technical writers, or teams needing to maintain a consistent brand voice and professional documentation, ensuring uniformity and reducing manual proofreading efforts.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd stylesyncer
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start StyleSyncer.

## Project Structure

```
├── cli.py
├── style_guide.py
├── document_processor.py
├── reporter.py
├── corrector.py
├── config_loader.py
├── guide_validator.py
├── format_handlers.py
├── requirements.txt
└── README.md
```

## Modules

- **cli**: Core module for cli functionality.
- **core**: Core module for core functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
