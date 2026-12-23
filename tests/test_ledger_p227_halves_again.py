"""
The ledger's P222, what a reader found after: an object of a program that
stands for two C++ objects, as one of 'class Worker(QObject, QRunnable)'.
Which of the two is meant is said where a list or a map is given back to Qt,
where a list stands before a layout, for a specialization, for an address in
an array of C, and at a name both classes have; and what cannot be told is
refused. See 'CuteHalves' and 'HalfAddress'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import ctypes
import gc
import os
import unittest
from typing import Any, List, Tuple

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.dispatch import overload  # NOQA
from worktoy.waitaminute.dispatch import DispatchException  # NOQA

import cutienator  # NOQA
from cutienator.cute import CuteMixin, Signal  # NOQA
from cutienator.occult import HalfAddress, Rituals  # NOQA
from cutienator.QtCore import QAbstractListModel  # NOQA
from cutienator.QtCore import QAbstractNativeEventFilter  # NOQA
from cutienator.QtCore import QAnyStringView, QByteArray  # NOQA
from cutienator.QtCore import QByteArrayView, QChar  # NOQA
from cutienator.QtCore import QCoreApplication, QCryptographicHash  # NOQA
from cutienator.QtCore import QDir, QEvent, QHash  # NOQA
from cutienator.QtCore import QIdentityProxyModel, QLatin1Char, QList  # NOQA
from cutienator.QtCore import QModelIndex, QObject, QPoint, QPointF  # NOQA
from cutienator.QtCore import QRect, QRectF, QRunnable, QSet, QSize  # NOQA
from cutienator.QtCore import QString, QStringList, Qt, QUrl  # NOQA
from cutienator.QtCore import QVariant, QVariantAnimation  # NOQA
from cutienator.QtCore import QVariantList, QVariantMap  # NOQA
from cutienator.QtGui import QAccessible, QAccessibleInterface  # NOQA
from cutienator.QtGui import QPolygonF, QTextLayout  # NOQA
from cutienator.QtWidgets import QApplication, QCompleter  # NOQA
from cutienator.QtWidgets import QGraphicsObject, QGraphicsRectItem  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QTableWidgetItem  # NOQA
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem  # NOQA
from cutienator.QtWidgets import QVBoxLayout, QWidget  # NOQA

#  What gives an address, and where CuteMixin is told of the class second.
_GIVING = ('_valueOf', '_addressOf', '_lentAddressOf', '_giveAddress')
#  What a program cannot build a class with two halves on, as only a QRhi
#  makes one; '_addressOf' knows of these that Qt does not keep them.
_MADE_BY_QT = (('_q_rhi_command_buffer.py', 'setVertexInput'),
               ('_q_rhi_shader_resource_binding.py', 'sampledTextures'),
               ('_q_rhi_shader_resource_binding.py', 'textures'))


class _Tests(unittest.TestCase):
  """What the tests below share."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    cls.app = QApplication.instance() or QApplication(['p227'])


