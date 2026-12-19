"""
TestLedgerP130QmlLists tests what QML takes of classes of Python beside
P128, built by hand on 2026-12-19 (the ledger's P130), on his word of that
day: a property 'QQmlListProperty[Page]' over a getter giving a list of
Python, which QML fills ('Book { Page {} Page {} }'); the names of the
arguments of a signal, 'Signal(int, arguments=['number'])', which a handler
of QML reads; 'qmlRegisterAnonymousType'; and a list of QML read out of a
QVariant. What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List, Tuple

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.cute import ClassInfo, Property, Signal
from cutienator.QtCore import QCoreApplication, QMetaObject, QObject, QUrl
from cutienator.QtQml import QQmlComponent, QQmlEngine, QQmlListProperty
from cutienator.QtQml import qmlRegisterAnonymousType, qmlRegisterType
from cutienator.QtQuick import QQuickItem
from cutienator.QtWidgets import QApplication


class Page(QObject):
  """A page, of a title."""
  titleChanged = Signal()
  turned = Signal(int, str, arguments=['number', 'text'])

  def __init__(self, parent: QObject = None) -> None:
    """Makes it."""
    super().__init__(parent)
    self._title = ''

  @Property(str, notify=titleChanged)
  def title(self) -> str:
    """The title."""
    return self._title

  @title.setter
  def title(self, title: str) -> None:
    """Sets it."""
    self._title = title
    self.titleChanged.emit()


@ClassInfo({'DefaultProperty': 'pages'})
class Book(QObject):
  """A book of pages, which QML fills."""

  def __init__(self, parent: QObject = None) -> None:
    """Makes it, with no page."""
    super().__init__(parent)
    self._pages = []  # type: List[Page]

  @Property(QQmlListProperty[Page], constant=True)
  def pages(self) -> list:
    """The pages, a list of Python."""
    return self._pages


class TestLedgerP130QmlLists(BaseTest):
  """Tests of lists of classes of Python in QML, and of the names of the
  arguments of a signal."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  How many modules of QML the tests have made: each has its own.
  __module_count__ = 0

  @classmethod
  def setUpClass(cls) -> None:
    """The one application."""
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])

  def _module(self, *named: Tuple[type, str]) -> str:
    """A module of QML no test had, with Page and Book in it, and the
    classes named."""
    type(self).__module_count__ += 1
    module = 'P130Own%d' % self.__module_count__
    for kind, name in ((Page, 'Page'), (Book, 'Book'), *named):
      qmlRegisterType(kind, module, 1, 0, name)
    return module

  def _make(self, text: str, module: str, **names: Any) -> Any:
    """The object of a QML text of a module."""
    engine = QQmlEngine()
    for name, held in names.items():
      engine.rootContext().setContextProperty(name, held)
    component = QQmlComponent(engine)
    component.setData(('import QtQuick\nimport %s 1.0\n%s' % (
        module, text)).encode(), QUrl())
    self.assertFalse(component.isError(), component.errorString())
    made = component.create()
    self.addCleanup(lambda: (engine, component, made) and None)
    return made

  def _errorOf(self, text: str, module: str) -> str:
    """What QML says to a text it does not take."""
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(('import QtQuick\nimport %s 1.0\n%s' % (
        module, text)).encode(), QUrl())
    self.assertTrue(component.isError())
    return component.errorString()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  LISTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_list_from_array(self) -> None:
    """QML fills the list from an array of objects."""
    book = self._make('Book { pages: [Page { title: "a" }, '
                      'Page { title: "b" }] }', self._module())
    self.assertEqual([page.title for page in book.pages], ['a', 'b'])
    self.assertIsInstance(book.pages, list)
    self.assertIsInstance(book.pages[0], Page)

  def test_list_default_property(self) -> None:
    """Objects written inside the book are its pages."""
    book = self._make('Book { Page { title: "a" } Page { title: "b" } '
                      'Page { title: "c" } }', self._module())
    self.assertEqual([page.title for page in book.pages], ['a', 'b', 'c'])

  def test_list_from_javascript(self) -> None:
    """JavaScript pushes onto the list, counts it and clears it."""
    book = self._make(
        'Book { id: book; property int counted\n'
        'Component.onCompleted: { book.pages.push(Qt.createQmlObject('
        '"import %s 1.0; Page { title: \\"c\\" }", book)); counted = '
        'book.pages.length } }' % 'P130Own%d' % (self.__module_count__ + 1),
        self._module())
    self.assertEqual([page.title for page in book.pages], ['c'])
    self.assertEqual(book.property('counted').value(), 1)

  def test_list_read_by_qml(self) -> None:
    """QML reads the pages Python put into the list."""
    book, page = Book(), Page()
    page.title = 'p'
    book.pages.append(page)
    made = self._make('QtObject { property int count: book.pages.length\n'
                      'property string first: book.pages[0].title }',
                      self._module(), book=book)
    self.assertEqual(made.property('count').value(), 1)
    self.assertEqual(made.property('first').value(), 'p')

  def test_list_of_objects(self) -> None:
    """A list of QObject takes objects of any class."""

    @ClassInfo({'DefaultProperty': 'held'})
    class Bag(QObject):
      """Holds objects."""

      def __init__(self, parent: QObject = None) -> None:
        """Makes it."""
        super().__init__(parent)
        self._held = []  # type: List[QObject]

      @Property(QQmlListProperty[QObject], constant=True)
      def held(self) -> list:
        """What it holds."""
        return self._held
    bag = self._make('Bag { QtObject { objectName: "x" } Item { } '
                     'Page { title: "p" } }', self._module((Bag, 'Bag')))
    self.assertEqual(len(bag.held), 3)
    self.assertEqual(bag.held[0].objectName(), 'x')
    self.assertIsInstance(bag.held[1], QQuickItem)
    self.assertEqual(bag.held[2].title, 'p')

  def test_list_type(self) -> None:
    """One type for each class, and QML changes the list through Qt's
    functions alone."""
    self.assertIs(QQmlListProperty[Page], QQmlListProperty[Page])
    meta = QMetaObject.staticMetaObject(Book)
    found = meta.property(meta.indexOfProperty('pages'))
    self.assertFalse(found.isWritable())
    self.assertTrue(found.typeName().startswith('QQmlListProperty<'))

  def test_list_refused(self) -> None:
    """What cannot be such a list, each with its own word."""
    with self.assertRaises(TypeException):
      QQmlListProperty[int]
    with self.assertRaises(TypeError):
      QQmlListProperty[QQuickItem]
    module = self._module()
    self.assertIn('expected', self._errorOf(
        'Book { pages: [QtObject {}] }', module))

    class Shelf(QObject):
      """Its getter gives no list."""

      @Property(QQmlListProperty[QObject], constant=True)
      def books(self) -> tuple:
        """No list."""
        return ()
    other = self._module((Shelf, 'Shelf'))
    with self.assertRaises(TypeError):
      self._make('Shelf { books: [QtObject {}] }', other)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SIGNALS, TYPES, VALUES # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_signal_names(self) -> None:
    """A handler of QML reads the arguments of a signal by their names."""
    page = self._make('Page { property string last: ""\n'
                      'onTurned: last = number + text }', self._module())
    page.turned.emit(4, 'x')
    self.assertEqual(page.property('last').value(), '4x')
    meta = page.metaObject()
    method = meta.method(meta.indexOfSignal('turned(qlonglong,QString)'))
    self.assertEqual([bytes(name) for name in method.parameterNames()],
                     [b'number', b'text'])

  def test_signal_names_refused(self) -> None:
    """Names that are not one for each argument, as JavaScript writes
    them, are refused."""
    for arguments, kind in ((['a'], ValueError), ('ab', TypeError),
                            ([1, 2], TypeError), (['a b', 'c'], ValueError),
                            (['a', 'a'], ValueError)):
      with self.assertRaises(kind):
        Signal(int, str, arguments=arguments)
    self.assertIsNotNone(Signal(int, arguments=['n']))

  def test_anonymous_type(self) -> None:
    """A class QML knows by no name: it reads its objects and makes
    none."""

    class Note(Page):
      """Known by no name."""
    module = self._module()
    self.assertGreaterEqual(qmlRegisterAnonymousType(Note, module, 1), 0)
    note = Note()
    note.title = 'quiet'
    made = self._make('QtObject { property string t: note.title }',
                      module, note=note)
    self.assertEqual(made.property('t').value(), 'quiet')
    self.assertIn('Note', self._errorOf('Note {}', module))

  def test_variant_list(self) -> None:
    """A list of QML read out of a QVariant is a QQmlListProperty."""
    page = self._make('Page { property list<Page> many: [Page { title: '
                      '"1" }, Page { title: "2" }] }', self._module())
    many = page.property('many').value()
    self.assertIsInstance(many, QQmlListProperty)
    self.assertEqual([each.title for each in many], ['1', '2'])
    many.append(Page())
    self.assertEqual(len(page.property('many').value()), 3)
