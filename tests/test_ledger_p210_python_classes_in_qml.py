"""
The ledger's P210: classes of a program in QML. The enumerating classes
written in one go into its meta-object, QML calls what one writes of
QQmlParserStatus and QQmlPropertyValueSource, it may have attached
properties, a meta-object may be a type of its own, and
'QQmlIncubationController.incubateWhile' takes a flag, no address.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import os
import subprocess
import sys
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.dispatch import overload  # NOQA
from worktoy.keenum import Kee  # NOQA
from worktoy.waitaminute.meta import MissingImplementation  # NOQA

from cutienator.cute import ClassInfo, CuteFlags, CuteNum  # NOQA
from cutienator.cute import Property, Signal  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QMetaEnum  # NOQA
from cutienator.QtCore import QMetaObject, QObject, QTimer, QUrl, Qt  # NOQA
from cutienator.QtGui import QWindow  # NOQA
from cutienator.QtQml import QQmlComponent, QQmlEngine  # NOQA
from cutienator.QtQml import QQmlIncubationController  # NOQA
from cutienator.QtQml import QQmlIncubator, QQmlParserStatus  # NOQA
from cutienator.QtQml import QQmlProperty, QQmlPropertyValueSource  # NOQA
from cutienator.QtQml import qmlAttachedPropertiesObject  # NOQA
from cutienator.QtQml import qmlRegisterType  # NOQA
from cutienator.QtQml import qmlRegisterUncreatableMetaObject  # NOQA
from cutienator.QtQml import qmlRegisterUncreatableType  # NOQA
from cutienator.QtQuick import QQuickItem  # NOQA
from cutienator.QtWidgets import QApplication, QPushButton  # NOQA
from cutienator.QtWidgets import QSizePolicy, QWidget  # NOQA

#  A program that ends with its engine and its objects still there.
ENDING = '''
import sys
from cutienator.QtCore import QObject, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtQml import QQmlComponent, QQmlEngine, QQmlParserStatus
from cutienator.QtQml import QQmlPropertyValueSource, qmlRegisterType
app = QGuiApplication(sys.argv[:1])
class Page(QObject, QQmlParserStatus, QQmlPropertyValueSource):
  @staticmethod
  def qmlAttachedProperties(object) -> QObject:
    return QObject(object)
  def classBegin(self) -> None:
    pass
  def componentComplete(self) -> None:
    print('complete')
  def setTarget(self, prop) -> None:
    self.prop = prop
    print(prop.name())
qmlRegisterType(Page, 'Ending', 1, 0, 'Page')
engine = QQmlEngine()
component = QQmlComponent(engine)
component.setData(b"""import QtQml
import Ending 1.0
Page { property int n; Page on n {} Page.objectName: "x"
  Component.onDestruction: console.log(Page.objectName) }""", QUrl())
made = component.create()
'''


class Kinds:
  """A plain class of Python with an enumerating class of its own."""

  class Mixed(CuteNum):
    """One written beside the class of Qt."""
    Mix = Kee[int](9)


class Item(QObject, Kinds):
  """A class of a program with enumerating classes."""

  class Kind(CuteNum):
    """What it is."""
    One = Kee[int](1)
    Two = Kee[int](-2)

  class Look(CuteFlags):
    """How it looks."""
    Bold = 1
    Slanted = 2

  class Closed(CuteNum, scoped=True):
    """One whose names stay inside it."""
    Shut = Kee[int](11)

  class Wide(CuteNum):
    """One of 64 bits."""
    Big = Kee[int](1 << 40)

  class Most(CuteNum):
    """The most 64 bits hold."""
    Largest = Kee[int]((1 << 64) - 1)

  class Beyond(CuteNum):
    """What 64 bits do not hold."""
    Far = Kee[int](1 << 64)

  class Texts(CuteNum):
    """No numbers."""
    Text = Kee[str]('text')

  Policy = QSizePolicy.Policy
  kindChanged = Signal()
  _kind = Kind.One

  @Property(Kind, notify=kindChanged)
  def kind(self) -> Kind:
    """What it is."""
    return self._kind

  @kind.setter
  def kind(self, kind: Kind) -> None:
    """Sets it."""
    self._kind = kind
    self.kindChanged.emit()


class Sub(Item):
  """A class built on one of the program."""

  class Kind(CuteNum):
    """One hiding that of the class it is built on."""
    Three = Kee[int](3)


class Teller(QObject, QQmlParserStatus):
  """Notes what QML calls."""
  told = []  # type: list
  nChanged = Signal()
  _n = 0

  @Property(int, notify=nChanged)
  def n(self) -> int:
    """A number."""
    return self._n

  @n.setter
  def n(self, n: int) -> None:
    """Sets it."""
    self._n = n
    Teller.told.append(('n', n))

  def classBegin(self) -> None:
    """Before anything is set."""
    Teller.told.append(('begin', self._n))

  def componentComplete(self) -> None:
    """After everything is set."""
    Teller.told.append(('complete', self._n))


class Dice(QObject, QQmlPropertyValueSource):
  """Gives a property its value."""

  def setTarget(self, prop: QQmlProperty) -> None:
    """Writes 4 into it, and keeps it."""
    self.prop = prop
    prop.write(4)


class Both(Teller, QQmlPropertyValueSource):
  """Both interfaces of QML in one class."""

  def setTarget(self, prop: QQmlProperty) -> None:
    """Notes the property."""
    Teller.told.append(('target', prop.name()))


class Area(QQuickItem, QQmlPropertyValueSource):
  """A QQuickItem is a QQmlParserStatus in C++, and no value source."""

  def setTarget(self, prop: QQmlProperty) -> None:
    """Notes the property."""
    Teller.told.append(('target', prop.name()))

  def componentComplete(self) -> None:
    """Notes it."""
    super().componentComplete()
    Teller.told.append('area')


class HostAttached(QObject):
  """What 'Host' attaches to an object."""
  levelChanged = Signal()
  _level = 0

  @Property(int, notify=levelChanged)
  def level(self) -> int:
    """A number."""
    return self._level

  @level.setter
  def level(self, level: int) -> None:
    """Sets it."""
    self._level = level
    self.levelChanged.emit()


class Host(QObject):
  """A class with attached properties."""

  @staticmethod
  def qmlAttachedProperties(object: QObject) -> HostAttached:
    """Makes them for an object."""
    return HostAttached(object)


class SubHost(Host):
  """One built on it."""


class QmlCase(unittest.TestCase):
  """What the tests here share."""

  #  How many modules of QML the tests have made: each has its own.
  __module_count__ = 0

  @classmethod
  def setUpClass(cls) -> None:
    """The one application, and an engine."""
    cls.app = QCoreApplication.instance() or QApplication(['p210'])
    cls.engine = QQmlEngine()

  def setUp(self) -> None:
    """Nothing is told yet."""
    del Teller.told[:]

  @classmethod
  def _register(cls, *classes: type) -> str:
    """Has classes be types of a module of their own; gives its name."""
    QmlCase.__module_count__ += 1
    module = 'P210x%d' % QmlCase.__module_count__
    for each in classes:
      qmlRegisterType(each, module, 1, 0, each.__name__)
    return module

  def _component(self, module: str, text: str) -> QQmlComponent:
    """The component of a QML text."""
    component = QQmlComponent(self.engine)
    head = 'import QtQuick\nimport %s 1.0\n' % module
    component.setData((head + text).encode(), QUrl())
    return component

  def _make(self, module: str, text: str) -> QObject:
    """Makes the object of a QML text."""
    component = self._component(module, text)
    self.assertFalse(component.isError(), component.errorString())
    made = component.create()
    self.assertIsNotNone(made, component.errorString())
    return made

  def _read(self, made: QObject, names: str) -> list:
    """The values of the properties of one letter each."""
    return [made.property(name).value() for name in names]


class TestEnumeratingClasses(QmlCase):
  """'Q_ENUM' and 'Q_FLAG' for the classes of a program."""

  def test_qml_reads_the_members(self) -> None:
    """By the class and by the enumerating class, the flags joined: all
    were 'undefined'."""
    module = self._register(Item)
    made = self._make(module, """Item {
      property int a: Item.Two; property int b: Item.Kind.One
      property int c: Item.Bold | Item.Slanted; property int d: Item.Mix
      property int e: Item.Closed.Shut
      property bool f: kind === Item.Two; kind: Item.Two }""")
    self.assertEqual(self._read(made, 'abcdef'), [-2, 1, 3, 9, 11, True])
    self.assertIs(made.kind, Item.Kind.Two)

  def test_qml_keeps_32_bits(self) -> None:
    """As for a class of C++: of a wider number QML has the lower half."""
    made = self._make(self._register(Item),
                      'Item { property double a: Item.Big }')
    self.assertEqual(self._read(made, 'a'), [0])

  def test_names_kept_inside(self) -> None:
    """The class info of Qt keeps the names of a scoped one inside it, and
    leaves those of the others."""

    class Closed(QObject, RegisterEnumClassesUnscoped='false'):
      """A class of a program."""

      class Door(CuteNum, scoped=True):
        """A scoped one."""
        Ajar = Kee[int](1)

      class Wall(CuteNum):
        """Another."""
        Brick = Kee[int](2)

    made = self._make(self._register(Closed), """Closed {
      property bool a: Closed.Ajar === undefined
      property int b: Closed.Door.Ajar; property int c: Closed.Brick }""")
    self.assertEqual(self._read(made, 'abc'), [True, 1, 2])

  def test_the_meta_object(self) -> None:
    """What Qt is told of each, that of an object as that of the class."""
    meta = QMetaObject.staticMetaObject(Item)
    found = {}
    for index in range(meta.enumeratorOffset(), meta.enumeratorCount()):
      each = meta.enumerator(index)
      self.assertEqual(each.scope(), 'Item')
      found[each.name()] = (
          each.isFlag(), each.isScoped(), each.is64Bit(),
          {each.key(i): each.value64(i) for i in range(each.keyCount())})
    self.assertEqual(found, {
        'Mixed': (False, False, False, {'Mix': 9}),
        'Kind': (False, False, False, {'One': 1, 'Two': (1 << 64) - 2}),
        'Look': (True, False, False, {'Bold': 1, 'Slanted': 2}),
        'Closed': (False, True, False, {'Shut': 11}),
        'Wide': (False, False, True, {'Big': 1 << 40}),
        'Most': (False, False, True, {'Largest': (1 << 64) - 1}),
    })
    self.assertEqual(Item().metaObject().enumeratorCount(),
                     meta.enumeratorCount())

  def test_a_class_built_on_it(self) -> None:
    """Its list holds its own alone, on that of the other, as moc's."""
    meta = QMetaObject.staticMetaObject(Sub)
    above = QMetaObject.staticMetaObject(Item).enumeratorCount()
    self.assertEqual(meta.enumeratorOffset(), above)
    self.assertEqual(meta.enumeratorCount(), above + 1)
    made = self._make(self._register(Sub), """Sub {
      property int a: Sub.Kind.Three; property int b: Sub.Two }""")
    self.assertEqual(self._read(made, 'ab'), [3, -2])

  def test_from_type(self) -> None:
    """'QMetaEnum.fromType' finds one of a program, one of a class written
    in a function too, and refuses one no list holds."""

    class Inside(QPushButton):
      """A class Qt has a list of enumerators for."""

      class Side(CuteFlags):
        """Flags."""
        Left = 1
        Right = 2

    self.assertEqual(QMetaEnum.fromType(Item.Kind).key(1), 'Two')
    self.assertEqual(QMetaEnum.fromType(Sub.Kind).key(0), 'Three')
    side = QMetaEnum.fromType(Inside.Side)
    self.assertEqual(side.keysToValue('Left|Right'), (3, True))
    self.assertEqual(QMetaEnum.fromType(Qt.AlignmentFlag).scope(), 'Qt')
    for each in (Item.Texts, Item.Beyond):
      with self.assertRaises(TypeError):
        QMetaEnum.fromType(each)

  def test_from_type_with_class_infos(self) -> None:
    """The list of a class is made anew as it is given class infos, and
    'fromType' finds that one: it gave one with no class info."""

    @ClassInfo(Author='Somebody')
    class Told(QObject):
      """A class of a program."""

      class Kind(CuteNum):
        """What it is."""
        One = Kee[int](1)

    meta = QMetaEnum.fromType(Told.Kind).enclosingMetaObject()
    self.assertGreaterEqual(meta.indexOfClassInfo('Author'), 0)

  def test_left_to_python(self) -> None:
    """What C++ could not have, and one only bound to a name, are not
    told, and the class is made as before."""
    meta = QMetaObject.staticMetaObject(Item)
    for name in ('Texts', 'Beyond', 'Policy'):
      self.assertEqual(meta.indexOfEnumerator(name), -1, name)
    self.assertEqual(Item.Texts.Text.value, 'text')

  def test_an_object_of_no_cute_plus_plus_class(self) -> None:
    """A QHttpServer Python makes is of the class of Qt itself: it is made,
    and tells of its enumerating class."""
    try:
      from cutienator.QtHttpServer import QHttpServer
    except ImportError as error:
      self.skipTest(str(error))

    class Server(QHttpServer):
      """A class of a program."""

      class State(CuteNum):
        """Whether it is there."""
        Up = Kee[int](1)

    meta = Server().metaObject()
    self.assertEqual(meta.enumerator(meta.enumeratorOffset()).key(0), 'Up')


