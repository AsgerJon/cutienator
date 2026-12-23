"""
TestLedgerTwelveRecommended tests the twelve questions of section 2 of
bin/dev_tooling/remaining_ledger.md as built on my recommendation, his
word of 2026-12-20 ("Please implement your recommendation for each of the
twelfe"), each to be changed by his word once its effects are seen. An
event a signal of a program hands over is lent for the call (P161, his
pick). A QObject handed to a queued call is the cute object noted as the
signal was emitted, raising RuntimeError where Qt removed it since
(P104). 'Signal(object)' carries any object of Python, also queued, and a
class info may hold line breaks (P58). Plain values go where Qt takes a
list or map of QVariant (P173); None from a model's 'data' is an empty
QVariant (P103). 'a.swap(b)' leaves 'b' Python's own (P109). An item of a
scene, a layout of one or an undo command given a parent is made at once
and left to Qt (P65). Found with P65: a child the program names keeps the
container it was handed to (P188). What each test expects was first seen
with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import Any, List

from worktoy.work_test import BaseTest

from cutienator.cute import ClassInfo, CuteValue, Signal, Slot
from cutienator.QtCore import (
  QAbstractListModel, QCoreApplication, QEvent, QList, QMap, QModelIndex,
  QObject, QPointF, QSortFilterProxyModel, QTimerEvent, QUrl, QVariant, Qt)
from cutienator.QtGui import (
  QKeyEvent, QMouseEvent, QStandardItem, QUndoCommand)
from cutienator.QtWidgets import (
  QApplication, QGraphicsLinearLayout, QGraphicsRectItem, QGraphicsWidget,
  QTreeWidgetItem)


class Plain:
  """An object of Python Qt has no QVariant of."""

  def __init__(self, name: str) -> None:
    """Named, to be told apart."""
    self.name = name


class Sender(QObject):
  """Signals of a program with events, objects and anything."""
  pressed = Signal(QKeyEvent)
  ticked = Signal(QTimerEvent)
  handed = Signal(QObject)
  anything = Signal(object)

  def timerEvent(self, event: QTimerEvent) -> None:
    """Hands Qt's own event on, as it came."""
    self.ticked.emit(event)
    self.killTimer(event.timerId())


class Keeper(QObject):
  """A slot of a program Qt calls by name, keeping what it gets."""

  @Slot(QKeyEvent)
  def keep(self, event: QKeyEvent) -> None:
    """Keeps the event."""
    self.__dict__.setdefault('kept', []).append(event)


