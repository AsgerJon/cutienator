"""
TestQAxisAccumulator asks each function of QAxisAccumulator what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QAxis, QAxisAccumulator
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAxisAccumulator(CharonTest):
  """The functions of QAxisAccumulator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAxisAccumulator()
    self.other = QAxisAccumulator()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QAxisAccumulator::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAxisAccumulator.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAxisAccumulator.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAxisAccumulator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAxisAccumulator.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QAxisAccumulator::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_axis(self) -> None:
    """What 'sourceAxis' answers."""
    one, other = self.one, self.other
    #  Qt3DInput::QAxis *Qt3DInput::QAxisAccumulator::sourceAxis() const
    self.assertIsNone(one.sourceAxis())
    self.assertIsNone(other.sourceAxis())

  def test_source_axis_type(self) -> None:
    """What 'sourceAxisType' answers."""
    one, other = self.one, self.other
    #  SourceAxisType Qt3DInput::QAxisAccumulator::sourceAxisType() const
    self.assertAnswer(
        one.sourceAxisType(), QAxisAccumulator.SourceAxisType.Velocity)
    self.assertAnswer(
        other.sourceAxisType(), QAxisAccumulator.SourceAxisType.Velocity)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  float Qt3DInput::QAxisAccumulator::value() const
    self.assertAnswer(one.value(), 0.0)
    self.assertAnswer(other.value(), 0.0)

  def test_velocity(self) -> None:
    """What 'velocity' answers."""
    one, other = self.one, self.other
    #  float Qt3DInput::QAxisAccumulator::velocity() const
    self.assertAnswer(one.velocity(), 0.0)
    self.assertAnswer(other.velocity(), 0.0)

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  float Qt3DInput::QAxisAccumulator::scale() const
    self.assertAnswer(one.scale(), 1.0)
    self.assertAnswer(other.scale(), 1.0)

  def test_set_source_axis(self) -> None:
    """What 'setSourceAxis' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisAccumulator::setSourceAxis(Qt3DInput::QAxis
    #      *sourceAxis)
    sourceAxis = QAxis()
    one.setSourceAxis(sourceAxis)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    sourceAxis2 = QAxis()
    other.setSourceAxis(sourceAxis2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_scale(self) -> None:
    """What 'setScale' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisAccumulator::setScale(float scale)
    one.setScale(1.5)
    self.assertAnswer(one.scale(), 1.5)
    other.setScale(0.25)
    self.assertAnswer(other.scale(), 0.25)

  def test_made(self) -> None:
    """What a new QAxisAccumulator answers."""
    #  Qt3DInput::QAxisAccumulator::QAxisAccumulator(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAxisAccumulator(parent)
    parent2 = QNode()
    made = QAxisAccumulator(parent2)
    made = QAxisAccumulator()

  def test_source_axis_changed(self) -> None:
    """What 'sourceAxisChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisAccumulator::sourceAxisChanged(Qt3DInput::QAxis
    #      *sourceAxis)
    sourceAxis = QAxis()
    self.assertEmits(one.sourceAxisChanged, (sourceAxis,), (sourceAxis,))
    sourceAxis2 = QAxis()
    self.assertEmits(other.sourceAxisChanged, (sourceAxis2,), (sourceAxis2,))

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisAccumulator::valueChanged(float value)
    self.assertEmits(one.valueChanged, (1.5,), (1.5,))
    self.assertEmits(other.valueChanged, (0.25,), (0.25,))

  def test_velocity_changed(self) -> None:
    """What 'velocityChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisAccumulator::velocityChanged(float value)
    self.assertEmits(one.velocityChanged, (1.5,), (1.5,))
    self.assertEmits(other.velocityChanged, (0.25,), (0.25,))

  def test_scale_changed(self) -> None:
    """What 'scaleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisAccumulator::scaleChanged(float scale)
    self.assertEmits(one.scaleChanged, (1.5,), (1.5,))
    self.assertEmits(other.scaleChanged, (0.25,), (0.25,))