class TestPartsOfAnObject(QmlCase):
  """QQmlParserStatus and QQmlPropertyValueSource beside a QObject."""

  def test_a_value_source(self) -> None:
    """'Dice on n {}' was refused: 'cannot operate on'."""
    made = self._make(self._register(Dice),
                      'QtObject { property int n; Dice on n {} }')
    self.assertEqual(self._read(made, 'n'), [4])

  def test_registered_twice(self) -> None:
    """QML asks the type registered last where the parts lie, though it
    makes no object of that one."""
    module = self._register(Dice)
    qmlRegisterUncreatableType(Dice, module, 1, 0, 'NoDice', 'None here.')
    made = self._make(module, 'QtObject { property int n; Dice on n {} }')
    self.assertEqual(self._read(made, 'n'), [4])

  def test_a_parser_status(self) -> None:
    """Begun before anything is set and completed after everything, the
    inner object first; neither was called."""
    self._make(self._register(Teller),
               'Teller { n: 7; property var kid: Teller { n: 8 } }')
    self.assertEqual(Teller.told, [
        ('begin', 0), ('begin', 0), ('n', 8), ('n', 7), ('complete', 8),
        ('complete', 7)])

  def test_both_in_one(self) -> None:
    """Each finds its own functions, in a class two steps away too."""
    self._make(self._register(Both),
               'Both { property int k; Both on k { n: 9 } }')
    self.assertEqual(Teller.told, [
        ('begin', 0), ('begin', 0), ('n', 9), ('target', 'k'),
        ('complete', 9), ('complete', 0)])

  def test_beside_an_item(self) -> None:
    """A QQuickItem keeps the QQmlParserStatus it is in C++."""
    self._make(self._register(Area), 'Item { property int k; Area on k {} }')
    self.assertEqual(Teller.told, [('target', 'k'), 'area'])

  def test_made_by_the_program(self) -> None:
    """The object is a C++ QObject, and nobody calls the functions."""
    parent = QObject()
    made = Teller(parent)
    made.setObjectName('own')
    self.assertIs(parent.findChild(QObject, 'own'), made)
    self.assertEqual(Teller.told, [])
    with self.assertRaises(NotImplementedError):
      QQmlParserStatus.classBegin(made)

  def test_what_is_raised(self) -> None:
    """What '__init__' raises, before or after that of Qt's class, and what
    'classBegin' raises, is raised where Python was, and nothing else of
    the object is called."""
    called = []

    class Early(QObject, QQmlParserStatus):
      """Raises before there is a C++ object."""

      def __init__(self) -> None:
        """Raises."""
        raise ZeroDivisionError('early')

      def classBegin(self) -> None:
        """Notes it."""
        called.append('begin')

      def componentComplete(self) -> None:
        """Notes it."""
        called.append('complete')

    class Late(Early):
      """Raises after."""

      def __init__(self) -> None:
        """Raises."""
        QObject.__init__(self)
        raise ZeroDivisionError('late')

    class Begun(Early):
      """Raises as QML begins it."""

      def __init__(self) -> None:
        """Raises nothing."""
        QObject.__init__(self)

      def classBegin(self) -> None:
        """Raises."""
        raise ZeroDivisionError('begun')

    module = self._register(Early, Late, Begun)
    for name in ('Early', 'Late', 'Begun'):
      component = self._component(module, '%s {}' % name)
      with self.assertRaises(ZeroDivisionError) as raised:
        component.create()
      self.assertEqual(str(raised.exception), name.lower())
    self.assertEqual(called, [])

  def test_functions_to_write(self) -> None:
    """Both classes of Qt are abstract, here as in C++."""

    class Lazy(QObject, QQmlParserStatus):
      """Writes one of the two."""

      def classBegin(self) -> None:
        """Does nothing."""

    with self.assertRaises(MissingImplementation):
      self._register(Lazy)

  def test_the_other_order(self) -> None:
    """The C++ object would be no QObject: refused, with what to write."""
    with self.assertRaises(TypeError) as raised:
      type(QObject)('Turned', (QQmlPropertyValueSource, QObject), dict())
    self.assertIn('Write QObject first', str(raised.exception))

  def test_made_and_removed(self) -> None:
    """The parts go with the object, again and again."""
    module = self._register(Both)
    text = 'Both { property int k; Both on k { n: 9 } }'
    ended = []
    for index in range(200):
      made = self._make(module, text)
      made.destroyed.connect(lambda: ended.append(1))
      made.deleteLater()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(len(ended), 200)

  def test_the_end_of_the_program(self) -> None:
    """The engine and the objects are there as Python ends."""
    done = subprocess.run(
        [sys.executable, '-c', ENDING], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=120)
    self.assertEqual(done.returncode, 0, done.stderr.decode())
    self.assertEqual(done.stdout.decode().split(),
                     ['n', 'complete', 'complete'])


