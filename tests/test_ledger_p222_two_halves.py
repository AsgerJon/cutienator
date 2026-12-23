"""
The ledger's P222: a class of a program built on several classes of Qt of
which none is built on another, as 'class Worker(QObject, QRunnable)'. An
object of it stands for a C++ object of each, its halves; see 'CuteHalves'.
And objects a program draws inside a text, which are both a QObject and a
QTextObjectInterface.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import unittest
import weakref
from typing import Any, Callable, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.cute import Property, Signal  # NOQA
from cutienator.occult import RitualPlaces  # NOQA
from cutienator.QtCore import QAbstractNativeEventFilter  # NOQA
from cutienator.QtCore import QCoreApplication, QElapsedTimer  # NOQA
from cutienator.QtCore import QEvent, QObject, QPointF  # NOQA
from cutienator.QtCore import QPropertyAnimation, QRectF, QRunnable  # NOQA
from cutienator.QtCore import QSignalBlocker, QSize, QSizeF, Qt  # NOQA
from cutienator.QtCore import QThread, QThreadPool, QTimer, QUrl  # NOQA
from cutienator.QtGui import QColor, QImage, QOpenGLFunctions  # NOQA
from cutienator.QtGui import QPainter, QStandardItem  # NOQA
from cutienator.QtGui import QStandardItemModel, QTextCharFormat  # NOQA
from cutienator.QtGui import QTextCursor, QTextDocument  # NOQA
from cutienator.QtGui import QTextFormat, QTextObjectInterface  # NOQA
from cutienator.QtGui import QTransform, QUndoCommand, QUndoStack  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsEllipseItem  # NOQA
from cutienator.QtWidgets import QGraphicsItem  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QGraphicsView, QLabel  # NOQA
from cutienator.QtWidgets import QListWidget, QListWidgetItem  # NOQA
from cutienator.QtWidgets import QTableWidget, QTableWidgetItem  # NOQA
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem  # NOQA
from cutienator.QtWidgets import QWidget  # NOQA


def remove(held: QObject) -> None:
  """Has Qt remove a QObject now."""
  held.deleteLater()
  QCoreApplication.sendPostedEvents(held, QEvent.Type.DeferredDelete.value)


class _Tests(unittest.TestCase):
  """What the tests below share."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    cls.app = QApplication.instance() or QApplication(['p222'])

  def _until(self, done: Callable) -> None:
    """Runs Qt's loop until something is so, for ten seconds at most."""
    timer = QElapsedTimer()
    timer.start()
    while not done():
      self.assertLess(timer.elapsed(), 10000)
      self.app.processEvents()


