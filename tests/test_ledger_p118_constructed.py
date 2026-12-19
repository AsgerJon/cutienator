"""
TestLedgerP118Constructed tests how long what a constructor is handed
beside its parent stays, built by hand on 2026-12-19 (the ledger's P118).
Until then it stayed in memory for good, as the model of
'QCompleter(model)' or the document of 'QTextCursor(document)'. Now a
QObject made with it uses it until Qt removes the QObject made, as
'setModel' keeps a model ('Ugly.settleMade'); a value made with it holds
it for as long as it lives ('_madeOnAddress'); a few only read it in the
constructor ('_lentAddressOf'). A QQmlComponent still gives its engine to
Qt for good, as what it creates goes on using the engine; an event still
keeps what it was made with, as Qt may keep a posted event. Found with it:
an exception kept from a function Qt called was dropped by the callback
Python's collector runs. What each test expects was first seen with Qt
6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import Any, Callable, List

from worktoy.work_test import BaseTest

from cutienator.QtCore import (
  QCoreApplication, QEvent, QFile, QFileInfo, QMimeData, QPointF,
  QSignalBlocker, QStringListModel, QTimer, QUrl, Qt)
from cutienator.QtGui import QDropEvent, QTextCursor, QTextDocument
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.QtQuick import QQuickView
from cutienator.QtWidgets import (
  QApplication, QCommonStyle, QCompleter, QGraphicsScene, QGraphicsView,
  QListWidget, QListWidgetItem, QProxyStyle, QTreeWidget, QTreeWidgetItem,
  QWidget)

QML = (b'import QtQuick\nItem { property int n: 3; '
       b'property int m: n * 2 }')


class TestLedgerP118Constructed(BaseTest):
  """What a constructor is handed beside its parent, and for how long."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which widgets want."""
    cls.app = QApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _settle() -> None:
    """Runs what Qt removes later, and Python's collector."""
    for _ in range(3):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _watch(thing: Any, name: str, told: List[str]) -> None:
    """Notes the name in 'told' as Qt removes the thing."""
    thing.destroyed.connect(lambda *_, t=told, n=name: t.append(n))

  def _madeWith(self, makeThing: Callable, make: Callable) -> List[bool]:
    """Makes a thing and an object with it, lets go of the thing, then of
    the object: whether the thing was there after the first, and gone
    after the second."""
    told = []  # type: List[str]
    thing = makeThing()
    self._watch(thing, 'thing', told)
    held = [make(thing)]
    del thing
    self._settle()
    first = 'thing' not in told
    held.clear()
    self._settle()
    return [first, 'thing' in told]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QOBJECTS MADE WITH ANOTHER # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_completer_lets_its_model_go(self) -> None:
    """The model of 'QCompleter(model)' stays while the completer does,
    and goes with it; it stayed for good before."""
    answer = self._madeWith(lambda: QStringListModel(['a']), QCompleter)
    self.assertEqual(answer, [True, True])

  def test_a_completer_answers_with_the_model_alone_held(self) -> None:
    """A completer whose model nothing else holds completes from it."""
    completer = QCompleter(QStringListModel(['a', 'ab']))
    self._settle()
    completer.setCompletionPrefix('a')
    self.assertEqual(completer.completionCount(), 2)

  def test_a_view_lets_its_scene_go(self) -> None:
    """'QGraphicsView(scene)' holds the scene as long as it lives."""
    answer = self._madeWith(QGraphicsScene, QGraphicsView)
    self.assertEqual(answer, [True, True])

  def test_a_quick_view_lets_its_engine_go(self) -> None:
    """'QQuickView(engine, None)' holds the engine as long as it lives."""
    answer = self._madeWith(QQmlEngine, lambda e: QQuickView(e, None))
    self.assertEqual(answer, [True, True])

  def test_a_style_given_a_parent_goes_with_it(self) -> None:
    """Qt gives the style of 'QProxyStyle(style)' the proxy as its parent:
    it goes as the proxy does."""
    answer = self._madeWith(QCommonStyle, QProxyStyle)
    self.assertEqual(answer, [True, True])

  def test_a_model_naming_its_completer(self) -> None:
    """A model that names its completer, in a circle Python's collector
    sees: both go once the program lets go of them."""
    told = []  # type: List[str]
    model = QStringListModel(['a'])
    completer = QCompleter(model)
    model.owner = completer
    self._watch(model, 'model', told)
    self._watch(completer, 'completer', told)
    del model, completer
    self._settle()
    self.assertEqual(sorted(told), ['completer', 'model'])

  def test_two_completers_on_one_model(self) -> None:
    """A model two completers were made with stays until both are gone."""
    told = []  # type: List[str]
    model = QStringListModel(['a'])
    self._watch(model, 'model', told)
    first, second = QCompleter(model), QCompleter(model)
    del model, first
    self._settle()
    self.assertEqual(told, [])
    self.assertEqual(second.model().rowCount(), 1)
    del second
    self._settle()
    self.assertEqual(told, ['model'])

  def test_a_completer_of_a_window(self) -> None:
    """A completer made with a model and a window as its parent: the
    model goes as the window does."""
    told = []  # type: List[str]
    window = QWidget()
    model = QStringListModel(['a'])
    self._watch(model, 'model', told)
    QCompleter(model, window)
    del model
    self._settle()
    self.assertEqual(told, [])
    del window
    self._settle()
    self.assertEqual(told, ['model'])

  def test_the_program_holding_the_model(self) -> None:
    """A model the program holds stays when its completer goes."""
    told = []  # type: List[str]
    model = QStringListModel(['a', 'b'])
    self._watch(model, 'model', told)
    completer = QCompleter(model)
    self._watch(completer, 'completer', told)
    del completer
    self._settle()
    self.assertEqual(told, ['completer'])
    self.assertEqual(model.rowCount(), 2)

  def test_a_component_keeps_its_engine(self) -> None:
    """What a QQmlComponent creates goes on using its engine, which is
    kept after the component is gone: a binding runs after."""
    told = []  # type: List[str]
    engine = QQmlEngine()
    self._watch(engine, 'engine', told)
    component = QQmlComponent(engine)
    component.setData(QML, QUrl())
    item = component.create()
    self._watch(component, 'component', told)
    del engine, component
    self._settle()
    item.n = 5
    self.assertEqual(told, ['component'])
    self.assertEqual(item.m, 10)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  VALUES MADE WITH A QOBJECT # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_cursor_lets_its_document_go(self) -> None:
    """'QTextCursor(document)' holds the document as long as it lives; it
    stayed for good before."""
    told = []  # type: List[str]
    document = QTextDocument()
    document.setPlainText('hello')
    self._watch(document, 'document', told)
    cursor = QTextCursor(document)
    del document
    self._settle()
    cursor.movePosition(QTextCursor.MoveOperation.End)
    self.assertEqual((told, cursor.position()), ([], 5))
    del cursor
    self._settle()
    self.assertEqual(told, ['document'])

  def test_a_copy_of_a_cursor(self) -> None:
    """A copy of a cursor holds nothing: once the document goes, Qt tells
    the copy, which is null."""
    told = []  # type: List[str]
    document = QTextDocument()
    self._watch(document, 'document', told)
    cursor = QTextCursor(document)
    other = QTextCursor(cursor)
    del document, cursor
    self._settle()
    self.assertEqual(told, ['document'])
    self.assertTrue(other.isNull())

  def test_a_list_item_holds_its_list(self) -> None:
    """An item made into a list holds the list: the list answers while the
    program holds the item alone, and goes after it."""
    told = []  # type: List[str]
    view = QListWidget()
    self._watch(view, 'list', told)
    item = QListWidgetItem('a', view)
    del view
    self._settle()
    self.assertEqual((told, item.listWidget().count()), ([], 1))
    del item
    self._settle()
    self.assertEqual(told, ['list'])

  def test_a_tree_item_holds_its_tree(self) -> None:
    """'QTreeWidgetItem(tree)' holds the tree as long as it lives."""
    told = []  # type: List[str]
    view = QTreeWidget()
    self._watch(view, 'tree', told)
    item = QTreeWidgetItem(view)
    del view
    self._settle()
    self.assertEqual((told, item.treeWidget().topLevelItemCount()),
                     ([], 1))
    del item
    self._settle()
    self.assertEqual(told, ['tree'])

  def test_a_signal_blocker(self) -> None:
    """'QSignalBlocker(object)' holds the object it unblocks at its end."""
    told = []  # type: List[str]
    timer = QTimer()
    self._watch(timer, 'timer', told)
    blocker = QSignalBlocker(timer)
    del timer
    self._settle()
    self.assertEqual(told, [])
    del blocker
    self._settle()
    self.assertEqual(told, ['timer'])

  def test_a_file_info_reads_the_name_alone(self) -> None:
    """'QFileInfo(file)' reads the name of the file at once and keeps
    nothing."""
    told = []  # type: List[str]
    device = QFile('/nonexistent/p118')
    self._watch(device, 'file', told)
    info = QFileInfo(device)
    del device
    self._settle()
    self.assertEqual((told, info.fileName()), (['file'], 'p118'))

  def test_an_event_keeps_its_data(self) -> None:
    """An event keeps what it was made with until Qt removes that, as Qt
    may keep a posted event: left as it was."""
    told = []  # type: List[str]
    data = QMimeData()
    self._watch(data, 'data', told)
    event = QDropEvent(
        QPointF(1, 1), Qt.DropAction.CopyAction, data,
        Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier)
    del data, event
    self._settle()
    self.assertEqual(told, [])

  def test_an_exception_kept_through_a_collection(self) -> None:
    """What a function Qt called raised stays kept through a collection
    of Python's, whose callback asks C++ which children Qt moved: the
    next ritual the program calls raises it. Before, the callback's
    ritual raised it, and Python printed it and dropped it."""
    from cutienator.QtCore import QSize
    from cutienator.occult import Rituals
    model = QStringListModel(['a'])
    completer = QCompleter(model)
    Rituals.keepException(ValueError('kept'))
    gc.collect()
    self.assertTrue(Rituals.hasKeptException())
    with self.assertRaises(ValueError):
      QSize(1, 2).width()
    self.assertFalse(Rituals.hasKeptException())
    self.assertIs(completer.model(), model)

  def test_all_in_one_line(self) -> None:
    """A completer and a cursor made, used and let go of in one line."""
    model = QCompleter(QStringListModel(['a', 'b'])).model()
    self._settle()
    text = QTextCursor(QTextDocument('abc')).document().toPlainText()
    self._settle()
    self.assertEqual((model.rowCount(), text), (2, 'abc'))
