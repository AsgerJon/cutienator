"""
TestLedgerKeptFromQt tests that a function of Python Qt calls may keep what
it is handed (the ledger's P102, written by hand on 2026-12-15). Qt lends a
value, a list or a map for the call alone: what the program keeps of it
becomes a copy of its own as the call ends. An event nobody copies: its use
ends with the call. They run against the real target files, on Qt's platform
'offscreen'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin
from cutienator.QtCore import QAbstractListModel, QCoreApplication, QEvent
from cutienator.QtCore import QModelIndex, QRect, QSize
from cutienator.QtCore import QSortFilterProxyModel, QVariant
from cutienator.QtGui import QColor, QIcon, QIconEngine, QPainter, QPixmap
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtWidgets import QApplication, QLineEdit, QListView
from cutienator.QtWidgets import QStyledItemDelegate, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


def _stir() -> List[Any]:
  """Has Python and C++ use the memory that is free once more."""
  gc.collect()
  return [QModelIndex() for _ in range(300)]


class _Model(QAbstractListModel):
  """A model keeping whatever it is handed."""

  def __init__(self) -> None:
    """Nothing is kept yet."""
    super().__init__()
    self.kept = []  # type: List[Any]
    self.raising = False
    self.whole = True

  def rowCount(self, parent: Any = None) -> int:
    """Three rows."""
    return 3

  def data(self, index: QModelIndex, role: int = 0) -> QVariant:
    """Nothing is kept here."""
    return QVariant(index.row())

  def setData(self, index: QModelIndex, value: Any, role: int = 2) -> bool:
    """Keeps the index and the value."""
    self.kept.append((index, value))
    if self.raising:
      raise ValueError('no such value')
    return True

  def setItemData(self, index: QModelIndex, roles: Any) -> bool:
    """Keeps the map, or has Qt set each value of it by 'setData'."""
    if self.whole:
      self.kept.append(roles)
      return True
    return super().setItemData(index, roles)

  def mimeData(self, indexes: Any) -> None:
    """Keeps the list, and the first of it alone."""
    self.kept.append(indexes)
    self.kept.append(indexes[0])


class _Delegate(QStyledItemDelegate):
  """A delegate keeping what 'createEditor' is handed."""

  kept = None  # type: Any

  def createEditor(self, parent: Any, option: Any, index: Any) -> Any:
    """Keeps the index, the option, and the place of the option alone."""
    self.kept = (index, option, option.rect)
    return QLineEdit(parent)


class _Engine(QIconEngine):
  """An engine keeping the place it paints in and the pixmaps added."""

  def __init__(self) -> None:
    """Nothing is kept yet."""
    super().__init__()
    self.kept = []  # type: List[Any]
    self.sizes = []  # type: List[Any]

  def paint(self, painter: Any, rect: Any, mode: Any, state: Any) -> None:
    """Keeps the place."""
    self.kept.append(rect)

  def addPixmap(self, pixmap: Any, mode: Any, state: Any) -> None:
    """Keeps the pixmap."""
    self.kept.append(pixmap)

  def actualSize(self, size: Any, mode: Any, state: Any) -> QSize:
    """Gives back the very size it was handed."""
    self.sizes.append(size)
    return size

  def clone(self) -> Any:
    """Nobody clones it."""
    return None


class _Listener(QWidget):
  """A widget keeping its events."""

  def __init__(self) -> None:
    """Nothing is kept yet."""
    super().__init__()
    self.kept = []  # type: List[Any]

  def resizeEvent(self, event: Any) -> None:
    """Keeps the event."""
    self.kept.append((event, event.size()))

  def customEvent(self, event: Any) -> None:
    """Keeps the event."""
    self.kept.append(event)


class TestLedgerKeptFromQt(BaseTest):
  """
  TestLedgerKeptFromQt tests what a function of Python keeps of what Qt
  handed it.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv)

  @staticmethod
  def _behindProxy() -> Any:
    """A model and a proxy before it: Qt calls the model by the proxy."""
    model = _Model()
    proxy = QSortFilterProxyModel()
    proxy.setSourceModel(model)
    return model, proxy

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A value, a list, a map # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  def test_index_and_value(self) -> None:
    """A model keeping the index and the value of 'setData' has both
    after. They read as any number before."""
    model, proxy = self._behindProxy()
    proxy.setData(proxy.index(1, 0), 'letters', 2)
    proxy.setData(proxy.index(2, 0), 'others', 2)
    _stir()
    rows = [index.row() for index, _ in model.kept]
    self.assertEqual(rows, [1, 2])
    values = [value.value() for _, value in model.kept]
    self.assertEqual(values, ['letters', 'others'])
    for one in (*model.kept[0], *model.kept[1]):
      self.assertTrue(one.uglySide.isOwned())
    self.assertIs(model.kept[0][0].model(), model)

  def test_list(self) -> None:
    """A list of indexes kept is a list of its own. Reading it ended the
    program before."""
    model, proxy = self._behindProxy()
    proxy.mimeData([proxy.index(2, 0), proxy.index(0, 0)])
    _stir()
    indexes, first = model.kept
    self.assertEqual([index.row() for index in indexes], [2, 0])
    self.assertEqual(first.row(), 2)
    indexes.append(indexes[0])
    self.assertEqual(len(indexes), 3)

  def test_map(self) -> None:
    """A map kept is a map of its own."""
    model, proxy = self._behindProxy()
    proxy.setItemData(
        proxy.index(0, 0), {0: QVariant('a'), 3: QVariant(5)})
    _stir()
    roles = model.kept[0]
    pairs = {key: value.value() for key, value in roles.items()}
    self.assertEqual(pairs, {0: 'a', 3: 5})

  def test_value_of_qt(self) -> None:
    """A value C++ holds in a map, handed to 'setData', is kept too."""
    model, proxy = self._behindProxy()
    model.whole = False
    proxy.setItemData(
        proxy.index(0, 0), {0: QVariant('a' * 40), 3: QVariant(5)})
    _stir()
    values = [value.value() for _, value in model.kept]
    self.assertEqual(values, ['a' * 40, 5])
    self.assertEqual([index.row() for index, _ in model.kept], [0, 0])

  def test_option_and_member(self) -> None:
    """A delegate keeping the style option, and the place in it alone,
    which is read in place, has both after."""
    model = QStandardItemModel()
    for name in 'abcdefgh':
      model.appendRow(QStandardItem(name))
    view = QListView()
    view.setModel(model)
    delegate = _Delegate()
    view.setItemDelegate(delegate)
    view.show()
    view.setCurrentIndex(model.index(5, 0))
    view.edit(model.index(5, 0))
    self.app.processEvents()
    where = view.visualRect(model.index(5, 0))
    _stir()
    index, option, rect = delegate.kept
    self.assertEqual(index.row(), 5)
    self.assertEqual(index.data().value(), 'f')
    self.assertTrue(option.rect == where)
    self.assertTrue(rect == where)
    self.assertTrue(rect.uglySide.isOwned())
    view.close()

  def test_made_by_qt(self) -> None:
    """A rectangle C++ made on its stack is another one the next time."""
    engine = _Engine()
    icon = QIcon(engine)
    picture = QPixmap(64, 64)
    painter = QPainter(picture)
    icon.paint(painter, QRect(1, 2, 30, 31))
    icon.paint(painter, QRect(5, 6, 10, 11))
    painter.end()
    first, second = engine.kept
    self.assertIsNot(first, second)
    self.assertTrue(first == QRect(1, 2, 30, 31))
    self.assertTrue(second == QRect(5, 6, 10, 11))

  def test_given_back(self) -> None:
    """A function may give back the very value it was handed, and keep
    it."""
    engine = _Engine()
    icon = QIcon(engine)
    self.assertTrue(icon.actualSize(QSize(7, 9)) == QSize(7, 9))
    _stir()
    self.assertTrue(engine.sizes[0] == QSize(7, 9))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What stays as it is  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  def test_own_object(self) -> None:
    """An object of the program handed on by Qt is the object itself, and
    no copy is made of it."""
    engine = _Engine()
    icon = QIcon(engine)
    picture = QPixmap(8, 9)
    icon.addPixmap(picture)
    self.assertIs(engine.kept[0], picture)
    picture.fill(QColor('red'))
    self.assertEqual(
        engine.kept[0].toImage().pixelColor(0, 0).name(), '#ff0000')

  def test_no_copy_unless_kept(self) -> None:
    """Nothing is copied for a function that keeps nothing."""
    model, proxy = self._behindProxy()
    with mock.patch.object(
        CuteMixin, '_standAlone', side_effect=AssertionError) as copied:
      for row in range(3):
        self.assertEqual(proxy.data(proxy.index(row, 0), 0).value(), row)
    self.assertEqual(copied.call_count, 0)

  def test_inner_call(self) -> None:
    """A call inside a call is handed the same cute object, and as the
    inner one ends, it stays what it was for the outer one."""
    seen = []  # type: List[Any]

    class Widget(QWidget):
      """A widget seeing an event twice."""

      def event(self, event: Any) -> bool:
        """Qt hands the event to 'resizeEvent' from in here."""
        if event.type() is QEvent.Type.Resize:
          done = super().event(event)
          seen.append((event is seen[0], event.size().width()))
          return done
        return super().event(event)

      def resizeEvent(self, event: Any) -> None:
        """Keeps the event."""
        seen.append(event)

    widget = Widget()
    widget.resize(120, 50)
    widget.show()
    self.app.processEvents()
    self.assertEqual(seen[1], (True, 120))
    widget.close()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What ends with the call  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  def test_event(self) -> None:
    """An event kept refuses every use after the call, with RuntimeError.
    It read as any number before. What was read of it stays."""
    widget = _Listener()
    widget.resize(123, 45)
    widget.show()
    self.app.processEvents()
    event, size = widget.kept[0]
    _stir()
    self.assertEqual((size.width(), size.height()), (123, 45))
    with self.assertRaises(RuntimeError) as caught:
      event.size()
    self.assertIn("'resizeEvent' for that call alone", str(
        caught.exception))
    widget.resize(200, 50)
    self.app.processEvents()
    self.assertIsNot(widget.kept[-1][0], event)
    self.assertEqual(widget.kept[-1][1].width(), 200)
    widget.close()

  def test_own_event(self) -> None:
    """An event the program made stays its own."""
    widget = _Listener()
    event = QEvent(QEvent.Type.User)
    QCoreApplication.sendEvent(widget, event)
    self.assertIs(widget.kept[0], event)
    self.assertIs(event.type(), QEvent.Type.User)

  def test_view_of_memory(self) -> None:
    """A class of which a copy views the memory of others ends with the
    call, as one Qt copies none of does."""
    for name, refusal in (('QRect', None), ('Other', TypeError),
                          ('Other', NotImplementedError)):
      rect = QRect(1, 2, 3, 4)
      side = QRect._cuteAnew(rect.uglySide.getAddress())
      with mock.patch.object(
          CuteMixin, '__viewing_classes__', (name,)), mock.patch.object(
          QRect, '__copy__', side_effect=refusal):
        side._standAlone('paint')
      with self.assertRaises(RuntimeError) as caught:
        side.width()
      self.assertIn("Qt lent it to 'paint'", str(caught.exception))
      self.assertIsNone(CuteMixin._cuteAt(None))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Where the function raises  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  def test_raising(self) -> None:
    """What a function kept before it raised is its own too, and what it
    raised is raised where Qt was called."""
    model, proxy = self._behindProxy()
    model.raising = True
    with self.assertRaises(ValueError) as caught:
      proxy.setData(proxy.index(2, 0), 'letters', 2)
    self.assertEqual(str(caught.exception), 'no such value')
    _stir()
    index, value = model.kept[0]
    self.assertEqual((index.row(), value.value()), (2, 'letters'))

  def test_copy_raising(self) -> None:
    """What making the copy raises is raised where Qt was called, after
    a call that returned and after one that raised."""
    for raising in (False, True):
      model, proxy = self._behindProxy()
      model.raising = raising
      with mock.patch.object(
          CuteMixin, '_copyToKeep', side_effect=KeyError('copy')):
        with self.assertRaises(KeyError) as caught:
          proxy.setData(proxy.index(2, 0), 'letters', 2)
      self.assertEqual(
          isinstance(caught.exception.__context__, ValueError), raising)
      index, value = model.kept[0]
      self.assertRaises(RuntimeError, index.isValid)
      self.assertEqual(value.value(), 'letters')
