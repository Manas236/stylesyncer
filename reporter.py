import re
from typing import Dict, List, Any

class StyleReporter:
    """
    A class to report stylistic inconsistencies in text based on a defined style guide.
    """

    def __init__(self, style_guide: Dict[str, Dict[str, List[str]]]):
        """
        Initializes the StyleReporter with a style guide.

        Args:
            style_guide (Dict[str, Dict[str, List[str]]]): A dictionary representing the style guide.
                Expected format:
                {
                    "spellings": {
                        "preferred_spelling": ["alternative1", "alternative2"],
                        ...
                    },
                    "capitalization": {
                        "correct_case": ["incorrect_case1", "incorrect_case2"],
                        ...
                    },
                    "hyphenation": {
                        "correct_hyphenation": ["incorrect_hyphenation1", "incorrect_hyphenation2"],
                        ...
                    },
                    "phrases": {
                        "correct_phrase": ["incorrect_phrase1", "incorrect_phrase2"],
                        ...
                    }
                }
        """
        self.style_guide = style_guide
        self.deviations = []

    def _find_deviations(self, text: str, rule_type: str, rule_map: Dict[str, List[str]]):
        """
        Finds deviations for a given rule type and rule map.

        Args:
            text (str): The text to scan.
            rule_type (str): The type of rule being checked (e.g., "spellings", "capitalization").
            rule_map (Dict[str, List[str]]): The specific rules for the current rule type.
        """
        for preferred, alternatives in rule_map.items():
            # Check for alternatives that deviate from the preferred form
            for alternative in alternatives:
                # Use word boundaries to avoid partial matches within words
                pattern = r'\b' + re.escape(alternative) + r'\b'
                for match in re.finditer(pattern, text, re.IGNORECASE):
                    self.deviations.append({
                        "type": rule_type,
                        "location": (match.start(), match.end()),
                        "found": match.group(0),
                        "expected": preferred,
                        "message": f"Found '{match.group(0)}' instead of '{preferred}' for {rule_type}.",
                        "rule_specific_data": {"alternative": alternative, "preferred": preferred}
                    })

            # Also check for the preferred term if it's not present and alternatives are
            # This is a more complex check and might involve NLP for context.
            # For simplicity, we'll focus on finding the incorrect alternatives first.
            # A basic approach is to ensure the preferred term exists if any alternative is found,
            # but this can lead to false positives if the preferred term is not expected in all contexts.
            # A more robust implementation would check if the preferred term is *absent* when alternatives are present.
            # For this initial version, we'll rely on finding the incorrect alternatives.

    def scan_text(self, text: str):
        """
        Scans the given text for stylistic inconsistencies based on the style guide.

        Args:
            text (str): The text content to scan.
        """
        self.deviations = []  # Reset deviations for each new scan

        if "spellings" in self.style_guide:
            self._find_deviations(text, "spellings", self.style_guide["spellings"])

        if "capitalization" in self.style_guide:
            self._find_deviations(text, "capitalization", self.style_guide["capitalization"])

        if "hyphenation" in self.style_guide:
            self._find_deviations(text, "hyphenation", self.style_guide["hyphenation"])

        if "phrases" in self.style_guide:
            # Phrase matching requires careful handling to avoid substrings and ensure
            # that the entire phrase is matched.
            rule_map = self.style_guide["phrases"]
            for correct_phrase, incorrect_phrases in rule_map.items():
                for incorrect_phrase in incorrect_phrases:
                    pattern = r'\b' + re.escape(incorrect_phrase) + r'\b'
                    for match in re.finditer(pattern, text, re.IGNORECASE):
                        self.deviations.append({
                            "type": "phrases",
                            "location": (match.start(), match.end()),
                            "found": match.group(0),
                            "expected": correct_phrase,
                            "message": f"Found phrase '{match.group(0)}' instead of '{correct_phrase}'.",
                            "rule_specific_data": {"incorrect_phrase": incorrect_phrase, "correct_phrase": correct_phrase}
                        })

    def get_deviations(self) -> List[Dict[str, Any]]:
        """
        Returns a list of all detected stylistic deviations.

        Returns:
            List[Dict[str, Any]]: A list of dictionaries, where each dictionary
                                  represents a deviation with details like type,
                                  location, found text, and expected text.
        """
        return self.deviations

    def report(self, text_content: str, context_lines: int = 1) -> str:
        """
        Generates a human-readable report of stylistic deviations.

        Args:
            text_content (str): The original text content being reported on.
            context_lines (int): The number of lines of context to show around each deviation.

        Returns:
            str: A formatted string report of the deviations.
        """
        self.scan_text(text_content)
        report_lines = []

        if not self.deviations:
            return "No stylistic deviations found."

        report_lines.append(f"Found {len(self.deviations)} stylistic deviation(s):\n")

        # Sort deviations by their location in the text
        sorted_deviations = sorted(self.deviations, key=lambda x: x['location'][0])

        for deviation in sorted_deviations:
            report_lines.append(f"- Type: {deviation['type'].capitalize()}")
            report_lines.append(f"  Found: '{deviation['found']}'")
            report_lines.append(f"  Expected: '{deviation['expected']}'")
            report_lines.append(f"  Message: {deviation['message']}")

            # Add context around the deviation
            start_index, end_index = deviation['location']
            lines = text_content.splitlines()
            
            # Determine line number (1-based index)
            current_pos = 0
            line_num = 1
            for i, line in enumerate(lines):
                if current_pos <= start_index < current_pos + len(line) + 1: # +1 for newline
                    line_num = i + 1
                    break
                current_pos += len(line) + 1

            start_line_idx = max(0, line_num - 1 - context_lines)
            end_line_idx = min(len(lines), line_num + context_lines)

            report_lines.append(f"  Context (Line {line_num}):")
            for i in range(start_line_idx, end_line_idx):
                current_line = lines[i]
                line_display = f"{i + 1: >4} | {current_line}"
                if i == line_num - 1:  # The line with the deviation
                    # Highlight the deviation within the line
                    offset_in_line = start_index - (current_pos - len(current_line) - 1)
                    highlighted_line = (
                        current_line[:offset_in_line] +
                        "***" + current_line[offset_in_line:offset_in_line + len(deviation['found'])] + "***" +
                        current_line[offset_in_line + len(deviation['found']):]
                    )
                    line_display = f"{i + 1: >4} | {highlighted_line}"
                report_lines.append(line_display)
            report_lines.append("-" * 20) # Separator for each deviation

        return "\n".join(report_lines)