class TestLedgerTwelveRecommended(BaseTest):
  """The twelve questions, as built on my recommendation."""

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
  def _key() -> QKeyEvent:
    """A key event a program makes."""
    return QKeyEvent(QEvent.Type.KeyPress, Qt.Key.Key_A,
                     Qt.KeyboardModifier.NoModifier, 'a')

  @staticmethod
  def _settle() -> None:
    """Runs what Qt removes later, and Python's collector."""
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _held() -> int:
    """How many objects of Python QVariants hold now."""
    return len(getattr(CuteValue, '__python_objects__'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  P161, AN EVENT OF A SIGNAL OF A PROGRAM  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_event_of_the_program(self) -> None:
    """An event the program made and emits reaches each function, and is
    the program's own after."""
    sender, kept = Sender(), []  # type: Any, List[Any]
    sender.pressed.connect(kept.append)
    sender.pressed.connect(lambda event: kept.append(event.text()))
    event = self._key()
    sender.pressed.emit(event)
    self.assertIs(kept[0], event)
    self.assertEqual(kept[1], 'a')
    self.assertEqual(kept[0].key(), Qt.Key.Key_A.value)

  def test_event_lent_by_qt(self) -> None:
    """Qt's own timer event handed on is lent for the call: one kept
    raises RuntimeError after it."""
    sender, kept = Sender(), []  # type: Any, List[Any]
    sender.ticked.connect(
        lambda event: kept.append((event, event.timerId() > 0)))
    sender.startTimer(0)
    for _ in range(100):
      self.app.processEvents()
      if kept:
        break
    self.assertEqual(len(kept), 1)
    self.assertTrue(kept[0][1])
    with self.assertRaises(RuntimeError):
      kept[0][0].timerId()

  def test_event_refused(self) -> None:
    """Another event, None or a number is refused, and a queued
    connection too: the event lives for the call alone."""
    sender = Sender()
    mouse = QMouseEvent(QEvent.Type.MouseButtonPress, QPointF(1.0, 2.0),
                        QPointF(1.0, 2.0), Qt.MouseButton.LeftButton,
                        Qt.MouseButton.LeftButton,
                        Qt.KeyboardModifier.NoModifier)
    for wrong in (mouse, None, 5):
      with self.assertRaises(TypeError):
        sender.pressed.emit(wrong)
    with self.assertRaises(ValueError):
      sender.pressed.connect(print, Qt.ConnectionType.QueuedConnection)

  def test_event_to_a_slot_by_name(self) -> None:
    """A slot of a program Qt calls by name gets the event too."""
    sender, keeper = Sender(), Keeper()
    self.assertTrue(QObject.connect(
        sender, '2pressed(const QKeyEvent*)', keeper,
        '1keep(const QKeyEvent*)'))
    event = self._key()
    sender.pressed.emit(event)
    self.assertIs(keeper.kept[0], event)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  P104, A QOBJECT HANDED TO A QUEUED CALL  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_queued_object_removed(self) -> None:
    """A QObject Qt removed before the queued call: the function gets
    its cute object, which raises RuntimeError, where reading the
    address ended the program."""
    for named in (True, False):
      sender, got = Sender(), []  # type: Any, List[Any]
      sender.handed.connect(got.append, Qt.ConnectionType.QueuedConnection)
      other = QObject()
      sender.handed.emit(other)
      other.deleteLater()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
      if not named:
        del other
      self._settle()
      self.app.processEvents()
      self.assertEqual(len(got), 1)
      with self.assertRaises(RuntimeError):
        got[0].objectName()

  def test_queued_object_alive(self) -> None:
    """A QObject that lives reaches the queued call as itself, each time,
    and None as None."""
    sender, got = Sender(), []  # type: Any, List[Any]
    sender.handed.connect(got.append, Qt.ConnectionType.QueuedConnection)
    other = QObject()
    for one in (other, other, None):
      sender.handed.emit(one)
    self.app.processEvents()
    self.assertEqual(len(got), 3)
    self.assertIs(got[0], other)
    self.assertIs(got[1], other)
    self.assertIsNone(got[2])

  def test_queued_notes_end(self) -> None:
    """Calls pending as the connection ends still get what was noted;
    then nothing is held. A connection of one call ends its noting one
    at the next emission after it."""
    sender, got = Sender(), []  # type: Any, List[Any]
    link = sender.handed.connect(
        got.append, Qt.ConnectionType.QueuedConnection)
    first, second = QObject(), QObject()
    sender.handed.emit(first)
    sender.handed.emit(second)
    self.assertTrue(QObject.disconnect(link))
    sender.handed.emit(first)
    self.app.processEvents()
    self.assertEqual(len(got), 2)
    self.assertIs(got[0], first)
    self.assertIs(got[1], second)
    once = Sender()
    once.handed.connect(
        got.append, Qt.ConnectionType.QueuedConnection
        | Qt.ConnectionType.SingleShotConnection)
    once.handed.emit(first)
    once.handed.emit(first)
    self.app.processEvents()
    once.handed.emit(first)
    self.assertEqual(once.receivers('2handed(QObject*)'), 0)
    self._settle()
    records = getattr(Signal, '__queued_records__')
    watchers = getattr(Signal, '__queued_watchers__')
    self.assertEqual((len(records), len(watchers)), (0, 0))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  P58, ANY OBJECT, AND CLASS INFOS OF MANY LINES # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_object_of_python(self) -> None:
    """An object of Python crosses 'Signal(object)' as itself, directly
    and queued, and is let go of once the last copy goes."""
    sender, got = Sender(), []  # type: Any, List[Any]
    sender.anything.connect(got.append)
    plain, inside = Plain('p'), [Plain('a'), 1]
    for one in (plain, inside, 5, None, {'a': 1}):
      sender.anything.emit(one)
    self.assertIs(got[0], plain)
    self.assertIs(got[1], inside)
    self.assertEqual(got[2:], [5, None, {'a': 1}])
    queued = Sender()
    queued.anything.connect(got.append, Qt.ConnectionType.QueuedConnection)
    queued.anything.emit(Plain('q'))
    self._settle()
    self.assertGreaterEqual(self._held(), 1)
    self.app.processEvents()
    self.assertEqual(got[-1].name, 'q')
    del got[:]
    self._settle()
    self.assertEqual(self._held(), 0)

  def test_carry_of(self) -> None:
    """'CuteValue.carryOf' makes a QVariant of an object of Python, which
    its copies hold too; 'toVariant' still refuses one."""
    plain = Plain('v')
    made = CuteValue.carryOf(plain)
    self.assertEqual(made.typeName(), 'CutePythonObject')
    self.assertIs(CuteValue.fromVariant(made), plain)
    copy = QVariant(made)
    del made
    self._settle()
    self.assertIs(CuteValue.fromVariant(copy), plain)
    del copy
    self._settle()
    self.assertEqual(self._held(), 0)
    with self.assertRaises(TypeError):
      CuteValue.toVariant(plain)

  def test_class_info_of_many_lines(self) -> None:
    """A class info of many lines, and one with backslashes, reach Qt as
    they are; a NUL is refused."""
    xml = '<interface name="org.example.Hi">\n  <a b="c\\d"/>\n</interface>'
    told = {'D-Bus Introspection': xml, 'slashed': 'a\\nb\\'}

    @ClassInfo(told)
    class Told(QObject):
      """Class infos of many lines."""

    meta = Told().metaObject()
    for name, value in told.items():
      index = meta.indexOfClassInfo(name)
      self.assertEqual(meta.classInfo(index).value(), value)
    with self.assertRaises(ValueError):
      @ClassInfo({'nul': 'a\x00b'})
      class Refused(QObject):
        """A NUL."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  P173 AND P103, PLAIN VALUES AND NONE AS QVARIANT # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_plain_values_in_lists_and_maps(self) -> None:
    """Plain values go where Qt takes a list or a map of QVariant, None
    as an empty QVariant; an object of Python is refused there, and goes in
    a QVariant of its own."""
    listed = QList[QVariant]([1, 'a', 2.5, None])
    self.assertEqual([one.value() for one in listed], [1, 'a', 2.5, None])
    mapped = QMap[str, QVariant]({'a': 1, 'b': 'x'})
    self.assertEqual(mapped['a'].value(), 1)
    self.assertEqual(mapped['b'].value(), 'x')
    thing = object()
    with self.assertRaises(TypeError):
      QList[QVariant]([thing])
    with self.assertRaises(TypeError):
      QMap[str, QVariant]({'a': thing})
    #  Since the ledger's P221.
    self.assertIs(QList[QVariant]([QVariant(thing)])[0].value(), thing)

  def test_data_giving_none(self) -> None:
    """A model whose 'data' gives None gives Qt an empty QVariant."""

    class Model(QAbstractListModel):
      """Gives None for every role."""

      def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
        """Two rows."""
        return 2

      def data(self, index: QModelIndex, role: int = 0) -> object:
        """Nothing."""
        return None

    model = Model()
    proxy = QSortFilterProxyModel()
    proxy.setSourceModel(model)
    for row in (0, 1):
      value = proxy.data(proxy.index(row, 0))
      self.assertFalse(value.isValid())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  P109, SWAP # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_swap_keeps_the_other(self) -> None:
    """'a.swap(b)' swaps, and 'b' stays Python's own."""
    first, second = QUrl('https://a.example'), QUrl('https://b.example')
    first.swap(second)
    self.assertEqual(first.host(), 'b.example')
    self.assertEqual(second.host(), 'a.example')
    self.assertTrue(second.uglySide.isOwned())
    self.assertTrue(first.uglySide.isOwned())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  P65 AND P188, WHO REMOVES AN ITEM  # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_parent_given(self) -> None:
    """An item, a layout and an undo command made with a parent, or given
    one, are made at once and left to Qt."""
    top = QGraphicsRectItem(0, 0, 10, 10)
    child = QGraphicsRectItem(0, 0, 1, 1, top)
    self.assertIs(child.parentItem(), top)
    self.assertFalse(child.uglySide.isOwned())
    later = QGraphicsRectItem(0, 0, 2, 2)
    later.setParentItem(top)
    self.assertFalse(later.uglySide.isOwned())
    self.assertEqual(len(top.childItems()), 2)
    command = QUndoCommand('top')
    sub = QUndoCommand('sub', command)
    self.assertFalse(sub.uglySide.isOwned())
    self.assertEqual(command.childCount(), 1)
    widget = QGraphicsWidget()
    layout = QGraphicsLinearLayout(widget)
    self.assertFalse(layout.uglySide.isOwned())

  def test_named_child_keeps_its_container(self) -> None:
    """A child the program names, handed to a parent Python removes,
    keeps that parent while it is named: before, the parent took the
    child with it, and the child read freed memory."""
    parent = QTreeWidgetItem(['parent'])
    child = QTreeWidgetItem(['child'])
    parent.addChild(child)
    item, sub = QStandardItem('p'), QStandardItem('c')
    item.appendRow(sub)
    self.assertTrue(any(one is parent for one in child.__handed_to__))
    del parent, item
    self._settle()
    junk = [b'\xee' * 64 * n for n in range(1, 300)]
    self.assertEqual(child.text(0), 'child')
    self.assertEqual(sub.text(), 'c')
    self.assertGreater(len(junk), 0)
