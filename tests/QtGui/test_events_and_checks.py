"""
TestEventsAndChecks makes the events of devices that Charon had nothing to
hand over for, asks the checks of what is typed that a scene of QML makes,
and the items a model makes itself. By hand: some of it takes a tag that is
a type alone, and some Qt alone makes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QDataStream, QEvent
from cutienator.QtCore import QIODevice, QLocale, QObject, QPointF, QVariant
from cutienator.QtCore import Qt
from cutienator.QtGui import QAbstractUndoItem, QChildWindowEvent, QColor
from cutienator.QtGui import QDoubleValidator, QEventPoint, QGenericPlugin
from cutienator.QtGui import QGuiApplication, QIconEnginePlugin
from cutienator.QtGui import QInputDevice, QInputEvent, QIntValidator
from cutienator.QtGui import QKeySequence
from cutienator.QtGui import QNativeGestureEvent, QPointerEvent
from cutienator.QtGui import QPointingDevice, QPointingDeviceUniqueId
from cutienator.QtGui import QRegularExpressionValidator
from cutienator.QtGui import QScreenOrientationChangeEvent, QShortcut
from cutienator.QtGui import QStandardItem
from cutienator.QtGui import QStandardItemModel, QSyntaxHighlighter
from cutienator.QtGui import QTextCursor, QTextDocument
from cutienator.QtGui import QTouchEvent, QValidator, QWindow

from tests.kept_test import KeptTest

KIND, STATE = QEvent.Type, QValidator.State
DEVICE, POINTER = QInputDevice.DeviceType, QPointingDevice.PointerType


class Change(QAbstractUndoItem):
  """A change of a program among those of a text."""

  def __init__(self, heard: List[str]) -> None:
    """It notes what is done with it."""
    super().__init__()
    self.heard = heard

  def undo(self) -> None:
    """Is taken back."""
    self.heard.append('undo')

  def redo(self) -> None:
    """Is made again."""
    self.heard.append('redo')


class TestEventsAndChecks(KeptTest):
  """QInputEvent, QPointerEvent, QEventPoint, QInputDevice, the validators,
  QStandardItem and QAbstractUndoItem."""

  @classmethod
  def setUpClass(cls) -> None:
    """Devices and windows need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def device(number: int, pointer: Any = POINTER.Finger,
             unique: int = -1) -> QPointingDevice:
    """Gives a device with a number at the system."""
    return QPointingDevice(
        'screen', number, DEVICE.TouchScreen, pointer,
        QInputDevice.Capability.Position, 5, 1, 'seat',
        QPointingDeviceUniqueId.fromNumericId(unique))

  def test_tags(self) -> None:
    """An event is told by its tag whether it comes from a pointer, and
    whether from one with a single point."""
    one, shift = self.device(3), Qt.KeyboardModifier.ShiftModifier
    many, single = QEvent.PointerEventTag(), QEvent.SinglePointEventTag()
    for kind, tag, answers in (
        (QInputEvent, many, (True, True, False)),
        (QInputEvent, single, (True, True, True)),
        (QPointerEvent, single, (True, True, True))):
      with self.subTest(kind=kind.__name__, tag=type(tag).__name__):
        event = kind(KIND.MouseMove, tag, one, shift)
        self.assertEqual(
            (event.isInputEvent(), event.isPointerEvent(),
             event.isSinglePointEvent()), answers)
        self.assertEqual(event.type(), KIND.MouseMove)
        self.assertIs(event.device(), one)
        self.assertEqual(event.modifiers(), shift)
        plain = kind(KIND.KeyPress, tag, None)
        self.assertIsNone(plain.device())
        self.assertEqual(
            plain.modifiers(), Qt.KeyboardModifier.NoModifier)
    self.assertFalse(QInputEvent(KIND.KeyPress, one).isPointerEvent())

  def test_places(self) -> None:
    """A place as a part of all that a device can reach: of nothing, where
    the device does not say how far that is."""
    devices = [self.device(4), QPointingDevice.primaryPointingDevice()]
    at = QPointF(120.0, 90.0)
    for one in devices:
      event = QTouchEvent(
          KIND.TouchBegin, one, Qt.KeyboardModifier.NoModifier,
          [QEventPoint(1, QEventPoint.State.Pressed, at, at)])
      point, box = event.points()[0], one.availableVirtualGeometry()
      wanted = QPointF()
      if not box.isNull():
        wanted = QPointF((120.0 - box.left()) / box.width(),
                         (90.0 - box.top()) / box.height())
      self.assertEqual(point.globalPosition(), at)
      self.assertEqual(point.normalizedPosition(), wanted)
      self.assertEqual(point.normalizedPos(), wanted)
      for name, place in (('startNormalizedPos', 'globalPressPosition'),
                          ('lastNormalizedPos', 'globalLastPosition')):
        found, where = getattr(point, name)(), getattr(point, place)()
        if box.isNull():
          self.assertEqual(found, QPointF(), name)
        else:
          self.assertEqual(found, QPointF(
              (where.x() - box.left()) / box.width(),
              (where.y() - box.top()) / box.height()), name)

  def test_devices(self) -> None:
    """Two are the same where their number is; two pens, where the pen and
    its end are too."""
    one, same, other = self.device(5), self.device(5), self.device(6)
    self.assertTrue(one == same)
    self.assertFalse(one == other)
    end = self.device(5, POINTER.Eraser)
    pen = self.device(5, POINTER.Finger, 77)
    for each in (end, pen):
      self.assertTrue(QInputDevice.__eq__(one, each))
      self.assertFalse(one == each)
    keys = QInputDevice('keys', 5, DEVICE.Keyboard, 'seat')
    self.assertTrue(keys == QInputDevice('more', 5, DEVICE.Keyboard))
    self.assertFalse(keys == QInputDevice('keys', 6, DEVICE.Keyboard))
    QInputDevice.primaryKeyboard()
    seats = [*QInputDevice.seatNames()]
    self.assertEqual(
        {*seats}, {each.seatName() for each in QInputDevice.devices()})
    self.assertEqual(len(seats), len({*seats}))
    self.assertGreater(len(seats), 0)

  def test_copies(self) -> None:
    """An event of a window, of a screen and of fingers, copied by Python
    and by Qt, and the copy of Qt copied once more."""
    window, screen = QWindow(), QGuiApplication.primaryScreen()
    way = Qt.ScreenOrientation.InvertedPortraitOrientation
    one = QChildWindowEvent(KIND.ChildWindowAdded, window)
    for each in (QChildWindowEvent(one), one.clone(), one.clone().clone()):
      self.assertEqual(each.type(), KIND.ChildWindowAdded)
      self.assertIs(each.child(), window)
      self.assertIsNot(each, one)
    one = QScreenOrientationChangeEvent(screen, way)
    for each in (one, QScreenOrientationChangeEvent(one), one.clone(),
                 one.clone().clone()):
      self.assertEqual(each.type(), KIND.OrientationChange)
      self.assertIs(each.screen(), screen)
      self.assertEqual(each.orientation(), way)
    at, kind = QPointF(1.0, 2.0), Qt.NativeGestureType.SwipeNativeGesture
    fingers = QNativeGestureEvent(
        kind, self.device(7), 3, at, at, at, 1.5, QPointF(5.0, 6.0))
    self.assertEqual(fingers.fingerCount(), 3)
    self.assertEqual((fingers.gestureType(), fingers.value()), (kind, 1.5))
    self.assertEqual(fingers.clone().fingerCount(), 3)

  def made(self, text: str) -> Any:
    """Gives an object that QML makes."""
    if 'QtQuick' not in Rituals.getInstalledParts():
      self.skipTest('there is no QtQuick here')
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    self.engine = QQmlEngine()
    self.component = QQmlComponent(self.engine)
    self.component.setData(
        QByteArray(b'import QtQuick\n' + text.encode()), QUrl())
    one = self.component.create()
    self.assertIsNotNone(one, self.component.errorString())
    self.addCleanup(one.deleteLater)
    return one

  def test_whole_numbers(self) -> None:
    """The check a scene makes for whole numbers."""
    one = self.made('IntValidator { bottom: 10; top: 99 }')
    self.assertIsInstance(one, QIntValidator)
    for text, wanted in (('42', STATE.Acceptable), ('4', STATE.Intermediate),
                         ('hay', STATE.Invalid), ('123', STATE.Invalid)):
      self.assertEqual(one.validate(text, 1), (wanted, text, 1))
    #  It writes a number as people do there.
    one.setLocale(QLocale('en_US'))
    self.assertEqual(QIntValidator.fixup(one, '1234'), '1,234')
    self.assertEqual(QIntValidator.fixup(one, 'hay'), 'hay')

  def test_numbers(self) -> None:
    """The check a scene makes for numbers with a fraction."""
    one = self.made('DoubleValidator { bottom: 1; top: 9; decimals: 2; '
                    'notation: DoubleValidator.StandardNotation }')
    self.assertIsInstance(one, QDoubleValidator)
    one.setLocale(QLocale('en_US'))
    for text, wanted in (('4.25', STATE.Acceptable), ('4.', (
        STATE.Acceptable)), ('4.255', STATE.Invalid), ('x', STATE.Invalid)):
      self.assertEqual(one.validate(text, 0)[0], wanted, text)
    self.assertEqual(one.validate('4.25', 3), (STATE.Acceptable, '4.25', 3))
    self.assertEqual(QDoubleValidator.fixup(one, '1234.5'), '1,234.5')
    self.assertEqual(QDoubleValidator.fixup(one, 'hay'), 'hay')

  def test_words(self) -> None:
    """The check a scene makes by an expression."""
    one = self.made(
        'RegularExpressionValidator { regularExpression: /[a-f]{3}/ }')
    self.assertIsInstance(one, QRegularExpressionValidator)
    self.assertEqual(one.validate('abc', 2), (STATE.Acceptable, 'abc', 2))
    self.assertEqual(one.validate('ab', 2)[0], STATE.Intermediate)
    #  Where it goes wrong the place is set behind the text.
    self.assertEqual(one.validate('xyz', 1), (STATE.Invalid, 'xyz', 3))
    #  It knows no better text, and QValidator itself changes none.
    self.assertEqual(one.fixup('xyz'), 'xyz')

  def test_items(self) -> None:
    """The items a model makes by itself, and the model of a list to choose
    from."""
    model = QStandardItemModel(1, 1)
    self.assertTrue(model.setData(model.index(0, 0), QVariant('needle')))
    one, held = model.item(0, 0), QBuffer()
    one.setBackground(QColor(1, 2, 3))
    held.open(QIODevice.OpenModeFlag.ReadWrite)
    one.write(QDataStream(held))
    held.seek(0)
    other = one.clone()
    other.setText('hay')
    other.read(QDataStream(held))
    self.assertEqual(other.text(), 'needle')
    self.assertEqual(other.background().color(), QColor(1, 2, 3))
    top = QStandardItem('top')
    for word in 'abcd':
      top.appendRow([QStandardItem(word + '0'), QStandardItem(word + '1'),
                     QStandardItem(word + '2')])
    top.removeRows(1, 2)
    self.assertEqual([top.child(at).text() for at in range(top.rowCount())],
                     ['a0', 'd0'])
    top.removeColumns(0, 2)
    self.assertEqual((top.columnCount(), top.child(1).text()), (1, 'd2'))

  def test_change_of_a_program(self) -> None:
    """A text takes a change of a program back with its own."""
    document, heard = QTextDocument(), []
    cursor = QTextCursor(document)
    cursor.insertText('hay')
    #  The text does not keep what Python has of it: the program does.
    change = Change(heard)
    document.appendUndoItem(change)
    document.undo()
    self.assertEqual(heard, ['undo'])
    self.assertEqual(document.toPlainText(), 'hay')
    document.redo()
    self.assertEqual(heard, ['undo', 'redo'])
    document.undo()
    document.undo()
    self.assertEqual((heard, document.toPlainText()), (
        ['undo', 'redo', 'undo'], ''))

  def test_shortcuts(self) -> None:
    """Each has a number of its own once it has a key."""
    window = QWindow()
    one, two = (QShortcut(QKeySequence(keys), window)
                for keys in ('Ctrl+K', 'Ctrl+L'))
    none = QShortcut(window)
    self.assertEqual(none.id(), 0)
    self.assertNotIn(0, (one.id(), two.id()))
    self.assertNotEqual(one.id(), two.id())
    none.setKey(QKeySequence('Ctrl+M'))
    self.assertNotIn(none.id(), (0, one.id(), two.id()))
    self.assertIs(one.parentWidget(), window)

  def test_colors_of_words(self) -> None:
    """What colors a text belongs to an object that need not be one."""

    class Words(QSyntaxHighlighter):
      """Notes each line."""

      seen = []  # type: List[str]

      def highlightBlock(self, text: str) -> None:
        """Notes it."""
        self.seen.append(text)

    owner, document = QObject(), QTextDocument('hay\nstack')
    one = Words(owner)
    self.assertIs(one.parent(), owner)
    self.assertIsNone(one.document())
    one.setDocument(document)
    one.rehighlight()
    self.assertEqual(one.seen[:2], ['hay', 'stack'])

  def test_plugins(self) -> None:
    """What a program gives instead of a plugin lives with its parent."""

    class Devices(QGenericPlugin):
      """Gives nothing."""

      def create(self, name: str, how: str) -> None:
        """Nothing is known by a name."""

    class Engines(QIconEnginePlugin):
      """Gives nothing."""

      def create(self, name: str = '') -> None:
        """Nothing is known by a name."""

    owner = QObject()
    for kind, name in ((Devices, 'QGenericPlugin'),
                       (Engines, 'QIconEnginePlugin')):
      one = kind(owner)
      self.assertIs(one.parent(), owner)
      self.assertTrue(one.inherits(name))
      self.assertIn(one, [*owner.children()])
