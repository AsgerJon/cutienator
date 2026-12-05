"""
QDBusError binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/qdbuserror.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QDBusMessage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusMessage = WAIT['QDBusMessage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusError(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusError: a plain Python object standing in front
  of one C++ QDBusError.

  C++ hands a QDBusError around as a copy, so every C++ QDBusError behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusError that has a ritual and that Python can
  call so far, 6 names in all: 'swap', 'type', 'name', 'message', 'isValid',
  'errorString'. It can be made from Python, in 5 ways; see '__init__'. The
  data members of Qt's QDBusError that Python can read are attributes, 4 in
  all: 'code', 'msg', 'nm', 'unused'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusError::QDBusError(QDBusError &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDBusError &QDBusError::operator=(QDBusError &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QDBusError &QDBusError::operator=(const QDBusError &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDBusError &QDBusError::operator=(const QDBusMessage &msg)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDBusError::~QDBusError()': the destructor: Python removes its C++
    QDBusError by it, and has no other use for it.
  - Qt's 'writes the data member void * QDBusError::unused': a data member of
    a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 19 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QDBusError is created at the first use, not by 'QDBusError(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusError back gives a copy the ritual made for
    Python, in a new cute QDBusError.
  """

  #  The enums Qt writes inside QDBusError, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class ErrorType(CuteNum):
    """
    The enum 'QDBusError::ErrorType' of Qt, with the 29 names Qt gives in it.
    """

    NoError = Kee[int](0)
    Other = Kee[int](1)
    Failed = Kee[int](2)
    NoMemory = Kee[int](3)
    ServiceUnknown = Kee[int](4)
    NoReply = Kee[int](5)
    BadAddress = Kee[int](6)
    NotSupported = Kee[int](7)
    LimitsExceeded = Kee[int](8)
    AccessDenied = Kee[int](9)
    NoServer = Kee[int](10)
    Timeout = Kee[int](11)
    NoNetwork = Kee[int](12)
    AddressInUse = Kee[int](13)
    Disconnected = Kee[int](14)
    InvalidArgs = Kee[int](15)
    UnknownMethod = Kee[int](16)
    TimedOut = Kee[int](17)
    InvalidSignature = Kee[int](18)
    UnknownInterface = Kee[int](19)
    UnknownObject = Kee[int](20)
    UnknownProperty = Kee[int](21)
    PropertyReadOnly = Kee[int](22)
    InternalError = Kee[int](23)
    InvalidService = Kee[int](24)
    InvalidObjectPath = Kee[int](25)
    InvalidInterface = Kee[int](26)
    InvalidMember = Kee[int](27)
    LastErrorType = Kee[int](27)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(ErrorType)
  def errorString(error: ErrorType) -> str:
    """
    Calls Qt's 'QString QDBusError::errorString(ErrorType error)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#errorString

    Parameters
    ----------

    error : ErrorType
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusError::errorString(ErrorType error)
    return Rituals.callFrom(
        'QtDBus', 'ritual_ZN10QDBusError11errorStringENS_9ErrorTypeE',
        error.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusError'

  #  What C++ makes a QDBusError of, unasked, where a QDBusError is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QDBusError is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QDBusMessage',)

  #  Qt's '~QDBusError()'. Naming it makes this a value class: Python owns
  #  every C++ QDBusError behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QDBusErrorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusError, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  code = Field()
  msg = Field()
  nm = Field()
  unused = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @code.GET
  def _getCode(self) -> ErrorType:
    """
    Reads Qt's data member 'QDBusError::ErrorType QDBusError::code'.
    """
    #  reads the data member ErrorType QDBusError::code
    return QDBusError.ErrorType(self.uglySide.call(
        'ritual_get_10QDBusError4code',
    ))

  @msg.GET
  def _getMsg(self) -> str:
    """
    Reads Qt's data member 'QString QDBusError::msg'.
    """
    #  reads the data member QString QDBusError::msg
    return self.uglySide.call('ritual_get_10QDBusError3msg')

  @nm.GET
  def _getNm(self) -> str:
    """
    Reads Qt's data member 'QString QDBusError::nm'.
    """
    #  reads the data member QString QDBusError::nm
    return self.uglySide.call('ritual_get_10QDBusError2nm')

  @unused.GET
  def _getUnused(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QDBusError::unused'.
    """
    #  reads the data member void * QDBusError::unused
    return self.uglySide.call('ritual_get_10QDBusError6unused')

  def type(self) -> ErrorType:
    """
    Calls Qt's 'ErrorType QDBusError::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#type

    Returns
    -------

    ErrorType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ErrorType(number)' gives.
    """
    #  ErrorType QDBusError::type() const
    return QDBusError.ErrorType(self.uglySide.call(
        'ritual_ZNK10QDBusError4typeEv',
    ))

  def name(self) -> str:
    """
    Calls Qt's 'QString QDBusError::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusError::name() const
    return self.uglySide.call('ritual_ZNK10QDBusError4nameEv')

  def message(self) -> str:
    """
    Calls Qt's 'QString QDBusError::message() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#message

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusError::message() const
    return self.uglySide.call('ritual_ZNK10QDBusError7messageEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QDBusError::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#isValid
    """
    #  bool QDBusError::isValid() const
    return self.uglySide.call('ritual_ZNK10QDBusError7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @code.SET
  def _setCode(self, value: ErrorType) -> None:
    """
    Writes Qt's data member 'QDBusError::ErrorType QDBusError::code'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDBusError.ErrorType):
      raise TypeException('code', value, QDBusError.ErrorType)
    #  writes the data member ErrorType QDBusError::code
    self.uglySide.call('ritual_set_10QDBusError4code', value.value)

  @msg.SET
  def _setMsg(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusError::msg'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('msg', value, str)
    #  writes the data member QString QDBusError::msg
    self.uglySide.call('ritual_set_10QDBusError3msg', value)

  @nm.SET
  def _setNm(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusError::nm'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('nm', value, str)
    #  writes the data member QString QDBusError::nm
    self.uglySide.call('ritual_set_10QDBusError2nm', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusError:
    """
    Gives a new QDBusError made by Qt's copy constructor: a C++ QDBusError of
    its own, which Python owns, holding what this one holds.
    """
    return QDBusError(self)

  def __deepcopy__(self, memo: dict) -> QDBusError:
    """As '__copy__': C++ copies a QDBusError whole."""
    return QDBusError(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusError::QDBusError()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#QDBusError
    """
    #  QDBusError::QDBusError()
    self._noteCreation(QDBusError, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN10QDBusErrorC1Ev',
    ))

  @overload(QDBusMessage)
  def __init__(self, msg: QDBusMessage) -> None:
    """
    Notes what was given, for Qt's 'QDBusError::QDBusError(const QDBusMessage
    &msg)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#QDBusError

    Parameters
    ----------

    msg : QDBusMessage
      Passed on as a value: Qt reads the C++ QDBusMessage, which stays
      Python's own.
    """
    #  QDBusError::QDBusError(const QDBusMessage &msg)
    self._noteCreation(QDBusError, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN10QDBusErrorC1ERK12QDBusMessage',
        self._valueOf(msg),
    ))

  @overload(ErrorType, str)
  def __init__(self, error: ErrorType, message: str) -> None:
    """
    Notes what was given, for Qt's 'QDBusError::QDBusError(ErrorType error,
    const QString &message)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#QDBusError

    Parameters
    ----------

    error : ErrorType
      Passed on as its number.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QDBusError::QDBusError(ErrorType error, const QString &message)
    self._noteCreation(QDBusError, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN10QDBusErrorC1ENS_9ErrorTypeERK7QString',
        error.value, message,
    ))

  @overload(THIS)
  def __init__(self, other: QDBusError) -> None:
    """
    Notes what was given, for Qt's 'QDBusError::QDBusError(const QDBusError
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#QDBusError

    Parameters
    ----------

    other : QDBusError
      Passed on as a value: Qt reads the C++ QDBusError, which stays Python's
      own.
    """
    #  QDBusError::QDBusError(const QDBusError &other)
    self._noteCreation(QDBusError, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN10QDBusErrorC1ERKS_', self._valueOf(other),
    ))

  @overload(int)
  @overload(NoneType)
  def __init__(self, error: Optional[int]) -> None:
    """
    Notes what was given, for Qt's 'QDBusError::QDBusError(const DBusError
    *error)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#QDBusError

    Parameters
    ----------

    error : Optional[int]
      The address of a 'DBusError', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  QDBusError::QDBusError(const DBusError *error)
    self._noteCreation(QDBusError, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN10QDBusErrorC1EPK9DBusError', error,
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

  @overload(THIS)
  def swap(self, other: QDBusError) -> None:
    """
    Calls Qt's 'void QDBusError::swap(QDBusError &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuserror.html#swap

    Parameters
    ----------

    other : QDBusError
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDBusError::swap(QDBusError &other)
    self.uglySide.call(
        'ritual_ZN10QDBusError4swapERS_', self._addressOf(other),
    )