class TestAttachedProperties(QmlCase):
  """'Host.level: 5' on any object."""

  @classmethod
  def setUpClass(cls) -> None:
    """A module whose 'Host' QML makes no object of."""
    super().setUpClass()
    cls.module = cls._register(SubHost, HostAttached)
    qmlRegisterUncreatableType(
        Host, cls.module, 1, 0, 'Host', 'It is attached alone.')

  def test_set_and_read(self) -> None:
    """QML sets one, binds to it and hears it change; the program reads the
    very object, and a class built on 'Host' has the same."""
    made = self._make(self.module, """QtObject {
      Host.level: 5; property int a: Host.level + 1; property int b: 0
      property int c: SubHost.level; Host.onLevelChanged: b = Host.level
      }""")
    attached = qmlAttachedPropertiesObject(Host, made)
    self.assertIsInstance(attached, HostAttached)
    self.assertIs(attached.parent(), made)
    self.assertIs(qmlAttachedPropertiesObject(SubHost, made), attached)
    self.assertEqual(self._read(made, 'ac'), [6, 5])
    attached.level = 9
    self.assertEqual(self._read(made, 'abc'), [10, 9, 9])
    del attached
    gc.collect()
    self.assertEqual(qmlAttachedPropertiesObject(Host, made).level, 9)

  def test_asked_by_the_program(self) -> None:
    """None where there is none and none is to be made."""
    item = QObject()
    self.assertIsNone(qmlAttachedPropertiesObject(Host, item, False))
    attached = qmlAttachedPropertiesObject(Host, item)
    self.assertIs(qmlAttachedPropertiesObject(Host, item, False), attached)
    self.assertIsNone(qmlAttachedPropertiesObject(Host, None))
    with self.assertRaises(TypeError):
      qmlAttachedPropertiesObject(Item, item)

  def test_other_ways_to_write_it(self) -> None:
    """Under '@overload' as a cute function is, and as a method of the
    class, which hides that of the class it is built on."""

    class Formed(QObject):
      """Has forms."""

      @staticmethod
      @overload(QObject)
      def qmlAttachedProperties(object: QObject) -> HostAttached:
        """Makes one."""
        return HostAttached(object)

    class Hiding(Formed):
      """Is told the class."""

      @classmethod
      def qmlAttachedProperties(cls, object: QObject) -> HostAttached:
        """Makes another."""
        made = HostAttached(object)
        made.setObjectName(cls.__name__)
        return made

    item = QObject()
    attached = qmlAttachedPropertiesObject(Formed, item)
    self.assertIsInstance(attached, HostAttached)
    other = qmlAttachedPropertiesObject(Hiding, item)
    self.assertIsNot(other, attached)
    self.assertEqual(other.objectName(), 'Hiding')

  def test_the_class_has_to_be_said(self) -> None:
    """QML knows the properties by the return hint: one that is missing or
    names no QObject is refused as the class is registered."""

    class Mute(QObject):
      """No hint."""

      @staticmethod
      def qmlAttachedProperties(object: QObject):
        """Says nothing of what it gives."""
        return HostAttached(object)

    class Plain(QObject):
      """Another hint."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> int:
        """Gives a number."""
        return 5

    for each in (Mute, Plain):
      with self.assertRaises(TypeError) as raised:
        self._register(each)
      self.assertIn(each.__name__, str(raised.exception))

  def test_a_part_only_qml_makes(self) -> None:
    """QML would call 'classBegin' of an attached object at a place where
    one the program made has nothing."""

    class Late(QObject):
      """Its attached objects are of 'Teller'."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> Teller:
        """Makes one."""
        return Teller(object)

    with self.assertRaises(NotImplementedError):
      self._register(Late)

  def test_what_the_function_gives(self) -> None:
    """Another object than was said, what it raises, and an object that
    may go before the one it is for raise; None is said by QML."""
    other = QObject()

    class Wrong(QObject):
      """Gives a plain QObject."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> HostAttached:
        """Gives another class."""
        return QObject(object)

    class Raising(QObject):
      """Raises."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> HostAttached:
        """Raises."""
        raise ZeroDivisionError('attached')

    class Strange(QObject):
      """Gives the child of another object."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> HostAttached:
        """Gives it."""
        return HostAttached(other)

    class Loose(QObject):
      """Gives an object of no parent."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> HostAttached:
        """Gives it."""
        return HostAttached()

    class Empty(QObject):
      """Gives none."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> HostAttached:
        """Gives none."""
        return None

    module = self._register(Wrong, Raising, Strange, Loose, Empty)
    for name, error in (('Wrong', TypeError), ('Raising', ZeroDivisionError),
                        ('Strange', ValueError), ('Loose', ValueError)):
      component = self._component(module, 'QtObject { %s.level: 1 }' % name)
      with self.assertRaises(error):
        component.create()
    component = self._component(module, 'QtObject { Empty.level: 1 }')
    self.assertIsNone(component.create())
    self.assertIn('attached', component.errorString())

  def test_one_that_may_go(self) -> None:
    """A widget and a window, which a layout or 'setParent' gave another
    parent, and one whose 'deleteLater' was called, are refused: each ended
    the program as it was asked for again."""

    class Pane(QObject):
      """Its attached objects are widgets."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> QWidget:
        """Gives a widget."""
        return QWidget(object)

    class Frame(QObject):
      """Its attached objects are windows, which its hint leaves out."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> QObject:
        """Gives a window."""
        return QWindow(object)

    class Leaving(QObject):
      """Has Qt remove what it gives."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> HostAttached:
        """Gives one that goes."""
        made = HostAttached(object)
        made.deleteLater()
        return made

    for kind, holder, error in (
        (Pane, QWidget(), TypeError), (Frame, QWindow(), TypeError),
        (Leaving, QObject(), ValueError)):
      with self.subTest(kind=kind.__name__):
        with self.assertRaises(error):
          qmlAttachedPropertiesObject(kind, holder)
        self.assertIsNone(qmlAttachedPropertiesObject(kind, holder, False))

  def test_as_long_as_its_object(self) -> None:
    """QML goes on using it, so it stays though nobody holds it, and is
    removed with its object alone: QML read where it had been. One may be of
    a class of Qt."""

    class Timed(QObject):
      """Its attached objects are timers."""

      @staticmethod
      def qmlAttachedProperties(object: QObject) -> QTimer:
        """Gives a timer."""
        return QTimer(object)

    made = self._make(self._register(Timed),
                      'QtObject { Timed.interval: 70 }')
    gc.collect()
    timer = qmlAttachedPropertiesObject(Timed, made)
    self.assertEqual(timer.interval(), 70)
    for call in (timer.deleteLater, lambda: timer.setParent(None)):
      with self.assertRaises(RuntimeError):
        call()
    ended = []
    timer.destroyed.connect(lambda: ended.append(1))
    made.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(ended, [1])

  def test_a_class_of_qt_keeps_its_own(self) -> None:
    """One built on QQmlComponent has the attached object of that."""

    class Own(QQmlComponent):
      """A class of a program."""

    qmlRegisterUncreatableType(
        Own, self.module, 1, 0, 'Own', 'It is made by the program.')
    self.assertEqual(
        type(qmlAttachedPropertiesObject(Own, QObject())).__name__,
        'QQmlComponentAttached')


