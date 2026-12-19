"""
TestLedgerP129PropertiesEverywhere tests the properties of classes of Python
on any class of Qt, as QWidget (the ledger's P129, 2026-12-16): an animation,
a style sheet, a state, a wizard and QML find them, as they do a property of
Qt. On 13 classes the C++ side answers itself; see TestLedgerP128QmlTypes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.cute import Property, Signal, Slot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  A program whose object, made before the application, is still held as
#  Python ends: Qt removes it, and ends its connection, after that.
ENDING = '''
import sys
from cutienator.QtCore import QCoreApplication, QObject
from cutienator.cute import Property, Signal
class Own(QObject):
  changed = Signal()
  five = Property(int, lambda self: 5, notify=changed)
def run() -> None:
  own, heard = Own(), []
  def watcher(name: str, instance: object) -> None:
    heard.append(instance)
  Own.five.watch(own, watcher)
  own.changed.emit()
run()
QCoreApplication(sys.argv[:1])
print('end')
'''


class TestLedgerP129PropertiesEverywhere(BaseTest):
  """Tests of properties on classes QML makes no objects of."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application, and a widget with a number."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication, QPushButton, QWidget
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

    class Dial(QPushButton):
      """A button with an angle."""
      angleChanged = Signal()
      spun = Signal(int)

      def __init__(self, parent: QWidget = None) -> None:
        """Makes it."""
        super().__init__(parent)
        self._angle = 0.0

      @Property(float, notify=angleChanged)
      def angle(self) -> float:
        """Its angle."""
        return self._angle

      @angle.setter
      def angle(self, angle: float) -> None:
        """Sets it."""
        self._angle = angle
        self.angleChanged.emit()

      @Slot(int)
      def spin(self, number: int) -> None:
        """Spins."""
        self.angle += number
        self.spun.emit(number)

    cls.Dial = Dial

  @staticmethod
  def _wait(done: Any) -> None:
    """Runs Qt's loop until something is so, or two seconds are over."""
    from cutienator.QtCore import QCoreApplication, QElapsedTimer, QThread
    clock = QElapsedTimer()
    clock.start()
    while not done() and clock.elapsed() < 2000:
      QThread.msleep(1)
      QCoreApplication.processEvents()

  @staticmethod
  def _settle() -> None:
    """Runs what Qt posted, and Python's collector."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.processEvents()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def _make(self, text: str, **names: Any) -> Any:
    """Makes the object of a QML text, with objects handed over."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    engine = QQmlEngine()
    for name, held in names.items():
      engine.rootContext().setContextProperty(name, held)
    component = QQmlComponent(engine)
    component.setData(('import QtQml\n%s' % text).encode(), QUrl())
    self.assertFalse(component.isError(), component.errorString())
    made = component.create()
    self.addCleanup(lambda: (engine, component, made) and None)
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT FINDS A PROPERTY  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_by_name(self) -> None:
    """'property' and 'setProperty' of Qt come to the getter and the
    setter, and those of Qt's own names go on as before."""
    dial = self.Dial()
    meta = dial.metaObject()
    self.assertEqual(meta.className(), 'Dial')
    held = meta.property(meta.indexOfProperty('angle'))
    self.assertEqual(
        (held.typeName(), held.isWritable(), held.hasNotifySignal()),
        ('double', True, True))
    self.assertEqual(bytes(held.notifySignal().name()), b'angleChanged')
    self.assertIs(dial.setProperty('angle', 4.5), True)
    self.assertEqual((dial.angle, dial.property('angle').value()),
                     (4.5, 4.5))
    self.assertIs(dial.setProperty('text', 'own'), True)
    self.assertEqual((dial.text(), dial.property('text').value()),
                     ('own', 'own'))
    self.assertIs(dial.setProperty('none', 1), False)
    self.assertEqual(dial.property('none').value(), 1)

  def test_an_animation(self) -> None:
    """QPropertyAnimation moves it."""
    from cutienator.QtCore import QPropertyAnimation
    dial, seen = self.Dial(), []
    dial.angleChanged.connect(lambda: seen.append(dial.angle))
    moving = QPropertyAnimation(dial, b'angle')
    moving.setDuration(20)
    moving.setStartValue(0.0)
    moving.setEndValue(90.0)
    moving.start()
    self._wait(lambda: dial.angle == 90.0)
    self.assertEqual(dial.angle, 90.0)
    self.assertEqual(seen, sorted(seen))

  def test_a_style_sheet(self) -> None:
    """'qproperty-angle' of a style sheet sets it."""
    dial = self.Dial()
    dial.setStyleSheet('QPushButton { qproperty-angle: 12; }')
    dial.ensurePolished()
    self.assertEqual(dial.angle, 12.0)

  def test_the_user_property(self) -> None:
    """The one a user edits is the one Qt's forms take."""
    from cutienator.QtWidgets import QLineEdit

    class Edit(QLineEdit):
      """With one of its own."""
      picked = Property(str, lambda self: 'p', user=True)
    self.assertEqual(Edit().metaObject().userProperty().name(), 'picked')
    self.assertEqual(QLineEdit().metaObject().userProperty().name(), 'text')

  def test_a_wizard(self) -> None:
    """A field of a wizard is such a property."""
    from cutienator.QtWidgets import QWizard, QWizardPage
    Dial = self.Dial

    class Page(QWizardPage):
      """One page."""

      def __init__(self) -> None:
        """Makes it."""
        super().__init__()
        self.dial = Dial(self)
        self.registerField('turned', self.dial, 'angle')
    wizard, page = QWizard(), Page()
    wizard.addPage(page)
    wizard.setField('turned', 3.0)
    self.assertEqual(page.dial.angle, 3.0)

  def test_qml(self) -> None:
    """QML reads, sets and binds it, by the object and by a typed
    property, and calls its slots and signals as before."""
    dial = self.Dial()
    made = self._make('''QtObject { id: root
      property real seen: dial.angle; property QtObject plain: dial
      property string heard: ""; property real typed: plain.angle
      property list<QtObject> all: [dial]
      property Connections c: Connections { target: dial
        function onSpun(number) { heard += number } }
      property Binding b: Binding { target: dial; property: "angle"
        value: root.wanted; when: root.wanted > 0 }
      property real wanted: 0
      Component.onCompleted: { dial.angle = 5; dial.spin(3)
        heard += "," + ("angle" in dial) + all[0].angle } }''', dial=dial)
    self.assertEqual((dial.angle, made.property('seen').value(),
                      made.property('typed').value()), (8.0, 8.0, 8.0))
    self.assertEqual(made.property('heard').value(), '3,true8')
    made.setProperty('wanted', 30.0)
    self.assertEqual((dial.angle, made.property('seen').value()),
                     (30.0, 30.0))
    dial.angle = 1.0
    self.assertEqual(made.property('seen').value(), 1.0)

  def test_singletons(self) -> None:
    """A class with properties on a class QML makes no object of is a
    singleton of QML: an instance, and one for each engine."""
    from cutienator.QtCore import QThread
    from cutienator.QtQml import qmlRegisterSingletonInstance
    from cutienator.QtQml import qmlRegisterSingletonType

    class Work(QThread):
      """One."""
      doneChanged = Signal()
      held = 4

      @Property(int, notify=doneChanged)
      def done(self) -> int:
        """How far."""
        return self.held

      @done.setter
      def done(self, done: int) -> None:
        """Sets it."""
        self.held = done
        self.doneChanged.emit()
    one = Work()
    qmlRegisterSingletonInstance(Work, 'Everywhere', 1, 0, 'One', one)
    qmlRegisterSingletonType(Work, 'Everywhere', 1, 0, 'Two')
    made = self._make('''import Everywhere 1.0
      QtObject { property int a: One.done; property int b: Two.done
        Component.onCompleted: { One.done += 1; Two.done += 3 } }''')
    self.assertEqual((made.property('a').value(), one.done,
                      made.property('b').value()), (5, 5, 7))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASSES OF QT  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_classes_of_qt(self) -> None:
    """On classes of three packages: Qt reads and sets it, its own name
    too, and the object goes."""
    from cutienator import QtCore, QtGui, QtWidgets
    gone = []
    for package, name in (
        (QtCore, 'QThread'), (QtCore, 'QSignalMapper'),
        (QtCore, 'QParallelAnimationGroup'), (QtCore, 'QBuffer'),
        (QtGui, 'QAction'), (QtGui, 'QTextDocument'),
        (QtGui, 'QStandardItemModel'), (QtGui, 'QWindow'),
        (QtWidgets, 'QWidget'), (QtWidgets, 'QMainWindow'),
        (QtWidgets, 'QDialog'), (QtWidgets, 'QVBoxLayout'),
        (QtWidgets, 'QGraphicsScene'), (QtWidgets, 'QGraphicsWidget'),
        (QtWidgets, 'QTableWidget')):
      with self.subTest(name=name):
        base = getattr(package, name)
        own = type(base)('Own', (base,), {
            'held': 1, 'size_': Property(
                int, lambda self: self.held,
                lambda self, held: setattr(self, 'held', held))})
        made = own()
        self.assertIs(made.setProperty('size_', 5), True)
        self.assertEqual((made.held, made.property('size_').value()),
                         (5, 5))
        made.setObjectName('n')
        self.assertEqual(made.property('objectName').value(), 'n')
        made.destroyed.connect(lambda *_, name=name: gone.append(name))
        made.deleteLater()
        del made
        self._settle()
        self.assertEqual(gone[-1:], [name])

  def test_one_built_on_another(self) -> None:
    """A property declared again, and one of its own by a signal of the
    class it is built on."""
    Dial = self.Dial

    class More(Dial):
      """Built on it."""

      @Dial.angle.getter
      def angle(self) -> float:
        """Half of it."""
        return self._angle / 2
      whole = Property(int, lambda self: int(self._angle),
                       notify=Dial.spun)
    more = More()
    made = self._make('''QtObject { property real a: more.angle
      property int w: more.whole
      Component.onCompleted: more.spin(8) }''', more=more)
    self.assertEqual((made.property('a').value(),
                      made.property('w').value()), (4.0, 8))

  def test_no_cute_class_of_c(self) -> None:
    """QHttpServer, whose objects no method of a program can be given: a
    class with a property alone has it known to Qt, and one with a signal
    is refused as before."""
    try:
      from cutienator.QtHttpServer import QHttpServer
      QHttpServer()
    except (ImportError, NotImplementedError, OSError) as error:
      self.skipTest(str(error))

    class Own(QHttpServer):
      """A property alone."""
      five = Property(int, lambda self: 5)

    class Says(QHttpServer):
      """A signal too."""
      said = Signal()
      five = Property(int, lambda self: 5)
    self.assertEqual(Own().property('five').value(), 5)
    self.assertRaises(RuntimeError, Says)

  def test_those_that_tell_themselves(self) -> None:
    """A class built on QQmlPropertyMap has its properties known to Qt
    beside what is put into the map, which is there for QML as before (the
    ledger's P131); those of a class built on QDBusInterface stay with
    Python."""
    from cutienator.QtDBus import QDBusInterface
    from cutienator.QtQml import QQmlPropertyMap

    class Own(QQmlPropertyMap):
      """With a property."""
      five = Property(int, lambda self: 5)
    own = Own()
    own.insert('name', 'first')
    made = self._make('QtObject { property string seen: own.name\n'
                      'property int f: own.five }', own=own)
    own.insert('name', 'second')
    self.assertEqual(made.property('seen').value(), 'second')
    self.assertEqual(made.property('f').value(), 5)
    self.assertEqual(own.five, 5)
    self.assertEqual(own.metaObject().className(), 'Own')
    far = type(QDBusInterface)('Far', (QDBusInterface,), {
        'five': Property(int, lambda self: 5)})
    self.assertEqual(Property.findKnown(far), {})

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT GOES WRONG  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_errors(self) -> None:
    """What a getter or setter raises while Qt asks is raised where Python
    was."""
    from cutienator.QtWidgets import QWidget

    def wrong(self: Any, *_: Any) -> None:
      """Raises."""
      raise ValueError('wrong')
    own = type(QWidget)('Own', (QWidget,), {
        'angle': Property(float, wrong, wrong)})()
    with self.assertRaises(ValueError):
      own.property('angle')
    with self.assertRaises(ValueError):
      own.setProperty('angle', 1.0)

  def test_types_refused(self) -> None:
    """A property with no type, or one Qt cannot be told of, is refused
    with the class."""
    from cutienator.QtWidgets import QWidget
    for given in (None, 5, TestLedgerP129PropertiesEverywhere):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          type(QWidget)('Own', (QWidget,), {
              'bad': Property(given, lambda self: '')})

  def test_on_another_thread(self) -> None:
    """Objects set and read on threads of their own, at once."""
    from cutienator.QtCore import QThread
    Dial = self.Dial

    class Other(QThread):
      """Sets one object often."""

      def __init__(self, held: Any) -> None:
        """Makes it."""
        super().__init__()
        self.held, self.seen = held, 0.0

      def run(self) -> None:
        """Runs there."""
        for number in range(100):
          self.held.setProperty('angle', float(number))
          self.seen += self.held.property('angle').value()
    others = [Other(Dial()) for _ in range(3)]
    for one in others:
      one.start()
    for one in others:
      one.wait()
    self.assertEqual([one.seen for one in others], [4950.0] * 3)

  def test_a_connection_as_python_ends(self) -> None:
    """A connection Qt ends after Python is gone calls nothing of it: the
    program crashed there."""
    env = dict(os.environ, QT_QPA_PLATFORM='offscreen')
    env['PYTHONPATH'] = os.pathsep.join(path for path in sys.path if path)
    done = subprocess.run(
        [sys.executable, '-B', '-c', ENDING], env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    self.assertEqual((done.returncode, done.stdout.split()),
                     (0, [b'end']), done.stderr)
