"""
TestQFrontFace asks each function of QFrontFace what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QFrontFace
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQFrontFace(CharonTest):
  """The functions of QFrontFace."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFrontFace()
    self.other = QFrontFace()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QFrontFace::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QFrontFace.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QFrontFace.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFrontFace.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QFrontFace.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QFrontFace::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_direction(self) -> None:
    """What 'direction' answers."""
    one, other = self.one, self.other
    #  WindingDirection Qt3DRender::QFrontFace::direction() const
    self.assertAnswer(one.direction(), QFrontFace.WindingDirection.ClockWise)
    self.assertAnswer(
        other.direction(), QFrontFace.WindingDirection.ClockWise)

  def test_set_direction(self) -> None:
    """What 'setDirection' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QFrontFace::setDirection(WindingDirection direction)
    one.setDirection(QFrontFace.WindingDirection.ClockWise)
    other.setDirection(QFrontFace.WindingDirection.CounterClockWise)
    self.assertAnswer(
        other.direction(), QFrontFace.WindingDirection.CounterClockWise)

  def test_made(self) -> None:
    """What a new QFrontFace answers."""
    #  Qt3DRender::QFrontFace::QFrontFace(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QFrontFace(parent)
    parent2 = QNode()
    made = QFrontFace(parent2)
    made = QFrontFace()

  def test_direction_changed(self) -> None:
    """What 'directionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QFrontFace::directionChanged(WindingDirection
    #      direction)
    self.assertEmits(
        one.directionChanged,
        (QFrontFace.WindingDirection.ClockWise,),
        (QFrontFace.WindingDirection.ClockWise,))
    self.assertEmits(
        other.directionChanged,
        (QFrontFace.WindingDirection.CounterClockWise,),
        (QFrontFace.WindingDirection.CounterClockWise,))
