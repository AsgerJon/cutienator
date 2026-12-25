"""
TestQDepthRange asks each function of QDepthRange what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QDepthRange
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQDepthRange(CharonTest):
  """The functions of QDepthRange."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDepthRange()
    self.other = QDepthRange()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QDepthRange::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QDepthRange.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QDepthRange.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDepthRange.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDepthRange.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QDepthRange::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_near_value(self) -> None:
    """What 'nearValue' answers."""
    one, other = self.one, self.other
    #  double Qt3DRender::QDepthRange::nearValue() const
    self.assertAnswer(one.nearValue(), 0.0)
    self.assertAnswer(other.nearValue(), 0.0)

  def test_far_value(self) -> None:
    """What 'farValue' answers."""
    one, other = self.one, self.other
    #  double Qt3DRender::QDepthRange::farValue() const
    self.assertAnswer(one.farValue(), 1.0)
    self.assertAnswer(other.farValue(), 1.0)

  def test_set_near_value(self) -> None:
    """What 'setNearValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDepthRange::setNearValue(double value)
    one.setNearValue(1.5)
    self.assertAnswer(one.nearValue(), 1.5)
    other.setNearValue(0.25)
    self.assertAnswer(other.nearValue(), 0.25)

  def test_set_far_value(self) -> None:
    """What 'setFarValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDepthRange::setFarValue(double value)
    one.setFarValue(1.5)
    self.assertAnswer(one.farValue(), 1.5)
    other.setFarValue(0.25)
    self.assertAnswer(other.farValue(), 0.25)

  def test_made(self) -> None:
    """What a new QDepthRange answers."""
    #  Qt3DRender::QDepthRange::QDepthRange(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QDepthRange(parent)
    parent2 = QNode()
    made = QDepthRange(parent2)
    made = QDepthRange()

  def test_near_value_changed(self) -> None:
    """What 'nearValueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDepthRange::nearValueChanged(double nearValue)
    self.assertEmits(one.nearValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.nearValueChanged, (0.25,), (0.25,))

  def test_far_value_changed(self) -> None:
    """What 'farValueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDepthRange::farValueChanged(double farValue)
    self.assertEmits(one.farValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.farValueChanged, (0.25,), (0.25,))
