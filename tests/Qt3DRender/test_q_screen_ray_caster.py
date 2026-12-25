"""
TestQScreenRayCaster asks each function of QScreenRayCaster what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QScreenRayCaster
from cutienator.QtCore import QPoint
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQScreenRayCaster(CharonTest):
  """The functions of QScreenRayCaster."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScreenRayCaster()
    self.other = QScreenRayCaster()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QScreenRayCaster::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QScreenRayCaster.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QScreenRayCaster.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScreenRayCaster.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScreenRayCaster.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QScreenRayCaster::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPoint Qt3DRender::QScreenRayCaster::position() const
    self.assertAnswer(one.position(), QPoint(0, 0))
    self.assertAnswer(other.position(), QPoint(0, 0))

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScreenRayCaster::setPosition(const QPoint &position)
    one.setPosition(QPoint(3, -4))
    self.assertAnswer(one.position(), QPoint(3, -4))
    other.setPosition(QPoint(-7, 5))
    self.assertAnswer(other.position(), QPoint(-7, 5))

  def test_made(self) -> None:
    """What a new QScreenRayCaster answers."""
    #  Qt3DRender::QScreenRayCaster::QScreenRayCaster(QNode *parent)
    parent = QNode()
    made = QScreenRayCaster(parent)
    parent2 = QNode()
    made = QScreenRayCaster(parent2)
    made = QScreenRayCaster()

  def test_trigger(self) -> None:
    """What 'trigger' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScreenRayCaster::trigger()
    one.trigger()
    self.assertAnswer(one.isEnabled(), True)
    other.trigger()
    self.assertAnswer(other.isEnabled(), True)
    #  void Qt3DRender::QScreenRayCaster::trigger(const QPoint &position)
    one.trigger(QPoint(3, -4))
    self.assertAnswer(one.position(), QPoint(3, -4))
    other.trigger(QPoint(-7, 5))
    self.assertAnswer(other.position(), QPoint(-7, 5))

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScreenRayCaster::positionChanged(const QPoint
    #      &position)
    self.assertEmits(one.positionChanged, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(
        other.positionChanged, (QPoint(-7, 5),), (QPoint(-7, 5),))
