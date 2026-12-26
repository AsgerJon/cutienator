"""
TestEditorsAndGestures has a program write what edits a row, what makes an
editor and what knows a gesture, each built on the class of Qt that leaves it
to be written, and asks what Qt has for these itself. By hand: Charon can
make none of them, and changes nothing the whole program shares.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QByteArray, QEvent, QMetaType, QModelIndex
from cutienator.QtCore import QObject, QPointF, QRect, QRectF, QSize
from cutienator.QtCore import QSizeF, QStringList, QStringListModel, Qt
from cutienator.QtCore import QVariant
from cutienator.QtGui import QColor, QImage, QMouseEvent, QPainter
from cutienator.QtGui import QScrollPrepareEvent, QStandardItem
from cutienator.QtGui import QStandardItemModel
from cutienator.QtWidgets import QAbstractItemDelegate, QApplication
from cutienator.QtWidgets import QGesture, QGestureEvent
from cutienator.QtWidgets import QGestureRecognizer, QItemDelegate
from cutienator.QtWidgets import QItemEditorCreatorBase, QItemEditorFactory
from cutienator.QtWidgets import QLineEdit, QListView, QScroller
from cutienator.QtWidgets import QScrollerProperties, QStyledItemDelegate
from cutienator.QtWidgets import QStyleOptionViewItem, QTapAndHoldGesture
from cutienator.QtWidgets import QTreeView, QWidget

from tests.called_by_name import asQts, written
from tests.kept_test import KeptTest

BASE, RESULT = QAbstractItemDelegate, QGestureRecognizer.ResultFlag
STATE = Qt.GestureState


class Editing(QAbstractItemDelegate):
  """What draws and edits a row, all written by a program; what Qt has for
  it does nothing, and is asked first."""

  def __init__(self) -> None:
    """It has noted nothing."""
    super().__init__()
    self.notes = []  # type: List[Any]

  def paint(self, painter: QPainter, option: Any, index: Any) -> None:
    """Fills the row."""
    painter.fillRect(option.rect, QColor('red'))

  def sizeHint(self, option: Any, index: Any) -> QSize:
    """Each row is lower than the one before."""
    return QSize(50, 40 - 10 * index.row())

  def createEditor(self, parent: Any, option: Any, index: Any) -> QWidget:
    """Gives a line; Qt has none."""
    self.notes.append(super().createEditor(parent, option, index))
    return QLineEdit(parent)

  def setEditorData(self, editor: Any, index: Any) -> None:
    """Has the line say what the row does."""
    super().setEditorData(editor, index)
    self.notes.append(editor.text())
    editor.setText(index.data().toString())

  def updateEditorGeometry(self, editor: Any, option: Any,
                           index: Any) -> None:
    """Has the line go where the row is."""
    before = editor.geometry()
    super().updateEditorGeometry(editor, option, index)
    self.notes.append(editor.geometry() == before)
    editor.setGeometry(option.rect)

  def setModelData(self, editor: Any, model: Any, index: Any) -> None:
    """Has the row say what the line does."""
    before = index.data().toString()
    super().setModelData(editor, model, index)
    self.notes.append(index.data().toString() == before)
    model.setData(index, editor.text())

  def editorEvent(self, event: Any, model: Any, option: Any, index: Any
                  ) -> bool:
    """Notes what Qt does with the event."""
    answer = super().editorEvent(event, model, option, index)
    self.notes.append((event.type(), index.row(), answer))
    return answer


class Making(QItemEditorCreatorBase):
  """What makes the editor for a type."""

  def __init__(self) -> None:
    """It has made none."""
    super().__init__()
    self.made = []  # type: List[Any]

  def createWidget(self, parent: Any) -> QWidget:
    """Gives a line with a name."""
    out = QLineEdit(parent)
    out.setObjectName('needle')
    self.made.append(out)
    return out

  def valuePropertyName(self) -> QByteArray:
    """What of it holds the value."""
    return QByteArray(b'placeholderText')


class Knock(QGestureRecognizer):
  """A gesture that is a press and a release."""

  def __init__(self) -> None:
    """It has noted nothing."""
    super().__init__()
    self.made, self.states = [], []  # type: Any

  def create(self, target: Any) -> QGesture:
    """Has Qt make it."""
    out = super().create(target)
    self.made.append((type(out), target))
    return out

  def recognize(self, one: QGesture, watched: QObject, event: QEvent) -> Any:
    """Says how far it is."""
    if event.type() == QEvent.Type.MouseButtonPress:
      one.setHotSpot(QPointF(3.0, 4.0))
      return RESULT.TriggerGesture | RESULT.ConsumeEventHint
    if event.type() == QEvent.Type.MouseButtonRelease:
      return RESULT.FinishGesture | RESULT.ConsumeEventHint
    return RESULT.Ignore

  def reset(self, one: QGesture) -> None:
    """Has Qt forget what there was."""
    before = one.hasHotSpot()
    super().reset(one)
    self.states.append((before, one.hasHotSpot(), one.state()))


class Door(QWidget):
  """What is knocked at."""

  def __init__(self, kind: Qt.GestureType) -> None:
    """It listens to one gesture."""
    super().__init__()
    self.kind, self.heard = kind, []  # type: Any
    self.grabGesture(kind)

  def event(self, event: QEvent) -> bool:
    """Notes the gesture."""
    if isinstance(event, QGestureEvent):
      one = event.gesture(self.kind)
      self.heard.append((one.state(), one.hotSpot(), one.gestureType()))
      return True
    return super().event(event)


class Ground(QWidget):
  """What can be pushed on."""

  def event(self, event: QEvent) -> bool:
    """Says how large it is."""
    if isinstance(event, QScrollPrepareEvent):
      event.setViewportSize(QSizeF(50.0, 50.0))
      event.setContentPosRange(QRectF(0.0, 0.0, 200.0, 200.0))
      event.accept()
      return True
    return super().event(event)


class TestEditorsAndGestures(KeptTest):
  """QAbstractItemDelegate, QItemEditorCreatorBase, QGestureRecognizer and
  QScroller."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def mouse(kind: QEvent.Type, place: QPointF) -> QMouseEvent:
    """Gives an event of the left button."""
    held = Qt.MouseButton
    return QMouseEvent(
        kind, place, place, held.LeftButton,
        held.NoButton if kind == QEvent.Type.MouseButtonRelease
        else held.LeftButton, Qt.KeyboardModifier.NoModifier)

  def test_a_row_edited(self) -> None:
    """By what a program wrote: drawn, opened, and written back."""
    view, one = QListView(), Editing()
    model = QStringListModel(QStringList(['hay', 'straw']))
    view.setModel(model)
    view.setItemDelegate(one)
    view.resize(120, 120)
    view.show()
    self.app.processEvents()
    boxes = [view.visualRect(model.index(at, 0)) for at in range(2)]
    self.assertEqual([box.height() for box in boxes], [40, 30])
    look = view.viewport().grab().toImage()
    self.assertEqual(look.pixelColor(boxes[1].center()), QColor('red'))
    index, press = model.index(1, 0), QEvent.Type.MouseButtonPress
    self.app.sendEvent(view.viewport(), self.mouse(
        press, QPointF(boxes[1].center())))
    self.assertIn((press, 1, False), one.notes)
    del one.notes[:]
    view.edit(index)
    line = view.viewport().findChildren(QLineEdit)[0]
    self.assertEqual(line.text(), 'straw')
    self.assertEqual(line.geometry(), boxes[1])
    self.assertEqual([note for note in one.notes if (
        not isinstance(note, tuple))][:3], [None, True, ''])
    del one.notes[:]
    line.setText('needle')
    one.commitData.emit(line)
    one.closeEditor.emit(line)
    self.assertEqual([*model.stringList()], ['hay', 'needle'])
    #  The first is what Qt's own made of the row: nothing.
    self.assertEqual([note for note in one.notes if (
        not isinstance(note, tuple))][:1], [True])

  def test_a_row_edited_by_qt(self) -> None:
    """The same, asked of what a view has from Qt."""
    view, model = QTreeView(), QStandardItemModel()
    item = QStandardItem('hay')
    item.setCheckable(True)
    model.appendRow(item)
    view.setModel(model)
    view.resize(160, 90)
    view.show()
    self.app.processEvents()
    one, index = view.itemDelegate(), model.index(0, 0)
    self.assertFalse(one.uglySide.isOurs())
    option = QStyleOptionViewItem()
    option.initFrom(view)
    option.rect = QRect(0, 0, 90, 24)
    line = BASE.createEditor(one, view, option, index)
    self.assertIsInstance(line, QLineEdit)
    self.assertIs(line.parentWidget(), view)
    BASE.setEditorData(one, line, index)
    self.assertEqual(line.text(), 'hay')
    BASE.updateEditorGeometry(one, line, option, index)
    self.assertTrue(option.rect.contains(line.geometry()))
    self.assertGreater(line.x(), 0)
    line.setText('needle')
    BASE.setModelData(one, line, model, index)
    self.assertEqual(item.text(), 'needle')
    #  A press on the box of the row, and the release that ticks it.
    kinds, spot = QEvent.Type, QPointF(8.0, 12.0)
    self.assertEqual(item.checkState(), Qt.CheckState.Unchecked)
    BASE.editorEvent(
        one, self.mouse(kinds.MouseButtonPress, spot), model, option, index)
    self.assertTrue(BASE.editorEvent(
        one, self.mouse(kinds.MouseButtonRelease, spot), model, option,
        index))
    self.assertEqual(item.checkState(), Qt.CheckState.Checked)
    size = BASE.sizeHint(one, option, index)
    self.assertEqual(size, view.sizeHintForIndex(index))
    looks = []
    for isDrawn in (False, True):
      looks.append(QImage(90, 24, QImage.Format.Format_RGB32))
      looks[-1].fill(QColor('white'))
      painter = QPainter(looks[-1])
      if isDrawn:
        BASE.paint(one, painter, option, index)
      painter.end()
    self.assertFalse(looks[0] == looks[1])

  def test_what_makes_an_editor(self) -> None:
    """Of one delegate, and of all of them."""
    number, option = QMetaType.Type.Int.value, QStyleOptionViewItem()
    model = QStandardItemModel()
    item = QStandardItem()
    item.setData(QVariant(7), Qt.ItemDataRole.EditRole.value)
    model.appendRow(item)
    index, parent = model.index(0, 0), QWidget()
    for kind in (QItemDelegate, QStyledItemDelegate):
      with self.subTest(kind=kind.__name__):
        maker, factory, one = Making(), QItemEditorFactory(), kind()
        factory.registerEditor(number, maker)
        plain = one.createEditor(parent, option, index)
        self.assertNotEqual(plain.objectName(), 'needle')
        one.setItemEditorFactory(factory)
        self.assertIs(one.itemEditorFactory(), factory)
        line = one.createEditor(parent, option, index)
        self.assertIs(line, maker.made[0])
        self.assertEqual(line.objectName(), 'needle')
        one.setEditorData(line, index)
        self.assertEqual(line.text(), '7')
        self.assertEqual(
            bytes(factory.valuePropertyName(number)), b'placeholderText')
        one.setItemEditorFactory(None)
        self.assertIsNone(one.itemEditorFactory())
    maker, factory = Making(), QItemEditorFactory()
    with asQts(maker):
      line = QItemEditorCreatorBase.createWidget(maker, parent)
      self.assertEqual(bytes(QItemEditorCreatorBase.valuePropertyName(
          maker)), b'placeholderText')
    self.assertIs(line, maker.made.pop())
    self.assertIs(line.parentWidget(), parent)
    factory.registerEditor(number, maker)
    self.addCleanup(QItemEditorFactory.setDefaultFactory, None)
    QItemEditorFactory.setDefaultFactory(factory)
    self.assertIs(QItemEditorFactory.defaultFactory(), factory)
    line = QStyledItemDelegate().createEditor(parent, option, index)
    self.assertIs(line, maker.made[0])
    QItemEditorFactory.setDefaultFactory(None)
    line = QStyledItemDelegate().createEditor(parent, option, index)
    self.assertNotEqual(line.objectName(), 'needle')

  def test_box_of_a_row(self) -> None:
    """Where the box to tick is; there is none where nothing is asked."""

    class Own(QItemDelegate):
      """Asks for it as it draws."""

      def ask(self, option: Any, box: QRect, value: QVariant) -> QRect:
        """Gives it."""
        return self.doCheck(option, box, value)

    option, one = QStyleOptionViewItem(), Own()
    ticked = QVariant(Qt.CheckState.Checked.value)
    for left in (0, 30):
      box = one.ask(option, QRect(left, 0, 90, 24), ticked)
      self.assertGreater(box.width(), 0)
      self.assertTrue(QRect(left, 0, 90, 24).contains(box))
    self.assertEqual(one.ask(option, QRect(0, 0, 90, 24), QVariant()),
                     QRect())

  def test_knocked(self) -> None:
    """A gesture of a program comes to the widget that wants it."""
    knock = Knock()
    kind = QGestureRecognizer.registerRecognizer(knock)
    self.assertGreaterEqual(kind.value, Qt.GestureType.CustomGesture.value)
    door = Door(kind)
    kinds, place = QEvent.Type, QPointF(5.0, 5.0)
    door.show()
    for each in (kinds.MouseButtonPress, kinds.MouseButtonRelease):
      self.app.sendEvent(door, self.mouse(each, place))
    self.assertEqual([state for state, _, _ in door.heard],
                     [STATE.GestureStarted, STATE.GestureFinished])
    self.assertEqual(door.heard[0][1], QPointF(3.0, 4.0))
    self.assertEqual(door.heard[0][2], kind)
    #  Qt makes a first one for nobody, to ask which type it is.
    self.assertEqual(knock.made, [(QGesture, None), (QGesture, door)])
    self.assertIn((True, False, STATE.NoGesture), knock.states)
    del door.heard[:]
    QGestureRecognizer.unregisterRecognizer(kind)
    self.app.sendEvent(door, self.mouse(kinds.MouseButtonPress, place))
    self.assertEqual(door.heard, [])

  def test_knocked_in_cpp(self) -> None:
    """What knows a gesture is asked by C++, which makes the gesture and
    forgets what it stood at itself."""
    base, target = QGestureRecognizer, QWidget()
    answer = RESULT.MayBeGesture | RESULT.ConsumeEventHint
    one, event = written(base, recognize=lambda *_: answer)(), QEvent(
        QEvent.Type.User)
    with asQts(one):
      made = base.create(one, target)
      self.assertIsInstance(made, QGesture)
      made.setHotSpot(QPointF(3.0, 4.0))
      self.assertTrue(made.hasHotSpot())
      base.reset(one, made)
      self.assertFalse(made.hasHotSpot())
      self.assertEqual(base.recognize(one, made, target, event), answer)
    self.assertEqual(one.heard, [('recognize', (made, target, event))])

  def test_held_down(self) -> None:
    """How long a finger stays, for the whole program."""
    before = QTapAndHoldGesture.timeout()
    self.addCleanup(QTapAndHoldGesture.setTimeout, before)
    for wanted in (333, 555):
      QTapAndHoldGesture.setTimeout(wanted)
      self.assertEqual(QTapAndHoldGesture.timeout(), wanted)

  def test_pushed_on(self) -> None:
    """What pushes a widget on, and how, for one and for all."""
    metric, target = QScrollerProperties.ScrollMetric, QWidget()
    slow, plain = QScrollerProperties(), QScrollerProperties()
    slow.setScrollMetric(metric.MaximumVelocity, QVariant(.125))
    self.assertFalse(slow == plain)
    one, heard = QScroller.scroller(target), []
    one.scrollerPropertiesChanged.connect(heard.append)
    one.setScrollerProperties(slow)
    self.assertEqual(len(heard), 1)
    self.assertTrue(heard[0] == slow)
    self.assertTrue(one.scrollerProperties() == slow)
    one.scrollerPropertiesChanged.emit(plain)
    self.assertTrue(heard[1] == plain)
    screen, inch = target.screen(), .0254
    dots = one.pixelPerMeter()
    self.assertAlmostEqual(
        dots.x() * inch, screen.physicalDotsPerInchX(), delta=.01)
    self.assertAlmostEqual(
        dots.y() * inch, screen.physicalDotsPerInchY(), delta=.01)
    self.addCleanup(QScrollerProperties.unsetDefaultScrollerProperties)
    QScrollerProperties.setDefaultScrollerProperties(slow)
    self.assertTrue(QScrollerProperties() == slow)
    QScrollerProperties.unsetDefaultScrollerProperties()
    self.assertTrue(QScrollerProperties() == plain)

  def test_pulled_with_the_mouse(self) -> None:
    """A press takes hold of a widget, until nothing listens any more."""
    target, kinds = Ground(), QEvent.Type
    one, state = QScroller.scroller(target), QScroller.State
    target.show()
    kind = QScroller.grabGesture(
        target, QScroller.ScrollerGestureType.LeftMouseButtonGesture)
    self.assertEqual(QScroller.grabbedGesture(target), kind)
    for wanted in (state.Pressed, state.Inactive):
      self.assertEqual(one.state(), state.Inactive)
      self.app.sendEvent(target, self.mouse(
          kinds.MouseButtonPress, QPointF(5.0, 5.0)))
      self.assertEqual(one.state(), wanted)
      self.app.sendEvent(target, self.mouse(
          kinds.MouseButtonRelease, QPointF(5.0, 5.0)))
      one.stop()
      QScroller.ungrabGesture(target)

  def test_nothing_there(self) -> None:
    """An index of no row has no editor, whoever is asked."""
    view = QListView()
    self.assertIsNone(BASE.createEditor(
        view.itemDelegate(), view, QStyleOptionViewItem(), QModelIndex()))
