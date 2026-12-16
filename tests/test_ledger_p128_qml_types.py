"""
TestLedgerP128QmlTypes tests classes of Python as types of QML and their
properties, which Qt and QML read and write (the ledger's P128, 2026-12-16).
Every QML text runs here, with no display.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
from typing import TYPE_CHECKING, Dict, List
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.meta import MissingImplementation
from worktoy.work_test import BaseTest

from cutienator.cute import ClassInfo, CuteMixin, Property, Signal, Slot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple

#  What a program runs whose engine and objects are there as Python ends.
ENDING = '''
import sys
from cutienator.QtCore import QObject, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.QtQml import qmlRegisterSingletonType, qmlRegisterType
from cutienator.cute import Property, Signal, Slot
app = QGuiApplication(sys.argv[:1])
class Page(QObject):
  changed = Signal()
  held = 'a'
  @Property(str, notify=changed)
  def title(self) -> str:
    return self.held
  @title.setter
  def title(self, title: str) -> None:
    self.held = title
    self.changed.emit()
  @Slot()
  def tell(self) -> None:
    self.title = 'told'
qmlRegisterType(Page, 'Ending', 1, 0, 'Page')
qmlRegisterSingletonType(Page, 'Ending', 1, 0, 'One')
engine = QQmlEngine()
component = QQmlComponent(engine)
component.setData(b"""import QtQml
import Ending 1.0
Page { title: One.title; property list<Page> many: [Page {}, Page {}]
  Component.onDestruction: tell() }""", QUrl())
made = component.create()
print(made.title)
'''


class TestLedgerP128QmlTypes(BaseTest):
  """Tests of classes of Python in QML."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  How many modules of QML the tests have made: each has its own.
  __module_count__ = 0

  @classmethod
  def setUpClass(cls) -> None:
    """The one application, and a class to make objects of."""
    from cutienator.QtCore import QCoreApplication, QObject
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

    class Page(QObject):
      """A class of a program."""
      titleChanged = Signal()
      turned = Signal(int, str)

      def __init__(self, parent: QObject = None) -> None:
        """Makes it."""
        super().__init__(parent)
        self._title = 'new'
        self.seen = []  # type: List[int]

      @Property(str, notify=titleChanged)
      def title(self) -> str:
        """The title."""
        return self._title

      @title.setter
      def title(self, title: str) -> None:
        """Sets it."""
        self._title = title
        self.titleChanged.emit()

      @Slot(int)
      def turn(self, number: int) -> None:
        """Notes the number and says it."""
        self.seen.append(number)
        self.turned.emit(number, 'now')

    cls.Page = Page

  def _module(self) -> str:
    """A name no module of QML has yet."""
    type(self).__module_count__ += 1
    return 'Own%d' % self.__module_count__

  def _make(self, text: str, module: str = '', **names: Any) -> Any:
    """Makes the object of a QML text: of what is in 'QtObject {}' where
    no class begins it. The names are objects QML is handed."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    engine = QQmlEngine()
    for name, held in names.items():
      engine.rootContext().setContextProperty(name, held)
    component = QQmlComponent(engine)
    head = 'import QtQuick\n%s' % (
        'import %s 1.0\n' % module if module else '')
    component.setData((head + text).encode(), QUrl())
    self.assertFalse(component.isError(), component.errorString())
    made = component.create()
    self.addCleanup(lambda: (engine, component, made) and None)
    return made

  def _errorOf(self, text: str, module: str) -> str:
    """What QML says to a text it does not take."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(
        ('import QtQuick\nimport %s 1.0\n%s' % (module, text)).encode(),
        QUrl())
    self.assertTrue(component.isError())
    return component.errorString()

  @staticmethod
  def _settle() -> None:
    """Runs what Qt posted, and Python's collector."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.processEvents()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PROPERTIES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_types(self) -> None:
    """QML reads and writes a property of each type."""
    from cutienator.QtCore import QObject, QPointF, Qt, QUrl
    from cutienator.QtGui import QColor
    table = (
        ('truth', bool, True, 'false', 'true', False),
        ('whole', int, 7, '8', '7', 8),
        ('big', int, 2 ** 40, '4398046511104', '1099511627776', 2 ** 42),
        ('real', float, 1.5, '2.5', '1.5', 2.5),
        ('text', str, 'a', '"b"', 'a', 'b'),
        ('some', list, [1, 'a'], '[2, "b"]', '1,a', [2, 'b']),
        ('numbers', List[int], [1, 2], '[3, 4]', '1,2', [3, 4]),
        ('reals', List[float], [1.5], '[2.5]', '1.5', [2.5]),
        ('words', List[str], ['a'], '["b", "c"]', 'a', ['b', 'c']),
        ('thing', object, 'any', '5', 'any', 5),
        ('book', Dict[str, int], {'k': 1}, '({k: 2})', None, {'k': 2}),
        ('way', Qt.Orientation, Qt.Orientation.Vertical, '1', '2',
         Qt.Orientation.Horizontal))

    def make(name: str, given: Any) -> Property:
      """A property kept in 'held'."""
      def read(self: Any) -> Any:
        """Gives it."""
        return self.held[name]

      def write(self: Any, value: Any) -> None:
        """Sets it."""
        self.held[name] = value
      return Property(given, read, write)
    space = {row[0]: make(row[0], row[1]) for row in table}
    space.update(
        where=make('where', QPointF), color=make('color', QColor),
        link=make('link', QUrl), other=make('other', QObject),
        raw=make('raw', bytes))
    own = type(QObject)('Own', (QObject,), space)()
    own.held = {row[0]: row[2] for row in table}
    own.held.update(where=QPointF(1, 2), color=QColor('red'),
                    link=QUrl('a:b'), other=None, raw=b'xy')
    made = self._make('''QtObject { id: root
      property var was: ({})
      Component.onCompleted: {
        for (var name of [%s]) was[name] = "" + own[name]
        %s
        own.where = Qt.point(3, 4); own.color = "#00ff00"
        own.link = "c:d"; own.other = root } }''' % (
            ', '.join('"%s"' % name for name in space),
            '\n'.join('own.%s = %s' % (row[0], row[3]) for row in table)),
                      own=own)
    was = made.property('was').value().toVariant().value()
    for name, _, __, ___, text, after in table:
      with self.subTest(name=name):
        if text is not None:
          self.assertEqual(was[name], text)
        self.assertEqual(own.held[name], after)
        self.assertIs(type(own.held[name]), type(after))
    self.assertEqual(own.held['where'].toPoint().y(), 4)
    self.assertEqual(own.held['color'].name(), '#00ff00')
    self.assertEqual(own.held['link'].toString(), 'c:d')
    self.assertIs(own.held['other'], made)
    self.assertEqual(was['raw'], 'xy')

  def test_a_binding_follows(self) -> None:
    """Each emission of the 'notify' signal has QML read the property
    again, set from Python and from QML."""
    page = self.Page()
    made = self._make('''QtObject { property string seen: page.title + "!"
      property int go: 0; onGoChanged: page.title = "by QML" }''', page=page)
    self.assertEqual(made.property('seen').value(), 'new!')
    page.title = 'by Python'
    self.assertEqual(made.property('seen').value(), 'by Python!')
    made.setProperty('go', 1)
    self.assertEqual(page.title, 'by QML')
    self.assertEqual(made.property('seen').value(), 'by QML!')

  def test_signals_of_a_base(self) -> None:
    """A property may name a signal of a class its class is built on, one
    of Qt and one that hands the value over; QMetaProperty knows it."""
    from cutienator.QtCore import QObject

    class Base(QObject):
      """A class with signals."""
      changed = Signal()
      said = Signal(str)

    class Own(Base):
      """One built on it."""
      value = 'a'
      one = Property(str, lambda self: self.value, notify=Base.changed)
      two = Property(str, lambda self: self.value, notify=Base.said)
      three = Property(str, lambda self: self.objectName(),
                       notify=QObject.objectNameChanged)
    own = Own()
    made = self._make('QtObject { property string all: own.one + own.two + '
                      'own.three }', own=own)
    own.value = 'b'
    own.changed.emit()
    self.assertEqual(made.property('all').value(), 'bb')
    own.value = 'c'
    own.said.emit('c')
    self.assertEqual(made.property('all').value(), 'cc')
    own.setObjectName('n')
    self.assertEqual(made.property('all').value(), 'ccn')
    meta = own.metaObject()
    for name, signal in (('one', b'changed'), ('two', b'said'),
                         ('three', b'objectNameChanged')):
      held = meta.property(meta.indexOfProperty(name))
      self.assertEqual(bytes(held.notifySignal().name()), signal)

  def test_signals_refused(self) -> None:
    """A signal Qt cannot tell a change by is refused with the class."""
    from cutienator.QtCore import QObject

    class Base(QObject):
      """A class with a signal of two arguments."""
      odd = Signal(int, int)
    for signal in (Base.odd, Signal()):
      with self.assertRaises(TypeError) as caught:
        type(QObject)('Own', (Base,), {
            'bad': Property(str, lambda self: '', notify=signal)})
      self.assertIn("the property 'bad' of 'Own'", str(caught.exception))

  def test_declared_again(self) -> None:
    """A class built on another has its properties, and its own in the
    place of those it declares again."""
    Page = self.Page

    class Cover(Page):
      """Built on it."""

      @Page.title.getter
      def title(self) -> str:
        """Another."""
        return 'the %s' % self._title

      @Property(int, constant=True)
      def size(self) -> int:
        """One more."""
        return 3
    cover = Cover()
    made = self._make('''QtObject { property string seen: cover.title
      property int size: cover.size
      Component.onCompleted: cover.title = "cover" }''', cover=cover)
    self.assertEqual(made.property('seen').value(), 'the cover')
    self.assertEqual(made.property('size').value(), 3)

  def test_words(self) -> None:
    """What is said of a property reaches QMetaProperty, the copy a setter
    makes has it too, and 'freset' is called for 'undefined'."""
    from cutienator.QtCore import QTimer

    class Own(QTimer):
      """A class on another of the classes of Qt."""
      held = 5

      def back(self) -> None:
        """Sets it back."""
        self.held = 1

      @Property(int, freset=back, final=True, user=True, designable=False,
                stored=False)
      def size(self) -> int:
        """The size."""
        return self.held

      @size.setter
      def size(self, size: int) -> None:
        """Sets it."""
        self.held = size
      fixed = Property(str, lambda self: 'f', constant=True)
      hidden = Property(str, lambda self: 'h', scriptable=False)
    own = Own()
    meta = own.metaObject()
    held = meta.property(meta.indexOfProperty('size'))
    self.assertEqual(
        (held.isReadable(), held.isWritable(), held.isResettable(),
         held.isFinal(), held.isUser(), held.isDesignable(),
         held.isStored(), held.isConstant(), held.isScriptable()),
        (True, True, True, True, True, False, False, False, True))
    held = meta.property(meta.indexOfProperty('fixed'))
    self.assertEqual(
        (held.isConstant(), held.isWritable(), held.isDesignable(),
         held.isStored()), (True, False, True, True))
    made = self._make('''QtObject {
      property bool hid: own.hidden === undefined
      Component.onCompleted: own.size = undefined }''', own=own)
    self.assertEqual(own.held, 1)
    self.assertIs(made.property('hid').value(), True)
    self.assertIs(Own.size.getReset(), Own.back)

  def test_by_name(self) -> None:
    """'property' and 'setProperty' of Qt come to the getter and the
    setter."""
    page = self.Page()
    self.assertEqual(page.property('title').value(), 'new')
    self.assertIs(page.setProperty('title', 'set'), True)
    self.assertEqual(page.title, 'set')

  def test_errors(self) -> None:
    """What a getter or setter raises, and a value of another type, is
    raised where Python was; a property with no setter is not written."""
    from cutienator.QtCore import QObject

    class Own(QObject):
      """A class of wrong ones."""

      @Property(str)
      def raises(self) -> str:
        """Raises."""
        raise ValueError('by the getter')

      @Property(str)
      def wrong(self) -> str:
        """Gives another type."""
        return 5

      @Property(int)
      def whole(self) -> int:
        """Read and set."""
        return 1

      @whole.setter
      def whole(self, value: int) -> None:
        """Raises."""
        raise ValueError('by the setter %d' % value)
    own = Own()
    for text, kind, said in (
        ('own.raises', ValueError, 'by the getter'),
        ('own.whole = 4', ValueError, 'by the setter 4'),
        ('own.wrong', TypeError, "The property 'wrong' of 'Own' gave 5")):
      with self.subTest(text=text):
        with self.assertRaises(kind) as caught:
          self._make('QtObject { Component.onCompleted: { var x = %s } }'
                     % text, own=own)
        self.assertIn(said, str(caught.exception))

  def test_types_refused(self) -> None:
    """A property with no type, or one Qt cannot be told of, is refused
    with the class."""
    from cutienator.QtCore import QObject

    class Plain:
      """No class of Qt."""
    for given in (None, Plain, 5):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          type(QObject)('Own', (QObject,), {
              'bad': Property(given, lambda self: '')})

  def test_classes_qt_is_not_told_of(self) -> None:
    """A class built on one no type of QML is built on keeps its property
    to itself, and D-Bus, as before."""
    from cutienator.QtCore import QThread

    class Own(QThread):
      """Built on such a one."""
      size = Property(int, lambda self: 3)
    own = Own()
    self.assertEqual(own.metaObject().indexOfProperty('size'), -1)
    self.assertEqual(own.size, 3)

  def test_an_older_target_file(self) -> None:
    """An object whose C++ side does not answer for properties says so."""
    from cutienator.occult import Rituals
    callFrom = Rituals.callFrom

    def older(part: str, name: str, *args: Any) -> Any:
      """As a target file made before."""
      if name == 'ritual_cute_set_class_properties':
        return False
      return callFrom(part, name, *args)
    with mock.patch.object(Rituals, 'callFrom', older):
      with self.assertRaises(RuntimeError) as caught:
        self.Page()
    self.assertIn('summoned again', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TYPES OF QML # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_as_a_program_writes_it(self) -> None:
    """QML makes objects of a class, sets and binds its properties, calls
    its slots, hears its signals, and adds properties of its own."""
    from cutienator.QtQml import QQmlListReference, qmlRegisterType
    module = self._module()
    number = qmlRegisterType(self.Page, module, 1, 0, 'Page')
    self.assertGreaterEqual(number, 0)
    made = self._make('''Page { id: page; title: "x"
      property int extra: 5
      property string heard: ""
      property Page other: Page { title: page.title + "y" }
      property list<Page> many: [Page { title: "1" }, Page { title: "2" }]
      onTitleChanged: heard += title
      onTurned: (number, text) => { heard += number + text }
      Component.onCompleted: { turn(3); title = "z" } }''', module)
    self.assertIs(type(made), self.Page)
    self.assertEqual((made.title, made.seen), ('z', [3]))
    self.assertEqual(made.property('heard').value(), '3nowz')
    self.assertEqual(made.property('extra').value(), 5)
    other = made.property('other').value()
    self.assertIs(type(other), self.Page)
    self.assertEqual(other.title, 'zy')
    self.assertIs(other.parent(), made)
    many = QQmlListReference(made, 'many')
    self.assertEqual([many.at(i).title for i in range(many.count())],
                     ['1', '2'])

  def test_one_built_on_another(self) -> None:
    """QML knows that a class of a program is built on another, and that
    two are not; a class may say nothing at all."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import qmlRegisterType
    module = self._module()

    class Cover(self.Page):
      """Built on it."""

    class Bare(QObject):
      """Nothing in it."""

    class Other(QObject):
      """Nothing in it either."""
    for cls in (self.Page, Cover, Bare, Other):
      qmlRegisterType(cls, module, 1, 0, cls.__name__)
    made = self._make('Cover { title: "c"; property Page page: this\n'
                      'property Bare bare: Bare {} }', module)
    self.assertIs(type(made), Cover)
    self.assertIs(made.property('page').value(), made)
    self.assertIs(type(made.property('bare').value()), Bare)
    for text in ('Page { property Cover c: Page {} }',
                 'Other { property Bare b: Other {} }'):
      self.assertIn('Cannot assign object', self._errorOf(text, module))

  def test_each_class_of_qt(self) -> None:
    """A type of QML may be built on each of twelve classes; QML makes one
    and removes it."""
    from cutienator import QtCore, QtQuick
    from cutienator.QtCore import QModelIndex
    from cutienator.QtQml import qmlRegisterType
    written = {
        'index': lambda self, row, column, parent=None: QModelIndex(),
        'parent': lambda self, index=None: QModelIndex(),
        'rowCount': lambda self, parent=None: 0,
        'columnCount': lambda self, parent=None: 0,
        'data': lambda self, index, role=0: None,
        'paint': lambda self, painter: None,
        'createRenderer': lambda self: None}
    module, gone = self._module(), []
    names = ('QObject', 'QTimer', 'QAbstractItemModel',
             'QAbstractListModel', 'QAbstractTableModel',
             'QSortFilterProxyModel', 'QIdentityProxyModel', 'QQuickItem',
             'QQuickPaintedItem', 'QQuickRhiItem',
             'QQuickFramebufferObject', 'QQuickWindow')
    for name in names:
      with self.subTest(name=name):
        base = getattr(QtCore, name, None) or getattr(QtQuick, name)
        space = {label.partition('(')[0]: written[label.partition('(')[0]]
                 for label in base.__missing_implementations__}
        space['held'] = 'new'
        space['own'] = Property(
            str, lambda self: self.held,
            lambda self, held: setattr(self, 'held', held))
        cls = type(base)('Own%s' % name, (base,), space)
        qmlRegisterType(cls, module, 1, 0, cls.__name__)
        made = self._make('%s { own: "a"; objectName: own + "b" }'
                          % cls.__name__, module)
        self.assertIs(type(made), cls)
        self.assertEqual((made.own, made.objectName()), ('a', 'ab'))
        made.destroyed.connect(lambda _=None, name=name: gone.append(name))
        made.deleteLater()
        self._settle()
        self.assertEqual(gone[-1:], [name])

  def test_init_raises(self) -> None:
    """What '__init__' raises is raised at 'create', before and after the
    C++ object is there, and QML goes on."""
    from cutienator.QtQml import qmlRegisterType
    Page = self.Page

    class Early(Page):
      """Raises before."""

      def __init__(self) -> None:
        """Makes it."""
        raise ValueError('early')

    class Late(Page):
      """Raises after."""

      def __init__(self) -> None:
        """Makes it."""
        super().__init__()
        raise ValueError('late')

    class Never(Page):
      """Calls no '__init__' of Qt."""

      def __init__(self) -> None:
        """Makes it."""
        pass

    class Wants(Page):
      """Takes an argument."""

      def __init__(self, what: int) -> None:
        """Makes it."""
        super().__init__()
    module = self._module()
    for cls, kind in ((Early, ValueError), (Late, ValueError),
                      (Never, TypeError), (Wants, TypeError)):
      name = cls.__name__
      qmlRegisterType(cls, module, 1, 0, name)
      for text in ('%s { title: "x" }' % name, '''QtObject {
          property %s a: %s { property int more: 3; onTitleChanged: turn(1)
            Component.onCompleted: { turn(2); title = "z" } } }'''
                   % (name, name)):
        with self.subTest(name=name, text=text):
          with self.assertRaises(kind):
            self._make(text, module)
    self._settle()
    self.assertEqual(self._make(
        'QtObject { property int a: 4 }').property('a').value(), 4)

  def test_who_has_it(self) -> None:
    """An object is QML's: it lives while no name of the program holds it,
    with what it noted, and goes with its parent, by 'destroy' and by QML's
    collector."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine, qmlRegisterType
    module, gone = self._module(), []

    class Own(self.Page):
      """Says when it goes."""

      def __init__(self) -> None:
        """Makes it."""
        super().__init__()
        self.destroyed.connect(lambda: gone.append(1))
    qmlRegisterType(Own, module, 1, 0, 'Own')
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(('''import QtQml
      import %s 1.0
      QtObject { id: root; property Own held: Own {}; property int go: 0
        property Component c: Component { Own { id: one
          onTitleChanged: destroy() } }
        onGoChanged: { for (var i = 0; i < 20; ++i) c.createObject(null)
          c.createObject(root).title = "end" } }''' % module).encode(),
                      QUrl())
    made = component.create()
    made.property('held').value().note = 'kept'
    self._settle()
    self.assertEqual(made.property('held').value().note, 'kept')
    self.assertEqual(gone, [])
    made.setProperty('go', 1)
    self._settle()
    engine.collectGarbage()
    self._settle()
    self.assertEqual(len(gone), 21)
    held = made.property('held').value()
    made.deleteLater()
    self._settle()
    self.assertEqual(len(gone), 22)
    self.assertRaises(RuntimeError, held.objectName)

  def test_the_engine_gone(self) -> None:
    """An object outlives its engine, and a new engine makes others."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine, qmlRegisterType
    module = self._module()
    qmlRegisterType(self.Page, module, 1, 0, 'Page')
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(
        ('import %s 1.0\nPage { title: "t" }' % module).encode(), QUrl())
    made = component.create()
    component.deleteLater()
    engine.deleteLater()
    del component, engine
    self._settle()
    made.title = 'after'
    self.assertEqual(made.title, 'after')
    made.deleteLater()
    self._settle()
    self.assertEqual(self._make('Page { title: "u" }', module).title, 'u')

  def test_items_are_drawn(self) -> None:
    """An item that paints itself is drawn, and hears that it is
    complete."""
    from cutienator.QtCore import QCoreApplication, QUrl
    from cutienator.QtGui import QColor, QPainter
    from cutienator.QtQml import QQmlComponent, qmlRegisterType
    from cutienator.QtQuick import QQuickPaintedItem, QQuickView
    complete = []

    class Dot(QQuickPaintedItem):
      """One that paints itself."""

      def __init__(self) -> None:
        """Makes it."""
        super().__init__()
        self._color = QColor('black')

      def componentComplete(self) -> None:
        """QML is done with it."""
        super().componentComplete()
        complete.append((self.width(), self._color.name()))

      @Property(QColor)
      def color(self) -> QColor:
        """Its color."""
        return self._color

      @color.setter
      def color(self, color: QColor) -> None:
        """Sets it."""
        self._color = color
        self.update()

      def paint(self, painter: QPainter) -> None:
        """Paints it."""
        painter.fillRect(0, 0, int(self.width()), int(self.height()),
                         self._color)
    module = self._module()
    qmlRegisterType(Dot, module, 1, 0, 'Dot')
    view = QQuickView()
    component = QQmlComponent(view.engine())
    component.setData(('''import QtQuick
      import %s 1.0
      Rectangle { width: 60; height: 40; color: "white"
        Dot { width: 20; height: 10; color: "red" }
        Repeater { model: 2; Dot { x: 30 + index * 10; y: 20; width: 5
          height: 5; color: "blue" } } }''' % module).encode(), QUrl())
    root = component.create()
    view.setContent(QUrl(), component, root)
    view.show()
    for _ in range(5):
      QCoreApplication.processEvents()
    self.assertEqual(sorted(complete), [
        (5.0, '#0000ff'), (5.0, '#0000ff'), (20.0, '#ff0000')])
    picture = view.grabWindow()
    if not picture.isNull():
      self.assertEqual(
          [picture.pixelColor(*at).name() for at in (
              (5, 5), (32, 22), (42, 22), (55, 5))],
          ['#ff0000', '#0000ff', '#0000ff', '#ffffff'])
    view.deleteLater()
    self._settle()

  def test_models(self) -> None:
    """A model and a filter QML makes of classes of a program."""
    from cutienator.QtCore import QAbstractListModel, QModelIndex
    from cutienator.QtCore import QSortFilterProxyModel
    from cutienator.QtQml import qmlRegisterType

    class Words(QAbstractListModel):
      """A model."""

      def rowCount(self, parent: QModelIndex = None) -> int:
        """How many."""
        return 3

      def data(self, index: QModelIndex, role: int = 0) -> Any:
        """Each."""
        return 'abc'[index.row()]

    class Some(QSortFilterProxyModel):
      """A filter."""

      def filterAcceptsRow(self, row: int, parent: QModelIndex) -> bool:
        """All but the second."""
        return row != 1
    module = self._module()
    qmlRegisterType(Words, module, 1, 0, 'Words')
    qmlRegisterType(Some, module, 1, 0, 'Some')
    made = self._make('''Item { Words { id: words }
      Some { id: some; sourceModel: words }
      property string all: ""
      Repeater { model: some; Item {
        Component.onCompleted: all += display } } }''', module)
    self.assertEqual(made.property('all').value(), 'ac')

  def test_what_qml_does_with_a_property(self) -> None:
    """An alias, a Binding, a Behavior, a state and Connections."""
    from cutienator.QtQml import qmlRegisterType
    from cutienator.QtQuick import QQuickItem

    class Gauge(QQuickItem):
      """An item with a number."""
      valueChanged = Signal()
      held = 0

      @Property(int, notify=valueChanged)
      def value(self) -> int:
        """The number."""
        return self.held

      @value.setter
      def value(self, value: int) -> None:
        """Sets it."""
        if value != self.held:
          self.held = value
          self.valueChanged.emit()
    module = self._module()
    qmlRegisterType(Gauge, module, 1, 0, 'Gauge')
    made = self._make('''Item { id: root; property alias v: one.value
      property int got: 0; property var all: []
      Gauge { id: one; value: 3 }
      Gauge { id: two; states: State { name: "on"
        PropertyChanges { two.value: 44 } } }
      Gauge { id: three; Behavior on value { enabled: false
        NumberAnimation {} } }
      Gauge { id: four }
      Binding { target: four; property: "value"; value: one.value * 2 }
      Connections { target: one; function onValueChanged() { got++ } }
      Component.onCompleted: { v = 5; one.value += 1; one["value"]++
        two.state = "on"; three.value = 9
        all = [one.value, two.value, three.value, four.value, got]
        two.state = ""; all.push(two.value) } }''', module)
    self.assertEqual(made.property('all').value().toVariant().value(),
                     [7, 44, 9, 14, 3, 0])

  def test_a_default_property(self) -> None:
    """The class info 'DefaultProperty' has an object written inside of
    another be its property."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import qmlRegisterType

    @ClassInfo({'DefaultProperty': 'inside'})
    class Frame(QObject):
      """Has another in it."""
      held = None
      inside = Property(QObject, lambda self: self.held,
                        lambda self, held: setattr(self, 'held', held))
    module = self._module()
    qmlRegisterType(Frame, module, 1, 0, 'Frame')
    made = self._make('Frame { Frame { objectName: "in it" } }', module)
    self.assertEqual(made.inside.objectName(), 'in it')

  def test_two_names(self) -> None:
    """A class registered twice, under two names and in two modules, is
    one type to QML."""
    from cutienator.QtQml import qmlRegisterType
    module, other = self._module(), self._module()
    for where, name in ((module, 'Page'), (module, 'Page'),
                        (module, 'Sheet'), (other, 'Page')):
      self.assertGreaterEqual(
          qmlRegisterType(self.Page, where, 1, 0, name), 0)
    made = self._make('import %s 1.0 as E\nSheet { '
                      'property Page p: Sheet { title: "a" }\n'
                      'property E.Page e: Page { title: "b" } }' % other,
                      module)
    self.assertEqual([made.property(name).value().title for name in 'pe'],
                     ['a', 'b'])

  def test_refused(self) -> None:
    """What cannot be a type of QML, each with its own word."""
    from cutienator.QtCore import QAbstractListModel, QObject, QThread
    from cutienator.QtCore import QTimer
    from cutienator.QtQml import qmlRegisterSingletonInstance
    from cutienator.QtQml import qmlRegisterSingletonType, qmlRegisterType
    from cutienator.QtQml import qmlRegisterUncreatableType

    class Far(QThread):
      """On a class no type of QML is built on."""
      size = Property(int, lambda self: 3)

    class Open(QAbstractListModel):
      """With abstract methods."""
    Page, name = self.Page, self._module()
    for register, kind in (
        (lambda: qmlRegisterType(Page, name, 1, 0, 'page'), ValueError),
        (lambda: qmlRegisterType(Page, name, 1, 0, ''), ValueError),
        (lambda: qmlRegisterType(Page, name, 1, 0, 'Pa ge'), ValueError),
        (lambda: qmlRegisterType(Page, name, 300, 0, 'Page'), ValueError),
        (lambda: qmlRegisterType(Page, name, 1, -1, 'Page'), ValueError),
        (lambda: qmlRegisterType(int, name, 1, 0, 'Int'), TypeException),
        (lambda: qmlRegisterType(QTimer, name, 1, 0, 'Beat'), TypeError),
        (lambda: qmlRegisterType(Far, name, 1, 0, 'Far'),
         NotImplementedError),
        (lambda: qmlRegisterUncreatableType(Far, name, 1, 0, 'Far', 'no'),
         NotImplementedError),
        (lambda: qmlRegisterType(Open, name, 1, 0, 'Open'),
         MissingImplementation),
        (lambda: qmlRegisterSingletonType(Open, name, 1, 0, 'Open'),
         MissingImplementation),
        (lambda: qmlRegisterSingletonType(Page, name, 1, 0, 'One', 5),
         TypeException),
        (lambda: qmlRegisterSingletonType(name, 1, 0, 'One', 5),
         TypeException),
        (lambda: qmlRegisterSingletonInstance(
            Page, name, 1, 0, 'One', QObject()), TypeException)):
      with self.assertRaises(kind):
        register()
    self.assertIsNone(Far._findPlacing())
    self.assertIsNone(CuteMixin._findPlacing())

  def test_uncreatable(self) -> None:
    """QML knows the type, makes no object of it, and takes those the
    program makes."""
    from cutienator.QtCore import QThread
    from cutienator.QtQml import qmlRegisterUncreatableType
    module = self._module()
    qmlRegisterUncreatableType(self.Page, module, 1, 0, 'Page', 'Ask.')

    class Far(QThread):
      """On a class QML makes no object of."""
    qmlRegisterUncreatableType(Far, module, 1, 0, 'Far', 'No.')
    self.assertIn('Ask.', self._errorOf('Page {}', module))
    page, far = self.Page(), Far()
    made = self._make('''QtObject { property Page p: page
      property Far f: far; property string seen: p.title }''', module,
                      page=page, far=far)
    page.title = 'given'
    self.assertEqual(made.property('seen').value(), 'given')
    self.assertIs(made.property('p').value(), page)
    self.assertIs(made.property('f').value(), far)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SINGLETONS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_instance(self) -> None:
    """An object of the program as a singleton, also one no name of the
    program holds."""
    from cutienator.QtQml import qmlRegisterSingletonInstance
    module, page = self._module(), self.Page()
    qmlRegisterSingletonInstance(self.Page, module, 1, 0, 'One', page)
    qmlRegisterSingletonInstance(
        self.Page, module, 1, 0, 'Two', self.Page())
    self._settle()
    made = self._make('''QtObject { property string seen: One.title +
      Two.title; Component.onCompleted: One.turn(4) }''', module)
    self.assertEqual(made.property('seen').value(), 'newnew')
    page.title = 'set '
    self.assertEqual(made.property('seen').value(), 'set new')
    self.assertEqual(page.seen, [4])

  def test_a_class_and_a_function(self) -> None:
    """One object for each engine, which removes it: of the class, and by
    a function handed the engine."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    from cutienator.QtQml import qmlRegisterSingletonType
    module, asked, gone = self._module(), [], []

    def provide(engine: QQmlEngine) -> Any:
      """Makes the object of an engine."""
      made = self.Page()
      made.title = 'number %d' % len(asked)
      made.destroyed.connect(lambda: gone.append(1))
      asked.append(engine)
      return made
    qmlRegisterSingletonType(self.Page, module, 1, 0, 'One')
    qmlRegisterSingletonType(self.Page, module, 1, 0, 'Two', provide)
    for number in range(2):
      engine = QQmlEngine()
      component = QQmlComponent(engine)
      component.setData(('''import QtQml
        import %s 1.0
        QtObject { property string seen: One.title + Two.title + Two.title
        }''' % module).encode(), QUrl())
      made = component.create()
      self.assertEqual(made.property('seen').value(),
                       'new' + 'number %d' % number * 2)
      self.assertIs(asked[number], engine)
      asked[number] = None
      for one in (made, component, engine):
        one.deleteLater()
      del made, component, engine, one
      self._settle()
      self.assertEqual(len(gone), number + 1)

  def test_a_function_giving_none(self) -> None:
    """A function that raises, or gives something else: raised where
    Python was."""
    from cutienator.QtQml import qmlRegisterSingletonType

    def wrong(engine: Any) -> Any:
      """Raises."""
      raise ValueError('no object')
    module = self._module()
    qmlRegisterSingletonType(self.Page, module, 1, 0, 'One', wrong)
    qmlRegisterSingletonType(
        self.Page, module, 1, 0, 'Two', lambda engine: None)
    qmlRegisterSingletonType(module, 1, 0, 'Three', wrong)
    qmlRegisterSingletonType(module, 1, 0, 'Four', lambda engine: 5)
    for name, kind in (('One', ValueError), ('Two', TypeException),
                       ('Three', ValueError), ('Four', TypeException)):
      with self.subTest(name=name):
        with self.assertRaises(kind):
          self._make('QtObject { property var x: %s }' % name, module)

  def test_a_value(self) -> None:
    """A value of JavaScript as a singleton."""
    from cutienator.QtQml import QJSValue, qmlRegisterSingletonType

    def provide(engine: Any) -> QJSValue:
      """Makes it."""
      value = engine.newObject()
      value.setProperty('answer', 42)
      return value
    module = self._module()
    qmlRegisterSingletonType(module, 1, 0, 'Numbers', provide)
    made = self._make('QtObject { property int a: Numbers.answer }', module)
    self.assertEqual(made.property('a').value(), 42)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHILE AN EXCEPTION IS KEPT, AND THE END  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_while_an_exception_is_kept(self) -> None:
    """Python is asked nothing further until what was raised is raised."""
    from cutienator.QtQml import qmlRegisterSingletonType, qmlRegisterType
    from cutienator.QtQml._python_types import PythonTypes
    module, made = self._module(), []

    class Own(self.Page):
      """Notes each."""

      def __init__(self) -> None:
        """Makes it."""
        super().__init__()
        made.append(1)

      @Slot()
      def fail(self) -> None:
        """Raises."""
        raise ValueError('by the slot')
    qmlRegisterType(Own, module, 1, 0, 'Own')
    qmlRegisterSingletonType(Own, module, 1, 0, 'One')
    qmlRegisterSingletonType(module, 1, 0, 'Two', lambda engine: 5)
    with self.assertRaises(ValueError):
      self._make('''QtObject { id: root; property Own a: Own {}
        property Component c: Component { Own {} }
        Component.onCompleted: { a.fail(); c.createObject(root)
          var t = a.title; a.title = "x"; var o = One; var v = Two } }''',
                 module)
    self.assertEqual(len(made), 1)
    self.assertIsNotNone(PythonTypes.__call_functions__)

  def test_as_python_ends(self) -> None:
    """A program ends well with an engine and its objects there."""
    env = dict(os.environ, QT_QPA_PLATFORM='offscreen',
               MALLOC_PERTURB_='165')
    env['PYTHONPATH'] = os.pathsep.join(path for path in sys.path if path)
    done = subprocess.run(
        [sys.executable, '-B', '-c', ENDING], env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    self.assertEqual((done.returncode, done.stdout.split()), (0, [b'a']),
                     done.stderr)
