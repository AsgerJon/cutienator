"""
TestNobodyIsTold sets parts of a scene of Qt 3D to None and hears what the
signals say. What draws has a stand-in of cutienator there, as Qt reads the
part without a look, and a program is never told of it (the ledger's P333).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from worktoy.work_test import BaseTest

from cutienator.Qt3DCore import QArmature, QAttribute, QBuffer, QGeometry
from cutienator.Qt3DCore import QGeometryView, QJoint, QSkeleton
from cutienator.Qt3DRender import QRenderSettings, QRenderTargetOutput
from cutienator.Qt3DRender import QTexture2D, QViewport
from cutienator.QtGui import QGuiApplication

PLACES = (
    (QArmature, 'skeleton', QSkeleton), (QSkeleton, 'rootJoint', QJoint),
    (QAttribute, 'buffer', QBuffer), (QGeometryView, 'geometry', QGeometry),
    (QRenderSettings, 'activeFrameGraph', QViewport),
    (QRenderTargetOutput, 'texture', QTexture2D))


class TestNobodyIsTold(BaseTest):
  """The six signals that told of an object nobody had made."""

  @classmethod
  def setUpClass(cls) -> None:
    """A texture needs an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_what_is_heard(self) -> None:
    """One call for each change, with what the program set."""
    for owner, name, part in PLACES:
      with self.subTest(owner=owner.__name__, name=name):
        one, mine, other = owner(), part(), part()
        heard = []  # type: List[Any]
        signal = getattr(one, '%sChanged' % name)
        signal.connect(lambda given, heard=heard: heard.append(given))
        for value, wanted in (
            (None, []), (mine, [mine]), (mine, []), (other, [other]),
            (None, [None]), (None, []), (mine, [mine])):
          del heard[:]
          getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(value)
          self.assertEqual(len(heard), len(wanted), repr((value, heard)))
          for given, each in zip(heard, wanted):
            self.assertIs(given, each)
          self.assertIs(getattr(one, name)(), value)

  def test_emitted_by_the_program(self) -> None:
    """A signal the program emits itself changes nothing."""
    for owner, name, part in PLACES:
      with self.subTest(owner=owner.__name__, name=name):
        one, mine, other = owner(), part(), part()
        heard = []  # type: List[Any]
        put = getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))
        signal = getattr(one, '%sChanged' % name)
        signal.connect(lambda given, heard=heard: heard.append(given))
        for held in (None, mine):
          put(held)
          for said in (other, None):
            del heard[:]
            signal.emit(said)
            self.assertEqual(len(heard), 1)
            self.assertIs(heard[0], said)
            self.assertIs(getattr(one, name)(), held)
