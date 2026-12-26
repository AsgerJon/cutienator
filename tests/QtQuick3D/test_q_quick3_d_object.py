"""
TestQQuick3DObject asks each function of QQuick3DObject what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick3D import QQuick3DObject

from tests.charon_test import CharonTest


class TestQQuick3DObject(CharonTest):
  """The functions of QQuick3DObject."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuick3DObject()
    self.other = QQuick3DObject()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuick3DObject::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQuick3DObject.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQuick3DObject.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQuick3DObject.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuick3DObject.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQuick3DObject::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  QString QQuick3DObject::state() const
    self.assertAnswer(one.state(), '')
    self.assertAnswer(other.state(), '')

  def test_child_items(self) -> None:
    """What 'childItems' answers."""
    one, other = self.one, self.other
    #  QList<QQuick3DObject *> QQuick3DObject::childItems() const
    self.assertEqual(len(one.childItems()), 0)
    self.assertEqual(len(other.childItems()), 0)

  def test_parent_item(self) -> None:
    """What 'parentItem' answers."""
    one, other = self.one, self.other
    #  QQuick3DObject *QQuick3DObject::parentItem() const
    self.assertIsNone(one.parentItem())
    self.assertIsNone(other.parentItem())

  def test_is_component_complete(self) -> None:
    """What 'isComponentComplete' answers."""
    one, other = self.one, self.other
    #  bool QQuick3DObject::isComponentComplete() const
    self.assertAnswer(one.isComponentComplete(), True)
    self.assertAnswer(other.isComponentComplete(), True)

  def test_set_state(self) -> None:
    """What 'setState' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::setState(const QString &state)
    one.setState('Hello World')
    self.assertAnswer(one.state(), 'Hello World')
    other.setState('abcdefgh')
    self.assertAnswer(other.state(), 'abcdefgh')

  def test_set_parent_item(self) -> None:
    """What 'setParentItem' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::setParentItem(QQuick3DObject *parentItem)
    parentItem = QQuick3DObject()
    one.setParentItem(parentItem)
    parentItem2 = QQuick3DObject()
    other.setParentItem(parentItem2)

  def test_made(self) -> None:
    """What a new QQuick3DObject answers."""
    #  QQuick3DObject::QQuick3DObject(QQuick3DObject *parent)
    parent = QQuick3DObject()
    made = QQuick3DObject(parent)
    parent2 = QQuick3DObject()
    made = QQuick3DObject(parent2)
    made = QQuick3DObject()

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::update()
    one.update()
    other.update()

  def test_parent_changed(self) -> None:
    """What 'parentChanged' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::parentChanged()
    self.assertEmits(one.parentChanged, (), ())
    self.assertEmits(other.parentChanged, (), ())

  def test_children_changed(self) -> None:
    """What 'childrenChanged' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::childrenChanged()
    self.assertEmits(one.childrenChanged, (), ())
    self.assertEmits(other.childrenChanged, (), ())

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::stateChanged()
    self.assertEmits(one.stateChanged, (), ())
    self.assertEmits(other.stateChanged, (), ())

  def test_mark_all_dirty(self) -> None:
    """What 'markAllDirty' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::markAllDirty()
    one.markAllDirty()
    other.markAllDirty()

  def test_class_begin(self) -> None:
    """What 'classBegin' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::classBegin()
    one.classBegin()
    self.assertAnswer(one.isComponentComplete(), False)
    other.classBegin()
    self.assertAnswer(other.isComponentComplete(), False)

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::componentComplete()
    one.componentComplete()
    other.componentComplete()

  def test_pre_sync(self) -> None:
    """What 'preSync' answers."""
    one, other = self.one, self.other
    #  void QQuick3DObject::preSync()
    one.preSync()
    other.preSync()

class TestQQuick3DObjectOfQt(TestQQuick3DObject):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
