"""
QQuickKeyEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickKeyEvent to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QObject
from ..QtGui import QKeySequence

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QKeyEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QKeyEvent = WAIT['QKeyEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickKeyEvent(QObject):
  """
  The cute side of Qt's QQuickKeyEvent: a plain Python object standing in
  front of one C++ QQuickKeyEvent.

  It is built on the cute 'QObject', as Qt's QQuickKeyEvent is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickKeyEvent that has a ritual and that Python can
  call so far, 12 names in all: 'metaObject', 'tr', 'reset', 'key', 'text',
  'modifiers', 'isAutoRepeat', 'count', 'nativeScanCode', 'isAccepted',
  'setAccepted', 'matches'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickKeyEvent that Python can read
  are attributes, 8 in all: 'm_text', 'm_nativeScanCode', 'm_type', 'm_key',
  'm_modifiers', 'm_count', 'm_accepted', 'm_autoRepeat'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickKeyEvent::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQuickKeyEvent::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickKeyEvent::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickKeyEvent is created at the first use, not by
    'QQuickKeyEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickKeyEvent.
  - Qt tells when it has removed the C++ QQuickKeyEvent. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickKeyEvent, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickKeyEvent::QmlIsUncreatable' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuickKeyEvent::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickKeyEvent::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN14QQuickKeyEvent2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickKeyEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickKeyEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_text = Field()
  m_nativeScanCode = Field()
  m_type = Field()
  m_key = Field()
  m_modifiers = Field()
  m_count = Field()
  m_accepted = Field()
  m_autoRepeat = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QQuickKeyEvent::m_text'.
    """
    #  reads the data member QString QQuickKeyEvent::m_text
    return self.uglySide.call('ritual_get_14QQuickKeyEvent6m_text')

  @m_nativeScanCode.GET
  def _getM_nativeScanCode(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickKeyEvent::m_nativeScanCode'.
    """
    #  reads the data member quint32 QQuickKeyEvent::m_nativeScanCode
    return self.uglySide.call(
        'ritual_get_14QQuickKeyEvent16m_nativeScanCode',
    )

  @m_type.GET
  def _getM_type(self) -> QEvent.Type:
    """
    Reads Qt's data member 'QEvent::Type QQuickKeyEvent::m_type'.
    """
    #  reads the data member QEvent::Type QQuickKeyEvent::m_type
    return QEvent.Type(self.uglySide.call(
        'ritual_get_14QQuickKeyEvent6m_type',
    ))

  @m_key.GET
  def _getM_key(self) -> int:
    """
    Reads Qt's data member 'int QQuickKeyEvent::m_key'.
    """
    #  reads the data member int QQuickKeyEvent::m_key
    return self.uglySide.call('ritual_get_14QQuickKeyEvent5m_key')

  @m_modifiers.GET
  def _getM_modifiers(self) -> int:
    """
    Reads Qt's data member 'int QQuickKeyEvent::m_modifiers'.
    """
    #  reads the data member int QQuickKeyEvent::m_modifiers
    return self.uglySide.call('ritual_get_14QQuickKeyEvent11m_modifiers')

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'int QQuickKeyEvent::m_count'.
    """
    #  reads the data member int QQuickKeyEvent::m_count
    return self.uglySide.call('ritual_get_14QQuickKeyEvent7m_count')

  @m_accepted.GET
  def _getM_accepted(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickKeyEvent::m_accepted'.
    """
    #  reads the data member bool QQuickKeyEvent::m_accepted
    return self.uglySide.call('ritual_get_14QQuickKeyEvent10m_accepted')

  @m_autoRepeat.GET
  def _getM_autoRepeat(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickKeyEvent::m_autoRepeat'.
    """
    #  reads the data member bool QQuickKeyEvent::m_autoRepeat
    return self.uglySide.call('ritual_get_14QQuickKeyEvent12m_autoRepeat')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickKeyEvent::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickKeyEvent::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QQuickKeyEvent10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def key(self) -> int:
    """
    Calls Qt's 'int QQuickKeyEvent::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#key
    """
    #  int QQuickKeyEvent::key() const
    return self.uglySide.call('ritual_ZNK14QQuickKeyEvent3keyEv')

  def text(self) -> str:
    """
    Calls Qt's 'QString QQuickKeyEvent::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickKeyEvent::text() const
    return self.uglySide.call('ritual_ZNK14QQuickKeyEvent4textEv')

  def modifiers(self) -> int:
    """
    Calls Qt's 'int QQuickKeyEvent::modifiers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#modifiers
    """
    #  int QQuickKeyEvent::modifiers() const
    return self.uglySide.call('ritual_ZNK14QQuickKeyEvent9modifiersEv')

  def isAutoRepeat(self) -> bool:
    """
    Calls Qt's 'bool QQuickKeyEvent::isAutoRepeat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#isAutoRepeat
    """
    #  bool QQuickKeyEvent::isAutoRepeat() const
    return self.uglySide.call('ritual_ZNK14QQuickKeyEvent12isAutoRepeatEv')

  def count(self) -> int:
    """
    Calls Qt's 'int QQuickKeyEvent::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#count
    """
    #  int QQuickKeyEvent::count() const
    return self.uglySide.call('ritual_ZNK14QQuickKeyEvent5countEv')

  def nativeScanCode(self) -> int:
    """
    Calls Qt's 'quint32 QQuickKeyEvent::nativeScanCode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#nativeScanCode
    """
    #  quint32 QQuickKeyEvent::nativeScanCode() const
    return self.uglySide.call('ritual_ZNK14QQuickKeyEvent14nativeScanCodeEv')

  @overload(QKeySequence.StandardKey)
  def matches(self, key: QKeySequence.StandardKey) -> bool:
    """
    Calls Qt's 'bool QQuickKeyEvent::matches(QKeySequence::StandardKey key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#matches

    Parameters
    ----------

    key : QKeySequence.StandardKey
      Passed on as its number.
    """
    #  bool QQuickKeyEvent::matches(QKeySequence::StandardKey key) const
    return self.uglySide.call(
        'ritual_ZNK14QQuickKeyEvent7matchesEN12QKeySequence11StandardKeyE',
        key.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickKeyEvent::m_text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QQuickKeyEvent::m_text
    self.uglySide.call('ritual_set_14QQuickKeyEvent6m_text', value)

  @m_nativeScanCode.SET
  def _setM_nativeScanCode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickKeyEvent::m_nativeScanCode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nativeScanCode', value, int)
    #  writes the data member quint32 QQuickKeyEvent::m_nativeScanCode
    self.uglySide.call(
        'ritual_set_14QQuickKeyEvent16m_nativeScanCode', value,
    )

  @m_type.SET
  def _setM_type(self, value: QEvent.Type) -> None:
    """
    Writes Qt's data member 'QEvent::Type QQuickKeyEvent::m_type'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QEvent.Type):
      raise TypeException('m_type', value, QEvent.Type)
    #  writes the data member QEvent::Type QQuickKeyEvent::m_type
    self.uglySide.call('ritual_set_14QQuickKeyEvent6m_type', value.value)

  @m_key.SET
  def _setM_key(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickKeyEvent::m_key'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_key', value, int)
    #  writes the data member int QQuickKeyEvent::m_key
    self.uglySide.call('ritual_set_14QQuickKeyEvent5m_key', value)

  @m_modifiers.SET
  def _setM_modifiers(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickKeyEvent::m_modifiers'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_modifiers', value, int)
    #  writes the data member int QQuickKeyEvent::m_modifiers
    self.uglySide.call('ritual_set_14QQuickKeyEvent11m_modifiers', value)

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickKeyEvent::m_count'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member int QQuickKeyEvent::m_count
    self.uglySide.call('ritual_set_14QQuickKeyEvent7m_count', value)

  @m_accepted.SET
  def _setM_accepted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickKeyEvent::m_accepted'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_accepted', value, bool)
    #  writes the data member bool QQuickKeyEvent::m_accepted
    self.uglySide.call('ritual_set_14QQuickKeyEvent10m_accepted', value)

  @m_autoRepeat.SET
  def _setM_autoRepeat(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickKeyEvent::m_autoRepeat'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoRepeat', value, bool)
    #  writes the data member bool QQuickKeyEvent::m_autoRepeat
    self.uglySide.call('ritual_set_14QQuickKeyEvent12m_autoRepeat', value)

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void QQuickKeyEvent::setAccepted(bool accepted)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#setAccepted

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QQuickKeyEvent::setAccepted(bool accepted)
    self.uglySide.call('ritual_ZN14QQuickKeyEvent11setAcceptedEb', accepted)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickKeyEvent::QQuickKeyEvent()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#QQuickKeyEvent
    """
    #  QQuickKeyEvent::QQuickKeyEvent()
    self._noteCreation(QQuickKeyEvent, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN14QQuickKeyEventC1Ev',
    ))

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

  @overload(QEvent.Type, int, Qt.KeyboardModifiers)
  @overload(QEvent.Type, int, Qt.KeyboardModifiers, str)
  @overload(QEvent.Type, int, Qt.KeyboardModifiers, str, bool)
  @overload(QEvent.Type, int, Qt.KeyboardModifiers, str, bool, int)
  def reset(
      self,
      type: QEvent.Type,
      key: int,
      modifiers: Qt.KeyboardModifiers,
      text: str = '',
      autorep: bool = False,
      count: int = 1,
  ) -> None:
    """
    Calls Qt's 'void QQuickKeyEvent::reset(QEvent::Type type, int key,
    Qt::KeyboardModifiers modifiers, const QString &text, bool autorep,
    ushort count)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#reset

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    key : int
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    autorep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void QQuickKeyEvent::reset(QEvent::Type type, int key,
    #      Qt::KeyboardModifiers modifiers, const QString &text, bool
    #      autorep, ushort count)
    self.uglySide.call(
        'ritual_ZN14QQuickKeyEvent5resetEN6QEvent4TypeEi6QFlagsIN2Qt16Keybo'
        'ardModifierEERK7QStringbt',
        type.value, key, modifiers.value, text, autorep, count,
    )

  @overload(QKeyEvent)
  def reset(self, ke: QKeyEvent) -> None:
    """
    Calls Qt's 'void QQuickKeyEvent::reset(const QKeyEvent &ke)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#reset

    Parameters
    ----------

    ke : QKeyEvent
      Passed on as a value: Qt reads the C++ QKeyEvent, which stays Python's
      own.
    """
    #  void QQuickKeyEvent::reset(const QKeyEvent &ke)
    self.uglySide.call(
        'ritual_ZN14QQuickKeyEvent5resetERK9QKeyEvent', self._valueOf(ke),
    )

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QQuickKeyEvent::isAccepted()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickkeyevent.html#isAccepted
    """
    #  bool QQuickKeyEvent::isAccepted()
    return self.uglySide.call('ritual_ZN14QQuickKeyEvent10isAcceptedEv')