class TestHalves(_Tests):
  """What a class built on two classes of Qt can do."""

  def test_a_runnable_with_signals(self) -> None:
    """In either order, its functions called by the object, by the class and
    by 'super()'."""
    for bases in ((QObject, QRunnable), (QRunnable, QObject)):
      with self.subTest(first=bases[0].__name__):

        class Worker(*bases):
          """Tells what it did."""
          done = Signal(int)

          def __init__(self, number: int) -> None:
            """Each half is made by its own class."""
            QObject.__init__(self)
            QRunnable.__init__(self)
            self.number = number

          def autoDelete(self) -> bool:
            """As Qt has it."""
            return super().autoDelete()

          def run(self) -> None:
            """The work, in a thread of the pool."""
            self.done.emit(self.number)

        worker, got = Worker(7), []  # type: Any, List[int]
        self.assertIsInstance(worker, QRunnable)
        self.assertIsInstance(worker, QObject)
        worker.done.connect(got.append)
        worker.setAutoDelete(False)
        self.assertFalse(worker.autoDelete())
        self.assertFalse(QRunnable.autoDelete(worker))
        QThreadPool.globalInstance().start(worker)
        self._until(lambda: got)
        self.assertEqual(got, [7])
        worker.setObjectName('mine')
        self.assertEqual(worker.objectName(), 'mine')

  def test_an_item_with_signals(self) -> None:
    """A QGraphicsRectItem that is animated by a property of its own, painted
    and handed back by its scene."""
    for bases in ((QGraphicsRectItem, QObject),
                  (QObject, QGraphicsRectItem)):
      with self.subTest(first=bases[0].__name__):

        class Ball(*bases):
          """Tells that it moved."""
          moved = Signal(QPointF)
          painted = 0

          def __init__(self) -> None:
            """Of a size."""
            QObject.__init__(self)
            QGraphicsRectItem.__init__(self, -5, -5, 10, 10)
            self.setFlag(
                QGraphicsItem.GraphicsItemFlag.ItemSendsGeometryChanges)

          def paint(self, painter: Any, *args: Any) -> None:
            """As Qt does."""
            self.painted += 1
            super().paint(painter, *args)

          def itemChange(self, change: Any, value: Any) -> Any:
            """Tells of a move."""
            if change == (
                QGraphicsItem.GraphicsItemChange.ItemPositionHasChanged):
              self.moved.emit(self.pos())
            return super().itemChange(change, value)

          place = Property(QPointF, lambda self: self.pos(),
                           lambda self, to: self.setPos(to))

        scene, ball = QGraphicsScene(), Ball()
        got = []  # type: List[QPointF]
        ball.moved.connect(got.append)
        scene.addItem(ball)
        self.assertIs(ball.scene(), scene)
        self.assertIs(scene.items()[0], ball)
        ball.setPos(3, 4)
        self.assertEqual(got, [QPointF(3, 4)])
        self.assertEqual(ball.rect(), QRectF(-5, -5, 10, 10))
        view = QGraphicsView(scene)
        view.show()
        view.grab()
        self.assertGreater(ball.painted, 0)
        animation = QPropertyAnimation(ball, b'place')
        animation.setDuration(20)
        animation.setEndValue(QPointF(50, 0))
        animation.start()
        self._until(lambda: ball.pos() == QPointF(50, 0))
        self.assertIs(scene.itemAt(QPointF(50, 0), QTransform()), ball)
        child = QGraphicsEllipseItem(0, 0, 2, 2, ball)
        self.assertIs(child.parentItem(), ball)
        self.assertIs(ball.childItems()[0], child)
        scene.removeItem(ball)
        self.assertIsNone(ball.scene())

  def test_items_of_views(self) -> None:
    """The four classes of items, put in, handed back and taken out."""

    class Row(QTreeWidgetItem, QObject):
      """Of a tree."""
      said = Signal(str)

    tree, row, got = QTreeWidget(), Row(['one']), []  # type: Any, Any, list
    row.said.connect(got.append)
    tree.addTopLevelItems([row, Row(['two'])])
    self.assertIs(tree.topLevelItem(0), row)
    row.said.emit('x')
    self.assertEqual((got, row.text(0)), (['x'], 'one'))
    below = Row(['below'])
    row.addChild(below)
    self.assertIs(below.parent(), row)
    self.assertIs(row.takeChild(0), below)
    self.assertIs(tree.takeTopLevelItem(0), row)

    class Line(QListWidgetItem, QObject):
      """Of a list."""

    lines, line = QListWidget(), Line('a')
    lines.addItem(line)
    self.assertIs(lines.takeItem(0), line)

    class Cell(QObject, QTableWidgetItem):
      """Of a table."""

    table, cell = QTableWidget(1, 1), Cell('x')
    table.setItem(0, 0, cell)
    cell.setText('y')
    self.assertIs(table.item(0, 0), cell)
    self.assertEqual(table.item(0, 0).text(), 'y')

    class Entry(QObject, QStandardItem):
      """Of a model."""

      def type(self) -> int:
        """One of the program."""
        return 1005

    model, entry = QStandardItemModel(), Entry('z')
    model.appendRow([entry, QStandardItem('q')])
    self.assertIs(model.itemFromIndex(model.index(0, 0)), entry)
    self.assertEqual(model.index(0, 0).data().value(), 'z')

  def test_other_pairs(self) -> None:
    """A window that filters the events of the system, a command that tells,
    and an object of three."""

    class Window(QWidget, QAbstractNativeEventFilter):
      """Lets everything through."""

      def nativeEventFilter(self, kind: Any, message: Any) -> tuple:
        """Nothing of its own."""
        return False, 0

    window = Window()
    self.app.installNativeEventFilter(window)
    window.show()
    self.app.processEvents()
    self.app.removeNativeEventFilter(window)

    class Command(QObject, QUndoCommand):
      """Tells what is done."""
      did = Signal(str)

      def __init__(self, text: str) -> None:
        """With a text."""
        super().__init__()
        QUndoCommand.__init__(self, text)

      def redo(self) -> None:
        """Forth."""
        self.did.emit('redo')

      def undo(self) -> None:
        """Back."""
        self.did.emit('undo')

    stack, command, got = QUndoStack(), Command('t'), []
    command.did.connect(got.append)
    stack.push(command)
    stack.undo()
    self.assertEqual(got, ['redo', 'undo'])
    self.assertEqual(stack.redoText(), 't')
    self.assertIs(stack.command(0), command)

    class All(QObject, QRunnable, QAbstractNativeEventFilter):
      """Three halves."""
      ran = False

      def run(self) -> None:
        """The work."""
        self.ran = True

      def nativeEventFilter(self, kind: Any, message: Any) -> tuple:
        """Nothing of its own."""
        return False, 0

    every = All()
    every.setAutoDelete(False)
    self.app.installNativeEventFilter(every)
    self.app.removeNativeEventFilter(every)
    QThreadPool.globalInstance().start(every)
    self._until(lambda: every.ran)

  def test_none_built_on_qobject(self) -> None:
    """The first one named is the first half then."""

    class Work(QGraphicsRectItem, QRunnable):
      """An item that runs."""
      ran = False

      def run(self) -> None:
        """The work."""
        self.ran = True

    work, scene = Work(0, 0, 4, 4), QGraphicsScene()
    work.setAutoDelete(False)
    scene.addItem(work)
    self.assertIs(scene.items()[0], work)
    QThreadPool.globalInstance().start(work)
    self._until(lambda: work.ran)
    self.assertEqual(work.rect().width(), 4.0)

  def test_a_class_between(self) -> None:
    """One of the program built on the second, made before, and one built on
    both and on a third."""

    class Job(QRunnable):
      """Notes that it ran."""
      ran = False

      def run(self) -> None:
        """The work."""
        self.ran = True

    alone = Job()
    alone.setAutoDelete(False)
    self.assertFalse(alone.autoDelete())

    class Worker(QObject, Job):
      """Runs what the other wrote."""

    class More(Worker, QAbstractNativeEventFilter):
      """A third half."""

      def nativeEventFilter(self, kind: Any, message: Any) -> tuple:
        """Nothing of its own."""
        return False, 0

    for cls in (Worker, More):
      with self.subTest(cls=cls.__name__):
        worker = cls()
        worker.setAutoDelete(False)
        self.assertFalse(super(cls, worker).autoDelete())
        QThreadPool.globalInstance().start(worker)
        self._until(lambda: worker.ran)

  def test_a_function_of_both(self) -> None:
    """Both classes have a 'run', and the program writes it for both."""

    class Both(QThread, QRunnable):
      """Counts."""
      count = 0

      def run(self) -> None:
        """Called by either."""
        self.count += 1

    both = Both()
    both.start()
    self.assertTrue(both.wait(10000))
    both.setAutoDelete(False)
    QThreadPool.globalInstance().start(both)
    self._until(lambda: both.count == 2)

  def test_functions_of_opengl(self) -> None:
    """As Qt's own examples have it, a window with the functions of OpenGL:
    the look before each stands, where there is no context."""
    from cutienator.QtGui import QWindow

    class View(QWindow, QOpenGLFunctions):
      """A window that draws by OpenGL."""

    view = View()
    for call in (view.initializeOpenGLFunctions,
                 lambda: view.glClear(0x4000),
                 lambda: QOpenGLFunctions.glClear(view, 0x4000)):
      with self.assertRaises(RuntimeError) as caught:
        call()
      self.assertIn('no QOpenGLContext', str(caught.exception))

  def test_painted_on(self) -> None:
    """A QImage beside a QObject, handed to Qt as a value and as what is
    painted on."""

    class Card(QObject, QImage):
      """A picture that is a QObject."""

      def __init__(self) -> None:
        """Of a size."""
        super().__init__()
        QImage.__init__(self, 8, 8, QImage.Format.Format_RGB32)

    card = Card()
    card.fill(Qt.GlobalColor.red)
    self.assertEqual(card.size(), QSize(8, 8))
    painter = QPainter(card)
    painter.fillRect(0, 0, 8, 8, Qt.GlobalColor.blue)
    painter.end()
    self.assertEqual(card.pixelColor(1, 1), QColor('blue'))
    self.assertEqual(QImage(card).pixelColor(1, 1), QColor('blue'))

  def test_in_qml(self) -> None:
    """QML makes one, and it runs."""
    from cutienator.QtQml import QQmlComponent, QQmlEngine, qmlRegisterType

    class Work(QObject, QRunnable):
      """Has a number."""

      def __init__(self, parent: Any = None) -> None:
        """QML gives it a parent."""
        super().__init__(parent)
        self._number = 1

      number = Property(int, lambda self: self._number,
                        lambda self, to: setattr(self, '_number', to))

      def run(self) -> None:
        """The work."""
        self._number = 9

    qmlRegisterType(Work, 'P222', 1, 0, 'Work')
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(b'import P222\nWork { number: 5 }', QUrl())
    made = component.create()
    self.assertEqual([each.toString() for each in component.errors()], [])
    self.assertIs(type(made), Work)
    self.assertEqual(made.number, 5)
    made.setAutoDelete(False)
    QThreadPool.globalInstance().start(made)
    self._until(lambda: made.number == 9)

  def test_the_ends(self) -> None:
    """Both C++ objects go with the object; the parent removes the QObject
    alone, and what is left says so."""

    class Worker(QObject, QRunnable):
      """Does nothing."""

      def run(self) -> None:
        """No work."""

    worker = Worker()
    self.assertTrue(worker.autoDelete())
    seen = weakref.ref(worker)
    del worker
    gc.collect()
    self.assertIsNone(seen())
    parent = QObject()
    worker = Worker(parent)
    self.assertIs(worker.parent(), parent)
    remove(parent)
    with self.assertRaises(RuntimeError):
      worker.objectName()
    self.assertTrue(worker.autoDelete())

  def test_what_is_refused(self) -> None:
    """Two that are both a QObject, or both of another class; and a half that
    cannot be made of nothing."""
    for bases, shared in (((QWidget, QTimer), 'QObject'),
                          ((QGraphicsRectItem, QGraphicsEllipseItem),
                           'QAbstractGraphicsShapeItem')):
      with self.subTest(bases=bases):
        with self.assertRaises(TypeError) as caught:
          type(QObject)('Both', bases, dict())
        self.assertIn(shared, str(caught.exception))

    class Need(QObject, QSignalBlocker):
      """A QSignalBlocker is made with what it blocks."""

    with self.assertRaises(TypeError) as caught:
      Need().unblock()
    self.assertIn('QSignalBlocker.__init__(self', str(caught.exception))

  def test_one_class_is_as_before(self) -> None:
    """One built on the other, and classes of Python on either side."""

    class Named:
      """A plain class of Python."""

      def getName(self) -> str:
        """The name."""
        return 'named'

    class Panel(QWidget, QObject, Named):
      """A widget that names QObject too."""

    class Label(Named, QLabel):
      """A plain class first."""

    for made in (Panel(), Label()):
      self.assertEqual(made.getName(), 'named')
      self.assertEqual(made.__half_classes__, ())


