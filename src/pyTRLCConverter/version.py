"""This module provides version and author information.

    Author: Andreas Merkle (andreas.merkle@newtec.de)
"""

# pyTRLCConverter - A tool to convert TRLC files to specific formats.
# Copyright (c) 2024 - 2026 NewTec GmbH
#
# This file is part of pyTRLCConverter program.
#
# The pyTRLCConverter program is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free Software Foundation,
# either version 3 of the License, or (at your option) any later version.
#
# The pyTRLCConverter program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License along with pyTRLCConverter.
# If not, see <https://www.gnu.org/licenses/>.

# Imports **********************************************************************
import importlib.metadata as meta
import os
import sys
import tomllib

# Variables ********************************************************************

__version__ = "???"
__author__ = "???"
__email__ = "???"
__repository__ = "???"
__license__ = "???"

# Classes **********************************************************************

# Functions ********************************************************************

def resource_path(relative_path):
    # lobster-trace: SwRequirements.sw_req_version
    """ Get the absolute path to the resource, works for dev and for PyInstaller """

    # Use getattr to avoid static analyzers complaining about sys._MEIPASS
    base_path = getattr(sys, "_MEIPASS", None)
    if base_path is None:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

def init_from_metadata():
    # lobster-trace: SwRequirements.sw_req_version
    """Initialize dunders from importlib.metadata
    Requires that the package was installed.

    Returns:
        list: Tool related information
    """

    my_metadata = meta.metadata('pyTRLCConverter')

    return \
        my_metadata.get('Version', '???'), \
        my_metadata.get('Author', '???'), \
        my_metadata.get('Author-email', '???'), \
        next((u.split(", ", 1)[1] for u in (my_metadata.get_all('Project-URL') or [])
              if u.startswith("repository,")), '???'), \
        my_metadata.get('License') or my_metadata.get('License-Expression', '???')

def init_from_toml():
    # lobster-trace: SwRequirements.sw_req_version
    """Initialize dunders from pypackage.toml file

    Tried if package wasn't installed.

    Returns:
        list: Tool related information
    """

    toml_file = resource_path("pyproject.toml")
    with open(toml_file, "rb") as file:
        data = tomllib.load(file)

    # Handle license as either a string or a dictionary
    license_field = data["project"]["license"]
    if isinstance(license_field, dict):
        license_text = license_field.get("text", "???")
    else:
        license_text = license_field

    return \
        data["project"]["version"], \
        data["project"]["authors"][0]["name"], \
        data["project"]["authors"][0]["email"], \
        data["project"]["urls"]["repository"], \
        license_text

# Main *************************************************************************

try:
    __version__, __author__, __email__, __repository__, __license__ = init_from_metadata()

except meta.PackageNotFoundError:
    __version__, __author__, __email__, __repository__, __license__ = init_from_toml()
