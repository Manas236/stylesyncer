import json

def load_style_guide(filepath):
    """
    Loads a style guide from a file.
    Supports JSON format.

    Args:
        filepath (str): The path to the style guide file.

    Returns:
        dict: The loaded style guide configuration.

    Raises:
        FileNotFoundError: If the style guide file does not exist.
        ValueError: If the file format is unsupported or the content is invalid.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            if filepath.lower().endswith('.json'):
                return json.load(f)
            else:
                raise ValueError(f"Unsupported file format for style guide (only JSON is supported): {filepath}")
    except FileNotFoundError:
        raise FileNotFoundError(f"Style guide file not found at: {filepath}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Error decoding style guide file {filepath}: {e}")
    except Exception as e:
        raise ValueError(f"An unexpected error occurred while loading the style guide: {e}")

def save_style_guide(filepath, style_guide_data):
    """
    Saves a style guide dictionary to a file.
    Supports JSON format based on the file extension.

    Args:
        filepath (str): The path to save the style guide file.
        style_guide_data (dict): The style guide configuration to save.

    Raises:
        ValueError: If the file format is unsupported.
        IOError: If there's an error writing to the file.
    """
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            if filepath.lower().endswith('.json'):
                json.dump(style_guide_data, f, indent=4, ensure_ascii=False)
            else:
                raise ValueError(f"Unsupported file format for saving style guide (only JSON is supported): {filepath}")
    except IOError as e:
        raise IOError(f"Error writing style guide to file {filepath}: {e}")
    except Exception as e:
        raise ValueError(f"An unexpected error occurred while saving the style guide: {e}")

def handle_plain_text(filepath):
    """
    Reads content from a plain text file.

    Args:
        filepath (str): The path to the plain text file.

    Returns:
        str: The content of the file.

    Raises:
        FileNotFoundError: If the file does not exist.
        IOError: If there's an error reading the file.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found at: {filepath}")
    except IOError as e:
        raise IOError(f"Error reading file {filepath}: {e}")
    except Exception as e:
        raise IOError(f"An unexpected error occurred while reading plain text file: {e}")

def save_plain_text(filepath, content):
    """
    Writes content to a plain text file.

    Args:
        filepath (str): The path to the plain text file.
        content (str): The content to write.

    Raises:
        IOError: If there's an error writing to the file.
    """
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
    except IOError as e:
        raise IOError(f"Error writing to file {filepath}: {e}")
    except Exception as e:
        raise IOError(f"An unexpected error occurred while writing plain text file: {e}")

def handle_markdown(filepath):
    """
    Reads content from a Markdown file.
    Currently, this is the same as plain text handling, but could be extended
    to parse Markdown for specific structural elements if needed in the future.

    Args:
        filepath (str): The path to the Markdown file.

    Returns:
        str: The content of the file.

    Raises:
        FileNotFoundError: If the file does not exist.
        IOError: If there's an error reading the file.
    """
    # For now, Markdown is treated as plain text for content reading.
    # Future enhancements might involve specific Markdown parsing.
    return handle_plain_text(filepath)

def save_markdown(filepath, content):
    """
    Writes content to a Markdown file.
    Currently, this is the same as plain text handling.

    Args:
        filepath (str): The path to the Markdown file.
        content (str): The content to write.

    Raises:
        IOError: If there's an error writing to the file.
    """
    # For now, Markdown is treated as plain text for content writing.
    save_plain_text(filepath, content)

# Add more handlers as needed for other file formats (e.g., .rst, .html)

class UnsupportedFileTypeError(Exception):
    """Custom exception for unsupported file types."""
    pass

def get_file_handler(filepath):
    """
    Determines and returns the appropriate file reading and writing handlers
    based on the file extension.

    Args:
        filepath (str): The path to the file.

    Returns:
        tuple: A tuple containing (read_handler, write_handler).

    Raises:
        UnsupportedFileTypeError: If the file extension is not supported.
    """
    lower_filepath = filepath.lower()

    if lower_filepath.endswith(('.txt', '.md', '.markdown')):
        return handle_plain_text, save_plain_text
    elif lower_filepath.endswith('.json'):
        # Handlers for style guide files themselves (now only JSON)
        return load_style_guide, save_style_guide
    # Add more elif conditions for other file types
    # elif lower_filepath.endswith('.rst'):
    #     return handle_rst, save_rst
    # elif lower_filepath.endswith('.html'):
    #     return handle_html, save_html
    else:
        raise UnsupportedFileTypeError(f"Unsupported file type: {filepath}")