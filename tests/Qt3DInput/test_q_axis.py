"""
TestQAxis asks each function of QAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QAnalogAxisInput, QAxis
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAxis(CharonTest):
  """The functions of QAxis."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAxis()
    self.other = QAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(QAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(QAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_inputs(self) -> None:
    """What 'inputs' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractAxisInput *> Qt3DInput::QAxis::inputs() const
    self.assertEqual(len(one.inputs()), 0)
    self.assertEqual(len(other.inputs()), 0)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  float Qt3DInput::QAxis::value() const
    self.assertAnswer(one.value(), 0.0)
    self.assertAnswer(other.value(), 0.0)

  def test_made(self) -> None:
    """What a new QAxis answers."""
    #  Qt3DInput::QAxis::QAxis(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAxis(parent)
    parent2 = QNode()
    made = QAxis(parent2)
    made = QAxis()

  def test_add_input(self) -> None:
    """What 'addInput' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxis::addInput(QAbstractAxisInput *input)
    input = QAnalogAxisInput()
    one.addInput(input)
    self.assertEqual(len(one.inputs()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    input2 = QAnalogAxisInput()
    other.addInput(input2)
    self.assertEqual(len(other.inputs()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_input(self) -> None:
    """What 'removeInput' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxis::removeInput(QAbstractAxisInput *input)
    input = QAnalogAxisInput()
    one.removeInput(input)
    input2 = QAnalogAxisInput()
    other.removeInput(input2)

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxis::valueChanged(float value)
    self.assertEmits(one.valueChanged, (1.5,), (1.5,))
    self.assertEmits(other.valueChanged, (0.25,), (0.25,))
