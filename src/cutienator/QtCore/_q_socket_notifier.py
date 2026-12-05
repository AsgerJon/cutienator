"""
QSocketNotifier binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsocketnotifier.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QEvent, QMetaObject, QSocketDescriptor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QSocketDescriptor = WAIT['QSocketDescriptor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSocketNotifier(QObject):
  """
  The cute side of Qt's QSocketNotifier: a plain Python object standing in
  front of one C++ QSocketNotifier.

  It is built on the cute 'QObject', as Qt's QSocketNotifier is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSocketNotifier that has a ritual and that Python
  can call so far, 11 names in all: 'metaObject', 'tr', 'd_func',
  'setSocket', 'socket', 'type', 'isValid', 'isEnabled', 'setEnabled',
  'activated', 'event'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSocketNotifier::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QSocketNotifier::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QSocketNotifierPrivate *QSocketNotifier::d_func() const':
    takes in Python what 'QSocketNotifierPrivate *QSocketNotifier::d_func()'
    takes.
  - Qt's 'QSocketNotifier::~QSocketNotifier()': the destructor: Python never
    removes a C++ QSocketNotifier.

  What has no ritual
  ------------------

  4 of the 21 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QSocketNotifier is created at the first use, not by
    'QSocketNotifier(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSocketNotifier.
  - Qt tells when it has removed the C++ QSocketNotifier. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QSocketNotifier, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QSocketNotifier::Type' of Qt, with the 3 names Qt gives in it.
    """

    Read = Kee[int](0)
    Write = Kee[int](1)
    Exception = Kee[int](2)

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
    Calls Qt's 'QString QSocketNotifier::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#tr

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
    #  QString QSocketNotifier::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN15QSocketNotifier2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSocketNotifier'
  #  The signals Qt declares in QSocketNotifier, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('activated',)

  #  A C++ QSocketNotifier Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSocketNotifier'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSocketNotifier::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSocketNotifier::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QSocketNotifier10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def socket(self) -> int:
    """
    Calls Qt's 'qintptr QSocketNotifier::socket() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#socket
    """
    #  qintptr QSocketNotifier::socket() const
    return self.uglySide.call('ritual_ZNK15QSocketNotifier6socketEv')

  def type(self) -> Type:
    """
    Calls Qt's 'Type QSocketNotifier::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QSocketNotifier::type() const
    return QSocketNotifier.Type(self.uglySide.call(
        'ritual_ZNK15QSocketNotifier4typeEv',
    ))

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSocketNotifier::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#isValid
    """
    #  bool QSocketNotifier::isValid() const
    return self.uglySide.call('ritual_ZNK15QSocketNotifier7isValidEv')

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSocketNotifier::isEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#isEnabled
    """
    #  bool QSocketNotifier::isEnabled() const
    return self.uglySide.call('ritual_ZNK15QSocketNotifier9isEnabledEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setSocket(self, socket: int) -> None:
    """
    Calls Qt's 'void QSocketNotifier::setSocket(qintptr socket)'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#setSocket

    Parameters
    ----------

    socket : int
      Passed on as it is.
    """
    #  void QSocketNotifier::setSocket(qintptr socket)
    self.uglySide.call('ritual_ZN15QSocketNotifier9setSocketEx', socket)

  @overload(bool)
  def setEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QSocketNotifier::setEnabled(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#setEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QSocketNotifier::setEnabled(bool a0)
    self.uglySide.call('ritual_ZN15QSocketNotifier10setEnabledEb', enable)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Type)
  @overload(Type, QObject)
  @overload(Type, NoneType)
  def __init__(self, type: Type, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QSocketNotifier::QSocketNotifier(Type a0,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocketnotifier.html#QSocketNotifier

    Parameters
    ----------

    type : Type
      Passed on as its number.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSocketNotifier::QSocketNotifier(Type a0, QObject *parent)
    self._noteCreation(QSocketNotifier, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QSocketNotifierC1ENS_4TypeEP7QObject',
        type.value, self._addressOf(parent, 'QObject'),
    ))

  @overload(int, Type)
  @overload(int, Type, QObject)
  @overload(int, Type, NoneType)
  def __init__(
      self,
      socket: int,
      type: Type,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSocketNotifier::QSocketNotifier(qintptr
    socket, Type a1, QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocketnotifier.html#QSocketNotifier

    Parameters
    ----------

    socket : int
      Passed on as it is.

    type : Type
      Passed on as its number.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSocketNotifier::QSocketNotifier(qintptr socket, Type a1, QObject
    #      *parent)
    self._noteCreation(QSocketNotifier, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QSocketNotifierC1ExNS_4TypeEP7QObject',
        socket, type.value, self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QSocketNotifierPrivate *QSocketNotifier::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QSocketNotifierPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QSocketNotifierPrivate *QSocketNotifier::d_func()
    return self.uglySide.call('ritual_ZN15QSocketNotifier6d_funcEv')

  @overload(QSocketDescriptor, Type)
  def activated(
      self,
      socket: QSocketDescriptor,
      activationEvent: Type,
  ) -> None:
    """
    Calls Qt's 'void QSocketNotifier::activated(QSocketDescriptor socket,
    QSocketNotifier::Type activationEvent, QPrivateSignal a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#activated

    Parameters
    ----------

    socket : QSocketDescriptor
      Passed on as a value: Qt reads the C++ QSocketDescriptor, which stays
      Python's own.

    activationEvent : Type
      Passed on as its number.
    """
    #  void QSocketNotifier::activated(QSocketDescriptor socket,
    #      QSocketNotifier::Type activationEvent, QPrivateSignal a2)
    self.uglySide.call(
        'ritual_ZN15QSocketNotifier9activatedE17QSocketDescriptorNS_4TypeEN'
        'S_14QPrivateSignalE',
        self._valueOf(socket), activationEvent.value,
    )

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QSocketNotifier::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifier.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSocketNotifier::event(QEvent *a0)
    ritual = 'ritual_ZN15QSocketNotifier5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QSocketNotifier5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))


#  Qt's 'QList<QSocketNotifier *>': the list of QSocketNotifier, which
#  'QList[QSocketNotifier]' gives. It is made here, so that there is one as
#  soon as there can be a QSocketNotifier.
QList.createSpecialization(
    QSocketNotifier, 'address',
    make='ritual_list_make_QSocketNotifier_ptr',
    add='ritual_list_add_QSocketNotifier_ptr',
    size='ritual_list_size_QSocketNotifier_ptr',
    at='ritual_list_at_QSocketNotifier_ptr',
    drop='ritual_list_drop_QSocketNotifier_ptr',
)
