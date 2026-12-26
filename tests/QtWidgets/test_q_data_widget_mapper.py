"""
TestQDataWidgetMapper asks each function of QDataWidgetMapper what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QModelIndex, QObject, QStringList
from cutienator.QtCore import QStringListModel, Qt
from cutienator.QtWidgets import QApplication, QDataWidgetMapper
from cutienator.QtWidgets import QStyledItemDelegate, QWidget

from tests.charon_test import CharonTest


class TestQDataWidgetMapper(CharonTest):
  """The functions of QDataWidgetMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDataWidgetMapper()
    self.other = QDataWidgetMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDataWidgetMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDataWidgetMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDataWidgetMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDataWidgetMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDataWidgetMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDataWidgetMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QDataWidgetMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_item_delegate(self) -> None:
    """What 'itemDelegate' answers."""
    one, other = self.one, self.other
    #  QAbstractItemDelegate *QDataWidgetMapper::itemDelegate() const
    self.assertIs(type(one.itemDelegate()), QStyledItemDelegate)
    self.assertIs(type(other.itemDelegate()), QStyledItemDelegate)

  def test_root_index(self) -> None:
    """What 'rootIndex' answers."""
    one, other = self.one, self.other
    #  QModelIndex QDataWidgetMapper::rootIndex() const
    self.assertAnswer(one.rootIndex(), QModelIndex())
    self.assertAnswer(other.rootIndex(), QModelIndex())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QDataWidgetMapper::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_submit_policy(self) -> None:
    """What 'submitPolicy' answers."""
    one, other = self.one, self.other
    #  SubmitPolicy QDataWidgetMapper::submitPolicy() const
    self.assertAnswer(
        one.submitPolicy(), QDataWidgetMapper.SubmitPolicy.AutoSubmit)
    self.assertAnswer(
        other.submitPolicy(), QDataWidgetMapper.SubmitPolicy.AutoSubmit)

  def test_mapped_section(self) -> None:
    """What 'mappedSection' answers."""
    one, other = self.one, self.other
    #  int QDataWidgetMapper::mappedSection(QWidget *widget) const
    widget = QWidget()
    self.assertAnswer(one.mappedSection(widget), -1)
    widget2 = QWidget()
    self.assertAnswer(other.mappedSection(widget2), -1)

  def test_mapped_property_name(self) -> None:
    """What 'mappedPropertyName' answers."""
    one, other = self.one, self.other
    #  QByteArray QDataWidgetMapper::mappedPropertyName(QWidget *widget)
    #      const
    widget = QWidget()
    self.assertAnswer(one.mappedPropertyName(widget), QByteArray(b''))
    widget2 = QWidget()
    self.assertAnswer(other.mappedPropertyName(widget2), QByteArray(b''))

  def test_mapped_widget_at(self) -> None:
    """What 'mappedWidgetAt' answers."""
    one, other = self.one, self.other
    #  QWidget *QDataWidgetMapper::mappedWidgetAt(int section) const
    self.assertIsNone(one.mappedWidgetAt(2))
    self.assertIsNone(other.mappedWidgetAt(3))

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  int QDataWidgetMapper::currentIndex() const
    self.assertAnswer(one.currentIndex(), -1)
    self.assertAnswer(other.currentIndex(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_item_delegate(self) -> None:
    """What 'setItemDelegate' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::setItemDelegate(QAbstractItemDelegate
    #      *delegate)
    delegate = QStyledItemDelegate()
    one.setItemDelegate(delegate)
    delegate2 = QStyledItemDelegate()
    other.setItemDelegate(delegate2)

  def test_set_root_index(self) -> None:
    """What 'setRootIndex' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::setRootIndex(const QModelIndex &index)
    one.setRootIndex(QModelIndex())
    other.setRootIndex(QModelIndex())

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::setOrientation(Qt::Orientation aOrientation)
    one.setOrientation(Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_set_submit_policy(self) -> None:
    """What 'setSubmitPolicy' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::setSubmitPolicy(SubmitPolicy policy)
    one.setSubmitPolicy(QDataWidgetMapper.SubmitPolicy.ManualSubmit)
    self.assertAnswer(
        one.submitPolicy(), QDataWidgetMapper.SubmitPolicy.ManualSubmit)
    other.setSubmitPolicy(QDataWidgetMapper.SubmitPolicy.ManualSubmit)
    self.assertAnswer(
        other.submitPolicy(), QDataWidgetMapper.SubmitPolicy.ManualSubmit)

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::setCurrentIndex(int index)
    one.setCurrentIndex(2)
    other.setCurrentIndex(3)

  def test_set_current_model_index(self) -> None:
    """What 'setCurrentModelIndex' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::setCurrentModelIndex(const QModelIndex &index)
    one.setCurrentModelIndex(QModelIndex())
    other.setCurrentModelIndex(QModelIndex())

  def test_made(self) -> None:
    """What a new QDataWidgetMapper answers."""
    #  QDataWidgetMapper::QDataWidgetMapper(QObject *parent)
    parent = QObject()
    made = QDataWidgetMapper(parent)
    parent2 = QObject()
    made = QDataWidgetMapper(parent2)
    made = QDataWidgetMapper()

  def test_add_mapping(self) -> None:
    """What 'addMapping' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::addMapping(QWidget *widget, int section)
    widget = QWidget()
    one.addMapping(widget, 2)
    widget2 = QWidget()
    other.addMapping(widget2, 3)
    #  void QDataWidgetMapper::addMapping(QWidget *widget, int section, const
    #      QByteArray &propertyName)
    widget3 = QWidget()
    one.addMapping(widget3, 2, QByteArray(b'Hello World'))
    widget4 = QWidget()
    other.addMapping(widget4, 3, QByteArray(b'abcdefgh'))

  def test_remove_mapping(self) -> None:
    """What 'removeMapping' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::removeMapping(QWidget *widget)
    widget = QWidget()
    one.removeMapping(widget)
    widget2 = QWidget()
    other.removeMapping(widget2)

  def test_clear_mapping(self) -> None:
    """What 'clearMapping' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::clearMapping()
    one.clearMapping()
    other.clearMapping()

  def test_revert(self) -> None:
    """What 'revert' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::revert()
    one.revert()
    other.revert()

  def test_submit(self) -> None:
    """What 'submit' answers."""
    one, other = self.one, self.other
    #  bool QDataWidgetMapper::submit()
    self.assertAnswer(one.submit(), True)
    self.assertAnswer(other.submit(), True)

  def test_to_first(self) -> None:
    """What 'toFirst' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::toFirst()
    one.toFirst()
    other.toFirst()

  def test_to_last(self) -> None:
    """What 'toLast' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::toLast()
    one.toLast()
    other.toLast()

  def test_to_next(self) -> None:
    """What 'toNext' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::toNext()
    one.toNext()
    other.toNext()

  def test_to_previous(self) -> None:
    """What 'toPrevious' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::toPrevious()
    one.toPrevious()
    other.toPrevious()

  def test_current_index_changed(self) -> None:
    """What 'currentIndexChanged' answers."""
    one, other = self.one, self.other
    #  void QDataWidgetMapper::currentIndexChanged(int index)
    self.assertEmits(one.currentIndexChanged, (2,), (2,))
    self.assertEmits(other.currentIndexChanged, (3,), (3,))

class TestQDataWidgetMapperOfQt(TestQDataWidgetMapper):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
