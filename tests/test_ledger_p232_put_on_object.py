"""
Ledger P232: a function put on one object at a name of Qt, as in
'label.mousePressEvent = f', is called by Qt for that object alone; and an
attribute of a program at a name of Qt hides Qt's function on that object, as
in Python.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import threading
import weakref
from functools import partial
from typing import Any
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.dispatch import overload  # NOQA

from cutienator.cute import YieldingDispatcher  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QObject  # NOQA
from cutienator.QtCore import QPointF, QRect, QRectF, QRunnable  # NOQA
from cutienator.QtCore import QSize, Qt, QThread, QThreadPool  # NOQA
from cutienator.QtGui import QMouseEvent, QStandardItem  # NOQA
from cutienator.QtGui import QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsRectItem  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QGraphicsView  # NOQA
from cutienator.QtWidgets import QLabel, QLineEdit, QPushButton  # NOQA
from cutienator.QtWidgets import QTableView, QTableWidget, QTreeView  # NOQA
from cutienator.QtWidgets import QVBoxLayout, QWidget  # NOQA


def press(widget: Any, x: float = 5) -> bool:
  """Sends a press of the left button to a widget, as Qt does."""
  where, button = QPointF(x, 5), Qt.MouseButton.LeftButton
  return QCoreApplication.sendEvent(widget, QMouseEvent(
      QEvent.Type.MouseButtonPress, where, where, button, button,
      Qt.KeyboardModifier.NoModifier))


def removeAll() -> None:
  """Has Python and Qt let go of what nothing holds."""
  for _ in range(2):
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


class Window(QWidget):
  """A window that hears the presses of its label."""

  def __init__(self) -> None:
    super().__init__()
    self.heard = []
    self.label = QLabel('Press me', self)
    self.label.mousePressEvent = self.onPress

  def onPress(self, event: Any) -> None:
    """Notes where, and has Qt do what it does."""
    self.heard.append(event.position().x())
    QLabel.mousePressEvent(self.label, event)


class TestPutOnObject(TestCase):
  """What is put on one object at a name of Qt."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application."""
    cls.app = QApplication.instance() or QApplication([])

  def test_qt_calls_it_for_that_object_alone(self) -> None:
    """The one label tells, another does not, and the class stays."""
    window, other = Window(), QLabel('Not me')
    press(window.label, 7)
    press(other, 8)
    self.assertEqual(window.heard, [7.0])
    self.assertIs(type(window.label), QLabel)
    self.assertEqual(window.label.mousePressEvent, window.onPress)
    self.assertNotEqual(other.mousePressEvent, window.onPress)

  def test_deleting_it_gives_qts_own_back(self) -> None:
    """'del' takes it off, and once only."""
    window = Window()
    del window.label.mousePressEvent
    press(window.label)
    self.assertEqual(window.heard, [])
    self.assertFalse(window.label.uglySide.__taken_keys__)
    with self.assertRaises(AttributeError):
      del window.label.mousePressEvent
    window.label.mousePressEvent = window.onPress
    press(window.label, 3)
    self.assertEqual(window.heard, [3.0])

  def test_super_from_another_method(self) -> None:
    """'super()' reaches Qt's own, and not what is on the object."""
    heard = []

    class Own(QWidget):
      """Puts its own method on itself."""

      def __init__(self) -> None:
        super().__init__()
        self.mousePressEvent = self.onPress

      def onPress(self, event: Any) -> None:
        """Hands on to Qt's."""
        heard.append(event.isAccepted())
        super().mousePressEvent(event)
        heard.append(event.isAccepted())

    press(Own())
    self.assertEqual(heard, [True, False])

  def test_wrapped_around_what_the_class_wrote(self) -> None:
    """The function of the class is kept, called and given back."""
    heard = []

    class Own(QWidget):
      """Writes the function anew."""

      def mousePressEvent(self, event: Any) -> None:
        """Notes it."""
        heard.append('class')

    own = Own()
    before = own.mousePressEvent
    own.mousePressEvent = lambda event: (heard.append('put'), before(event))
    press(own)
    del own.mousePressEvent
    press(own)
    self.assertEqual(heard, ['put', 'class', 'class'])

  def test_what_it_gives_goes_to_qt(self) -> None:
    """Qt asks 'sizeHint' and 'event', and takes what comes back."""
    window, label = QWidget(), QLabel('a')
    layout = QVBoxLayout(window)
    layout.setContentsMargins(0, 0, 0, 0)
    label.sizeHint = lambda: QSize(321, 123)
    layout.addWidget(label)
    self.assertEqual(layout.sizeHint(), QSize(321, 123))
    self.assertNotEqual(QLabel.sizeHint(label), QSize(321, 123))
    label.event = lambda event: event.type() is QEvent.Type.User
    self.assertTrue(QCoreApplication.sendEvent(
        label, QEvent(QEvent.Type.User)))
    self.assertFalse(QCoreApplication.sendEvent(
        label, QEvent(QEvent.Type.Leave)))

  def test_what_it_raises_is_raised(self) -> None:
    """As of a function of a class."""
    label = QLabel('a')
    label.mousePressEvent = lambda event: 1 / 0
    with self.assertRaises(ZeroDivisionError):
      press(label)

  def test_any_function(self) -> None:
    """A 'partial', a method of anything, and an object that is called."""
    heard = []

    class Called:
      """Is called itself."""

      def __call__(self, event: Any) -> None:
        heard.append('called')

    for one in (partial(lambda name, event: heard.append(name), 'partial'),
                Called(), lambda *args: heard.append(len(args))):
      label = QLabel('a')
      label.mousePressEvent = one
      press(label)
    self.assertEqual(heard, ['partial', 'called', 1])

  def test_the_run_of_a_thread(self) -> None:
    """'thread.run = work' is what the thread runs."""
    thread, seen = QThread(), []
    thread.run = lambda: seen.append(QThread.currentThread() is thread)
    thread.start()
    self.assertTrue(thread.wait(20000))
    self.assertEqual(seen, [True])

  def test_a_filter(self) -> None:
    """A plain QObject with a function put at 'eventFilter'."""
    label, hearer, seen = QLabel('a'), QObject(), []
    hearer.eventFilter = lambda watched, event: (
        seen.append(watched is label) or False)
    label.installEventFilter(hearer)
    press(label)
    self.assertEqual(seen, [True])

  def test_items(self) -> None:
    """An item no C++ object is made for yet, and one with it."""
    drawn, scene = [], QGraphicsScene()
    first, second = (QGraphicsRectItem(0, 0, 10, 10) for _ in range(2))
    second.setPos(20, 0)
    for item in (first, second):
      item.paint = partial(lambda one, *args: drawn.append(one), item)
      scene.addItem(item)
    view = QGraphicsView(scene)
    view.resize(100, 100)
    view.grab()
    self.assertEqual({id(one) for one in drawn}, {id(first), id(second)})
    del first.paint
    drawn.clear()
    view.grab()
    self.assertEqual({id(one) for one in drawn}, {id(second)})

  def test_an_item_of_a_model(self) -> None:
    """'data' of a QStandardItem, which Qt asks."""
    model, item = QStandardItemModel(1, 1), QStandardItem('x')
    item.data = lambda role=0: 'put' if role == 0 else None
    model.setItem(0, 0, item)
    self.assertEqual(model.index(0, 0).data(), 'put')

  def test_an_object_of_two_classes_of_qt(self) -> None:
    """The half that has the function hands it over."""
    seen = []

    class Worker(QObject, QRunnable):
      """A QObject and a QRunnable."""

      def __init__(self) -> None:
        QObject.__init__(self)
        QRunnable.__init__(self)
        self.setAutoDelete(False)

      def run(self) -> None:
        """What the class runs."""
        seen.append('class')

    worker, pool = Worker(), QThreadPool()
    worker.run = lambda: seen.append('put')
    worker.event = lambda event: seen.append('event') or True
    pool.start(worker)
    self.assertTrue(pool.waitForDone(20000))
    QCoreApplication.sendEvent(worker, QEvent(QEvent.Type.User))
    del worker.run
    pool.start(worker)
    self.assertTrue(pool.waitForDone(20000))
    self.assertEqual(seen, ['put', 'event', 'class'])

  def test_an_attribute_of_the_program(self) -> None:
    """Anything may stand at a name of Qt on an object of a class of a
    program, and Qt goes on calling its own."""

    class Own(QWidget):
      """Has attributes at names of Qt."""

      def __init__(self, parent: Any) -> None:
        super().__init__(parent)
        self.parent, self.event, self.font = parent, 7, None
        self.style = QWidget

    window = QWidget()
    own = Own(window)
    self.assertIs(own.parent, window)
    self.assertEqual((own.event, own.font, own.style), (7, None, QWidget))
    self.assertTrue(press(own))
    self.assertIs(QWidget.parent(own), window)
    del own.parent
    self.assertIs(own.parent(), window)

  def test_an_attribute_hides_the_function_of_the_class(self) -> None:
    """From Python; Qt goes on calling the function."""
    heard = []

    class Own(QWidget):
      """Writes the function anew."""

      def mousePressEvent(self, event: Any) -> None:
        """Notes it."""
        heard.append('class')

    own = Own()
    own.mousePressEvent = 7
    press(own)
    self.assertEqual((own.mousePressEvent, heard), (7, ['class']))

  def test_attributes_at_names_cutienator_calls(self) -> None:
    """What cutienator asks an object it asks of Qt, as C++ does."""

    class View(QTableView):
      """Names its model as PySide's examples do."""

      def __init__(self) -> None:
        super().__init__()
        self.model = QStandardItemModel(3, 2)
        self.setModel(self.model)

    class Table(QTableWidget):
      """Has numbers at names of Qt."""

      def __init__(self) -> None:
        super().__init__(3, 2)
        self.rowCount, self.columnCount = 'rows', 'columns'

    view, table = View(), Table()
    view.selectRow(1)
    self.assertEqual(view.selectedIndexes()[0].row(), 1)
    table.setRowCount(5)
    table.setColumnCount(4)
    self.assertEqual(QTableWidget.rowCount(table), 5)
    table.setCurrentCell(4, 3)
    self.assertEqual(table.currentRow(), 4)

    class Named(QObject):
      """Has a name of its own."""

      def __init__(self, parent: Any) -> None:
        super().__init__(parent)
        self.setObjectName('kid')
        self.objectName, self.children = 5, 'none'

    parent = QObject()
    kid = Named(parent)
    self.assertIs(parent.findChild(QObject, 'kid'), kid)
    self.assertIsNone(kid.findChild(QObject, 'kid'))

  def test_a_widget_kept_on_an_object_of_qts_class(self) -> None:
    """A script keeps a layout or a model so."""
    window, view = QWidget(), QTableView()
    window.layout = QVBoxLayout()
    window.setLayout(window.layout)
    view.model = QStandardItemModel(2, 2)
    view.setModel(view.model)
    view.selectRow(1)
    self.assertIs(QWidget.layout(window), window.layout)
    self.assertIs(QTableView.model(view), view.model)

  def test_numbers_of_a_game_are_quick(self) -> None:
    """'ball.x += 1' at a name of Qt, and a function there in between."""
    class Ball(QGraphicsRectItem):
      """Keeps where it is itself."""

      def __init__(self) -> None:
        super().__init__(0, 0, 5, 5)
        self.x, self.speed = 0, 1

    ball, other, scene = Ball(), Ball(), QGraphicsScene()
    self.assertLessEqual({'x', 'speed'}, Ball.__free_names__)
    scene.addItem(ball)
    ball.x += 1
    ball.paint = 'of the program'
    drawn = []
    other.paint = lambda *args: drawn.append(1)
    scene.addItem(other)
    view = QGraphicsView(scene)
    view.grab()
    self.assertEqual((ball.x, ball.paint, drawn), (1, 'of the program', [1]))
    other.paint = 'as well'
    view.grab()
    self.assertEqual((other.paint, drawn), ('as well', [1]))

  def test_a_mixin_that_hears_attributes(self) -> None:
    """A class beside Qt's, with a '__setattr__' of its own."""
    heard = []

    class Heard:
      """Notes each attribute."""

      def __setattr__(self, name: str, value: Any) -> None:
        heard.append(name)
        super().__setattr__(name, value)

    class Item(QGraphicsRectItem, Heard):
      """An item."""

    item = Item()
    item.x, item.other = 5, 6
    self.assertEqual((heard, item.x), (['x', 'other'], 5))

  def test_two_threads(self) -> None:
    """Each function is noted, whichever thread put it there."""
    names = ('event', 'eventFilter', 'timerEvent', 'childEvent',
             'customEvent', 'connectNotify')
    for _ in range(30):
      target, start = QObject(), threading.Barrier(len(names))

      def put(name: str, target: Any = target, start: Any = start) -> None:
        start.wait(20)
        setattr(target, name, lambda *args: False)

      threads = [threading.Thread(target=put, args=(one,)) for one in names]
      for thread in threads:
        thread.start()
      for thread in threads:
        thread.join(20)
      self.assertEqual(len(target.uglySide.__taken_keys__), len(names))

  def test_no_function_on_an_object_of_qts_class(self) -> None:
    """It would hide a function and change nothing Qt shows."""
    label, rect = QLabel('a'), QRect(1, 2, 3, 4)
    for target, name, value, told in (
        (label, 'text', 'b', "'setText(...)'"),
        (label, 'sizeHint', QSize(1, 1), 'Call it'),
        (label, 'mousePressEvent', None, 'mousePressEvent'),
        (label, 'mousePressEvent', QWidget, 'mousePressEvent'),
        (rect, 'x', 5, "'setX(...)'")):
      with self.assertRaises(AttributeError) as caught:
        setattr(target, name, value)
      self.assertIn(told, str(caught.exception))
      self.assertNotIn(name, vars(target))
    self.assertEqual((label.text(), rect.x()), ('a', 1))

  def test_an_object_qt_made(self) -> None:
    """Qt cannot be made to call Python for it, and that is said."""
    tree = QTreeView()
    with self.assertRaises(RuntimeError) as caught:
      tree.viewport().mousePressEvent = print
    self.assertIn('installEventFilter', str(caught.exception))
    self.assertNotIn('mousePressEvent', vars(tree.viewport()))

  def test_a_signal_is_refused(self) -> None:
    """A signal is connected to, and the message says so; an attribute of a
    program needs another name."""
    button = QPushButton('a')
    with self.assertRaises(AttributeError) as caught:
      button.clicked = print
    self.assertIn("a signal of QAbstractButton", str(caught.exception))
    self.assertIn("'clicked.connect(...)'", str(caught.exception))

    class Worker(QThread):
      """Names an attribute as QThread names a signal."""

      def __init__(self) -> None:
        super().__init__()
        self.finished = False

    with self.assertRaises(AttributeError) as caught:
      Worker()
    self.assertIn("'finished' is a signal of QThread", str(caught.exception))
    self.assertIn('another name', str(caught.exception))

  def test_a_name_qt_does_not_call(self) -> None:
    """Only Python finds it there."""
    label = QLabel('a')
    label.setText = lambda text: QLabel.setText(label, text.upper())
    label.setText('b')
    self.assertEqual(label.text(), 'B')
    other = QLabel('c')
    other.setText('d')
    self.assertEqual(other.text(), 'd')

  def test_the_name_stays_whole(self) -> None:
    """A name something was put at has its forms, its slots, and those a
    class adds."""
    label, line, shown = QLabel('a'), QLineEdit(), QLabel('b')
    label.setNum = lambda number: None
    self.assertIs(type(vars(QLabel)['setNum']), YieldingDispatcher)
    other = QLabel('c')
    other.setNum(5)
    self.assertEqual(other.text(), '5')
    other.setNum(5.5)
    self.assertEqual(other.text(), '5.5')
    with self.assertRaises(TypeError):
      other.setNum('no number')

    class More(QLabel):
      """Adds a form."""

      @overload(dict)
      def setNum(self, numbers: dict) -> None:
        """Shows how many."""
        self.setNum(len(numbers))

    more = More()
    more.setNum(dict(a=1, b=2))
    self.assertEqual(more.text(), '2')
    label.setText = lambda text: None
    line.textChanged.connect(shown.setText)
    line.setText('typed')
    self.assertEqual(shown.text(), 'typed')

  def test_nothing_is_held(self) -> None:
    """The window goes with what its label holds of it."""
    window = Window()
    label, gone = weakref.ref(window.label), weakref.ref(window)
    del window
    removeAll()
    QLabel('next', QWidget())
    removeAll()
    self.assertIsNone(gone())
    self.assertIsNone(label())

  def test_after_the_object_is_gone(self) -> None:
    """Qt removed the C++ object: that is said, and nothing is called."""
    window = QWidget()
    label = QLabel('a', window)
    window.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    with self.assertRaises(RuntimeError):
      label.mousePressEvent = print

  def test_a_put_in_the_middle(self) -> None:
    """A function that takes itself off, and one that puts another on."""
    label, heard = QLabel('a'), []

    def second(event: Any) -> None:
      heard.append('second')
      del label.mousePressEvent

    def first(event: Any) -> None:
      heard.append('first')
      label.mousePressEvent = second

    label.mousePressEvent = first
    for _ in range(3):
      press(label)
    self.assertEqual(heard, ['first', 'second'])

  def test_the_geometry_of_an_item(self) -> None:
    """A function that gives a value of Qt."""
    item = QGraphicsRectItem(0, 0, 1, 1)
    item.boundingRect = lambda: QRectF(0, 0, 50, 60)
    scene = QGraphicsScene()
    scene.addItem(item)
    self.assertEqual(scene.itemsBoundingRect(), QRectF(0, 0, 50, 60))
