"""
TestViewsFromBelow works on views as QAbstractItemView has them, the class
below them all: on a list Qt made, which writes its functions in C++, and on
a class of a program that is built on it and on nothing else of Qt. By hand:
Charon has neither.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List, Tuple

from cutienator.QtCore import QCoreApplication, QEvent, QItemSelection
from cutienator.QtCore import QItemSelectionModel, QModelIndex, QPoint
from cutienator.QtCore import QPointF, QRect, QStringList, QStringListModel
from cutienator.QtCore import Qt
from cutienator.QtGui import QDragEnterEvent, QDragLeaveEvent
from cutienator.QtGui import QDragMoveEvent, QDropEvent, QMouseEvent
from cutienator.QtGui import QRegion
from cutienator.QtWidgets import QAbstractItemView, QWidget

from tests.called_by_name import CalledByName, Handing

BASE = QAbstractItemView
ACTION, WORDS = BASE.CursorAction, ['row %d' % at for at in range(5)]
LEFT, NONE = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
FREE, COPY = Qt.KeyboardModifier.NoModifier, Qt.DropAction.CopyAction
FLAG = QItemSelectionModel.SelectionFlag


class Asked(QStringListModel):
  """A model that notes of which rows a drag wants the data, and has none:
  the drag ends there."""

  def mimeData(self, indexes: Any) -> None:
    """Notes the rows."""
    self.asked = [
        *getattr(self, 'asked', []), sorted(at.row() for at in indexes)]


class Rows(QAbstractItemView):
  """A view of a program: rows of 20 pixels, one below the other."""

  def __init__(self) -> None:
    """It has noted nothing."""
    super().__init__()
    self.taken = []  # type: List[str]

  def visualRect(self, index: QModelIndex) -> QRect:
    """Where a row is."""
    if not index.isValid():
      return QRect()
    return QRect(0, index.row() * 20 - self.verticalOffset(), 200, 20)

  def scrollTo(self, index: QModelIndex,
               hint: Any = BASE.ScrollHint.EnsureVisible) -> None:
    """Has a row come into sight."""
    self.verticalScrollBar().setValue(index.row() * 20)

  def indexAt(self, point: QPoint) -> QModelIndex:
    """Which row is there."""
    row = (point.y() + self.verticalOffset()) // 20
    return self.model().index(row, 0)

  def moveCursor(self, action: Any, held: Any) -> QModelIndex:
    """One down, whatever the key."""
    return self.model().index(self.currentIndex().row() + 1, 0)

  def horizontalOffset(self) -> int:
    """It never moves sideways."""
    return 0

  def verticalOffset(self) -> int:
    """As far as the bar is pulled."""
    return self.verticalScrollBar().value()

  def isIndexHidden(self, index: QModelIndex) -> bool:
    """None is."""
    return False

  def setSelection(self, box: QRect, how: Any) -> None:
    """Chooses all between the two ends."""
    ends = [self.indexAt(at) for at in (box.topLeft(), box.bottomRight())]
    ends.sort(key=lambda each: each.row())
    self.selectionModel().select(QItemSelection(*ends), how)

  def visualRegionForSelection(self, chosen: QItemSelection) -> QRegion:
    """Where the chosen rows are."""
    out = QRegion()
    for index in chosen.indexes():
      out = out.united(self.visualRect(index))
    return out

  def startDrag(self, actions: Any) -> None:
    """Notes it, and hands it on."""
    self.taken.append('startDrag')
    super().startDrag(actions)

  def dragMoveEvent(self, event: QDragMoveEvent) -> None:
    """Notes it, and hands it on."""
    self.taken.append('dragMoveEvent')
    super().dragMoveEvent(event)

  def dragLeaveEvent(self, event: QDragLeaveEvent) -> None:
    """Notes it, and hands it on."""
    self.taken.append('dragLeaveEvent')
    super().dragLeaveEvent(event)

  def dropEvent(self, event: QDropEvent) -> None:
    """Notes it, and hands it on."""
    self.taken.append('dropEvent')
    super().dropEvent(event)


class TestViewsFromBelow(CalledByName):
  """QAbstractItemView, asked through itself."""

  def ready(self, one: Any, words: Any = None, model: type = QStringListModel
            ) -> Tuple[Any, QStringListModel]:
    """Gives a view on a model, both shown and settled."""
    rows = model(QStringList(words or WORDS))
    one.setModel(rows)
    one.setSelectionMode(BASE.SelectionMode.ExtendedSelection)
    one.resize(200, 200)
    one.show()
    self.app.processEvents()
    return one, rows

  @staticmethod
  def chosen(one: Any) -> List[int]:
    """Gives the rows that are chosen."""
    return sorted(at.row() for at in one.selectionModel().selectedIndexes())

  @staticmethod
  def mouse(kind: QEvent.Type, at: QPoint) -> QMouseEvent:
    """Gives an event of the left button."""
    held = NONE if kind == QEvent.Type.MouseButtonRelease else LEFT
    button = NONE if kind == QEvent.Type.MouseMove else LEFT
    place = QPointF(at)
    return QMouseEvent(kind, place, place, button, held, FREE)

  def test_places(self) -> None:
    """Where a row is, and which is there."""
    one, model = self.ready(self.made('QListView'))
    boxes = [BASE.visualRect(one, model.index(at, 0)) for at in range(5)]
    for at, box in enumerate(boxes):
      self.assertGreater(box.height(), 0)
      self.assertEqual(BASE.indexAt(one, box.center()), model.index(at, 0))
      if at:
        self.assertGreaterEqual(box.top(), boxes[at - 1].bottom())
    below = QPoint(5, boxes[-1].bottom() + 30)
    self.assertFalse(BASE.indexAt(one, below).isValid())
    one.setRowHidden(2, True)
    self.assertEqual([
        BASE.isIndexHidden(one, model.index(at, 0)) for at in range(5)
    ], [False, False, True, False, False])

  def test_scrolled(self) -> None:
    """How far it is pulled, in each direction."""
    words = ['%d %s' % (at, 'needle ' * 40) for at in range(50)]
    one, model = self.ready(self.made('QListView'), words)
    mode = BASE.ScrollMode.ScrollPerPixel
    one.setVerticalScrollMode(mode)
    one.setHorizontalScrollMode(mode)
    self.assertEqual((BASE.horizontalOffset(one),
                      BASE.verticalOffset(one)), (0, 0))
    hint = BASE.ScrollHint
    BASE.scrollTo(one, model.index(10, 0), hint.PositionAtTop)
    self.assertEqual(BASE.visualRect(one, model.index(10, 0)).top(), 0)
    self.assertEqual(
        BASE.verticalOffset(one), one.verticalScrollBar().value())
    self.assertGreater(BASE.verticalOffset(one), 0)
    one.horizontalScrollBar().setValue(17)
    self.assertEqual(BASE.horizontalOffset(one), 17)
    BASE.scrollTo(one, model.index(0, 0))
    self.assertEqual(BASE.verticalOffset(one), 0)
    #  A row that becomes the current one is brought into sight.
    BASE.currentChanged(one, model.index(45, 0), QModelIndex())
    self.assertTrue(one.viewport().rect().intersects(
        BASE.visualRect(one, model.index(45, 0))))

  def test_keys_and_boxes(self) -> None:
    """Where a key leads, and what a frame around rows chooses."""
    one, model = self.ready(self.made('QListView'))
    one.setCurrentIndex(model.index(1, 0))
    for action, row in ((ACTION.MoveDown, 2), (ACTION.MoveUp, 0),
                        (ACTION.MoveEnd, 4), (ACTION.MoveHome, 0)):
      self.assertEqual(BASE.moveCursor(one, action, FREE).row(), row)
    boxes = [one.visualRect(model.index(at, 0)) for at in range(5)]
    BASE.setSelection(one, boxes[1].united(boxes[3]), FLAG.ClearAndSelect)
    self.assertEqual(self.chosen(one), [1, 2, 3])
    region = BASE.visualRegionForSelection(
        one, QItemSelection(model.index(1, 0), model.index(2, 0)))
    self.assertEqual([region.contains(box.center()) for box in boxes],
                     [False, True, True, False, False])

  def test_drawn_again(self) -> None:
    """What was chosen or no longer is, is painted again."""
    one, model = self.ready(self.made('QListView'))
    index = model.index(1, 0)
    hand = Handing(one, one.viewport(), BASE, 'paintEvent')
    self.until(lambda: not self.app.processEvents() and hand.isStill())
    BASE.selectionChanged(
        one, QItemSelection(index, index), QItemSelection())
    self.until(lambda: hand.taken, 10.0)

  def test_pulled_over(self) -> None:
    """A pull with the mouse chooses the rows it goes over."""

    def make() -> QWidget:
      """Gives a list with the button down on its second row."""
      one, model = self.ready(self.made('QListView'))
      places.append([one.visualRect(model.index(at, 0)).center()
                     for at in range(5)])
      self.app.sendEvent(one.viewport(), self.mouse(
          QEvent.Type.MouseButtonPress, places[-1][1]))
      return one

    def pull(one: Any, target: QWidget) -> None:
      """Moves down to the fourth."""
      for at in (2, 3):
        self.app.sendEvent(target, self.mouse(
            QEvent.Type.MouseMove, places[-1][at]))

    places = []  # type: List[Any]
    stood = self.assertByName(
        make, ('mouseMoveEvent',), self.chosen, [('pull', pull)], BASE,
        lambda one: one.viewport())
    self.assertEqual(stood, {'at first': [1], 'pull': [1, 2, 3]})

  def test_laid_out_later(self) -> None:
    """A row that comes is laid out as a timer of the view runs out."""
    one, model = self.ready(self.made('QListView'), WORDS[:1])
    self.assertEqual(one.verticalScrollBar().maximum(), 0)
    hand = Handing(one, one, BASE, 'timerEvent')
    model.setStringList(QStringList(WORDS * 20))
    self.until(lambda: one.verticalScrollBar().maximum() > 0, 10.0)
    self.assertIn('timerEvent', hand.taken)

  def test_a_drag_begins(self) -> None:
    """It asks the model for the chosen rows: of a view of Qt, and of one of
    the program as the mouse pulls."""
    one, model = self.ready(self.made('QListView'), model=Asked)
    one.setSelection(one.visualRect(model.index(1, 0)).united(
        one.visualRect(model.index(2, 0))), FLAG.ClearAndSelect)
    BASE.startDrag(one, COPY)
    self.assertEqual(model.asked, [[1, 2]])
    own, model = self.ready(Rows(), model=Asked)
    own.setDragEnabled(True)
    kinds = QEvent.Type
    for kind, at in ((kinds.MouseButtonPress, QPoint(9, 50)),
                     (kinds.MouseMove, QPoint(10, 51)),
                     (kinds.MouseMove, QPoint(90, 91)),
                     (kinds.MouseButtonRelease, QPoint(90, 91))):
      self.app.sendEvent(own.viewport(), self.mouse(kind, at))
    self.assertEqual(own.taken, ['startDrag'])
    self.assertEqual(model.asked, [[2]])

  def test_dropped(self) -> None:
    """A row that is dropped below the others is there; one that is pulled
    away again is not."""
    held = QStringListModel(QStringList(['needle']))
    data = held.mimeData([held.index(0, 0)])
    names = ('dragMoveEvent', 'dragLeaveEvent', 'dropEvent')
    state, spot = BASE.State, BASE.DropIndicatorPosition
    for make in (Rows, lambda: self.made('QListView')):
      one, model = self.ready(make())
      with self.subTest(kind=type(one).__name__):
        one.setDragDropMode(BASE.DragDropMode.DragDrop)
        target = one.viewport()
        hand = Handing(one, target, BASE, *names) if (
            not isinstance(one, Rows)) else one
        place = QPoint(9, one.visualRect(model.index(4, 0)).bottom() + 30)
        for isDropped in (False, True):
          for kind in (QDragEnterEvent, QDragMoveEvent):
            event = kind(place, COPY, data, LEFT, FREE)
            event.ignore()
            QCoreApplication.sendEvent(target, event)
            self.assertTrue(event.isAccepted())
          self.assertEqual(one.dropIndicatorPosition(), spot.OnViewport)
          self.assertEqual(one.state(), state.DraggingState)
          self.app.sendEvent(target, QDropEvent(
              QPointF(place), COPY, data, LEFT, FREE
          ) if isDropped else QDragLeaveEvent())
          self.assertEqual(one.state(), state.NoState)
          self.assertEqual([*model.stringList()], WORDS + (
              ['needle'] if isDropped else []))
        self.assertEqual(hand.taken, [
            'dragMoveEvent', 'dragLeaveEvent', 'dragMoveEvent', 'dropEvent'])
        one.close()