class TestGivenToQt(_Tests):
  """The half Qt is handed."""

  def test_given_back(self) -> None:
    """A list and a map a function of the program gives back: Qt read the
    QObject as the list."""

    class Types(QObject, QStringList):
      """A list of text that is a QObject."""

      def __init__(self, names: List[str]) -> None:
        """Both are made."""
        QObject.__init__(self)
        QStringList.__init__(self, names)

    class Names(QObject, QHash[int, QByteArray]):
      """The names of roles, in a QObject."""

      def __init__(self) -> None:
        """One name."""
        QObject.__init__(self)
        QHash[int, QByteArray].__init__(self, {257: b'size'})

    class Model(QAbstractListModel):
      """Gives both."""

      def rowCount(self, parent: Any = QModelIndex()) -> int:
        """One row."""
        return 1

      def data(self, index: Any, role: int = 0) -> Any:
        """Nothing."""
        return None

      def mimeTypes(self) -> Any:
        """What 'given' is."""
        return self.given

      def roleNames(self) -> Any:
        """A map."""
        return self.names

    class Asking(QCompleter):
      """Splits every path alike."""

      def splitPath(self, path: str) -> Any:
        """Two parts."""
        return Types(['a', 'b'])

    model, proxy = Model(), QIdentityProxyModel()
    model.given, model.names = Types(['text/a', 'text/b']), Names()
    proxy.setSourceModel(model)
    self.assertEqual([*proxy.mimeTypes()], ['text/a', 'text/b'])
    names = proxy.roleNames()
    self.assertEqual([bytes(names.value(257))], [b'size'])
    completer = Asking()
    completer.setCompletionPrefix('a/b')
    self.assertEqual([*completer.splitPath('a/b')], ['a', 'b'])

  def test_a_list_before_the_other(self) -> None:
    """The functions of QList are none a program wrote: a layout ended the
    program, an item was not found, and a tree was sorted wrongly."""

    class Rows(QStringList, QVBoxLayout):
      """A layout that knows the names of its rows."""

      def __init__(self, names: List[str]) -> None:
        """Both are made."""
        QVBoxLayout.__init__(self)
        QStringList.__init__(self, names)

    class Table(QVariantMap, QVBoxLayout):
      """The same of a map."""

      def __init__(self) -> None:
        """Both are made."""
        QVBoxLayout.__init__(self)
        QVariantMap.__init__(self, {'a': 1})

    for made in (Rows(['a']), Table()):
      with self.subTest(made=type(made).__name__):
        window, label = QWidget(), QWidget()
        window.setLayout(made)
        QVBoxLayout.addWidget(made, label)
        self.assertEqual(QVBoxLayout.count(made), 1)
        self.assertIs(label.parent(), window)
        self.assertEqual(len(made), 1)

    square = [QPointF(0, 0), QPointF(9, 0), QPointF(9, 9), QPointF(0, 9)]

    class Drawn(QPolygonF, QGraphicsObject):
      """An item that is a polygon."""

      def __init__(self) -> None:
        """A square."""
        QGraphicsObject.__init__(self)
        QPolygonF.__init__(self, square)

      def boundingRect(self) -> QRectF:
        """That of the polygon."""
        return QPolygonF.boundingRect(self)

      def paint(self, painter: Any, *others: Any) -> None:
        """Nothing."""

    scene, item = QGraphicsScene(), Drawn()
    scene.addItem(item)
    self.assertEqual(scene.items(QPointF(4, 4)), [item])

    class Row(QStringList, QTreeWidgetItem):
      """A row that is a list of text."""

      def __init__(self, number: str) -> None:
        """The number stands in the second column."""
        QTreeWidgetItem.__init__(self, ['x', number])
        QStringList.__init__(self, ['x'])

    tree = QTreeWidget()
    tree.setColumnCount(2)
    rows = [Row(number) for number in '312']
    tree.addTopLevelItems(rows)
    tree.sortItems(1, Qt.SortOrder.AscendingOrder)
    self.assertEqual(
        [tree.topLevelItem(place).text(1) for place in range(3)],
        ['1', '2', '3'])

  def test_an_address_is_no_number(self) -> None:
    """Where nobody said which half is meant, 'ctypes' refuses the address:
    it was taken for that of the first."""

    class View(QObject, QByteArrayView):
      """Bytes that are a QObject."""

      def __init__(self, data: bytes) -> None:
        """Both are made."""
        QObject.__init__(self)
        QByteArrayView.__init__(self, data)

    view = View(b'abc')
    address = CuteMixin._valueOf(view)
    self.assertIs(type(address), HalfAddress)
    self.assertNotIsInstance(address, int)
    for take in (ctypes.c_void_p, ctypes.c_void_p * 1,
                 ctypes.c_ubyte.from_address,
                 lambda one: ctypes.string_at(one, 1)):
      with self.assertRaises((TypeError, ctypes.ArgumentError)):
        take(address)
    number = view._addressAs('QObject')
    self.assertIs(type(number), int)
    self.assertEqual((address, int(address)), (number, number))
    self.assertEqual(hex(address), hex(number))
    self.assertEqual({number: 'found'}[address], 'found')
    self.assertEqual({address: 'found'}[number], 'found')
    named = CuteMixin._valueOf(view, 'QByteArrayView')
    self.assertIs(type(named), int)
    self.assertNotEqual(named, address)

  def test_in_an_array(self) -> None:
    """The functions that lay addresses into an array of C name the class,
    with the value as first half and as second."""

    def beside(cls: type, *named: type) -> Any:
      """Gives a class of the program built on two, made as 'cls' is."""

      class Two(*named):
        """Both."""

        def __init__(self, *args: Any) -> None:
          """The other is made of nothing."""
          cls.__init__(self, *args)
      return Two

    md5 = QCryptographicHash.Algorithm.Md5
    wanted = bytearray(16)
    QCryptographicHash.hashInto(wanted, [b'abc', b'q'], md5)
    filter_ = QAbstractNativeEventFilter

    class Filter(filter_):
      """What a class of the program has to write of the other."""

      def nativeEventFilter(self, kind: Any, message: Any) -> Any:
        """Lets everything pass."""
        return False, 0

    for isFirst in (False, True):
      with self.subTest(isFirst=isFirst):
        views, texts, values, letters, small, strings = (
            beside(cls, *((cls, Filter) if isFirst else (QObject, cls)))
            for cls in (QByteArrayView, QAnyStringView, QVariant, QChar,
                        QLatin1Char, QString))
        room = bytearray(16)
        QCryptographicHash.hashInto(room, [views(b'abc'), views(b'q')], md5)
        self.assertEqual(room, wanted)
        self.assertEqual(
            texts('%1 and %2').arg(texts('one'), 'two'), 'one and two')
        moving = QVariantAnimation()
        moving.setKeyValues([(0.0, values(1.0)), (1.0, values(5.0))])
        self.assertEqual(
            [value.value() for _, value in moving.keyValues()], [1.0, 5.0])
        for letter in (letters('q'), small('q')):
          view = QAnyStringView._fromCharInternal(letter)
          self.assertEqual(view.toString(), 'q')
        text = strings('abcb')
        text.removeIf(lambda one: one == 'b')
        self.assertEqual(str(text), 'ac')

  def test_no_file_forgets_the_class(self) -> None:
    """In no file an address with no class named goes into 'ctypes', by
    itself, in a list, or by a name."""
    folder, found = os.path.dirname(cutienator.__file__), []
    for root, folders, files in os.walk(folder):
      folders[:] = [one for one in folders if one != 'rituals']
      for file in sorted(files):
        with open(os.path.join(root, file), 'rb') as held:
          text = held.read() if file.endswith('.py') else b''
        if b'ctypes' in text and any(
            one.encode() in text for one in _GIVING):
          found.extend((file, *place) for place in self._findBare(text))
    found = [one for one in found if one[:2] not in _MADE_BY_QT]
    self.assertEqual(found, [])

  @staticmethod
  def _findBare(text: bytes) -> List[Tuple[str, int]]:
    """Gives the function and line of each such place in a file."""

    def isBare(one: Any) -> bool:
      """Whether it is the call that gives an address, of no class."""
      return isinstance(one, ast.Call) and isinstance(
          one.func, ast.Attribute) and one.func.attr in _GIVING and (
          len(one.args) == 1 and not one.keywords)

    def isInC(one: Any) -> bool:
      """Whether it calls 'ctypes', or makes an array of it."""
      if not isinstance(one, ast.Call):
        return False
      called = one.func
      if isinstance(called, ast.BinOp):
        called = called.left
      return isinstance(called, ast.Attribute) and isinstance(
          called.value, ast.Name) and called.value.id == 'ctypes' and (
          called.attr != 'addressof')

    found = []
    for function in ast.walk(ast.parse(text)):
      if not isinstance(function, ast.FunctionDef):
        continue
      names = set()
      for one in ast.walk(function):
        given = target = None
        if isinstance(one, ast.Assign):
          given, target = one.value, one.targets[0]
          if isinstance(given, (ast.ListComp, ast.GeneratorExp)):
            given = given.elt
        elif isinstance(one, ast.Call) and isinstance(
            one.func, ast.Attribute) and one.func.attr == 'append':
          given, target = one.args[0], one.func.value
        if isBare(given) and isinstance(target, ast.Name):
          names.add(target.id)
      for one in filter(isInC, ast.walk(function)):
        for each in ast.walk(ast.Tuple(one.args, ast.Load())):
          if isBare(each) or (
              isinstance(each, ast.Name) and each.id in names):
            found.append((function.name, one.lineno))
    return found


