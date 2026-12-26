"""
TestQ3DObject asks each function of Q3DObject what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDataVisualization import Q3DObject
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQ3DObject(CharonTest):
  """The functions of Q3DObject."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DObject()
    self.other = Q3DObject()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DObject::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DObject.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(Q3DObject.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DObject.tr('Hello World'), 'Hello World')
    self.assertAnswer(Q3DObject.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DObject::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QVector3D Q3DObject::position() const
    self.assertAnswer(one.position(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.0))

  def test_is_dirty(self) -> None:
    """What 'isDirty' answers."""
    one, other = self.one, self.other
    #  bool Q3DObject::isDirty() const
    self.assertAnswer(one.isDirty(), True)
    self.assertAnswer(other.isDirty(), True)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void Q3DObject::setPosition(const QVector3D &position)
    one.setPosition(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 0.5))
    other.setPosition(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 1.0))

  def test_set_dirty(self) -> None:
    """What 'setDirty' answers."""
    one, other = self.one, self.other
    #  void Q3DObject::setDirty(bool dirty)
    one.setDirty(True)
    other.setDirty(False)
    self.assertAnswer(other.isDirty(), False)

  def test_made(self) -> None:
    """What a new Q3DObject answers."""
    #  Q3DObject::Q3DObject(QObject *parent)
    parent = QObject()
    made = Q3DObject(parent)
    parent2 = QObject()
    made = Q3DObject(parent2)
    made = Q3DObject()

  def test_copy_values_from(self) -> None:
    """What 'copyValuesFrom' answers."""
    one, other = self.one, self.other
    #  void Q3DObject::copyValuesFrom(const Q3DObject &source)
    one.copyValuesFrom(other)
    other.copyValuesFrom(one)

  def test_parent_scene(self) -> None:
    """What 'parentScene' answers."""
    one, other = self.one, self.other
    #  Q3DScene *Q3DObject::parentScene()
    self.assertIsNone(one.parentScene())
    self.assertIsNone(other.parentScene())

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DObject::positionChanged(const QVector3D &position)
    self.assertEmits(
        one.positionChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.positionChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

class TestQ3DObjectOfQt(TestQ3DObject):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
