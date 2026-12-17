"""
TestLedgerP120NamedCalls tests a function of an object called by its name,
which had been refused until 2026-12-17 (the ledger's P120):
'QMetaObject.invokeMethod(item, "start")', with its like
'QMetaObject.newInstance', 'QMetaMethod.invoke' and
'QMetaMethod.invokeOnGadget', and 'qReturnArg', which names the place for
what the function gives.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import ctypes
import sys
import threading
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.dispatch import overload
from worktoy.work_test import BaseTest

from cutienator.cute import NamedCall, Signal, Slot, quint8
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

ITEM = b"""
import QtQml
QtObject {
  property int count: 0
  signal told(int x)
  function start() { count += 1 }
  function add(a, b) { return a + b }
  function half(x) { return x / 2 }
  function typed(a: int, b: string): string { return b + a }
  function whole(x: int): int { return x * 2 }
  function list() { return [1, 'a', {b: 2}] }
  function nothing() {}
  function sort(x) { return typeof x }
  function same(o: QtObject): QtObject { return o }
}
"""


class TestLedgerP120NamedCalls(BaseTest):
  """Tests of the functions called by their names."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests, and a class with slots."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtCore import QCoreApplication, QObject, QPoint, Qt
    from cutienator.QtWidgets import QApplication, QWidget
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

    class Own(QObject):
      """An object of a program whose slots are called by their names."""
      said = Signal(int)

      def __init__(self) -> None:
        """An empty list of what the slots were handed."""
        QObject.__init__(self)
        self.heard = []

      @Slot()
      def plain(self) -> None:
        """Takes nothing."""
        self.heard.append(threading.current_thread().name)

      @Slot(int)
      def more(self, number: int) -> int:
        """Gives one more."""
        self.heard.append(number)
        return number + 1

      @Slot
      @overload(float)
      def take(self, number: float) -> None:
        """Takes a float."""
        self.heard.append(('float', number))

      @Slot
      @overload(str)
      def take(self, text: str) -> None:
        """Takes a text."""
        self.heard.append(('str', text))

      @Slot(QWidget, QPoint, Qt.AlignmentFlag, list, dict, bytes)
      def many(self, *args: Any) -> None:
        """Takes one of each sort."""
        self.heard.append(args)

      @Slot()
      def fails(self) -> None:
        """Raises."""
        raise ValueError('mine')

      def unmarked(self) -> None:
        """No slot."""
        self.heard.append('unmarked')

    cls.Own = Own

  def _item(self) -> Any:
    """Gives an object QML made, with functions written in QML."""
    if 'QtQml' not in Rituals.getInstalledParts():
      raise SkipTest('QtQml is not installed here')
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    self.engine = QQmlEngine()
    self.component = QQmlComponent(self.engine)
    self.component.setData(ITEM, '')
    item = self.component.create()
    self.assertIsNotNone(item, self.component.errorString())
    return item

  def _warned(self, call: Any) -> List[str]:
    """Gives what Qt writes while something is called."""
    from cutienator.QtCore import qInstallMessageHandler
    texts = []
    before = qInstallMessageHandler(
        lambda kind, context, text: texts.append(text))
    try:
      call()
    finally:
      qInstallMessageHandler(before)
    return texts

  @staticmethod
  def _method(target: Any, signature: str) -> Any:
    """Gives a method of an object by its signature."""
    meta = target.metaObject()
    return meta.method(meta.indexOfMethod(signature))

  #@ invokeMethod, A FUNCTION WRITTEN IN QML

  def test_function_of_qml(self) -> None:
    """One with no arguments, at once and later, and a signal."""
    from cutienator.QtCore import QMetaObject, Qt
    item = self._item()
    invoke = QMetaObject.invokeMethod
    self.assertIs(invoke(item, 'start'), True)
    self.assertEqual(item.property('count').value(), 1)
    queued = Qt.ConnectionType.QueuedConnection
    self.assertIs(invoke(item, 'start', queued), True)
    self.assertEqual(item.property('count').value(), 1)
    self.app.processEvents()
    self.assertEqual(item.property('count').value(), 2)
    self.assertIs(invoke(item, 'add', 3, 4), True)
    self.assertIs(invoke(item, 'told', 5), True)

  def test_what_qml_gives(self) -> None:
    """What the function gives comes back beside the answer, of the type
    asked for."""
    from cutienator.QtCore import QMetaObject, QObject, QVariant, qReturnArg
    item = self._item()
    invoke = QMetaObject.invokeMethod
    self.assertEqual(invoke(item, 'add', qReturnArg(int), 3, 4), (True, 7))
    done, given = invoke(item, 'add', qReturnArg(float), 3, 4)
    self.assertEqual((given, type(given)), (7.0, float))
    self.assertEqual(
        invoke(item, 'add', qReturnArg(object), 'a', 'b'), (True, 'ab'))
    self.assertEqual(invoke(item, 'half', qReturnArg(int), 10), (True, 5))
    self.assertEqual(
        invoke(item, 'typed', qReturnArg(str), 3, 'x'), (True, 'x3'))
    self.assertEqual(
        invoke(item, 'list', qReturnArg(list)), (True, [1, 'a', {'b': 2}]))
    self.assertEqual(
        invoke(item, 'nothing', qReturnArg(object)), (True, None))
    other = QObject()
    self.assertIs(invoke(item, 'same', qReturnArg(QObject), other)[1], other)
    self.assertEqual(
        invoke(item, 'same', qReturnArg(QObject), None), (True, None))
    answer = QVariant()
    self.assertIs(invoke(item, 'add', qReturnArg(answer), 3, 4), True)
    self.assertEqual(answer.value(), 7)
    _, box = invoke(item, 'add', qReturnArg(QVariant), 3, 4)
    self.assertIsInstance(box, QVariant)

  def test_qml_gives_something_else(self) -> None:
    """A function of QML says no type, so it is called, and what is of
    another type than asked for raises."""
    from cutienator.QtCore import QMetaObject, qReturnArg
    item = self._item()
    invoke = QMetaObject.invokeMethod
    for asked, name, args in (
        (str, 'add', (3, 4)), (int, 'half', (5,)), (int, 'nothing', ()),
        (int, 'add', ('a', 'b')), (bool, 'add', (3, 4))):
      with self.subTest(asked=asked, name=name):
        with self.assertRaises(TypeError) as caught:
          invoke(item, name, qReturnArg(asked), *args)
        self.assertIn('was called and gave', str(caught.exception))
    with self.assertRaises(OverflowError):
      invoke(item, 'add', qReturnArg(quint8), 200, 100)

  def test_values_for_qml(self) -> None:
    """Every value Qt has a QVariant of reaches a function of QML."""
    from cutienator.QtCore import QMetaObject, QObject, QPoint, QVariant, Qt
    from cutienator.QtCore import qReturnArg
    item = self._item()
    for value, sort in (
        (5, 'number'), (2.5, 'number'), ('a', 'string'), (True, 'boolean'),
        (None, 'undefined'), ([1, 'a'], 'object'), ({'a': 1}, 'object'),
        (QPoint(1, 2), 'object'), (QObject(), 'object'),
        (Qt.Key.Key_A, 'number'), (QVariant(7), 'number'),
        (QVariant('a'), 'string')):
      with self.subTest(value=value):
        self.assertEqual(QMetaObject.invokeMethod(
            item, 'sort', qReturnArg(str), value), (True, sort))
    with self.assertRaises(TypeError):
      QMetaObject.invokeMethod(item, 'sort', object())

  #@ invokeMethod, FUNCTIONS OF QT AND OF A PROGRAM

  def test_function_of_qt(self) -> None:
    """Slots of Qt, each argument made what the slot asks for."""
    from cutienator.QtCore import QMetaObject, QTimer, Qt, qReturnArg
    from cutienator.QtGui import QColor
    from cutienator.QtWidgets import QLabel, QListWidget, QSlider, QSpinBox
    from cutienator.QtWidgets import QTextEdit
    invoke = QMetaObject.invokeMethod
    timer, label, spin = QTimer(), QLabel(), QSpinBox()
    edit, slider, listed = QTextEdit(), QSlider(), QListWidget()
    self.assertTrue(invoke(timer, 'start', 500))
    self.assertEqual((timer.interval(), timer.isActive()), (500, True))
    self.assertTrue(invoke(timer, 'stop'))
    self.assertFalse(timer.isActive())
    self.assertTrue(invoke(label, 'setText', 'hello'))
    self.assertEqual(label.text(), 'hello')
    #  'setNum(int)' and 'setNum(double)': the one that fits best.
    self.assertTrue(invoke(label, 'setNum', 5))
    self.assertEqual(label.text(), '5')
    self.assertTrue(invoke(label, 'setNum', 2.5))
    self.assertEqual(label.text(), '2.5')
    self.assertTrue(invoke(spin, 'setValue', quint8(7)))
    self.assertEqual(spin.value(), 7)
    self.assertTrue(invoke(edit, 'setFontPointSize', 20))
    self.assertEqual(edit.fontPointSize(), 20.0)
    self.assertTrue(invoke(edit, 'setTextColor', QColor('red')))
    self.assertEqual(edit.textColor().name(), '#ff0000')
    for given in (Qt.Orientation.Horizontal, 1, 'Horizontal'):
      slider.setOrientation(Qt.Orientation.Vertical)
      self.assertTrue(invoke(slider, 'setOrientation', given))
      self.assertIs(slider.orientation(), Qt.Orientation.Horizontal)
    listed.addItem('a')
    self.assertTrue(invoke(listed, 'scrollToItem', listed.item(0)))
    self.assertTrue(invoke(listed, 'scrollToItem', None))
    model = listed.model()
    self.assertEqual(
        invoke(model, 'rowCount', qReturnArg(int)), (True, 1))
    role = Qt.ItemDataRole.DisplayRole
    self.assertEqual(invoke(
        model, 'data', qReturnArg(str), model.index(0, 0), role),
        (True, 'a'))

  def test_function_of_a_program(self) -> None:
    """A method under '@Slot', what it gives and what it raises."""
    from cutienator.QtCore import QMetaObject, QPoint, Qt, qReturnArg
    from cutienator.QtWidgets import QLabel
    invoke = QMetaObject.invokeMethod
    own, label = self.Own(), QLabel()
    self.assertTrue(invoke(own, 'plain'))
    self.assertEqual(invoke(own, 'more', qReturnArg(int), 5), (True, 6))
    self.assertTrue(invoke(own, 'take', 3))
    self.assertTrue(invoke(own, 'take', 'a'))
    self.assertEqual(own.heard[1:], [5, ('float', 3.0), ('str', 'a')])
    both = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
    self.assertTrue(invoke(
        own, 'many', label, QPoint(1, 2), both, (1, 'b'), {'a': 2}, b'x'))
    handed = own.heard[-1]
    self.assertIs(handed[0], label)
    self.assertEqual((handed[1].x(), handed[1].y()), (1, 2))
    self.assertEqual(handed[2:], (both, [1, 'b'], {'a': 2}, b'x'))
    own.said.connect(own.heard.append)
    self.assertTrue(invoke(own, 'said', 9))
    self.assertEqual(own.heard[-1], 9)
    with self.assertRaises(ValueError):
      invoke(own, 'fails')

  def test_no_such_function(self) -> None:
    """Qt gives False and says which functions there are."""
    from cutienator.QtCore import QMetaObject, QTimer, Qt, qReturnArg
    from cutienator.QtWidgets import QSlider, QSpinBox
    invoke = QMetaObject.invokeMethod
    own, spin, slider = self.Own(), QSpinBox(), QSlider()
    for target, name, args in (
        (QTimer(), 'begin', ()), (QTimer(), 'start()', ()),
        (QTimer(), 'start', (1, 2)), (spin, 'setValue', ('8',)),
        (spin, 'setValue', (2.5,)), (spin, 'setValue', (2 ** 40,)),
        (spin, 'setValue', (None,)), (own, 'unmarked', ()),
        (slider, 'setOrientation', (Qt.Key.Key_A,)),
        (slider, 'setOrientation', (77,))):
      with self.subTest(name=name, args=args):
        given = []
        warned = self._warned(
            lambda: given.append(invoke(target, name, *args)))
        self.assertEqual(given, [False])
        self.assertIn('No such method', ' '.join(warned))
        self.assertIn('::%s(' % name, ' '.join(warned))
    self.assertEqual((spin.value(), own.heard), (0, []))
    self.assertIs(invoke(None, 'start'), False)
    self.assertEqual(
        invoke(None, 'start', qReturnArg(int)), (False, None))

  def test_function_gives_another_type(self) -> None:
    """A function of C++ says what it gives: it is not called where that is
    not the type asked for."""
    from cutienator.QtCore import QMetaObject, QSize, qReturnArg
    from cutienator.QtWidgets import QListWidget
    own, listed, given = self.Own(), QListWidget(), []
    invoke = QMetaObject.invokeMethod
    warned = self._warned(lambda: given.extend((
        invoke(own, 'more', qReturnArg(str), 5),
        invoke(own, 'more', qReturnArg(bool), 5),
        invoke(own, 'plain', qReturnArg(object)),
        invoke(listed.model(), 'index', qReturnArg(QSize()), 0, 0))))
    self.assertEqual(given, [(False, None)] * 3 + [False])
    self.assertEqual(len(warned), 4)
    self.assertEqual(own.heard, [])

  def test_other_thread(self) -> None:
    """A call waited for, one made later, and one from a thread of
    Python."""
    from cutienator.QtCore import QMetaObject, QThread, Qt, qReturnArg
    invoke = QMetaObject.invokeMethod
    blocking = Qt.ConnectionType.BlockingQueuedConnection
    own, worker = self.Own(), QThread()
    worker.start()
    try:
      own.moveToThread(worker)
      self.assertEqual(
          invoke(own, 'more', blocking, qReturnArg(int), 5), (True, 6))
      self.assertTrue(invoke(own, 'plain', blocking))
      self.assertNotEqual(own.heard[-1], threading.current_thread().name)
    finally:
      worker.quit()
      worker.wait()
    here, given = self.Own(), []
    other = threading.Thread(
        target=lambda: given.append(invoke(here, 'more', 8)))
    other.start()
    other.join()
    self.assertEqual((given, here.heard), ([True], []))
    self.app.processEvents()
    self.assertEqual(here.heard, [8])
    #  Qt sees that it would wait for itself.
    self._warned(lambda: given.append(invoke(here, 'more', blocking, 8)))
    self.assertIs(given[-1], False)

  def test_older_functions(self) -> None:
    """A QGenericArgument goes to Qt's older function, the empty ones filled
    in as in C++."""
    from cutienator.QtCore import QGenericArgument, QMetaObject, QObject
    from cutienator.QtCore import Qt
    from cutienator.QtWidgets import QSpinBox
    invoke, spin = QMetaObject.invokeMethod, QSpinBox()
    direct = Qt.ConnectionType.DirectConnection
    five, six = ctypes.c_int(5), ctypes.c_int(6)
    self.assertTrue(invoke(spin, 'setValue', QGenericArgument('int', five)))
    self.assertEqual(spin.value(), 5)
    self.assertTrue(
        invoke(spin, 'setValue', direct, QGenericArgument('int', six)))
    self.assertEqual(spin.value(), 6)
    method = self._method(spin, 'setValue(int)')
    self.assertTrue(method.invoke(spin, QGenericArgument('int', five)))
    self.assertEqual(spin.value(), 5)
    with self.assertRaises(TypeError):
      invoke(spin, 'setValue', QGenericArgument('int', five), 5)
    nothing = (ctypes.c_void_p * 1)()
    made = QMetaObject.staticMetaObject(QObject).newInstance(
        QGenericArgument('QObject*', nothing))
    self.assertIsInstance(made, QObject)
    made.deleteLater()

  def test_too_many_arguments(self) -> None:
    """20 arguments are handed over, 21 refused."""
    from cutienator.QtCore import QMetaObject, QTimer
    timer, given = QTimer(), []
    warned = self._warned(lambda: given.append(
        QMetaObject.invokeMethod(timer, 'start', *range(20))))
    self.assertEqual((given, len(warned)), ([False], 1))
    with self.assertRaises(TypeError):
      QMetaObject.invokeMethod(timer, 'start', *range(21))

  def test_function_itself(self) -> None:
    """The form taking a function of Python gives its value back too."""
    from cutienator.QtCore import QMetaObject, QObject, QPoint, Qt
    from cutienator.QtCore import qReturnArg
    invoke, target = QMetaObject.invokeMethod, QObject()
    self.assertEqual(
        invoke(target, lambda: 42, qReturnArg(int)), (True, 42))
    self.assertEqual(
        invoke(target, lambda x: x * 2, qReturnArg(str), 'ab'),
        (True, 'abab'))
    self.assertEqual(
        invoke(target, lambda: [1, 'a'], qReturnArg(object)),
        (True, [1, 'a']))
    point = QPoint()
    self.assertIs(
        invoke(target, lambda: QPoint(3, 4), qReturnArg(point)), True)
    self.assertEqual((point.x(), point.y()), (3, 4))
    self.assertEqual(invoke(
        target, lambda: 42, Qt.ConnectionType.QueuedConnection,
        qReturnArg(int)), (False, None))
    with self.assertRaises(TypeError):
      invoke(target, lambda: 'a', qReturnArg(int))

  def test_no_empty_value(self) -> None:
    """A type Qt makes no empty value of is refused before the call: C++
    would write into no object. An object there is takes it."""
    from cutienator.QtCore import QLatin1Char, QMetaObject, QObject
    from cutienator.QtCore import qReturnArg
    invoke, target, called = QMetaObject.invokeMethod, QObject(), []

    def give() -> Any:
      """Gives a letter."""
      called.append(1)
      return QLatin1Char('b')

    with self.assertRaises(TypeError):
      self._warned(lambda: invoke(target, give, qReturnArg(QLatin1Char)))
    self.assertEqual(called, [])
    letter = QLatin1Char('a')
    self.assertIs(invoke(target, give, qReturnArg(letter)), True)
    self.assertEqual(letter.toLatin1(), QLatin1Char('b').toLatin1())

  #@ THE LIKE OF IT

  def test_method(self) -> None:
    """'QMetaMethod.invoke', and the uses Qt does not look at."""
    from cutienator.QtCore import QMetaMethod, QTimer, Qt, qReturnArg
    from cutienator.QtWidgets import QLabel
    timer, own = QTimer(), self.Own()
    start = self._method(timer, 'start(int)')
    self.assertIs(start.invoke(timer, 5), True)
    self.assertEqual(timer.interval(), 5)
    direct = Qt.ConnectionType.DirectConnection
    self.assertIs(start.invoke(timer, direct, 7), True)
    self.assertEqual(timer.interval(), 7)
    more = self._method(own, 'more(qlonglong)')
    self.assertEqual(more.invoke(own, qReturnArg(int), 5), (True, 6))
    #  Qt would call it on any object, and read past the end of its types.
    with self.assertRaises(TypeError):
      start.invoke(QLabel(), 5)
    with self.assertRaises(TypeError):
      start.invoke(timer, 5, 6)
    given = []
    self._warned(lambda: given.extend(
        (start.invoke(timer), start.invoke(timer, 'a'))))
    self.assertEqual(given, [False, False])
    self.assertIs(start.invoke(None, 5), False)
    self.assertIs(QMetaMethod().invoke(timer, 5), False)

  def test_new_instance(self) -> None:
    """'QMetaObject.newInstance' makes an object of the class."""
    from cutienator.QtCore import QMetaObject, QObject, QTimer
    meta, parent = QMetaObject.staticMetaObject(QObject), QObject()
    made = meta.newInstance(parent)
    self.assertIs(made.parent(), parent)
    alone = meta.newInstance()
    self.assertIsNone(alone.parent())
    alone.deleteLater()
    self.assertIsNone(meta.newInstance(5))
    #  Qt marks no constructor of QTimer 'Q_INVOKABLE'.
    self.assertIsNone(
        QMetaObject.staticMetaObject(QTimer).newInstance(parent))

  def test_value_class(self) -> None:
    """'QMetaMethod.invokeOnGadget' calls a method of a value."""
    if 'QtPositioning' not in Rituals.getInstalledParts():
      raise SkipTest('QtPositioning is not installed here')
    from cutienator.QtCore import QMetaMethod, QMetaObject, QPoint
    from cutienator.QtCore import qReturnArg
    from cutienator.QtPositioning import QGeoCircle, QGeoCoordinate
    from cutienator.QtPositioning import QGeoShape
    meta = QMetaObject.staticMetaObject(QGeoCoordinate)
    far = meta.method(meta.indexOfMethod('distanceTo(QGeoCoordinate)'))
    here, there = QGeoCoordinate(55.0, 12.0), QGeoCoordinate(56.0, 12.0)
    self.assertEqual(
        far.invokeOnGadget(here, qReturnArg(float), there),
        (True, here.distanceTo(there)))
    self.assertIs(far.invokeOnGadget(None, there), False)
    self.assertIs(QMetaMethod().invokeOnGadget(here, there), False)
    with self.assertRaises(TypeError):
      far.invokeOnGadget(QPoint(1, 2), there)
    with self.assertRaises(TypeError):
      far.invokeOnGadget(here, there, there)
    #  A method of the class it is built on.
    meta = QMetaObject.staticMetaObject(QGeoShape)
    inside = meta.method(meta.indexOfMethod('contains(QGeoCoordinate)'))
    circle = QGeoCircle(here, 5000.0)
    self.assertEqual(inside.invokeOnGadget(
        circle, qReturnArg(bool), here), (True, True))
    self.assertEqual(inside.invokeOnGadget(
        circle, qReturnArg(bool), there), (True, False))

  def test_return_arg(self) -> None:
    """'qReturnArg' takes a type or an object C++ can write into."""
    from cutienator.QtCore import QObject, QPoint, qReturnArg
    for asked in (int, str, object, QPoint, QObject, quint8, list):
      made = qReturnArg(asked)
      self.assertIs(made.__asked_type__, asked)
      self.assertIsNone(made.data)
      self.assertIs(copy.copy(made).__asked_type__, asked)
    point = QPoint(3, 4)
    made = qReturnArg(point)
    self.assertEqual(
        (made.name, made.data), ('QPoint', point._addressAs('QPoint')))
    self.assertIs(copy.copy(made).__kept_place__, point)
    for wrong in (5, 'a', None, [1], QObject(), object(), type(self)):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          qReturnArg(wrong)

  def test_every_type(self) -> None:
    """There is a way to hand over each type a method of QtCore and
    QtWidgets takes."""
    import importlib
    from cutienator.QtCore import QMetaObject
    from cutienator.cute._signal import ENUMERATION, IS_POINTER, NUMBERS
    from cutienator.cute._signal import POINTER_TO_QOBJECT
    missing, count = [], 0
    for partName in ('QtCore', 'QtWidgets'):
      pack = importlib.import_module('cutienator.%s' % partName)
      for name in pack.__all__:
        cls = getattr(pack, name, None)
        if not isinstance(cls, type) or not isinstance(
            getattr(cls, '__qt_class__', None), str):
          continue
        try:
          meta = QMetaObject.staticMetaObject(cls)
        except (TypeError, NotImplementedError):
          continue
        for at in range(meta.methodOffset(), meta.methodCount()):
          method = meta.method(at)
          for index in range(method.parameterCount()):
            count += 1
            typeId = method.parameterType(index)
            if not typeId:
              #  A reference, or a class the header only names: by name.
              self.assertIsNotNone(Signal._findUntyped(method, index, 0))
              continue
            flags = Signal._askMetaType(typeId)[0]
            if typeId in NUMBERS or typeId in (10, 31, 39, 41):
              continue
            if flags & (ENUMERATION | POINTER_TO_QOBJECT):
              continue
            if flags & IS_POINTER:
              self.assertIsNotNone(Signal._findPythonType(typeId))
            elif NamedCall._findValueClass(typeId) is None:
              missing.append(name)
    self.assertGreater(count, 600)
    self.assertEqual(missing, [])