class TestPlaces(unittest.TestCase):
  """What the name of a ritual says of its arguments."""

  def test_names(self) -> None:
    """Types written before, templates, functions of no object, and names
    that say nothing."""
    for name, place, count, wanted in (
        ('ritual_ZN11QThreadPool5startEP9QRunnablei', 1, 3, 'QRunnable'),
        ('ritual_ZN11QThreadPool5startEP9QRunnablei', 0, 3, 'QThreadPool'),
        ('ritual_ZN15QTreeWidgetItem11removeChildEPS_', 1, 2,
         'QTreeWidgetItem'),
        ('ritual_ZN8QPointerI7QObjectEC1IvEEPS0_', 0, 1, 'QObject'),
        ('ritual_own_ZNK13QGraphicsItem12collidesWithEPKS_N2Qt17ItemSelecti'
         'onModeE', 2, 3, 'Qt::ItemSelectionMode'),
        ('ritual_ZN16QCoreApplication16sendPostedEventsEP7QObjecti', 0, 2,
         'QObject'),
        ('ritual_cute_note_kept', 0, 1, None),
        ('ritual_ZN11QThreadPool5startEP9QRunnablei', 0, 7, None)):
      with self.subTest(name=name, place=place):
        self.assertEqual(RitualPlaces.classAt(name, place, count), wanted)


