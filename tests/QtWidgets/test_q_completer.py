"""
TestQCompleter asks each function of QCompleter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractProxyModel, QEvent, QModelIndex
from cutienator.QtCore import QObject, QStringList, QStringListModel, Qt
from cutienator.QtWidgets import QApplication, QCompleter, QListView, QWidget

from tests.charon_test import CharonTest


class TestQCompleter(CharonTest):
  """The functions of QCompleter."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCompleter()
    self.other = QCompleter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCompleter::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCompleter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCompleter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCompleter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCompleter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCompleter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QCompleter::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QCompleter::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_completion_mode(self) -> None:
    """What 'completionMode' answers."""
    one, other = self.one, self.other
    #  CompletionMode QCompleter::completionMode() const
    self.assertAnswer(
        one.completionMode(), QCompleter.CompletionMode.PopupCompletion)
    self.assertAnswer(
        other.completionMode(), QCompleter.CompletionMode.PopupCompletion)

  def test_filter_mode(self) -> None:
    """What 'filterMode' answers."""
    one, other = self.one, self.other
    #  Qt::MatchFlags QCompleter::filterMode() const
    self.assertAnswer(one.filterMode(), Qt.MatchFlags.MatchStartsWith)
    self.assertAnswer(other.filterMode(), Qt.MatchFlags.MatchStartsWith)

  def test_popup(self) -> None:
    """What 'popup' answers."""
    one, other = self.one, self.other
    #  QAbstractItemView *QCompleter::popup() const
    self.assertIs(type(one.popup()), QListView)
    self.assertIs(type(other.popup()), QListView)

  def test_case_sensitivity(self) -> None:
    """What 'caseSensitivity' answers."""
    one, other = self.one, self.other
    #  Qt::CaseSensitivity QCompleter::caseSensitivity() const
    self.assertAnswer(
        one.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(
        other.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)

  def test_model_sorting(self) -> None:
    """What 'modelSorting' answers."""
    one, other = self.one, self.other
    #  ModelSorting QCompleter::modelSorting() const
    self.assertAnswer(
        one.modelSorting(), QCompleter.ModelSorting.UnsortedModel)
    self.assertAnswer(
        other.modelSorting(), QCompleter.ModelSorting.UnsortedModel)

  def test_completion_column(self) -> None:
    """What 'completionColumn' answers."""
    one, other = self.one, self.other
    #  int QCompleter::completionColumn() const
    self.assertAnswer(one.completionColumn(), 0)
    self.assertAnswer(other.completionColumn(), 0)

  def test_completion_role(self) -> None:
    """What 'completionRole' answers."""
    one, other = self.one, self.other
    #  int QCompleter::completionRole() const
    self.assertAnswer(one.completionRole(), 2)
    self.assertAnswer(other.completionRole(), 2)

  def test_wrap_around(self) -> None:
    """What 'wrapAround' answers."""
    one, other = self.one, self.other
    #  bool QCompleter::wrapAround() const
    self.assertAnswer(one.wrapAround(), True)
    self.assertAnswer(other.wrapAround(), True)

  def test_max_visible_items(self) -> None:
    """What 'maxVisibleItems' answers."""
    one, other = self.one, self.other
    #  int QCompleter::maxVisibleItems() const
    self.assertAnswer(one.maxVisibleItems(), 7)
    self.assertAnswer(other.maxVisibleItems(), 7)

  def test_completion_count(self) -> None:
    """What 'completionCount' answers."""
    one, other = self.one, self.other
    #  int QCompleter::completionCount() const
    self.assertAnswer(one.completionCount(), 0)
    self.assertAnswer(other.completionCount(), 0)

  def test_current_row(self) -> None:
    """What 'currentRow' answers."""
    one, other = self.one, self.other
    #  int QCompleter::currentRow() const
    self.assertAnswer(one.currentRow(), -1)
    self.assertAnswer(other.currentRow(), -1)

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  QModelIndex QCompleter::currentIndex() const
    self.assertAnswer(one.currentIndex(), QModelIndex())
    self.assertAnswer(other.currentIndex(), QModelIndex())

  def test_current_completion(self) -> None:
    """What 'currentCompletion' answers."""
    one, other = self.one, self.other
    #  QString QCompleter::currentCompletion() const
    self.assertAnswer(one.currentCompletion(), '')
    self.assertAnswer(other.currentCompletion(), '')

  def test_completion_model(self) -> None:
    """What 'completionModel' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QCompleter::completionModel() const
    self.assertIs(type(one.completionModel()), QAbstractProxyModel)
    self.assertIs(type(other.completionModel()), QAbstractProxyModel)

  def test_completion_prefix(self) -> None:
    """What 'completionPrefix' answers."""
    one, other = self.one, self.other
    #  QString QCompleter::completionPrefix() const
    self.assertAnswer(one.completionPrefix(), '')
    self.assertAnswer(other.completionPrefix(), '')

  def test_path_from_index(self) -> None:
    """What 'pathFromIndex' answers."""
    one, other = self.one, self.other
    #  QString QCompleter::pathFromIndex(const QModelIndex &index) const
    self.assertAnswer(one.pathFromIndex(QModelIndex()), '')
    self.assertAnswer(other.pathFromIndex(QModelIndex()), '')

  def test_split_path(self) -> None:
    """What 'splitPath' answers."""
    one, other = self.one, self.other
    #  QStringList QCompleter::splitPath(const QString &path) const
    self.assertAnswer(one.splitPath('Hello World'), QStringList(['']))
    self.assertAnswer(other.splitPath('abcdefgh'), QStringList(['']))

  def test_set_widget(self) -> None:
    """What 'setWidget' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setWidget(QWidget *widget)
    widget = QWidget()
    one.setWidget(widget)
    widget2 = QWidget()
    other.setWidget(widget2)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setModel(QAbstractItemModel *c)
    c = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(c)
    self.assertAnswer(one.completionCount(), 3)
    self.assertAnswer(one.currentRow(), 0)
    self.assertAnswer(one.currentCompletion(), 'a')
    c2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(c2)
    self.assertAnswer(other.completionCount(), 2)
    self.assertAnswer(other.currentRow(), 0)
    self.assertAnswer(other.currentCompletion(), 'x')

  def test_set_completion_mode(self) -> None:
    """What 'setCompletionMode' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setCompletionMode(CompletionMode mode)
    one.setCompletionMode(
        QCompleter.CompletionMode.UnfilteredPopupCompletion)
    self.assertAnswer(
        one.completionMode(),
        QCompleter.CompletionMode.UnfilteredPopupCompletion)
    other.setCompletionMode(QCompleter.CompletionMode.InlineCompletion)
    self.assertAnswer(
        other.completionMode(), QCompleter.CompletionMode.InlineCompletion)

  def test_set_filter_mode(self) -> None:
    """What 'setFilterMode' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setFilterMode(Qt::MatchFlags filterMode)
    one.setFilterMode(Qt.MatchFlags.MatchContains)
    self.assertAnswer(one.filterMode(), Qt.MatchFlags.MatchContains)
    other.setFilterMode(Qt.MatchFlags.MatchRecursive)

  def test_set_popup(self) -> None:
    """What 'setPopup' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setPopup(QAbstractItemView *popup)
    popup = QListView()
    one.setPopup(popup)
    popup2 = QListView()
    other.setPopup(popup2)

  def test_set_case_sensitivity(self) -> None:
    """What 'setCaseSensitivity' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setCaseSensitivity(Qt::CaseSensitivity
    #      caseSensitivity)
    one.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)
    other.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)

  def test_set_model_sorting(self) -> None:
    """What 'setModelSorting' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setModelSorting(ModelSorting sorting)
    one.setModelSorting(QCompleter.ModelSorting.CaseSensitivelySortedModel)
    self.assertAnswer(
        one.modelSorting(),
        QCompleter.ModelSorting.CaseSensitivelySortedModel)
    other.setModelSorting(
        QCompleter.ModelSorting.CaseInsensitivelySortedModel)
    self.assertAnswer(
        other.modelSorting(),
        QCompleter.ModelSorting.CaseInsensitivelySortedModel)

  def test_set_completion_column(self) -> None:
    """What 'setCompletionColumn' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setCompletionColumn(int column)
    one.setCompletionColumn(2)
    self.assertAnswer(one.completionColumn(), 2)
    other.setCompletionColumn(3)
    self.assertAnswer(other.completionColumn(), 3)

  def test_set_completion_role(self) -> None:
    """What 'setCompletionRole' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setCompletionRole(int role)
    one.setCompletionRole(Qt.ItemDataRole.DecorationRole)
    self.assertAnswer(one.completionRole(), 1)
    other.setCompletionRole(Qt.ItemDataRole.RemoteObjectsCacheRole)
    self.assertAnswer(other.completionRole(), 255)
    one.setCompletionRole(2)
    self.assertAnswer(one.completionRole(), 2)
    other.setCompletionRole(3)
    self.assertAnswer(other.completionRole(), 3)

  def test_set_max_visible_items(self) -> None:
    """What 'setMaxVisibleItems' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setMaxVisibleItems(int maxItems)
    one.setMaxVisibleItems(2)
    self.assertAnswer(one.maxVisibleItems(), 2)
    other.setMaxVisibleItems(3)
    self.assertAnswer(other.maxVisibleItems(), 3)

  def test_set_current_row(self) -> None:
    """What 'setCurrentRow' answers."""
    one, other = self.one, self.other
    #  bool QCompleter::setCurrentRow(int row)
    self.assertAnswer(one.setCurrentRow(2), False)
    self.assertAnswer(other.setCurrentRow(3), False)
    self.assertAnswer(one.setCurrentRow(5), False)
    self.assertAnswer(other.setCurrentRow(7), False)

  def test_set_completion_prefix(self) -> None:
    """What 'setCompletionPrefix' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setCompletionPrefix(const QString &prefix)
    one.setCompletionPrefix('Hello World')
    self.assertAnswer(one.completionPrefix(), 'Hello World')
    other.setCompletionPrefix('abcdefgh')
    self.assertAnswer(other.completionPrefix(), 'abcdefgh')

  def test_set_wrap_around(self) -> None:
    """What 'setWrapAround' answers."""
    one, other = self.one, self.other
    #  void QCompleter::setWrapAround(bool wrap)
    one.setWrapAround(True)
    other.setWrapAround(False)
    self.assertAnswer(other.wrapAround(), False)

  def test_made(self) -> None:
    """What a new QCompleter answers."""
    #  QCompleter::QCompleter(QAbstractItemModel *model, QObject *parent)
    model3 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent = QObject()
    made = QCompleter(model3, parent)
    self.assertAnswer(made.completionCount(), 3)
    self.assertAnswer(made.currentRow(), 0)
    self.assertAnswer(made.currentCompletion(), 'a')
    model4 = QStringListModel(QStringList(['x', 'gh']))
    parent2 = QObject()
    made = QCompleter(model4, parent2)
    self.assertAnswer(made.completionCount(), 2)
    self.assertAnswer(made.currentRow(), 0)
    self.assertAnswer(made.currentCompletion(), 'x')
    model5 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QCompleter(model5)
    self.assertAnswer(made.completionCount(), 3)
    self.assertAnswer(made.currentRow(), 0)
    self.assertAnswer(made.currentCompletion(), 'a')
    #  QCompleter::QCompleter(QObject *parent)
    parent3 = QObject()
    made = QCompleter(parent3)
    parent4 = QObject()
    made = QCompleter(parent4)
    made = QCompleter()
    #  QCompleter::QCompleter(const QStringList &completions, QObject
    #      *parent)
    parent5 = QObject()
    made = QCompleter(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        parent5)
    self.assertAnswer(made.completionCount(), 8)
    self.assertAnswer(made.currentRow(), 0)
    self.assertAnswer(made.currentCompletion(), 'a')
    self.assertEqual(len(made.children()), 2)
    parent6 = QObject()
    made = QCompleter(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']), parent6)
    self.assertAnswer(made.completionCount(), 8)
    self.assertAnswer(made.currentRow(), 0)
    self.assertAnswer(made.currentCompletion(), 'x')
    self.assertEqual(len(made.children()), 2)
    made = QCompleter(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.completionCount(), 8)
    self.assertAnswer(made.currentRow(), 0)
    self.assertAnswer(made.currentCompletion(), 'a')
    self.assertEqual(len(made.children()), 2)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QCompleter::eventFilter(QObject *o, QEvent *e)
    o = QObject()
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(o, e), False)
    o2 = QObject()
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(o2, e), False)
    o3 = QObject()
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(o3, e), False)
    o4 = QObject()
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(o4, e), False)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QCompleter::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)

  def test_activated(self) -> None:
    """What 'activated' answers."""
    one, other = self.one, self.other
    #  void QCompleter::activated(const QString &text)
    self.assertEmits(one.activated[str], ('Hello World',), ('Hello World',))
    self.assertEmits(other.activated[str], ('abcdefgh',), ('abcdefgh',))
    #  void QCompleter::activated(const QModelIndex &index)
    self.assertEmits(
        one.activated[QModelIndex], (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(
        other.activated[QModelIndex], (QModelIndex(),), (QModelIndex(),))

  def test_highlighted(self) -> None:
    """What 'highlighted' answers."""
    one, other = self.one, self.other
    #  void QCompleter::highlighted(const QString &text)
    self.assertEmits(
        one.highlighted[str], ('Hello World',), ('Hello World',))
    self.assertEmits(other.highlighted[str], ('abcdefgh',), ('abcdefgh',))
    #  void QCompleter::highlighted(const QModelIndex &index)
    self.assertEmits(
        one.highlighted[QModelIndex], (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(
        other.highlighted[QModelIndex], (QModelIndex(),), (QModelIndex(),))

class TestQCompleterOfQt(TestQCompleter):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
