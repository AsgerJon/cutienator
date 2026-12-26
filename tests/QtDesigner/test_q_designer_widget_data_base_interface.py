"""
TestQDesignerWidgetDataBaseInterface asks each function of
QDesignerWidgetDataBaseInterface what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDesigner import QDesignerWidgetDataBaseInterface
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQDesignerWidgetDataBaseInterface(CharonTest):
  """The functions of QDesignerWidgetDataBaseInterface."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDesignerWidgetDataBaseInterface()
    self.other = QDesignerWidgetDataBaseInterface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDesignerWidgetDataBaseInterface::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QDesignerWidgetDataBaseInterface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDesignerWidgetDataBaseInterface.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QDesignerWidgetDataBaseInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDesignerWidgetDataBaseInterface.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDesignerWidgetDataBaseInterface::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QDesignerWidgetDataBaseInterface::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_index_of_object(self) -> None:
    """What 'indexOfObject' answers."""
    one, other = self.one, self.other
    #  int QDesignerWidgetDataBaseInterface::indexOfObject(QObject *object,
    #      bool resolveName) const
    object = QObject()
    self.assertAnswer(one.indexOfObject(object, True), -1)
    object2 = QObject()
    self.assertAnswer(other.indexOfObject(object2, False), -1)
    object3 = QObject()
    self.assertAnswer(one.indexOfObject(object3), -1)

  def test_index_of_class_name(self) -> None:
    """What 'indexOfClassName' answers."""
    one, other = self.one, self.other
    #  int QDesignerWidgetDataBaseInterface::indexOfClassName(const QString
    #      &className, bool resolveName) const
    self.assertAnswer(one.indexOfClassName('Hello World', True), -1)
    self.assertAnswer(other.indexOfClassName('abcdefgh', False), -1)
    self.assertAnswer(one.indexOfClassName('Hello World'), -1)

  def test_core(self) -> None:
    """What 'core' answers."""
    one, other = self.one, self.other
    #  QDesignerFormEditorInterface *QDesignerWidgetDataBaseInterface::core()
    #      const
    self.assertIsNone(one.core())
    self.assertIsNone(other.core())

  def test_is_container(self) -> None:
    """What 'isContainer' answers."""
    one, other = self.one, self.other
    #  bool QDesignerWidgetDataBaseInterface::isContainer(QObject *object,
    #      bool resolveName) const
    object = QObject()
    self.assertAnswer(one.isContainer(object, True), False)
    object2 = QObject()
    self.assertAnswer(other.isContainer(object2, False), False)
    object3 = QObject()
    self.assertAnswer(one.isContainer(object3, True), False)
    object4 = QObject()
    self.assertAnswer(other.isContainer(object4, False), False)
    object5 = QObject()
    self.assertAnswer(one.isContainer(object5), False)

  def test_is_custom(self) -> None:
    """What 'isCustom' answers."""
    one, other = self.one, self.other
    #  bool QDesignerWidgetDataBaseInterface::isCustom(QObject *object, bool
    #      resolveName) const
    object = QObject()
    self.assertAnswer(one.isCustom(object, True), False)
    object2 = QObject()
    self.assertAnswer(other.isCustom(object2, False), False)
    object3 = QObject()
    self.assertAnswer(one.isCustom(object3, True), False)
    object4 = QObject()
    self.assertAnswer(other.isCustom(object4, False), False)
    object5 = QObject()
    self.assertAnswer(one.isCustom(object5), False)

  def test_made(self) -> None:
    """What a new QDesignerWidgetDataBaseInterface answers."""
    #  QDesignerWidgetDataBaseInterface::QDesignerWidgetDataBaseInterface(QOb
    #      ject *parent)
    parent = QObject()
    made = QDesignerWidgetDataBaseInterface(parent)
    parent2 = QObject()
    made = QDesignerWidgetDataBaseInterface(parent2)
    made = QDesignerWidgetDataBaseInterface()

  def test_changed(self) -> None:
    """What 'changed' answers."""
    one, other = self.one, self.other
    #  void QDesignerWidgetDataBaseInterface::changed()
    self.assertEmits(one.changed, (), ())
    self.assertEmits(other.changed, (), ())

class TestQDesignerWidgetDataBaseInterfaceOfQt(
    TestQDesignerWidgetDataBaseInterface):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
