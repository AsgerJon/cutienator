"""
TestAccessibleOfAProgram has a program say itself what stands for its
objects before a helper for people who do not see: with all the parts such
an object can have, with a factory of its own, and in the events that tell of
it. By hand: Charon makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import Any, Callable, Dict, List, Optional

from cutienator.QtCore import QCoreApplication, QEvent, QObject, QRect
from cutienator.QtCore import QVariant
from cutienator.QtGui import QAccessible, QAccessibleActionInterface
from cutienator.QtGui import QAccessibleAnnouncementEvent
from cutienator.QtGui import QAccessibleApplication
from cutienator.QtGui import QAccessibleAttributesInterface
from cutienator.QtGui import QAccessibleBridge, QAccessibleBridgePlugin
from cutienator.QtGui import QAccessibleEditableTextInterface
from cutienator.QtGui import QAccessibleEvent, QAccessibleHyperlinkInterface
from cutienator.QtGui import QAccessibleImageInterface, QAccessibleInterface
from cutienator.QtGui import QAccessibleObject, QAccessiblePlugin
from cutienator.QtGui import QAccessibleSelectionInterface
from cutienator.QtGui import QAccessibleStateChangeEvent
from cutienator.QtGui import QAccessibleTableCellInterface
from cutienator.QtGui import QAccessibleTableInterface
from cutienator.QtGui import QAccessibleTableModelChangeEvent
from cutienator.QtGui import QAccessibleTextCursorEvent
from cutienator.QtGui import QAccessibleTextInsertEvent
from cutienator.QtGui import QAccessibleTextInterface
from cutienator.QtGui import QAccessibleTextRemoveEvent
from cutienator.QtGui import QAccessibleTextSelectionEvent
from cutienator.QtGui import QAccessibleTextUpdateEvent
from cutienator.QtGui import QAccessibleValueChangeEvent
from cutienator.QtGui import QAccessibleValueInterface
from cutienator.QtGui import QAccessibleViewportInterface, QGuiApplication
from cutienator.QtGui import QWindow

from tests.kept_test import KeptTest

ROLE, TEXT, EVENT = QAccessible.Role, QAccessible.Text, QAccessible.Event
KIND = QAccessible.InterfaceType

#  What a part of each type has to have written, and what gives it.
PARTS = {
    'textInterface': (KIND.TextInterface, QAccessibleTextInterface, (
        'selectionCount', 'cursorPosition', 'text', 'characterCount',
        'characterRect', 'offsetAtPoint', 'attributes', 'setSelection',
        'setCursorPosition', 'selection', 'addSelection', 'removeSelection',
        'scrollToSubstring')),
    'editableTextInterface': (
        KIND.EditableTextInterface, QAccessibleEditableTextInterface,
        ('deleteText', 'insertText', 'replaceText')),
    'valueInterface': (KIND.ValueInterface, QAccessibleValueInterface, (
        'currentValue', 'maximumValue', 'minimumValue', 'minimumStepSize',
        'setCurrentValue')),
    'actionInterface': (KIND.ActionInterface, QAccessibleActionInterface, (
        'actionNames', 'doAction', 'keyBindingsForAction')),
    'imageInterface': (KIND.ImageInterface, QAccessibleImageInterface, (
        'imageDescription', 'imageSize', 'imagePosition')),
    'tableInterface': (KIND.TableInterface, QAccessibleTableInterface, (
        'caption', 'summary', 'cellAt', 'selectedCellCount',
        'selectedCells', 'columnDescription', 'rowDescription',
        'selectedColumnCount', 'selectedRowCount', 'columnCount', 'rowCount',
        'selectedColumns', 'selectedRows', 'isColumnSelected',
        'isRowSelected', 'selectRow', 'selectColumn', 'unselectRow',
        'unselectColumn', 'modelChange')),
    'tableCellInterface': (
        KIND.TableCellInterface, QAccessibleTableCellInterface, (
            'isSelected', 'columnHeaderCells', 'rowHeaderCells',
            'columnIndex', 'rowIndex', 'columnExtent', 'rowExtent',
            'table')),
    'hyperlinkInterface': (
        KIND.HyperlinkInterface, QAccessibleHyperlinkInterface,
        ('anchor', 'anchorTarget', 'startIndex', 'endIndex', 'isValid')),
    'selectionInterface': (
        KIND.SelectionInterface, QAccessibleSelectionInterface, (
            'selectedItemCount', 'selectedItems', 'selectedItem',
            'isSelected', 'select', 'unselect', 'selectAll', 'clear')),
    'attributesInterface': (
        KIND.AttributesInterface, QAccessibleAttributesInterface,
        ('attributeKeys', 'attributeValue')),
    'viewportInterface': (
        KIND.ViewportInterface, QAccessibleViewportInterface, (
            'contentSize', 'position', 'viewportSize', 'isIndexed',
            'setPosition'))}


def part(base: type, names: Any, heard: List[Any]) -> Any:
  """Gives an object of a program's class that writes the functions named,
  each noting that it was called and with what."""

  def write(name: str) -> Callable:
    """Gives the function for a name."""

    def own(self, *args: Any) -> None:
      """Notes the call."""
      heard.append((name, args))

    own.__name__ = name
    return own

  space = {name: write(name) for name in names}  # type: Dict[str, Any]
  space.update({'__module__': __name__,
                '__qualname__': 'Own%s' % base.__name__})
  return type(base)('Own%s' % base.__name__, (base,), space)()


class Said(QAccessibleInterface):
  """All that a program says of something that is no object of Qt."""

  def __init__(self, about: Optional[QObject] = None) -> None:
    """It has no parts yet."""
    super().__init__()
    self.about, self.parts, self.asked = about, {}, []  # type: Any
    self.children, self.words = [], {TEXT.Name: 'said'}  # type: Any
    self.place = QRect(1, 2, 3, 4)

  def isValid(self) -> bool:
    """It always is."""
    return True

  def object(self) -> Optional[QObject]:
    """The object, where there is one."""
    return self.about

  def childAt(self, x: int, y: int) -> Optional[QAccessibleInterface]:
    """None is anywhere."""
    return None

  def parent(self) -> Optional[QAccessibleInterface]:
    """It stands alone."""
    return None

  def child(self, index: int) -> Optional[QAccessibleInterface]:
    """One of them."""
    return self.children[index] if index < len(self.children) else None

  def childCount(self) -> int:
    """How many there are."""
    return len(self.children)

  def indexOfChild(self, child: Optional[QAccessibleInterface]) -> int:
    """Which one it is."""
    return self.children.index(child) if child in self.children else -1

  def text(self, kind: QAccessible.Text) -> str:
    """Its name."""
    return self.words.get(kind, '')

  def setText(self, kind: QAccessible.Text, text: str) -> None:
    """Takes another."""
    self.words[kind] = text

  def rect(self) -> QRect:
    """Where it is."""
    return self.place

  def role(self) -> QAccessible.Role:
    """A clock."""
    return ROLE.Clock

  def state(self) -> QAccessible.State:
    """It can be checked."""
    one = QAccessible.State()
    one.checkable = True
    return one

  def focusChild(self) -> Optional[QAccessibleInterface]:
    """Hands it on."""
    self.asked.append('focusChild')
    return super().focusChild()

  def virtual_hook(self, which: int, data: Any) -> None:
    """Hands it on."""
    self.asked.append(('hook', which))
    return super().virtual_hook(which, data)

  def interface_cast(self, kind: QAccessible.InterfaceType) -> Any:
    """Gives the address of a part, or what Qt gives."""
    self.asked.append(kind)
    if kind in self.parts:
      return self.parts[kind].uglySide.getAddress()
    return super().interface_cast(kind)


class Handed(QAccessibleObject):
  """Hands on what Qt's own says of an object."""

  def __init__(self, one: QObject, *children: Any) -> None:
    """It has these below it."""
    super().__init__(one)
    self.children, self.asked = children, []  # type: Any

  def isValid(self) -> bool:
    """Hands it on."""
    self.asked.append('isValid')
    return super().isValid()

  def object(self) -> Optional[QObject]:
    """Hands it on."""
    self.asked.append('object')
    return super().object()

  def rect(self) -> QRect:
    """Hands it on."""
    self.asked.append('rect')
    return super().rect()

  def childAt(self, x: int, y: int) -> Optional[QAccessibleInterface]:
    """Hands it on."""
    self.asked.append(('childAt', x, y))
    return super().childAt(x, y)

  def setText(self, kind: QAccessible.Text, text: str) -> None:
    """Hands it on."""
    self.asked.append(('setText', kind, text))
    super().setText(kind, text)

  def parent(self) -> Optional[QAccessibleInterface]:
    """There is none."""
    return None

  def child(self, index: int) -> Optional[QAccessibleInterface]:
    """One of them."""
    return self.children[index]

  def childCount(self) -> int:
    """How many there are."""
    return len(self.children)

  def indexOfChild(self, child: Optional[QAccessibleInterface]) -> int:
    """Which one it is."""
    return self.children.index(child)

  def text(self, kind: QAccessible.Text) -> str:
    """It has none."""
    return ''

  def role(self) -> QAccessible.Role:
    """A clock."""
    return ROLE.Clock

  def state(self) -> QAccessible.State:
    """Nothing special."""
    return QAccessible.State()


