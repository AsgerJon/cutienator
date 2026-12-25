"""
InFolder is what tests that work on files are built on.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import tempfile

from worktoy.work_test import BaseTest


class InFolder(BaseTest):
  """A test that runs in an empty folder of its own, which is the current
  one while it runs and is removed after it."""

  def setUp(self) -> None:
    """Makes the folder and goes there."""
    held = tempfile.TemporaryDirectory()
    self.addCleanup(held.cleanup)
    self.addCleanup(os.chdir, os.getcwd())
    self.folder = os.path.realpath(held.name).replace(os.sep, '/')
    os.chdir(self.folder)

  @staticmethod
  def write(name: str, data: bytes = b'') -> None:
    """Writes a file by Python, and the folders before it."""
    before = os.path.dirname(name)
    if before:
      os.makedirs(before, exist_ok=True)
    with open(name, 'wb') as file:
      file.write(data)

  @staticmethod
  def read(name: str) -> bytes:
    """Gives what a file holds, read by Python."""
    with open(name, 'rb') as file:
      return file.read()
