"""
Loads YAML configuration files.
"""

import yaml


def load_yaml(path):
    """
    Load YAML configuration.
    """
    with open(path, "r") as file:
        return yaml.safe_load(file)