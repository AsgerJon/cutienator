"""
TestQVirtualKeyboardSelectionListModel asks each function of
QVirtualKeyboardSelectionListModel what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QHash, QModelIndex, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtVirtualKeyboard import QVirtualKeyboardInputContext
from cutienator.QtVirtualKeyboard import QVirtualKeyboardSelectionListModel

from tests.charon_test import CharonTest


class TestQVirtualKeyboardSelectionListModel(CharonTest):
  """The functions of QVirtualKeyboardSelectionListModel."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QVirtualKeyboardInputContext()
    otherHolder = self.otherHolder = QVirtualKeyboardInputContext()
    self.one = oneHolder.inputEngine().wordCandidateListModel()
    self.other = otherHolder.inputEngine().wordCandidateListModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVirtualKeyboardSelectionListModel::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QVirtualKeyboardSelectionListModel.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QVirtualKeyboardSelectionListModel.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QVirtualKeyboardSelectionListModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVirtualKeyboardSelectionListModel.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVirtualKeyboardSelectionListModel::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_data_source(self) -> None:
    """What 'dataSource' answers."""
    one, other = self.one, self.other
    #  QVirtualKeyboardAbstractInputMethod
    #      *QVirtualKeyboardSelectionListModel::dataSource() const
    self.assertIsNone(one.dataSource())
    self.assertIsNone(other.dataSource())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QVirtualKeyboardSelectionListModel::rowCount(const QModelIndex
    #      &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QVirtualKeyboardSelectionListModel::data(const QModelIndex
    #      &index, int role) const
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())
    self.assertAnswer(one.data(QModelIndex()), QVariant())

  def test_role_names(self) -> None:
    """What 'roleNames' answers."""
    one, other = self.one, self.other
    #  QHash<int, QByteArray> QVirtualKeyboardSelectionListModel::roleNames()
    #      const
    self.assertAnswer(
        one.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                257: QByteArray(b'wordCompletionLength'),
                258: QByteArray(b'dictionary'),
                259: QByteArray(b'canRemoveSuggestion')}))
    self.assertAnswer(
        other.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                257: QByteArray(b'wordCompletionLength'),
                258: QByteArray(b'dictionary'),
                259: QByteArray(b'canRemoveSuggestion')}))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QVirtualKeyboardSelectionListModel::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_data_at(self) -> None:
    """What 'dataAt' answers."""
    one, other = self.one, self.other
    #  QVariant QVirtualKeyboardSelectionListModel::dataAt(int index, Role
    #      role) const
    self.assertAnswer(
        one.dataAt(
            2, QVirtualKeyboardSelectionListModel.Role.WordCompletionLength),
        QVariant())
    self.assertAnswer(
        other.dataAt(
            3, QVirtualKeyboardSelectionListModel.Role.CanRemoveSuggestion),
        QVariant())
    self.assertAnswer(one.dataAt(2), QVariant())

  def test_select_item(self) -> None:
    """What 'selectItem' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardSelectionListModel::selectItem(int index)
    one.selectItem(2)
    other.selectItem(3)

  def test_remove_item(self) -> None:
    """What 'removeItem' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardSelectionListModel::removeItem(int index)
    one.removeItem(2)
    other.removeItem(3)

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardSelectionListModel::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_active_item_changed(self) -> None:
    """What 'activeItemChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardSelectionListModel::activeItemChanged(int index)
    self.assertEmits(one.activeItemChanged, (2,), (2,))
    self.assertEmits(other.activeItemChanged, (3,), (3,))

  def test_item_selected(self) -> None:
    """What 'itemSelected' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardSelectionListModel::itemSelected(int index)
    self.assertEmits(one.itemSelected, (2,), (2,))
    self.assertEmits(other.itemSelected, (3,), (3,))

  def test_selection_list_changed(self) -> None:
    """What 'selectionListChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardSelectionListModel::selectionListChanged(Type
    #      type)
    one.selectionListChanged(QVirtualKeyboardSelectionListModel.Type(3))
    other.selectionListChanged(QVirtualKeyboardSelectionListModel.Type(5))

  def test_selection_list_active_item_changed(self) -> None:
    """What 'selectionListActiveItemChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardSelectionListModel::selectionListActiveItemChange
    #      d(Type type, int index)
    one.selectionListActiveItemChanged(
        QVirtualKeyboardSelectionListModel.Type(3), 2)
    other.selectionListActiveItemChanged(
        QVirtualKeyboardSelectionListModel.Type(5), 3)

  def test_data_source_destroyed(self) -> None:
    """What 'dataSourceDestroyed' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardSelectionListModel::dataSourceDestroyed()
    one.dataSourceDestroyed()
    other.dataSourceDestroyed()
