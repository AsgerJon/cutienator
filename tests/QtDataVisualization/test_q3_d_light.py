"""
TestQ3DLight asks each function of Q3DLight what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDataVisualization import Q3DLight
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQ3DLight(CharonTest):
  """The functions of Q3DLight."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DLight()
    self.other = Q3DLight()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DLight::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DLight.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(Q3DLight.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DLight.tr('Hello World'), 'Hello World')
    self.assertAnswer(Q3DLight.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DLight::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_set_auto_position(self) -> None:
    """What 'setAutoPosition' answers."""
    one, other = self.one, self.other
    #  void Q3DLight::setAutoPosition(bool enabled)
    one.setAutoPosition(True)
    other.setAutoPosition(False)

  def test_made(self) -> None:
    """What a new Q3DLight answers."""
    #  Q3DLight::Q3DLight(QObject *parent)
    parent = QObject()
    made = Q3DLight(parent)
    parent2 = QObject()
    made = Q3DLight(parent2)
    made = Q3DLight()

  def test_is_auto_position(self) -> None:
    """What 'isAutoPosition' answers."""
    one, other = self.one, self.other
    #  bool Q3DLight::isAutoPosition()
    self.assertAnswer(one.isAutoPosition(), False)
    self.assertAnswer(other.isAutoPosition(), False)

  def test_auto_position_changed(self) -> None:
    """What 'autoPositionChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DLight::autoPositionChanged(bool autoPosition)
    self.assertEmits(one.autoPositionChanged, (True,), (True,))
    self.assertEmits(other.autoPositionChanged, (False,), (False,))
