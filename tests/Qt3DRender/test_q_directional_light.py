"""
TestQDirectionalLight asks each function of QDirectionalLight what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QDirectionalLight
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQDirectionalLight(CharonTest):
  """The functions of QDirectionalLight."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDirectionalLight()
    self.other = QDirectionalLight()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QDirectionalLight::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QDirectionalLight.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDirectionalLight.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDirectionalLight.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDirectionalLight.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QDirectionalLight::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_world_direction(self) -> None:
    """What 'worldDirection' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QDirectionalLight::worldDirection() const
    self.assertAnswer(one.worldDirection(), QVector3D(0.0, -1.0, 0.0))
    self.assertAnswer(other.worldDirection(), QVector3D(0.0, -1.0, 0.0))

  def test_set_world_direction(self) -> None:
    """What 'setWorldDirection' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDirectionalLight::setWorldDirection(const QVector3D
    #      &worldDirection)
    one.setWorldDirection(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.worldDirection(), QVector3D(1.5, -2.0, 0.5))
    other.setWorldDirection(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.worldDirection(), QVector3D(0.25, 3.0, 1.0))

  def test_made(self) -> None:
    """What a new QDirectionalLight answers."""
    #  Qt3DRender::QDirectionalLight::QDirectionalLight(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QDirectionalLight(parent)
    parent2 = QNode()
    made = QDirectionalLight(parent2)
    made = QDirectionalLight()

  def test_world_direction_changed(self) -> None:
    """What 'worldDirectionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDirectionalLight::worldDirectionChanged(const
    #      QVector3D &worldDirection)
    self.assertEmits(
        one.worldDirectionChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.worldDirectionChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))
