import json
import os
import sys

# Removed PyYAML import and related HAS_YAML flag as per instructions.
# The code will now only support JSON files.

class StyleGuide:
    """
    Represents a style guide loaded from a configuration file (JSON).

    The style guide defines rules for various stylistic elements, including:
    - Preferred spellings (e.g., "e-mail" vs. "email")
    - Capitalization rules (e.g., "GitHub" vs. "github")
    - Hyphenation preferences (e.g., "co-operate" vs. "cooperate")
    - Specific phrase usage or replacements (e.g., "in order to" vs. "to")
    - Prohibited words or phrases.

    The structure of the configuration file is expected to be a dictionary
    with top-level keys like 'spelling', 'capitalization', 'hyphenation',
    'phrases', and 'prohibited_words'.
    """

    def __init__(self, file_path: str):
        """
        Initializes the StyleGuide by loading rules from the specified file.

        Args:
            file_path: The path to the style guide configuration file (JSON).

        Raises:
            FileNotFoundError: If the specified file does not exist.
            ValueError: If the file format is unsupported or the content is invalid JSON.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Style guide file not found: {file_path}")
        if not os.path.isfile(file_path):
            raise ValueError(f"Path is not a file: {file_path}")

        self._rules = self._load_rules(file_path)

        # Initialize attributes for different rule categories, providing empty defaults
        # if a category is not present in the loaded file.
        self.spelling_rules: dict[str, str] = self._rules.get('spelling', {})
        self.capitalization_rules: dict[str, str] = self._rules.get('capitalization', {})
        self.hyphenation_rules: dict[str, str] = self._rules.get('hyphenation', {})
        self.phrase_rules: dict[str, str] = self._rules.get('phrases', {})
        # Prohibited words are stored as a set for efficient lookup
        self.prohibited_words: set[str] = set(self._rules.get('prohibited_words', []))

    def _load_rules(self, file_path: str) -> dict:
        """
        Loads rules from the specified file, supporting JSON format only.

        Args:
            file_path: The path to the style guide configuration file.

        Returns:
            A dictionary containing the parsed style guide rules.

        Raises:
            ValueError: If the file format is unsupported or the content is invalid.
        """
        _, ext = os.path.splitext(file_path)
        ext = ext.lower()

        if ext == '.json':
            return self._load_json(file_path)
        else:
            raise ValueError(f"Unsupported style guide file format: '{ext}'. "
                             "Only .json is supported.")

    def _load_json(self, file_path: str) -> dict:
        """
        Loads rules from a JSON file.

        Args:
            file_path: The path to the JSON style guide file.

        Returns:
            A dictionary containing the parsed rules.

        Raises:
            ValueError: If the JSON file content is malformed.
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if not content.strip(): # Handle empty or whitespace-only files
                    return {}
                return json.loads(content)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format in '{file_path}': {e}")
        except Exception as e:
            # Catch other potential issues during file read (e.g., permission errors)
            raise ValueError(f"Error loading JSON file '{file_path}': {e}")

    # Removed _load_yaml method entirely as PyYAML is no longer supported.

    def get_all_rules(self) -> dict:
        """
        Returns the raw dictionary of all loaded rules as they appeared in the file.
        """
        return self._rules

    def get_spelling_corrections(self) -> dict[str, str]:
        """
        Returns a dictionary of spelling corrections.
        Keys are incorrect spellings, values are preferred spellings.
        """
        return self.spelling_rules

    def get_capitalization_rules(self) -> dict[str, str]:
        """
        Returns a dictionary of capitalization rules.
        Keys are words in their common form, values are preferred capitalization.
        Example: {"github": "GitHub"}
        """
        return self.capitalization_rules

    def get_hyphenation_rules(self) -> dict[str, str]:
        """
        Returns a dictionary of hyphenation rules.
        Keys are incorrect hyphenations, values are preferred forms (e.g., with or without hyphen).
        """
        return self.hyphenation_rules

    def get_phrase_rules(self) -> dict[str, str]:
        """
        Returns a dictionary of phrase replacements.
        Keys are phrases to find, values are preferred replacements.
        """
        return self.phrase_rules

    def get_prohibited_words(self) -> set[str]:
        """
        Returns a set of words that are explicitly prohibited.
        """
        return self.prohibited_words

    def __repr__(self) -> str:
        """
        Provides a developer-friendly representation of the StyleGuide object.
        """
        # Summing lengths of iterable rule categories for a total count
        num_rules = (len(self.spelling_rules) +
                     len(self.capitalization_rules) +
                     len(self.hyphenation_rules) +
                     len(self.phrase_rules) +
                     len(self.prohibited_words))
        return (f"<StyleGuide: {num_rules} total rules (spelling={len(self.spelling_rules)}, "
                f"cap={len(self.capitalization_rules)}, hyphen={len(self.hyphenation_rules)}, "
                f"phrases={len(self.phrase_rules)}, prohibited={len(self.prohibited_words)})>")

    def __str__(self) -> str:
        """
        Provides a user-friendly string representation of the StyleGuide object.
        """
        return (f"StyleGuide loaded with {len(self.spelling_rules)} spelling rules, "
                f"{len(self.capitalization_rules)} capitalization rules, "
                f"{len(self.hyphenation_rules)} hyphenation rules, "
                f"{len(self.phrase_rules)} phrase rules, "
                f"and {len(self.prohibited_words)} prohibited words.")