class TestTheClassStatement(_Tests):
  """What a class statement gets, and what it does to others."""

  def test_specializations(self) -> None:
    """QList[int], QSet[str] and QVariantMap beside a QObject, whichever is
    made first: they were made in the place of the QObject."""

    class Marks(QObject, QList[int]):
      """The list is made before the QObject."""

      def __init__(self) -> None:
        """The list first."""
        QList[int].__init__(self)
        QObject.__init__(self)

    class Tags(QObject, QSet[str]):
      """A set."""

      def __init__(self, tags: List[str]) -> None:
        """Both are made."""
        QObject.__init__(self)
        QSet[str].__init__(self, tags)

    class Values(QObject, QVariantMap):
      """A map, and nothing else is said of the QObject."""

      def __init__(self) -> None:
        """The map alone."""
        QVariantMap.__init__(self, {'a': 5})

    marks, tags, values = Marks(), Tags(['a', 'b']), Values()
    marks.append(4)
    self.assertEqual([*marks], [4])
    self.assertEqual(sorted(tags), ['a', 'b'])
    self.assertEqual(values.value('a').value(), 5)
    for made in (marks, tags, values):
      made.setObjectName('mine')
      self.assertEqual(made.objectName(), 'mine')

  def test_two_statements(self) -> None:
    """A class of which an event is the second half, and one of which it is
    the first: a call on the second ran in a circle without end."""

    class Told(QObject, QEvent):
      """An event that is a QObject; never made."""

    class Laid(QObject, QTextLayout):
      """The same of a text; never made."""

    class Work(QEvent, QRunnable):
      """An event that runs."""

      def __init__(self) -> None:
        """An event of the program's own."""
        QEvent.__init__(self, QEvent.Type.User)

      def run(self) -> None:
        """Nothing."""

    class Lines(QTextLayout, QRunnable):
      """A text that runs."""

      def __init__(self) -> None:
        """A text."""
        QTextLayout.__init__(self, 'lines')

      def run(self) -> None:
        """Nothing."""

    seen = []

    class Taker(QObject):
      """Notes what it is sent."""

      def event(self, event: Any) -> bool:
        """The very object of the program."""
        seen.append(event)
        return True

    work = Work()
    self.assertTrue(QCoreApplication.sendEvent(Taker(), work))
    self.assertIs(seen[0], work)
    self.assertEqual(Lines().text(), 'lines')

  def test_a_class_between(self) -> None:
    """What a class can do is the same whatever class statement stands
    before: the second one here took it away from the third."""

    class Box(QGraphicsRectItem, QRunnable):
      """The item is the first half."""

      def run(self) -> None:
        """Nothing."""

    class Filter(Box, QAbstractNativeEventFilter):
      """Never made."""

      def nativeEventFilter(self, kind: Any, message: Any) -> Any:
        """Lets everything pass."""
        return False, 0

    class Named(Box, QObject):
      """Here the QObject is."""

      def __init__(self) -> None:
        """The item by the class between."""
        QObject.__init__(self)
        Box.__init__(self, 0, 0, 5, 5)

    class Both(Filter, QObject):
      """Built on the one between, which was made before."""

      def __init__(self) -> None:
        """As above."""
        QObject.__init__(self)
        Filter.__init__(self, 0, 0, 6, 6)

    self.assertEqual(Named().rect(), QRectF(0, 0, 5, 5))
    self.assertEqual(Both().rect(), QRectF(0, 0, 6, 6))
    self.assertEqual(Box(0, 0, 7, 7).rect(), QRectF(0, 0, 7, 7))

  def test_of_a_dictionary(self) -> None:
    """A class made by calling the class of QObject with a dictionary has
    its functions turned as one of a class statement: this ended the
    program."""

    def begin(self: Any) -> None:
      """The runnable first."""
      QPolygonF.__init__(self, [QPointF(0, 0), QPointF(4, 2)])
      QObject.__init__(self)

    made = type(QObject)(
        'Made', (QObject, QPolygonF), {'__init__': begin})()
    made.setObjectName('mine')
    self.assertEqual(made.objectName(), 'mine')
    self.assertEqual(made.boundingRect(), QRectF(0, 0, 4, 2))

  def test_two_containers(self) -> None:
    """The second was made in the place of the first."""
    for bases, shared in (((QVariantList, QStringList), 'QList'),
                          ((QObject, QPolygonF, QList[int]), 'QList'),
                          ((QVariantMap, QStringList), 'CuteContainer'),
                          ((QSet[str], QVariantMap), 'CuteContainer')):
      with self.subTest(bases=bases):
        with self.assertRaises(TypeError) as caught:
          type(QObject)('Two', bases, dict())
        self.assertIn(
            'both built on %s:' % shared, str(caught.exception))

    class Text(QObject, QTextLayout, QPolygonF):
      """A class that only helps cutienator, as TextPart, is no reason."""

    self.assertEqual(len(Text.__half_classes__), 3)


