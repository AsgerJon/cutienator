"""
TestCuteMixin tests what every cute object does in the rarer cases: objects
with two halves handed to Qt, functions Qt keeps, memory lent for a call,
what a function of a program gives back, and copies by 'pickle'. The
everyday use is in 'test_cute_cute_mixin'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import pickle
import sys
import threading
from typing import TYPE_CHECKING
from unittest import SkipTest
from unittest.mock import patch

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QMetaType
from cutienator.QtCore import QModelIndex, QObject, QPoint, QRect
from cutienator.QtCore import QStringListModel, Qt, QTimer
from cutienator.cute import CuteMixin, CuteSpace
from cutienator.occult import Rituals, Ugly
from cutienator.occult._half_address import HalfAddress

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class _With:
  """Has a class have something else at a name for a while."""

  def __init__(self, cls: type, name: str, value: Any) -> None:
    """Takes the class, the name and the value."""
    self.cls, self.name, self.value = cls, name, value

  def __enter__(self) -> None:
    """Puts it there."""
    self.held = vars(self.cls).get(self.name, self)
    type.__setattr__(self.cls, self.name, self.value)

  def __exit__(self, *_: Any) -> None:
    """Puts back what was there."""
    if self.held is self:
      type.__delattr__(self.cls, self.name)
    else:
      type.__setattr__(self.cls, self.name, self.held)


class TestCuteMixin(BaseTest):
  """Tests of 'CuteMixin'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  @staticmethod
  def _remove(target: Any) -> None:
    """Has Qt remove an object now."""
    target.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  #@ TWO HALVES HANDED OVER

  def test_half_given_away(self) -> None:
    """Of an object with two halves the one of the class named is given to
    Qt; where none is of it, which is meant shows as Qt is called."""
    from cutienator.QtWidgets import QGraphicsRectItem

    class Both(QObject, QGraphicsRectItem):
      """An object with two halves."""

    both, give = Both(), CuteMixin._giveAddress
    self.assertIsNone(give(None))
    self.assertIsInstance(give(Both(), 'QPoint'), HalfAddress)
    where = both._addressAs('QGraphicsItem')
    self.assertEqual(give(both, 'QGraphicsItem'), where)
    self.assertIs(
        both._halfAs('QGraphicsItem').uglySide.isOwned(), False)
    self.assertIs(both._halfOn(QPoint), both)

  def test_painter_given_in_the_place_of_another(self) -> None:
    """A painter that has nothing to paint on is handed over as one that
    is not begun."""
    from cutienator.QtGui import QPainter
    painter, other = QPainter(), QPainter()
    with patch.object(
        QPainter, '_lookBeforeHanding', lambda self: other):
      where = CuteMixin._giveAddress(painter, 'QPainter')
    self.assertEqual(where, other._addressAs('QPainter'))
    self.assertIs(painter.uglySide.isOwned(), True)
    self.assertIs(other.uglySide.isOwned(), False)
    other.uglySide.takeBack(QPainter.__delete_ritual__)
    self.assertIsNone(QPoint(1, 2)._lookBeforeHanding())

  def test_made_on_a_half(self) -> None:
    """A QStylePainter is made on a widget that is a rectangle too."""
    from cutienator.QtWidgets import QStylePainter, QWidget

    class Both(QWidget, QRect):
      """A widget first."""

    class Turned(QRect, QWidget):
      """A rectangle first."""

    for kind in (Both, Turned):
      with self.subTest(kind=kind.__name__):
        both = kind()
        made = CuteMixin._madeOnAddress
        with patch.dict(CuteMixin.__borrow_keepers__, {}):
          CuteMixin.__borrow_keepers__[threading.get_ident()] = []
          self.assertEqual(
              made(both, 'QWidget'), both._addressAs('QWidget'))
          self.assertIsInstance(made(both, 'QTimer'), HalfAddress)
    self.assertIsInstance(QStylePainter(), QStylePainter)

  def test_index_that_is_an_object(self) -> None:
    """A half that is an index looks at its model before Qt is handed it."""

    class Both(QObject, QModelIndex):
      """An object that is an index of nothing."""

    model, both = QStringListModel(['a']), Both()
    self.assertEqual(CuteMixin._valueOf(both, 'QModelIndex'),
                     both._addressAs('QModelIndex'))
    role = Qt.ItemDataRole.DisplayRole
    self.assertIs(model.data(Both(), role).isValid(), False)
    self.assertEqual(model.data(model.index(0, 0), role).value(), 'a')

  def test_shared_half(self) -> None:
    """An entity that is an item too is shared with Qt3D by its half."""
    if 'Qt3DCore' not in Rituals.getInstalledParts():
      raise SkipTest('Qt3DCore is not installed here')
    from cutienator.Qt3DCore import QAspectEngine, QEntity
    from cutienator.QtWidgets import QGraphicsRectItem

    class Both(QGraphicsRectItem, QEntity):
      """An item first, and an entity."""

    engine, root = QAspectEngine(), Both()
    engine.setRootEntity(root)
    self.assertIs(engine.rootEntity(), root)
    engine.setRootEntity(None)

  #@ FUNCTIONS QT KEEPS

  def test_function_kept_for_qt(self) -> None:
    """Qt calls a function by its key until it lets go of it. What it raises
    is raised where Python was, and Qt is told that it failed; while that
    waits, no function is called."""
    told, heard = [], []

    def hear(number: int) -> int:
      """Doubles it, but for 0."""
      heard.append(number)
      if not number:
        raise ValueError('nothing')
      return number * 2

    shape = (ctypes.c_int, ctypes.c_int)
    self.assertEqual(CuteMixin._keepForQt(
        hear, -1, shape, lambda *three: told.append(three) or 'given'),
        'given')
    call, drop, key = told[0]
    call = ctypes.CFUNCTYPE(
        ctypes.c_int, ctypes.c_void_p, ctypes.c_int)(call)
    self.assertEqual(call(key, 4), 8)
    self.assertEqual(call(key, 0), -1)
    self.assertEqual(call(key, 4), -1)
    self.assertEqual(heard, [4, 0])
    with self.assertRaises(ValueError):
      QPoint(1, 2).x()
    self.assertEqual(call(key, 5), 10)
    ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop)(key)

    def missing(*three: Any) -> None:
      """Has no such ritual."""
      told.append(three)
      raise NotImplementedError('none here')

    with self.assertRaises(NotImplementedError):
      CuteMixin._keepForQt(hear, -1, shape, missing)
    self.assertNotEqual(told[1][2], key)

  def test_connection_refused_after_another(self) -> None:
    """Of two forms connected with a context none stays where the second is
    refused."""
    from cutienator.cute import Signal
    timer, context, heard = QTimer(), QObject(), []
    connect, tried = Signal._connectMethod, []

    def failing(self: Any, *args: Any) -> Any:
      """Refuses the second."""
      tried.append(args)
      if len(tried) == 2:
        raise RuntimeError('refused')
      return connect(self, *args)

    def hear() -> None:
      """Hears it."""
      heard.append(1)

    with patch.object(Signal, '_chooseMethods', (
        lambda self, methods, slot, sender: methods * 2)):
      with patch.object(Signal, '_connectMethod', failing):
        with self.assertRaises(RuntimeError):
          CuteMixin._connectIn(timer.timeout, context, hear)
    timer.timeout.emit()
    self.assertEqual(heard, [])
    self.assertTrue(CuteMixin._connectIn(timer.timeout, context, hear))
    timer.timeout.emit()
    self.assertEqual(heard, [1])

  #@ A FUNCTION OF THE PROGRAM IN THE PLACE OF QT'S

  def test_text_and_number_given_back(self) -> None:
    """A validator of a program is handed the text and the place in it, and
    gives back what they are to be."""
    from cutienator.QtGui import QValidator
    from cutienator.QtWidgets import QLineEdit
    heard = []

    class Upper(QValidator):
      """Makes every letter large."""

      def validate(self, text: str, pos: int) -> tuple:
        """Gives the text so."""
        heard.append((text, pos))
        return QValidator.State.Acceptable, text.upper(), pos

    edit, validator = QLineEdit(), Upper()
    edit.setValidator(validator)
    edit.insert('ab')
    self.assertEqual(edit.text(), 'AB')
    self.assertEqual(heard[0], ('ab', 2))
    self.assertEqual(edit.cursorPosition(), 2)

    class Wrong(QValidator):
      """Gives back no text."""

      def validate(self, text: str, pos: int) -> tuple:
        """Gives a number."""
        return QValidator.State.Acceptable, 5, pos

    other = QLineEdit()
    wrong = Wrong()
    with self.assertRaises(TypeException):
      other.setValidator(wrong)
      other.insert('ab')

  def test_member_for_a_number(self) -> None:
    """A function giving a number may give a member, as in C++ 'int type()
    const override { return Type; }'."""
    back = CuteMixin._handBack
    self.assertEqual(
        back('type', ('int', 'number', ''), Qt.Key.Key_A), 65)
    self.assertEqual(back('type', ('int', 'number', ''), 7), 7)
    with self.assertRaises(TypeError):
      back('type', ('int', 'number', ''), 'a')

  def test_set_given_back(self) -> None:
    """What is no set of texts is refused, and what would be taken said."""
    check = CuteMixin._checkListGivenBack
    with self.assertRaises(TypeException) as caught:
      check("'names'", 'QSet|text', 0, 5)
    said = str(caught.exception)
    self.assertIn('frozenset', said)
    with self.assertRaises(TypeException) as caught:
      check("'names'", 'QList|text', 0, 5)
    self.assertNotIn('frozenset', str(caught.exception))

  def test_function_qt_cannot_hand_over(self) -> None:
    """A function put at a name Qt calls itself and Python cannot be handed
    is refused, on the object as in a class; so is one at a name of a class
    with no Cute++ class."""
    from cutienator.QtCore import QProcess
    process = QProcess()
    with self.assertRaises(NotImplementedError) as caught:
      process.setupChildProcess = lambda: None
    self.assertIn("Qt calls 'setupChildProcess' of a QProcess itself", str(
        caught.exception))
    self.assertNotIn('setupChildProcess', vars(process))
    timer = QTimer()
    with _With(QTimer, '__take_ritual__', None):
      with self.assertRaises(NotImplementedError) as caught:
        timer.timerEvent = lambda event: None
    self.assertIn("no Cute++ class for Qt's QTimer", ' '.join(str(
        caught.exception).split()))

  def test_function_taken_off_what_is_gone(self) -> None:
    """A function put on an object is taken off also once Qt has removed
    it."""
    one, heard = QObject(), []
    one.event = lambda event: heard.append(event.type()) or True
    QCoreApplication.sendEvent(one, QEvent(QEvent.Type.User))
    self.assertEqual(heard, [QEvent.Type.User])
    self._remove(one)
    del one.event
    self.assertNotIn('event', vars(one))

  def test_function_taken_off_before_qt_makes_it(self) -> None:
    """So is one put on an object before Qt has made it: Qt never calls
    it."""
    heard = []

    class Own(QObject):
      """Puts one there and takes it off again."""

      def __init__(self) -> None:
        """Does both first."""
        self.event = heard.append
        del self.event
        QObject.__init__(self)

    QCoreApplication.sendEvent(Own(), QEvent(QEvent.Type.User))
    self.assertEqual(heard, [])

  def test_shorter_form_of_another_class(self) -> None:
    """The longer form is asked of the class that declares it where the
    object has no function of the name."""

    class Declaring:
      """Declares one."""

      @staticmethod
      def longer(target: Any, *args: Any) -> tuple:
        """Gives what it is handed."""
        return target, args

    one = QObject()
    self.assertEqual(
        one._callFilled(Declaring, 'longer', 1, 2), (one, (1, 2)))

  #@ MEMORY

  def test_memory_lent(self) -> None:
    """Memory Qt lends a function for a call is copied in and out. A length
    below 0, or bytes at no address, is refused."""
    turn, lent = CuteMixin._turnMemory, []
    room = ctypes.create_string_buffer(b'abcd', 4)
    where = ctypes.addressof(room)
    self.assertEqual(turn('f', 'bytes', 0, where, 4, lent), b'abcd')
    self.assertEqual(turn('f', 'bytes', 0, None, 0, lent), b'')
    self.assertIsNone(turn('f', 'buffer', 0, None, 4, lent))
    for address, size, said in (
        (where, -1, 'memory of -1 bytes'), (None, 4, 'at no address')):
      with self.assertRaises(ValueError) as caught:
        turn('f', 'bytes', 0, address, size, lent)
      self.assertIn(said, str(caught.exception))
    self.assertEqual(lent, [])
    view = turn('f', 'buffer', 0, where, 4, lent)
    view[:2] = b'xy'
    self.assertEqual(room.raw, b'abcd')
    CuteMixin._settleLent('f', lent, True)
    self.assertEqual(room.raw, b'xycd')

  def test_memory_a_call_holds(self) -> None:
    """The memory '_memoryOf' wrapped is found among the names of the call
    that makes a C++ object, whatever else those are, set or not."""
    array = (ctypes.c_int * 2)(1, 2)

    def make(isLate: bool) -> Any:
      """Gives such a call."""
      handed, text, number = (5, array), (6, b'ab'), 7
      if isLate:
        late = (8, b'cd')

      def call() -> tuple:
        """Holds all four."""
        return handed, text, number, late

      return call

    self.assertEqual(
        sorted(map(bytes, CuteMixin._madeMemoryOf(make(True)))),
        sorted([bytes(array), b'ab', b'cd']))
    self.assertEqual(len(CuteMixin._madeMemoryOf(make(False))), 2)
    self.assertEqual(CuteMixin._madeMemoryOf(print), ())

  def test_memory_kept_after_the_call(self) -> None:
    """A function that keeps a view of memory lent to it is told so."""
    lent = []
    room = ctypes.create_string_buffer(b'abcd', 4)
    view = CuteMixin._turnMemory(
        'readData', 'buffer', 0, ctypes.addressof(room), 4, lent)
    view[:2] = b'xy'
    keeping = pickle.PickleBuffer(view)
    with self.assertRaises(BufferError) as caught:
      CuteMixin._settleLent('readData', lent, True)
    self.assertIn('readData', str(caught.exception))
    self.assertEqual(room.raw, b'abcd')
    keeping.release()

  def test_one_text_or_many(self) -> None:
    """One text is a text or bytes; a list is many, and a number is none."""
    is_ = CuteMixin._isOneText
    self.assertEqual(
        [is_(one) for one in ('a', b'a', ['a'], ('a',), 5, None)],
        [True, True, False, False, False, False])

  def test_text_that_ends(self) -> None:
    """Memory Qt reads up to a zero has one, of as many bytes as a letter
    has; bytes of Python end with one by themselves."""
    look = CuteMixin._zeroWithin
    self.assertIsNone(look((None, None), 1, 'f'))
    self.assertIsNone(look((1, b'ab'), 1, 'f'))
    self.assertIsNone(look((1, b'a\0\0\0'), 2, 'f'))
    for wrong in (b'a\0b\0', b'ab\0'):
      with self.assertRaises(ValueError):
        look((1, wrong), 2, 'f')
    with self.assertRaises(ValueError):
      look((1, bytearray(b'ab')), 1, 'f')

  #@ COPIES AND COMPARISONS

  def test_pickle(self) -> None:
    """A value is pickled by the bytes Qt writes. One Qt writes none of, or
    fails to write, is refused, and so are bytes that are none of it."""
    point = QPoint(3, 4)
    self.assertEqual(pickle.loads(pickle.dumps(point)), point)
    with patch.object(QMetaType, 'fromType', side_effect=TypeError):
      with self.assertRaises(TypeError) as caught:
        pickle.dumps(point)
    self.assertIn('no way to write one into a QDataStream', str(
        caught.exception))
    from cutienator.QtCore import QDataStream
    status = QDataStream.Status
    with patch.object(QDataStream, 'status', lambda self: (
        status.WriteFailed)):
      with self.assertRaises(TypeError) as caught:
        pickle.dumps(point)
    self.assertIn('cannot write what this one holds', str(
        caught.exception))
    with self.assertRaises(ValueError) as caught:
      CuteMixin._cuteUnpickled(QPoint, QPoint, b'', {})
    self.assertIn("no bytes Qt writes for a 'QPoint'", str(
        caught.exception))

  def test_compared_by_qt(self) -> None:
    """Qt compares two values of one class where it can; None where it has
    no '==' of them, or knows the type not."""
    from cutienator.QtGui import QTextOption
    self.assertIs(QPoint(1, 2)._equalInQt(QPoint(1, 2)), True)
    self.assertIs(QPoint(1, 2)._equalInQt(QPoint(2, 2)), False)
    self.assertIsNone(QPoint(1, 2)._equalInQt(5))
    self.assertIsNone(QTextOption()._equalInQt(QTextOption()))
    with patch.object(QMetaType, 'fromType', side_effect=TypeError):
      self.assertIsNone(QPoint(1, 2)._equalInQt(QPoint(1, 2)))

  #@ WHAT STANDS FOR WHAT

  def test_class_of_qt(self) -> None:
    """The class of Qt an object is of, which 'CuteMixin' itself has
    none of."""
    self.assertIs(QTimer._mainClass(), QTimer)
    with self.assertRaises(TypeError) as caught:
      CuteMixin._mainClass()
    self.assertIn('built on no class of Qt', str(caught.exception))

  def test_handed_what_went(self) -> None:
    """An object another was handed as it was made, and that Qt removed
    meanwhile, is held by nobody."""
    gone, stays = QObject(), QObject()
    self._remove(gone)
    with patch.object(Ugly, 'takeHanded', return_value=[
        gone.__ugly_side__, stays.uglySide]):
      one = QObject()
      self.assertEqual(one.objectName(), '')
    self.assertIs(gone.__ugly_side__.isGone(), True)

  def test_name_that_is_not_there(self) -> None:
    """A name of a part is None where the part has it not, and where its
    file is not there; a module of another library that is missing is
    raised."""
    find = CuteMixin._findBound
    self.assertIs(find('QtCore', 'QPoint'), QPoint)
    self.assertIsNone(find('QtCore', 'QNoSuch'))
    for name, missing, isRaised in (
        ('QPoint', 'cutienator.QtCore._q_point', False),
        ('QPoint', 'numpy', True), ('QNoSuch', 'numpy', True)):
      with self.subTest(name=name, missing=missing):
        with patch.object(
            CuteSpace, 'findInPart', side_effect=ModuleNotFoundError(
                'none', name=missing)):
          if isRaised:
            with self.assertRaises(ModuleNotFoundError):
              find('QtCore', name)
          else:
            self.assertIsNone(find('QtCore', name))

  def test_class_an_object_grows_into(self) -> None:
    """An object known as one of a class becomes one of the class Qt says it
    is, where that is built on the first."""
    timer = QTimer()
    where = timer._addressAs('QObject')
    one = QObject._cuteAnew(where)
    self.assertIs(type(one), QTimer)
    for real, wanted in ((QObject, QTimer), (QTimer, QTimer)):
      with patch.object(QTimer, '_findRealClass', return_value=real):
        one._growInto(QTimer, where)
      self.assertIs(type(one), wanted)
    object.__setattr__(one, '__class__', QObject)
    one._growInto(QTimer, where)
    self.assertIs(type(one), QTimer)

  def test_object_taken_out_of_a_pointer(self) -> None:
    """A value taken out of a 'std::unique_ptr' is Python's to remove; one
    of a class it cannot remove stays."""
    point = QPoint(5, 6)
    where = point.uglySide.getAddress()
    self.assertIsNone(QPoint._cuteTaken(None))
    with _With(QPoint, '__delete_ritual__', None):
      self.assertIs(QPoint._cuteTaken(where), point)
    self.assertEqual(point.x(), 5)

  def test_lending_that_ends_early(self) -> None:
    """What an object borrowed is let go of also where it never had a C++
    object."""
    from cutienator.QtGui import QPainter
    painter = QPainter.__new__(QPainter)
    painter.__lent_objects__ = [1]
    painter._endLending()
    self.assertIsNone(painter.__lent_objects__)
    self.assertIsNone(painter.__ugly_side__)