def handingOn(name: str) -> Callable:
  """Gives a function that notes the call and hands it on."""

  def own(self, *args: Any) -> Any:
    """Notes it."""
    self.asked.append(name)
    return getattr(super(Desk, self), name)(*args)

  own.__name__ = name
  return own


#  Hands on what Qt's own says of the application.
DESK = ('window', 'childCount', 'indexOfChild', 'focusChild', 'parent',
        'child', 'text', 'role', 'state')
Desk = type(QAccessibleApplication)('Desk', (QAccessibleApplication,), dict(
    {name: handingOn(name) for name in DESK}, __module__=__name__,
    __qualname__='Desk'))  # type: Any


class Shown(QWindow):
  """A window with something to say."""

  def __init__(self) -> None:
    """It says it itself."""
    super().__init__()
    self.said = Said(self)
    #  From here on Qt finds it whenever it is asked about the window.
    QAccessible.registerAccessibleInterface(self.said)

  def accessibleRoot(self) -> QAccessibleInterface:
    """What stands for it."""
    return self.said


class TestAccessibleOfAProgram(KeptTest):
  """QAccessibleInterface and its parts, QAccessibleObject,
  QAccessibleApplication, QAccessible and the events."""

  @classmethod
  def setUpClass(cls) -> None:
    """An application is one of the things that are told of."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_parts(self) -> None:
    """Qt asks for each part by its number, and finds that of the
    program."""
    one = Said()
    for ask, (kind, base, names) in PARTS.items():
      with self.subTest(ask=ask):
        del one.asked[:]
        self.assertIsNone(getattr(one, ask)())
        self.assertEqual(one.asked, [kind])
        one.parts[kind] = part(base, names, [])
        self.assertIsInstance(one.parts[kind], base)
        self.assertIs(getattr(one, ask)(), one.parts[kind])
        self.assertEqual(one.asked, [kind, kind])
    self.assertIsNone(one.focusChild())
    self.assertIsNone(one.virtual_hook(3, None))
    self.assertEqual(one.asked[-2:], ['focusChild', ('hook', 3)])

  def test_table_told(self) -> None:
    """While somebody listens, Qt tells a table that its model changed."""
    one, heard, change = Said(), [], QAccessibleTableModelChangeEvent
    kind, base, names = PARTS['tableInterface']
    one.parts[kind] = part(base, names, heard)
    before = QAccessible.isActive()
    self.addCleanup(QAccessible.setActive, before)
    QAccessible.setActive(True)
    if not QAccessible.isActive():
      self.skipTest('nothing on this platform listens')
    event = change(one, change.ModelChangeType.RowsInserted)
    event.setFirstRow(2)
    QAccessible.updateAccessibility(event)
    self.assertEqual([name for name, _ in heard], ['modelChange'])
    told = heard[0][1][0]
    self.assertEqual(told.uniqueId(), event.uniqueId())
    self.assertEqual((told.modelChangeType(), told.firstRow()),
                     (change.ModelChangeType.RowsInserted, 2))

  def test_object(self) -> None:
    """Of an object of Qt: it is there as long as that is."""
    one, inner = QObject(), Said()
    say = Handed(one, inner)
    self.assertTrue(say.isValid())
    self.assertIs(say.object(), one)
    self.assertEqual(say.rect(), QRect())
    #  The child is at 1, 2 and three wide and four high.
    self.assertIs(say.childAt(3, 5), inner)
    self.assertIsNone(say.childAt(4, 5))
    self.assertIsNone(say.childAt(3, 6))
    say.setText(TEXT.Name, 'hay')
    self.assertEqual(say.text(TEXT.Name), '')
    self.assertEqual(say.asked, [
        'isValid', 'object', 'rect', ('childAt', 3, 5), ('childAt', 4, 5),
        ('childAt', 3, 6), ('setText', TEXT.Name, 'hay')])
    gone = QObject()
    say = Handed(gone)
    self.assertTrue(say.isValid())
    gone.deleteLater()
    QCoreApplication.sendPostedEvents(gone, QEvent.Type.DeferredDelete.value)
    self.assertFalse(say.isValid())
    self.assertIsNone(say.object())

  def test_application(self) -> None:
    """What stands for the whole program: its windows are below it."""
    window, two = Shown(), QWindow()
    window.setGeometry(10, 10, 80, 60)
    window.show()
    window.requestActivate()
    self.until(lambda: QGuiApplication.focusWindow() is window)
    for one in (QAccessibleApplication(), Desk()):
      one.asked = getattr(one, 'asked', [])
      with self.subTest(one=type(one).__name__):
        at = one.indexOfChild(window.said)
        self.assertGreaterEqual(at, 0)
        self.assertLess(at, one.childCount())
        self.assertIs(one.child(at), window.said)
        self.assertEqual(one.indexOfChild(None), -1)
        self.assertEqual(one.indexOfChild(Said(two)), -1)
        self.assertIsNone(one.child(one.childCount()))
        self.assertIsNone(one.window())
        self.assertIsNone(one.parent())
        self.assertIs(one.focusChild(), window.said)
        self.assertEqual(one.role(), ROLE.Application)
        self.assertTrue(one.state() == QAccessible.State())
        self.assertEqual(one.text(TEXT.Name), self.app.applicationName())
        self.assertEqual(
            one.text(TEXT.Description), self.app.applicationFilePath())
        self.assertEqual(
            one.text(TEXT.Identifier), self.app.desktopFileName())
        self.assertEqual(one.text(TEXT.Value), '')
        self.assertIs(one.object(), self.app)
    self.assertEqual({*one.asked}, {*DESK})
    window.hide()

  def test_application_by_qt(self) -> None:
    """The same, made by Qt."""
    window = Shown()
    window.setGeometry(10, 10, 80, 60)
    window.show()
    window.requestActivate()
    self.until(lambda: QGuiApplication.focusWindow() is window)
    #  Python knows it by the class all of them share: so the class is named.
    one = QAccessible.queryAccessibleInterface(self.app)
    base, desk = QAccessibleObject, QAccessibleApplication
    self.assertTrue(base.isValid(one))
    self.assertIs(base.object(one), self.app)
    self.assertEqual(base.rect(one), QRect())
    window.said.place = QRect(4000, 3000, 3, 4)
    self.assertIs(base.childAt(one, 4002, 3003), window.said)
    self.assertIsNone(base.childAt(one, 5000, 5000))
    #  An application takes no other name so.
    base.setText(one, TEXT.Name, 'other')
    self.assertEqual(desk.text(one, TEXT.Name), self.app.applicationName())
    self.assertEqual(
        desk.text(one, TEXT.Description), self.app.applicationFilePath())
    at = desk.indexOfChild(one, window.said)
    self.assertGreaterEqual(at, 0)
    self.assertLess(at, desk.childCount(one))
    self.assertIs(desk.child(one, at), window.said)
    self.assertIsNone(desk.child(one, desk.childCount(one)))
    self.assertIsNone(desk.window(one))
    self.assertIsNone(desk.parent(one))
    self.assertIs(desk.focusChild(one), window.said)
    self.assertEqual(desk.role(one), ROLE.Application)
    self.assertTrue(desk.state(one) == QAccessible.State())
    window.hide()

  def test_window_qt_was_not_told_of(self) -> None:
    """A window gives an interface nobody registered: C++ finds none for it
    then, and asks that where it is."""

    class Quiet(QWindow):
      """Says nothing to Qt beforehand."""

      def accessibleRoot(self) -> QAccessibleInterface:
        """What stands for it."""
        return self.said

    window = Quiet()
    window.said = Said(window)
    window.show()
    one = QAccessible.queryAccessibleInterface(self.app)
    for ask in (one.childAt, lambda x, y: QAccessibleObject.childAt(
        one, x, y)):
      with self.assertRaises(RuntimeError):
        ask(1, 1)
    QAccessible.registerAccessibleInterface(window.said)
    self.assertIsNone(one.childAt(5000, 5000))
    window.hide()

  def test_factory(self) -> None:
    """A function of a program makes what stands for an object."""
    asked, made, wanted = [], [], [QObject(), QObject()]

    def make(key: int, one: int) -> Optional[int]:
      """Is handed a text of Qt and an object, and gives an address."""
      where = ctypes.c_void_p.from_address(key + 8).value
      size = ctypes.c_ssize_t.from_address(key + 16).value
      asked.append(ctypes.string_at(where, 2 * size).decode('utf-16-le'))
      if one != wanted[0].uglySide.getAddress():
        return None
      made.append(Said(wanted[0]))
      return made[-1].uglySide.getAddress()

    call = ctypes.CFUNCTYPE(
        ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)(make)
    where = ctypes.cast(call, ctypes.c_void_p).value
    self.assertIsNone(QAccessible.queryAccessibleInterface(wanted[0]))
    QAccessible.installFactory(where)
    try:
      given = QAccessible.queryAccessibleInterface(wanted[0])
      self.assertEqual(len(made), 1)
      self.assertIs(given, made[0])
      self.assertEqual(asked, ['QObject'])
      #  Qt keeps it, and asks no second time.
      self.assertIs(
          QAccessible.queryAccessibleInterface(wanted[0]), made[0])
      self.assertEqual(asked, ['QObject'])
      self.assertIsNone(QAccessible.queryAccessibleInterface(wanted[1]))
      self.assertEqual(asked, ['QObject', 'QObject'])
    finally:
      QAccessible.removeFactory(where)
    self.assertIsNone(QAccessible.queryAccessibleInterface(wanted[1]))
    self.assertEqual(len(asked), 2)

  def test_root(self) -> None:
    """A function of a program hears which object is the root."""
    heard, one = [], QObject()
    call = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(heard.append)
    where = ctypes.cast(call, ctypes.c_void_p).value
    before = QAccessible.installRootObjectHandler(where)
    try:
      QAccessible.setRootObject(one)
      self.assertEqual(heard, [one.uglySide.getAddress()])
      QAccessible.setRootObject(None)
      self.assertEqual(heard[1:], [None])
    finally:
      self.assertEqual(QAccessible.installRootObjectHandler(before), where)

  def test_state(self) -> None:
    """What an object is, and what of it changed."""
    one = QAccessible.State()
    self.assertFalse(one.checked or one.focused or one.disabled)
    one.checked = one.selfVoicing = True
    two = QAccessible.State(one)
    self.assertTrue(two == one)
    self.assertTrue(two.checked and two.selfVoicing)
    two.checked = False
    self.assertFalse(two == one)
    self.assertTrue(one.checked)
    self.assertFalse(QAccessible.State() == one)

  def test_events(self) -> None:
    """Each kind of event tells of an interface, and of an object."""
    state, about = QAccessible.State(), QObject()
    state.checked = True
    change = QAccessibleTableModelChangeEvent.ModelChangeType
    alone, held = Said(), Said(about)
    number = QAccessible.uniqueId(alone)
    for kind, args, told, answers in (
        (QAccessibleEvent, (EVENT.NameChanged,), EVENT.NameChanged, {}),
        (QAccessibleAnnouncementEvent, ('hay',), EVENT.Announcement,
         {'message': 'hay'}),
        (QAccessibleTableModelChangeEvent, (change.RowsRemoved,),
         EVENT.TableModelChanged, {'modelChangeType': change.RowsRemoved}),
        (QAccessibleTextCursorEvent, (3,), EVENT.TextCaretMoved,
         {'cursorPosition': 3}),
        (QAccessibleTextInsertEvent, (2, 'hay'), EVENT.TextInserted,
         {'changePosition': 2, 'textInserted': 'hay'}),
        (QAccessibleTextRemoveEvent, (4, 'stack'), EVENT.TextRemoved,
         {'changePosition': 4, 'textRemoved': 'stack'}),
        (QAccessibleTextSelectionEvent, (1, 5), EVENT.TextSelectionChanged,
         {'selectionStart': 1, 'selectionEnd': 5}),
        (QAccessibleTextUpdateEvent, (6, 'old', 'new'), EVENT.TextUpdated,
         {'changePosition': 6, 'textRemoved': 'old',
          'textInserted': 'new'}),
        (QAccessibleValueChangeEvent, (QVariant(7),), EVENT.ValueChanged,
         {'value': QVariant(7)}),
        (QAccessibleStateChangeEvent, (state,), EVENT.StateChanged, {})):
      with self.subTest(kind=kind.__name__):
        event = kind(alone, *args)
        self.assertEqual(event.type(), told)
        self.assertIsNone(event.object())
        self.assertEqual(event.uniqueId(), number)
        self.assertIs(event.accessibleInterface(), alone)
        other = kind(held, *args)
        self.assertIs(other.object(), about)
        for name, answer in answers.items():
          self.assertEqual(getattr(event, name)(), answer, name)
          self.assertEqual(getattr(other, name)(), answer, name)
    for one in (alone, about):
      told = QAccessibleStateChangeEvent(one, state)
      self.assertEqual(told.type(), EVENT.StateChanged)
      self.assertTrue(told.changedStates() == state)
      self.assertFalse(told.changedStates().focused)

  def test_plugins(self) -> None:
    """What a program gives instead of a plugin."""
    owner = QObject()

    class Bridge(QAccessibleBridge):
      """Hears of all that changes."""

      def setRootObject(self, root: Any) -> None:
        """Notes it."""

      def notifyAccessibilityUpdate(self, event: Any) -> None:
        """Notes it."""

    class Bridges(QAccessibleBridgePlugin):
      """Gives one."""

      def create(self, key: str) -> QAccessibleBridge:
        """Makes it."""
        return Bridge()

    class Interfaces(QAccessiblePlugin):
      """Gives an interface."""

      def create(self, key: str, about: Any) -> QAccessibleInterface:
        """Makes it."""
        return Said(about)

    self.assertIsNotNone(Bridge().uglySide.getAddress())
    for kind, made in ((Bridges, Bridge), (Interfaces, Said)):
      one = kind(owner)
      self.assertIs(one.parent(), owner)
      self.assertTrue(one.inherits(kind.__mro__[1].__name__))
      args = ('hay',) if kind is Bridges else ('hay', owner)
      self.assertIsInstance(one.create(*args), made)