class TestTheNameOfBoth(_Tests):
  """A name two classes have with several forms each."""

  def test_the_first_named(self) -> None:
    """All forms of the class named first go before those of the next: the
    whole numbers went to the QRect."""

    class Box(QGraphicsRectItem, QRect):
      """An item that is a rectangle."""

    class Big(Box):
      """A class of the program built on it."""

      def grow(self) -> None:
        """By 'super()'."""
        super().setRect(0, 0, 20, 20)

    class Row(QTreeWidgetItem, QStringList):
      """A row of a tree that is a list of text."""

    item = QGraphicsRectItem.rect
    for box in (Box(0, 0, 9, 9), Big(0, 0, 9, 9)):
      with self.subTest(box=type(box).__name__):
        self.assertEqual(item(box), QRectF(0, 0, 9, 9))
        box.setRect(1, 2, 3, 4)
        self.assertEqual(item(box), QRectF(1, 2, 3, 4))
        type(box).setRect(box, QRect(1, 1, 7, 7))
        self.assertEqual(item(box), QRectF(1, 1, 7, 7))
        self.assertEqual(QRect.width(box), 0)
        QRect.setRect(box, 0, 0, 8, 8)
        self.assertEqual((QRect.width(box), item(box).width()), (8, 7))
    big = Big()
    big.grow()
    self.assertEqual(item(big), QRectF(0, 0, 20, 20))
    for cls in (Box, Big):
      self.assertFalse(CuteMixin._wroteItself(cls, 'setRect'))
    row = Row(['a', 'b'])
    self.assertEqual(QTreeWidgetItem.text(row, 1), 'b')
    self.assertEqual(QStringList.size(row), 0)

  def test_the_next(self) -> None:
    """Where the first takes the call not at all the next has it, and where
    none does the refusal names the forms of both."""

    class Cell(QObject, QTableWidgetItem):
      """A cell of a table with signals."""

    class Vector(QPoint, QSize):
      """Two values, whose operators ask the other side."""

    parent = QObject()
    self.assertEqual(QTableWidgetItem.text(Cell('x')), 'x')
    self.assertIs(Cell(parent).parent(), parent)
    with self.assertRaises(DispatchException) as caught:
      Cell(3.5)
    for word in ('Cell.__init__', 'QObject', 'str'):
      self.assertIn(word, str(caught.exception))
    vector = Vector(3, 4)
    self.assertEqual(vector + QPoint(1, 1), QPoint(4, 5))
    self.assertEqual(vector + QSize(1, 1), QSize(0, 0))
    self.assertEqual(vector * 2, QPoint(6, 8))
    with self.assertRaises(TypeError):
      vector + 'a'

  def test_forms_of_the_program(self) -> None:
    """A form the class writes itself stands with those of the first."""

    class Own(QGraphicsRectItem, QRect):
      """Takes a text as well."""

      @overload(str)
      def setRect(self, text: str) -> None:
        """Keeps it."""
        self.text = text

    own = Own(0, 0, 4, 4)
    own.setRect('text')
    own.setRect(1, 2, 3, 4)
    self.assertEqual(own.text, 'text')
    self.assertEqual(QGraphicsRectItem.rect(own), QRectF(1, 2, 3, 4))
    self.assertTrue(CuteMixin._wroteItself(Own, 'setRect'))

  def test_a_refusal_further_in(self) -> None:
    """What the function chosen raises goes out, and the next class is not
    asked."""
    refused = []

    class First(QGraphicsRectItem):
      """Its form refuses something itself."""

      @overload(int, int, int)
      def setRect(self, x: int, y: int, size: int) -> None:
        """Hands on what no QRect takes, and what one of another object of
        its class does not."""
        refused.append(size)
        if size:
          First.setRect(self, size)
        QRect.setRect(QRect(), x, y, size)

    class Second(QRect):
      """Would take the call too."""

      @overload(int, int, int)
      def setRect(self, x: int, y: int, size: int) -> None:
        """Must not be asked."""
        refused.append('second')

    class Both(First, Second):
      """Both have the form."""

    both = Both()
    for size, name in ((0, 'QRect.setRect'), (1, 'First.setRect')):
      with self.assertRaises(DispatchException) as caught:
        both.setRect(1, 2, size)
      self.assertIn("'%s'" % name, str(caught.exception))
    self.assertEqual(refused, [0, 1])

  def test_functions_of_the_class(self) -> None:
    """Static functions of either are found through the class as before."""

    class Mail(QObject, QUrl):
      """An address with signals."""

    class Folder(QObject, QDir):
      """'exists' takes an object and is static as well."""

    self.assertEqual(
        Mail.fromLocalFile('/a').toString(), 'file:///a')
    self.assertEqual(Folder.homePath(), QDir.homePath())
    self.assertTrue(Folder('/').exists())
    self.assertFalse(Folder('/').exists('no such file of anybody'))


