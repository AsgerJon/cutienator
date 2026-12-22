"""
QKeyEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'clone', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent
from . import QInputEvent, QKeySequence

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QKeyCombination
  from . import QInputDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QInputDevice = WAIT['QInputDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QKeyEvent(QInputEvent):
  """
  The cute side of Qt's QKeyEvent: a plain Python object standing in front of
  one C++ QKeyEvent.

  It is built on the cute 'QInputEvent', as Qt's QKeyEvent is built on Qt's
  QInputEvent, and has everything that class has.

  C++ hands a QKeyEvent around as a copy, so every C++ QKeyEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QKeyEvent that has a ritual and that Python can call
  so far, 11 names in all: 'clone', 'key', 'matches', 'modifiers',
  'keyCombination', 'text', 'isAutoRepeat', 'count', 'nativeScanCode',
  'nativeVirtualKey', 'nativeModifiers'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QKeyEvent that Python can
  read are attributes, 7 in all: 'm_text', 'm_key', 'm_scanCode',
  'm_virtualKey', 'm_nativeModifiers', 'm_count', 'm_autoRepeat'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QKeyEvent &QKeyEvent::operator=(const QKeyEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QKeyEvent::~QKeyEvent()': the destructor: Python removes its C++
    QKeyEvent by it, and has no other use for it.
  - Qt's 'bool operator==(QKeyEvent *e, QKeySequence::StandardKey key)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator==(QKeySequence::StandardKey key, QKeyEvent *e)': an
    operator between other classes, written inside this one.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QKeyEvent is created by 'QKeyEvent(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QKeyEvent back gives a copy the ritual made for
    Python, in a new cute QKeyEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QKeyEvent'

  #  A C++ QKeyEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QKeyEvent'

  #  Qt's '~QKeyEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QKeyEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QKeyEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QKeyEvent, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_text = Field()
  m_key = Field()
  m_scanCode = Field()
  m_virtualKey = Field()
  m_nativeModifiers = Field()
  m_count = Field()
  m_autoRepeat = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QKeyEvent::m_text'.
    """
    #  reads the data member QString QKeyEvent::m_text
    return self.uglySide.call('ritual_get_9QKeyEvent6m_text')

  @m_key.GET
  def _getM_key(self) -> int:
    """
    Reads Qt's data member 'int QKeyEvent::m_key'.
    """
    #  reads the data member int QKeyEvent::m_key
    return self.uglySide.call('ritual_get_9QKeyEvent5m_key')

  @m_scanCode.GET
  def _getM_scanCode(self) -> int:
    """
    Reads Qt's data member 'quint32 QKeyEvent::m_scanCode'.
    """
    #  reads the data member quint32 QKeyEvent::m_scanCode
    return self.uglySide.call('ritual_get_9QKeyEvent10m_scanCode')

  @m_virtualKey.GET
  def _getM_virtualKey(self) -> int:
    """
    Reads Qt's data member 'quint32 QKeyEvent::m_virtualKey'.
    """
    #  reads the data member quint32 QKeyEvent::m_virtualKey
    return self.uglySide.call('ritual_get_9QKeyEvent12m_virtualKey')

  @m_nativeModifiers.GET
  def _getM_nativeModifiers(self) -> int:
    """
    Reads Qt's data member 'quint32 QKeyEvent::m_nativeModifiers'.
    """
    #  reads the data member quint32 QKeyEvent::m_nativeModifiers
    return self.uglySide.call('ritual_get_9QKeyEvent17m_nativeModifiers')

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'quint16 QKeyEvent::m_count'.
    """
    #  reads the data member quint16 QKeyEvent::m_count
    return self.uglySide.call('ritual_get_9QKeyEvent7m_count')

  @m_autoRepeat.GET
  def _getM_autoRepeat(self) -> int:
    """
    Reads Qt's data member 'quint16 QKeyEvent::m_autoRepeat'.
    """
    #  reads the data member quint16 QKeyEvent::m_autoRepeat
    return self.uglySide.call('ritual_get_9QKeyEvent12m_autoRepeat')

  def clone(self) -> Optional[QKeyEvent]:
    """
    Calls Qt's 'QKeyEvent *QKeyEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#clone

    Returns
    -------

    Optional[QKeyEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QKeyEvent *QKeyEvent::clone() const
    ritual = 'ritual_ZNK9QKeyEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QKeyEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QKeyEvent._cuteOwning(address)

  def key(self) -> int:
    """
    Calls Qt's 'int QKeyEvent::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#key
    """
    #  int QKeyEvent::key() const
    return self.uglySide.call('ritual_ZNK9QKeyEvent3keyEv')

  @overload(QKeySequence.StandardKey)
  def matches(self, key: QKeySequence.StandardKey) -> bool:
    """
    Calls Qt's 'bool QKeyEvent::matches(QKeySequence::StandardKey key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#matches

    Parameters
    ----------

    key : QKeySequence.StandardKey
      Passed on as its number.
    """
    #  bool QKeyEvent::matches(QKeySequence::StandardKey key) const
    return self.uglySide.call(
        'ritual_ZNK9QKeyEvent7matchesEN12QKeySequence11StandardKeyE',
        key.value,
    )

  def modifiers(self) -> Qt.KeyboardModifiers:
    """
    Calls Qt's 'Qt::KeyboardModifiers QKeyEvent::modifiers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#modifiers

    Returns
    -------

    Qt.KeyboardModifiers
      The value standing for the combination Qt gave back.
    """
    #  Qt::KeyboardModifiers QKeyEvent::modifiers() const
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_ZNK9QKeyEvent9modifiersEv',
    ))

  def keyCombination(self) -> QKeyCombination:
    """
    Calls Qt's 'QKeyCombination QKeyEvent::keyCombination() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#keyCombination

    Returns
    -------

    QKeyCombination
      A new cute QKeyCombination around the copy Qt gave back. Python owns
      it.
    """
    #  QKeyCombination QKeyEvent::keyCombination() const
    address = self.uglySide.call('ritual_ZNK9QKeyEvent14keyCombinationEv')
    from ..QtCore import QKeyCombination
    return QKeyCombination._cuteOwning(address)

  def text(self) -> str:
    """
    Calls Qt's 'QString QKeyEvent::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QKeyEvent::text() const
    return self.uglySide.call('ritual_ZNK9QKeyEvent4textEv')

  def isAutoRepeat(self) -> bool:
    """
    Calls Qt's 'bool QKeyEvent::isAutoRepeat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#isAutoRepeat
    """
    #  bool QKeyEvent::isAutoRepeat() const
    return self.uglySide.call('ritual_ZNK9QKeyEvent12isAutoRepeatEv')

  def count(self) -> int:
    """
    Calls Qt's 'int QKeyEvent::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#count
    """
    #  int QKeyEvent::count() const
    return self.uglySide.call('ritual_ZNK9QKeyEvent5countEv')

  def nativeScanCode(self) -> int:
    """
    Calls Qt's 'quint32 QKeyEvent::nativeScanCode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#nativeScanCode
    """
    #  quint32 QKeyEvent::nativeScanCode() const
    return self.uglySide.call('ritual_ZNK9QKeyEvent14nativeScanCodeEv')

  def nativeVirtualKey(self) -> int:
    """
    Calls Qt's 'quint32 QKeyEvent::nativeVirtualKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#nativeVirtualKey
    """
    #  quint32 QKeyEvent::nativeVirtualKey() const
    return self.uglySide.call('ritual_ZNK9QKeyEvent16nativeVirtualKeyEv')

  def nativeModifiers(self) -> int:
    """
    Calls Qt's 'quint32 QKeyEvent::nativeModifiers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#nativeModifiers
    """
    #  quint32 QKeyEvent::nativeModifiers() const
    return self.uglySide.call('ritual_ZNK9QKeyEvent15nativeModifiersEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QKeyEvent::m_text'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QKeyEvent::m_text
    self.uglySide.call('ritual_set_9QKeyEvent6m_text', value)

  @m_key.SET
  def _setM_key(self, value: int) -> None:
    """
    Writes Qt's data member 'int QKeyEvent::m_key'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_key', value, int)
    #  writes the data member int QKeyEvent::m_key
    self.uglySide.call('ritual_set_9QKeyEvent5m_key', value)

  @m_scanCode.SET
  def _setM_scanCode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QKeyEvent::m_scanCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_scanCode', value, int)
    #  writes the data member quint32 QKeyEvent::m_scanCode
    self.uglySide.call('ritual_set_9QKeyEvent10m_scanCode', value)

  @m_virtualKey.SET
  def _setM_virtualKey(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QKeyEvent::m_virtualKey'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_virtualKey', value, int)
    #  writes the data member quint32 QKeyEvent::m_virtualKey
    self.uglySide.call('ritual_set_9QKeyEvent12m_virtualKey', value)

  @m_nativeModifiers.SET
  def _setM_nativeModifiers(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QKeyEvent::m_nativeModifiers'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nativeModifiers', value, int)
    #  writes the data member quint32 QKeyEvent::m_nativeModifiers
    self.uglySide.call('ritual_set_9QKeyEvent17m_nativeModifiers', value)

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QKeyEvent::m_count'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member quint16 QKeyEvent::m_count
    self.uglySide.call('ritual_set_9QKeyEvent7m_count', value)

  @m_autoRepeat.SET
  def _setM_autoRepeat(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QKeyEvent::m_autoRepeat'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_autoRepeat', value, int)
    #  writes the data member quint16 QKeyEvent::m_autoRepeat
    self.uglySide.call('ritual_set_9QKeyEvent12m_autoRepeat', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QKeyEvent:
    """
    Gives a new QKeyEvent made by Qt's copy constructor: a C++ QKeyEvent of
    its own, which Python owns, holding what this one holds.
    """
    return QKeyEvent(self)

  def __deepcopy__(self, memo: dict) -> QKeyEvent:
    """As '__copy__': C++ copies a QKeyEvent whole."""
    return QKeyEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QKeyEvent) -> None:
    """
    Calls Qt's 'QKeyEvent::QKeyEvent(const QKeyEvent &a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#QKeyEvent

    Parameters
    ----------

    a0 : QKeyEvent
      Passed on as a value: Qt reads the C++ QKeyEvent, which stays Python's
      own.
    """
    #  QKeyEvent::QKeyEvent(const QKeyEvent &a0)
    self._noteCreation(QKeyEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QKeyEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(QEvent.Type, int, Qt.KeyboardModifiers)
  @overload(QEvent.Type, int, Qt.KeyboardModifiers, str)
  @overload(QEvent.Type, int, Qt.KeyboardModifiers, str, bool)
  @overload(QEvent.Type, int, Qt.KeyboardModifiers, str, bool, int)
  def __init__(
      self,
      type: QEvent.Type,
      key: int,
      modifiers: Qt.KeyboardModifiers,
      text: Optional[str] = None,
      autorep: bool = False,
      count: int = 1,
  ) -> None:
    """
    Notes what was given, for Qt's 'QKeyEvent::QKeyEvent(Type type, int key,
    Qt::KeyboardModifiers modifiers, const QString &text, bool autorep,
    quint16 count)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#QKeyEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    key : int
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    text : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    autorep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  QKeyEvent::QKeyEvent(Type type, int key, Qt::KeyboardModifiers
    #      modifiers, const QString &text, bool autorep, quint16 count)
    self._noteCreation(QKeyEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN9QKeyEventC1EN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifie'
        'rEERK7QStringbt',
        type.value, key, modifiers.value, text, autorep, count,
    ))

  @overload(QEvent.Type, int, Qt.KeyboardModifiers, int, int, int)
  @overload(QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str)
  @overload(QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str, bool)
  @overload(
      QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str, bool, int,
  )
  @overload(
      QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str, bool, int,
      QInputDevice,
  )
  @overload(
      QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str, bool, int,
      NoneType,
  )
  def __init__(
      self,
      type: QEvent.Type,
      key: int,
      modifiers: Qt.KeyboardModifiers,
      nativeScanCode: int,
      nativeVirtualKey: int,
      nativeModifiers: int,
      text: Optional[str] = None,
      autorep: bool = False,
      count: int = 1,
      device: Optional[QInputDevice] = ...,
  ) -> None:
    """
    Calls Qt's 'QKeyEvent::QKeyEvent(Type type, int key,
    Qt::KeyboardModifiers modifiers, quint32 nativeScanCode, quint32
    nativeVirtualKey, quint32 nativeModifiers, const QString &text, bool
    autorep, quint16 count, const QInputDevice *device)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qkeyevent.html#QKeyEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    key : int
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    nativeScanCode : int
      Passed on as it is.

    nativeVirtualKey : int
      Passed on as it is.

    nativeModifiers : int
      Passed on as it is.

    text : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    autorep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    device : Optional[QInputDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: what
      'QInputDevice.primaryKeyboard()' gives is then passed on.
    """
    #  QKeyEvent::QKeyEvent(Type type, int key, Qt::KeyboardModifiers
    #      modifiers, quint32 nativeScanCode, quint32 nativeVirtualKey,
    #      quint32 nativeModifiers, const QString &text, bool autorep,
    #      quint16 count, const QInputDevice *device)
    if device is ...:
      from . import QInputDevice
      device = QInputDevice.primaryKeyboard()
    self._noteCreation(QKeyEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN9QKeyEventC1EN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifie'
        'rEEjjjRK7QStringbtPK12QInputDevice',
        type.value, key, modifiers.value, nativeScanCode, nativeVirtualKey,
        nativeModifiers, text, autorep, count, self._addressOf(device),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