class TestTextObjects(_Tests):
  """An object a program draws inside a text."""

  KIND = QTextFormat.ObjectTypes.UserObject + 1

  def test_drawn(self) -> None:
    """Qt asks it for its size and has it draw, and gives it back."""

    class Star(QObject, QTextObjectInterface):
      """A red square."""
      drawn = 0

      def intrinsicSize(self, *args: Any) -> QSizeF:
        """Its size."""
        return QSizeF(20, 20)

      def drawObject(self, painter: Any, rect: Any, *args: Any) -> None:
        """Fills it."""
        self.drawn += 1
        painter.fillRect(rect, QColor('red'))

    document, star = QTextDocument(), Star()
    layout = document.documentLayout()
    layout.registerHandler(self.KIND, star)
    self.assertIs(layout.handlerForObject(self.KIND), star)
    form = QTextCharFormat()
    form.setObjectType(self.KIND)
    QTextCursor(document).insertText('\ufffc', form)
    image = QImage(60, 60, QImage.Format.Format_RGB32)
    image.fill(Qt.GlobalColor.white)
    painter = QPainter(image)
    document.drawContents(painter)
    painter.end()
    self.assertGreater(star.drawn, 0)
    self.assertEqual(image.pixelColor(12, 12), QColor('red'))
    layout.registerHandler(self.KIND + 1, star)
    layout.unregisterHandler(self.KIND, star)
    self.assertIsNone(layout.handlerForObject(self.KIND))
    self.assertIs(layout.handlerForObject(self.KIND + 1), star)
    remove(star)
    self.assertIsNone(layout.handlerForObject(self.KIND + 1))

  def test_what_cannot_draw(self) -> None:
    """Qt passes over a QObject that is none without a word."""
    layout = QTextDocument().documentLayout()
    with self.assertRaises(TypeError):
      layout.registerHandler(self.KIND, QObject())


if __name__ == '__main__':
  unittest.main()
