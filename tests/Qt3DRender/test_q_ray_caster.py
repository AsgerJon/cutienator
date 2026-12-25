"""
TestQRayCaster asks each function of QRayCaster what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QRayCaster
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQRayCaster(CharonTest):
  """The functions of QRayCaster."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRayCaster()
    self.other = QRayCaster()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRayCaster::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QRayCaster.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QRayCaster.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRayCaster.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRayCaster.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRayCaster::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QRayCaster::origin() const
    self.assertAnswer(one.origin(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.origin(), QVector3D(0.0, 0.0, 0.0))

  def test_direction(self) -> None:
    """What 'direction' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QRayCaster::direction() const
    self.assertAnswer(one.direction(), QVector3D(0.0, 0.0, 1.0))
    self.assertAnswer(other.direction(), QVector3D(0.0, 0.0, 1.0))

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QRayCaster::length() const
    self.assertAnswer(one.length(), 1.0)
    self.assertAnswer(other.length(), 1.0)

  def test_set_origin(self) -> None:
    """What 'setOrigin' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRayCaster::setOrigin(const QVector3D &origin)
    one.setOrigin(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.origin(), QVector3D(1.5, -2.0, 0.5))
    other.setOrigin(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.origin(), QVector3D(0.25, 3.0, 1.0))

  def test_set_direction(self) -> None:
    """What 'setDirection' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRayCaster::setDirection(const QVector3D &direction)
    one.setDirection(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.direction(), QVector3D(1.5, -2.0, 0.5))
    other.setDirection(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.direction(), QVector3D(0.25, 3.0, 1.0))

  def test_set_length(self) -> None:
    """What 'setLength' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRayCaster::setLength(float length)
    one.setLength(1.5)
    self.assertAnswer(one.length(), 1.5)
    other.setLength(0.25)
    self.assertAnswer(other.length(), 0.25)

  def test_made(self) -> None:
    """What a new QRayCaster answers."""
    #  Qt3DRender::QRayCaster::QRayCaster(QNode *parent)
    parent = QNode()
    made = QRayCaster(parent)
    parent2 = QNode()
    made = QRayCaster(parent2)
    made = QRayCaster()

  def test_trigger(self) -> None:
    """What 'trigger' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRayCaster::trigger()
    one.trigger()
    self.assertAnswer(one.isEnabled(), True)
    other.trigger()
    self.assertAnswer(other.isEnabled(), True)
    #  void Qt3DRender::QRayCaster::trigger(const QVector3D &origin, const
    #      QVector3D &direction, float length)
    one.trigger(QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0), 1.5)
    self.assertAnswer(one.origin(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.direction(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(one.length(), 1.5)
    other.trigger(QVector3D(0.25, 3.0, 1.0), QVector3D(4.0, 0.5, -1.5), 0.25)
    self.assertAnswer(other.origin(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.direction(), QVector3D(4.0, 0.5, -1.5))
    self.assertAnswer(other.length(), 0.25)

  def test_origin_changed(self) -> None:
    """What 'originChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRayCaster::originChanged(const QVector3D &origin)
    self.assertEmits(
        one.originChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.originChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_direction_changed(self) -> None:
    """What 'directionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRayCaster::directionChanged(const QVector3D
    #      &direction)
    self.assertEmits(
        one.directionChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.directionChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_length_changed(self) -> None:
    """What 'lengthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRayCaster::lengthChanged(float length)
    self.assertEmits(one.lengthChanged, (1.5,), (1.5,))
    self.assertEmits(other.lengthChanged, (0.25,), (0.25,))