class TestCalledForQt(_Tests):
  """A function of cutienator that Qt calls in the place of one of the
  program, which it calls: see '__virtual_turns__'."""

  def test_relations(self) -> None:
    """Beside a QObject, Qt's own was called and not the program's."""

    class Mine(QObject, QAccessibleInterface):
      """Tells of one relation."""
      asked = 0

      def isValid(self) -> bool:
        """It is."""
        return True

      def object(self) -> Any:
        """None."""

      def childAt(self, x: int, y: int) -> Any:
        """None."""

      def parent(self) -> Any:
        """None."""

      def child(self, index: int) -> Any:
        """None."""

      def childCount(self) -> int:
        """None."""
        return 0

      def indexOfChild(self, child: Any) -> int:
        """None."""
        return -1

      def text(self, t: Any) -> str:
        """The same for all."""
        return 'mine'

      def rect(self) -> QRect:
        """Anywhere."""
        return QRect(0, 0, 1, 1)

      def role(self) -> Any:
        """A button."""
        return QAccessible.Role.Button

      def state(self) -> Any:
        """Nothing said."""
        return QAccessible.State()

      def setText(self, t: Any, text: str) -> None:
        """Not kept."""

      def relations(self, match: Any = None) -> List[Any]:
        """One, to itself."""
        self.asked += 1
        return [(self, QAccessible.RelationFlag.Label)]

    mine = Mine()
    given = mine._halfOn(QAccessibleInterface)._callAs(
        'QAccessibleInterface', 'ritual_ZNK20QAccessibleInterface9relatio'
        'nsE6QFlagsIN11QAccessible12RelationFlagEE', -1)
    self.assertEqual(Rituals.callFrom(
        'QtGui', 'ritual_cute_accessible_relations_size', given), 1)
    self.assertEqual(mine.asked, 1)

  def test_a_render_extension(self) -> None:
    """One that is a QObject draws, and is held by the scene while nobody
    else holds it."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtension
    from test_ledger_p197_render_extensions import _Scene, _createClasses
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
    scene, ran = _Scene(), []
    if scene.root is None:
      self.skipTest('QML has no scene here: %s' % scene.errors)

    class Drawing(QObject, QSSGRenderExtension):
      """Tells by a signal what ran."""
      done = Signal(str)

      def __init__(self) -> None:
        """Heard by the test."""
        super().__init__()
        self.done.connect(ran.append)

      def prepareData(self, data: Any) -> bool:
        """There is something to draw."""
        self.done.emit('prepareData')
        return True

      def prepareRender(self, data: Any) -> None:
        """Noted."""
        self.done.emit('prepareRender')

      def render(self, data: Any) -> None:
        """Noted."""
        self.done.emit('render')

      def resetForFrame(self) -> None:
        """Noted."""
        self.done.emit('resetForFrame')

      def mode(self) -> Any:
        """Within the pass of the scene."""
        return QSSGRenderExtension.RenderMode.Main

      def stage(self) -> Any:
        """Over the scene."""
        return QSSGRenderExtension.RenderStage.PostColor

    item = _createClasses()[1](Drawing)
    self.assertTrue(scene.listed.append(item))
    scene.draw(1)
    gc.collect()
    scene.draw(1)
    scene.view.close()
    scene.remove(scene.view)
    scene.folder.cleanup()
    self.assertEqual(ran[:5], [
        'prepareData', 'prepareRender', 'render', 'resetForFrame',
        'prepareData'])


if __name__ == '__main__':
  unittest.main()
