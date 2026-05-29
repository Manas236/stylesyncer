import re
from typing import List, Dict, Any, Optional

# Mocking the StyleGuide class as it's not provided and only used for its attributes
class StyleGuide:
    def __init__(self):
        self.spelling_rules: Dict[str, List[str]] = {}
        self.capitalization_rules: Dict[str, str] = {}
        self.hyphenation_rules: Dict[str, List[str]] = {}
        self.phrase_rules: Dict[str, str] = {}

class Corrector:
    """
    Core component of StyleSyncer responsible for processing documents
    against a style guide and identifying/correcting stylistic inconsistencies.
    """

    def __init__(self, style_guide: StyleGuide):
        """
        Initializes the Corrector with a StyleGuide object.

        Args:
            style_guide: An instance of the StyleGuide class containing the
                         rules for stylistic consistency.
        """
        self.style_guide = style_guide

    def _read_file_lines(self, file_path: str) -> List[str]:
        """
        Reads a file and returns its content as a list of lines.
        This replaces the functionality of DocumentProcessor.get_lines().
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.readlines()
        except FileNotFoundError:
            print(f"Error: File not found at {file_path}")
            return []
        except Exception as e:
            print(f"Error reading file {file_path}: {e}")
            return []

    def analyze_document(self, file_path: str) -> List[Dict[str, Any]]:
        """
        Analyzes a given document file against the loaded style guide.

        Args:
            file_path: The path to the document file to be analyzed.

        Returns:
            A list of dictionaries, where each dictionary represents a
            stylistic inconsistency found. Each dictionary contains:
            - 'line_number': The line number where the inconsistency was found.
            - 'column_number': The column number where the inconsistency was found.
            - 'original_text': The text segment that deviates from the style guide.
            - 'corrected_text': The suggested corrected text.
            - 'rule_type': The type of stylistic rule violated (e.g., spelling, capitalization).
            - 'message': A descriptive message about the inconsistency.
        """
        lines = self._read_file_lines(file_path)
        inconsistencies = []

        for line_num, line in enumerate(lines, 1):
            # Check for spelling variations
            for preferred, variations in self.style_guide.spelling_rules.items():
                for variation in variations:
                    # Use regex to find whole words and case-insensitively
                    pattern = r'\b' + re.escape(variation) + r'\b'
                    for match in re.finditer(pattern, line, re.IGNORECASE):
                        inconsistencies.append({
                            'line_number': line_num,
                            'column_number': match.start() + 1,
                            'original_text': match.group(0),
                            'corrected_text': preferred,
                            'rule_type': 'spelling',
                            'message': f"Consider using '{preferred}' instead of '{match.group(0)}'."
                        })

            # Check for capitalization rules
            for rule_pattern, preferred_case in self.style_guide.capitalization_rules.items():
                pattern = r'\b' + rule_pattern + r'\b'
                for match in re.finditer(pattern, line):
                    # A more nuanced check would be needed to confirm actual capitalization violation
                    # For now, we'll flag based on presence if it's not already in the preferred case.
                    # This simplified approach assumes rule_pattern is the exact string to check against.
                    # A more robust system might check if match.group(0) != preferred_case, but that's
                    # complex with regex groups. For now, this flags potential issues.
                    if match.group(0) != preferred_case: # Direct case comparison
                        inconsistencies.append({
                            'line_number': line_num,
                            'column_number': match.start() + 1,
                            'original_text': match.group(0),
                            'corrected_text': preferred_case,
                            'rule_type': 'capitalization',
                            'message': f"Apply capitalization rule: '{preferred_case}'."
                        })

            # Check for hyphenation rules (simplified for now)
            # This would ideally involve more complex linguistic analysis or specific patterns.
            # For demonstration, we can look for common hyphenated words and suggest alternatives
            # if they exist in the style guide.
            for preferred_hyphenated, hyphenated_variations in self.style_guide.hyphenation_rules.items():
                for variation in hyphenated_variations:
                    pattern = r'\b' + re.escape(variation) + r'\b'
                    for match in re.finditer(pattern, line, re.IGNORECASE):
                        inconsistencies.append({
                            'line_number': line_num,
                            'column_number': match.start() + 1,
                            'original_text': match.group(0),
                            'corrected_text': preferred_hyphenated,
                            'rule_type': 'hyphenation',
                            'message': f"Hyphenation preference: use '{preferred_hyphenated}' instead of '{match.group(0)}'."
                        })

            # Check for specific phrase usage
            for phrase, replacement in self.style_guide.phrase_rules.items():
                # Use word boundaries to avoid partial matches within words
                pattern = r'\b' + re.escape(phrase) + r'\b'
                for match in re.finditer(pattern, line):
                    inconsistencies.append({
                        'line_number': line_num,
                        'column_number': match.start() + 1,
                        'original_text': match.group(0),
                        'corrected_text': replacement,
                        'rule_type': 'phrase',
                        'message': f"Consider using '{replacement}' instead of '{match.group(0)}'."
                    })

        # Sort inconsistencies by line and column for better readability
        inconsistencies.sort(key=lambda x: (x['line_number'], x['column_number']))
        return inconsistencies

    def apply_corrections(self, file_path: str, inconsistencies: List[Dict[str, Any]]) -> str:
        """
        Applies suggested corrections to the document content.

        Args:
            file_path: The path to the original document file.
            inconsistencies: A list of inconsistencies as returned by analyze_document.

        Returns:
            The modified content of the document as a string.
        """
        lines = self._read_file_lines(file_path)
        # Create a mutable list of lines for modification
        modified_lines = list(lines)
        
        # Reverse sort inconsistencies to avoid index issues when modifying lines
        inconsistencies.sort(key=lambda x: (x['line_number'], x['column_number']), reverse=True)

        for inconsistency in inconsistencies:
            line_num = inconsistency['line_number']
            col_num = inconsistency['column_number']
            original_text = inconsistency['original_text']
            corrected_text = inconsistency['corrected_text']

            # Adjust line index for 0-based indexing
            line_index = line_num - 1
            
            # Ensure line_index is valid
            if not (0 <= line_index < len(modified_lines)):
                print(f"Warning: Invalid line number {line_num} for modification. Skipping.")
                continue

            current_line = modified_lines[line_index]
            
            # Find all occurrences of original_text in the line
            occurrences = []
            for match in re.finditer(re.escape(original_text), current_line):
                occurrences.append((match.start(), match.end()))
            
            # Find the occurrence that matches the column number
            target_occurrence_index = -1
            for i, (start, end) in enumerate(occurrences):
                if start == col_num - 1:
                    target_occurrence_index = i
                    break
            
            if target_occurrence_index != -1:
                start_idx = col_num - 1
                end_idx = start_idx + len(original_text)
                modified_lines[line_index] = current_line[:start_idx] + corrected_text + current_line[end_idx:]
            else:
                # This case should ideally not happen if inconsistencies are generated correctly
                # but it's good for debugging.
                print(f"Warning: Could not precisely locate inconsistency at line {line_num}, column {col_num} for text '{original_text}'.")

        return "".join(modified_lines) # Use "".join to keep original line endings