"""Regression test of the package dev_tooling, finding 97."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest

#  The tooling lives in 'bin' of the repository, beside 'src'.
BIN = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

import dev_tooling  # noqa: E402


class TestAll(unittest.TestCase):
  """Finding 97."""

  def test_every_class_is_in_all(self) -> None:
    """Each class the package brings in is named in '__all__', and
    'from dev_tooling import *' gives every one."""
    brought = {
        name for name, value in vars(dev_tooling).items()
        if isinstance(value, type) and not name.startswith('_')}
    self.assertEqual(brought - {*dev_tooling.__all__}, set())
    namespace = dict()
    exec('from dev_tooling import *', namespace)
    for name in ('Machine', 'FunctionPlan', 'ClassText',
                 'PackageGenerator'):
      self.assertIn(name, namespace)


if __name__ == '__main__':
  unittest.main()