class TestMetaObjectAsType(QmlCase):
  """'qmlRegisterUncreatableMetaObject'."""

  def test_the_names_of_a_class_and_a_namespace(self) -> None:
    """QML reads the members and makes no object."""
    for name, held in (('Names', Item), ('Space', Qt)):
      qmlRegisterUncreatableMetaObject(
          QMetaObject.staticMetaObject(held), 'P210names', 1, 0, name,
          'It has names alone.')
    made = self._make('P210names', """QtObject {
      property int a: Names.Bold; property int b: Space.AlignRight }""")
    self.assertEqual(self._read(made, 'ab'), [1, 2])
    component = self._component('P210names', 'Names {}')
    self.assertIn('It has names alone.', component.errorString())

  def test_one_that_may_go(self) -> None:
    """QML keeps the address: one of an object QML made, whose engine may
    go, and a copy, which is Python's, are refused."""
    made = self._make(self._register(Dice), 'QtObject { property int n }')
    copy = QMetaObject(QMetaObject.staticMetaObject(Item))
    for meta in (made.metaObject(), copy):
      with self.assertRaises(ValueError):
        qmlRegisterUncreatableMetaObject(
            meta, 'P210names', 1, 0, 'Gone', 'None.')
    for meta in (Item, 5, None):
      with self.assertRaises(TypeError):
        qmlRegisterUncreatableMetaObject(
            meta, 'P210names', 1, 0, 'Gone', 'None.')

  def test_the_name_and_the_version(self) -> None:
    """As for every type."""
    meta = QMetaObject.staticMetaObject(Item)
    for major, name in ((1, 'small'), (255, 'Large')):
      with self.assertRaises(ValueError):
        qmlRegisterUncreatableMetaObject(
            meta, 'P210names', major, 0, name, 'None.')


class TestIncubateWhile(QmlCase):
  """The flag of 'incubateWhile'."""

  def test_a_flag(self) -> None:
    """Qt looks at it, and at no number or None: both ended the program."""
    engine, controller = QQmlEngine(), QQmlIncubationController()
    engine.setIncubationController(controller)
    component = QQmlComponent(engine)
    component.setData(b'import QtQml\nQtObject {}', QUrl())
    incubator = QQmlIncubator()
    component.create(incubator)
    self.assertEqual(controller.incubatingObjectCount(), 1)
    for wrong in ((True, 50), (5, 50), (None,), (ctypes.c_int(1), 50)):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          controller.incubateWhile(*wrong)
    self.assertFalse(incubator.isReady())
    controller.incubateWhile(ctypes.c_bool(True), 5000)
    self.assertTrue(incubator.isReady())


if __name__ == '__main__':
  unittest.main()
