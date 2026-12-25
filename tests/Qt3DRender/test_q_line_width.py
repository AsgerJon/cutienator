"""
TestQLineWidth asks each function of QLineWidth what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QLineWidth
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQLineWidth(CharonTest):
  """The functions of QLineWidth."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLineWidth()
    self.other = QLineWidth()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QLineWidth::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QLineWidth.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLineWidth.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLineWidth.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLineWidth.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QLineWidth::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QLineWidth::value() const
    self.assertAnswer(one.value(), 1.0)
    self.assertAnswer(other.value(), 1.0)

  def test_smooth(self) -> None:
    """What 'smooth' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QLineWidth::smooth() const
    self.assertAnswer(one.smooth(), False)
    self.assertAnswer(other.smooth(), False)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLineWidth::setValue(float value)
    one.setValue(1.5)
    self.assertAnswer(one.value(), 1.5)
    other.setValue(0.25)
    self.assertAnswer(other.value(), 0.25)

  def test_set_smooth(self) -> None:
    """What 'setSmooth' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLineWidth::setSmooth(bool enabled)
    one.setSmooth(True)
    self.assertAnswer(one.smooth(), True)
    other.setSmooth(False)

  def test_made(self) -> None:
    """What a new QLineWidth answers."""
    #  Qt3DRender::QLineWidth::QLineWidth(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QLineWidth(parent)
    parent2 = QNode()
    made = QLineWidth(parent2)
    made = QLineWidth()

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLineWidth::valueChanged(float value)
    self.assertEmits(one.valueChanged, (1.5,), (1.5,))
    self.assertEmits(other.valueChanged, (0.25,), (0.25,))

  def test_smooth_changed(self) -> None:
    """What 'smoothChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLineWidth::smoothChanged(bool enabled)
    self.assertEmits(one.smoothChanged, (True,), (True,))
    self.assertEmits(other.smoothChanged, (False,), (False,))
