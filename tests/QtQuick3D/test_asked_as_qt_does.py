"""
TestAskedAsQtDoes tells an object of a scene in space that something of it
changed, as Qt does: Python asks C++, and C++ asks the class of the program.
By hand: Charon has none, and no such change.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any
from unittest import SkipTest

from cutienator.QtGui import QGuiApplication
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written

if 'QtQuick3D' not in Rituals.getInstalledParts():
  raise SkipTest('QtQuick3D is not installed here')

from cutienator.QtQuick3D import QQuick3D, QQuick3DGeometry, QQuick3DObject

CHANGE, VALUE = QQuick3DObject.ItemChange, QQuick3DObject.ItemChangeData


class TestAskedAsQtDoes(AskedThroughCpp):
  """QQuick3DObject and QQuick3D."""

  @classmethod
  def setUpClass(cls) -> None:
    """An object of a scene needs an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_changed(self) -> None:
    """What changed, and what to."""
    other = QQuick3DGeometry()
    seen = []

    def note(change: Any, value: Any) -> None:
      """Reads the value while it is there."""
      seen.append((change, getattr(value, name)))

    one = written(QQuick3DObject, itemChange=note)()
    for change, value, name, wanted in (
        (CHANGE.ItemRotationHasChanged, VALUE(.25), 'realValue', .25),
        (CHANGE.ItemVisibleHasChanged, VALUE(True), 'boolValue', True),
        (CHANGE.ItemChildAddedChange, VALUE(other), 'item', other)):
      with self.subTest(change=change):
        del seen[:]
        with asQts(one):
          QQuick3DObject.itemChange(one, change, value)
        self.assertEqual(seen, [(change, wanted)])

  def test_of_nothing(self) -> None:
    """A class of one static function may be made and copied all the same."""
    one = QQuick3D()
    other = QQuick3D(one)
    self.assertNotEqual(
        one.uglySide.getAddress(), other.uglySide.getAddress())
    self.assertEqual(other.idealSurfaceFormat(4).samples(),
                     QQuick3D.idealSurfaceFormat(4).samples())
