"""
TestQPointSize asks each function of QPointSize what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QPointSize
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPointSize(CharonTest):
  """The functions of QPointSize."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPointSize()
    self.other = QPointSize()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QPointSize::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QPointSize.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPointSize.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPointSize.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPointSize.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QPointSize::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_size_mode(self) -> None:
    """What 'sizeMode' answers."""
    one, other = self.one, self.other
    #  SizeMode Qt3DRender::QPointSize::sizeMode() const
    self.assertAnswer(one.sizeMode(), QPointSize.SizeMode.Programmable)
    self.assertAnswer(other.sizeMode(), QPointSize.SizeMode.Programmable)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QPointSize::value() const
    self.assertAnswer(one.value(), 0.0)
    self.assertAnswer(other.value(), 0.0)

  def test_set_size_mode(self) -> None:
    """What 'setSizeMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointSize::setSizeMode(SizeMode sizeMode)
    one.setSizeMode(QPointSize.SizeMode.Programmable)
    other.setSizeMode(QPointSize.SizeMode.Programmable)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointSize::setValue(float value)
    one.setValue(1.5)
    self.assertAnswer(one.value(), 1.5)
    other.setValue(0.25)
    self.assertAnswer(other.value(), 0.25)

  def test_made(self) -> None:
    """What a new QPointSize answers."""
    #  Qt3DRender::QPointSize::QPointSize(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QPointSize(parent)
    parent2 = QNode()
    made = QPointSize(parent2)
    made = QPointSize()

  def test_size_mode_changed(self) -> None:
    """What 'sizeModeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointSize::sizeModeChanged(SizeMode sizeMode)
    self.assertEmits(
        one.sizeModeChanged,
        (QPointSize.SizeMode.Programmable,),
        (QPointSize.SizeMode.Programmable,))
    self.assertEmits(
        other.sizeModeChanged,
        (QPointSize.SizeMode.Programmable,),
        (QPointSize.SizeMode.Programmable,))

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointSize::valueChanged(float value)
    self.assertEmits(one.valueChanged, (1.5,), (1.5,))
    self.assertEmits(other.valueChanged, (0.25,), (0.25,))
