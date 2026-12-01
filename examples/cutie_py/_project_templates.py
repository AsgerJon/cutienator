"""ProjectTemplates writes the first text of the files of the roles of a
project: its license, readme, guide for contributors and more."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import datetime
import getpass
import os
import re
import shutil
import subprocess
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict


class ProjectTemplates:
  """
  The first text of the file of a role of a project, see 'ProjectKind',
  filled in with the name of the project, its license and its holder:
  'writeText' gives it, 'makeFile' writes it where nothing is yet.

  The licenses are those of 'LICENSES', their texts in the folder
  'licenses' beside this file, by their names of SPDX; MIT and
  BSD-3-Clause name the year and the holder of the copyright. The
  environment of conda takes packages from conda-forge alone,
  'nodefaults' keeping Anaconda's channels out, which are free only for
  organizations of fewer than 200 people.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findHolder() -> str:
    """Gives who holds the copyright by default: the name git has for
    the user, else the user's name on this machine."""
    if shutil.which('git') is not None:
      try:
        done = subprocess.run(['git', 'config', '--get', 'user.name'],
                              capture_output=True, text=True, timeout=10)
        if done.returncode == 0 and done.stdout.strip():
          return done.stdout.strip()
      except (OSError, subprocess.TimeoutExpired):
        pass
    return getpass.getuser()

  @staticmethod
  def findSlug(name: str) -> str:
    """Gives a name of a project as a name of a package may be: lower
    case, words joined by '-'."""
    slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
    return slug or 'project'

  @classmethod
  def readLicense(cls, license: str, holder: str) -> str:
    """
    Gives the text of a license, by its name of SPDX, the year and the
    holder filled in where it names them.

    Raises
    ------

    KeyError
      CutiePy has no text of the license.
    """
    if license not in cls.LICENSES:
      raise KeyError("CutiePy has no text of the license '%s'; it has %s."
                     % (license, ', '.join(cls.LICENSES)))
    path = os.path.join(cls.LICENSE_FOLDER, license + '.txt')
    with open(path, encoding='utf-8') as file:
      text = file.read()
    year = str(datetime.date.today().year)
    return text.replace('{year}', year).replace('{holder}', holder)

  @classmethod
  def writeText(cls, key: str, name: str, license: str = 'MIT',
                holder: str = '') -> str:
    """
    Gives the first text of the file of a role, for a project of a name
    under a license.

    Raises
    ------

    KeyError
      There is no text for the role, as for a folder, or no text of the
      license.
    """
    holder = holder or cls.findHolder()
    slug = cls.findSlug(name)
    if key == 'license':
      return cls.readLicense(license, holder)
    if key == 'readme':
      return cls.README % {'name': name, 'license': license}
    if key == 'contributing':
      return cls.CONTRIBUTING % {'name': name}
    if key == 'gitignore':
      return cls.IGNORED
    if key == 'pyproject':
      return cls.PYPROJECT % {'slug': slug, 'license': license,
                              'holder': holder.replace('\\', '\\\\')
                              .replace('"', '\\"'),
                              'python': cls.findPythonFloor()}
    if key == 'condaEnvironment':
      return cls.ENVIRONMENT % {'slug': slug,
                                'python': '%d.%d' % sys.version_info[:2]}
    if key == 'pipRequirements':
      return cls.REQUIREMENTS
    raise KeyError("CutiePy has no first text for the role '%s'." % key)

  @staticmethod
  def findPythonFloor() -> str:
    """Gives the least version of Python a new project asks for: the
    one CutiePy runs on."""
    return '%d.%d' % sys.version_info[:2]

  @classmethod
  def makeFile(cls, path: str, key: str, name: str, license: str = 'MIT',
               holder: str = '') -> bool:
    """
    Writes the first text of a role's file at a path, where nothing is
    yet; tells whether it wrote. A folder of a role is made empty.

    Raises
    ------

    OSError
      It cannot be written.
    KeyError
      See 'writeText'.
    """
    if os.path.exists(path):
      return False
    if key in cls.FOLDERS:
      os.makedirs(path)
      return True
    text = cls.writeText(key, name, license, holder)
    folder = os.path.dirname(path)
    if folder:
      os.makedirs(folder, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as file:
      file.write(text)
    return True

  @classmethod
  def findLicenses(cls) -> Dict[str, str]:
    """Gives the licenses CutiePy has the text of, by their names of
    SPDX, each with words about it."""
    return dict(cls.LICENSES)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  LICENSE_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                'licenses')
  LICENSES = {
      'MIT': 'MIT: short; any use, the notice kept',
      'Apache-2.0': 'Apache 2.0: any use, the notice kept, a grant of '
                    'patents',
      'BSD-3-Clause': 'BSD 3-Clause: any use, the notice kept, no '
                      'endorsement by the name',
      'MPL-2.0': 'Mozilla 2.0: changed files stay open',
      'LGPL-3.0-only': 'LGPL 3.0: the library stays open, programs '
                       'using it need not',
      'GPL-3.0-only': 'GPL 3.0: all that is built on it stays open',
      'Unlicense': 'The Unlicense: given to the public domain',
  }
  #  The roles that are folders: made empty.
  FOLDERS = ('sources', 'tests')
  README = '''# %(name)s

What %(name)s is, in a sentence or two.

## Install

How to install it.

## Use

A first example.

## License

%(license)s; see LICENSE.
'''
  CONTRIBUTING = '''# Contributing to %(name)s

Thank you for helping.

- Report a problem as an issue: what you did, what you expected, and
  what happened instead.
- Offer a change as a pull request, one change each, with a test where
  it fits.
- Keep the style of the code around your change.
'''
  IGNORED = '''__pycache__/
*.py[cod]
.venv/
.conda/
build/
dist/
*.egg-info/
.pytest_cache/
'''
  PYPROJECT = '''[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "%(slug)s"
version = "0.1.0"
description = ""
readme = "README.md"
license = "%(license)s"
license-files = ["LICENSE"]
authors = [{ name = "%(holder)s" }]
requires-python = ">=%(python)s"
dependencies = []

[tool.setuptools.packages.find]
where = ["src"]
'''
  ENVIRONMENT = '''name: %(slug)s
channels:
  - conda-forge
  - nodefaults
dependencies:
  - python=%(python)s
  - pip
'''
  REQUIREMENTS = '''# The packages of pip the project needs, one a line, as
# requests>=2.31
'''

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
