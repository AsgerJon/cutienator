"""
QGrpcStatus binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcstatus.h, Qt 6.12.0. Changes made here are lost, save
#  '__eq__', '__ne__', '__doc__', written by hand on 2026-12-13, and
#  '__init__', written by hand on 2026-12-26 (the ledger's P373), and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import QtGrpc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QDebug = WAIT['QDebug']


class QGrpcStatus(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcStatus: a plain Python object standing in front
  of one C++ QGrpcStatus.

  C++ hands a QGrpcStatus around as a copy, so every C++ QGrpcStatus behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGrpcStatus that has a ritual and that Python can
  call so far, 7 names in all: 'swap', 'code', 'isOk', 'message', '__eq__',
  '__ne__', '__rlshift__'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcStatus::~QGrpcStatus()': the destructor: Python removes its
    C++ QGrpcStatus by it, and has no other use for it.
  - Qt's 'QGrpcStatus &QGrpcStatus::operator=(const QGrpcStatus &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QGrpcStatus::QGrpcStatus(QGrpcStatus &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QGrpcStatus &QGrpcStatus::operator=(QGrpcStatus &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QVariant QGrpcStatus::operator QVariant() const': an operator
    Python has no name for.
  - Qt's 'bool operator==(const QtGrpc::StatusCode &lhs, const QGrpcStatus
    &rhs)' and 'bool operator!=(const QtGrpc::StatusCode &lhs, const
    QGrpcStatus &rhs)', the member on the left: Python asks the member
    first, which has Python ask the QGrpcStatus, so 'code == status' calls
    what 'status == code' calls; see '__eq__'. Written by hand.
  - Qt's 'QDataStream &operator>>(QDataStream &in, QGrpcStatus &status)': an
    operator between other classes, written inside this one.

  What has no ritual
  ------------------

  4 of the 24 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QGrpcStatus is created by 'QGrpcStatus(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGrpcStatus back gives a copy the ritual made for
    Python, in a new cute QGrpcStatus.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcStatus'

  #  Qt's '~QGrpcStatus()'. Naming it makes this a value class: Python owns
  #  every C++ QGrpcStatus behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QGrpcStatusD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def code(self) -> QtGrpc.StatusCode:
    """
    Calls Qt's 'QtGrpc::StatusCode QGrpcStatus::code() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#code

    Returns
    -------

    QtGrpc.StatusCode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGrpc.StatusCode(number)' gives.
    """
    #  QtGrpc::StatusCode QGrpcStatus::code() const
    return QtGrpc.StatusCode(self.uglySide.call(
        'ritual_ZNK11QGrpcStatus4codeEv',
    ))

  def isOk(self) -> bool:
    """
    Calls Qt's 'bool QGrpcStatus::isOk() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#isOk
    """
    #  bool QGrpcStatus::isOk() const
    return self.uglySide.call('ritual_ZNK11QGrpcStatus4isOkEv')

  def message(self) -> str:
    """
    Calls Qt's 'const QString &QGrpcStatus::message() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#message

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QGrpcStatus::message() const
    return self.uglySide.call('ritual_ZNKR11QGrpcStatus7messageEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGrpcStatus:
    """
    Gives a new QGrpcStatus made by Qt's copy constructor: a C++ QGrpcStatus
    of its own, which Python owns, holding what this one holds.
    """
    return QGrpcStatus(self)

  def __deepcopy__(self, memo: dict) -> QGrpcStatus:
    """As '__copy__': C++ copies a QGrpcStatus whole."""
    return QGrpcStatus(self)

  @overload(THIS)
  def __eq__(self, rhs: QGrpcStatus) -> bool:
    """
    Calls Qt's 'bool operator==(const QGrpcStatus &lhs, const QGrpcStatus
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#operator==

    Parameters
    ----------

    rhs : QGrpcStatus
      Passed on as a value: Qt reads the C++ QGrpcStatus, which stays
      Python's own.
    """
    #  bool operator==(const QGrpcStatus &lhs, const QGrpcStatus &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZeqRK11QGrpcStatusS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QtGrpc.StatusCode)
  def __eq__(self, rhs: QtGrpc.StatusCode) -> bool:
    """
    Calls Qt's 'bool operator==(const QGrpcStatus &lhs, const
    QtGrpc::StatusCode &rhs)'. Written by hand on 2026-12-13 (the ledger's
    P72): Qt takes the member by reference, and the ritual RitualGenerator
    writes takes it by its address, 'const QtGrpc::StatusCode *'. It is
    called here with the address of a number of C holding the number of the
    member: Qt declares StatusCode an 'enum class' of 'quint8', one byte on
    every system, here a C 'uint8_t'.

    'x == member' asks this function, and so does 'member == x': Python
    asks the member first, which has Python ask the cute object; see
    'CuteNum.__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#operator==

    Parameters
    ----------

    rhs : QtGrpc.StatusCode
      A member of QtGrpc.StatusCode, passed on as its number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_uint8(rhs.value)
    #  bool operator==(const QGrpcStatus &lhs, const QtGrpc::StatusCode &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZeqRK11QGrpcStatusRKN6QtGrpc10StatusCodeE',
        CuteMixin._valueOf(self), ctypes.addressof(number),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QGrpcStatus) -> bool:
    """
    Calls Qt's 'bool operator!=(const QGrpcStatus &lhs, const QGrpcStatus
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#operator!=

    Parameters
    ----------

    rhs : QGrpcStatus
      Passed on as a value: Qt reads the C++ QGrpcStatus, which stays
      Python's own.
    """
    #  bool operator!=(const QGrpcStatus &lhs, const QGrpcStatus &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZneRK11QGrpcStatusS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QtGrpc.StatusCode)
  def __ne__(self, rhs: QtGrpc.StatusCode) -> bool:
    """
    Calls Qt's 'bool operator!=(const QGrpcStatus &lhs, const
    QtGrpc::StatusCode &rhs)'. Written by hand on 2026-12-13 (the ledger's
    P72): Qt takes the member by reference, and the ritual RitualGenerator
    writes takes it by its address, 'const QtGrpc::StatusCode *'. It is
    called here with the address of a number of C holding the number of the
    member: Qt declares StatusCode an 'enum class' of 'quint8', one byte on
    every system, here a C 'uint8_t'.

    'x != member' asks this function, and so does 'member != x': Python
    asks the member first, which has Python ask the cute object; see
    'CuteNum.__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#operator!=

    Parameters
    ----------

    rhs : QtGrpc.StatusCode
      A member of QtGrpc.StatusCode, passed on as its number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_uint8(rhs.value)
    #  bool operator!=(const QGrpcStatus &lhs, const QtGrpc::StatusCode &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZneRK11QGrpcStatusRKN6QtGrpc10StatusCodeE',
        CuteMixin._valueOf(self), ctypes.addressof(number),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, debug: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug debug, const QGrpcStatus &status)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#operator<<

    Parameters
    ----------

    debug : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug debug, const QGrpcStatus &status)
    address = Rituals.callFrom(
        'QtGrpc', 'ritual_Zls6QDebugRK11QGrpcStatus',
        CuteMixin._valueOf(debug), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @overload(QDataStream)
  def __rlshift__(self, out: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &out, const QGrpcStatus
    &status)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#operator<<

    Parameters
    ----------

    out : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &out, const QGrpcStatus &status)
    address = Rituals.callFrom(
        'QtGrpc', 'ritual_ZlsR11QDataStreamRK11QGrpcStatus',
        CuteMixin._addressOf(out), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QtGrpc.StatusCode)
  @overload(QtGrpc.StatusCode, str)
  def __init__(
      self,
      code: QtGrpc.StatusCode = QtGrpc.StatusCode.Ok,
      message: Optional[str] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcStatus::QGrpcStatus(QtGrpc::StatusCode code, QAnyStringView
    message)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#QGrpcStatus

    Parameters
    ----------

    code : QtGrpc.StatusCode
      Passed on as its number. May be left out, as in Qt: it is then
      QtGrpc.StatusCode.Ok.

    message : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  QGrpcStatus::QGrpcStatus(QtGrpc::StatusCode code, QAnyStringView
    #      message)
    self._noteCreation(QGrpcStatus, lambda: Rituals.callFrom(
        'QtGrpc',
        'ritual_ZN11QGrpcStatusC1EN6QtGrpc10StatusCodeE14QAnyStringView',
        code.value, message,
    ))

  @overload(THIS)
  def __init__(self, other: QGrpcStatus) -> None:
    """
    Calls Qt's 'QGrpcStatus::QGrpcStatus(const QGrpcStatus &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#QGrpcStatus

    Parameters
    ----------

    other : QGrpcStatus
      Passed on as a value: Qt reads the C++ QGrpcStatus, which stays
      Python's own.
    """
    #  QGrpcStatus::QGrpcStatus(const QGrpcStatus &other)
    self._noteCreation(QGrpcStatus, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN11QGrpcStatusC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QGrpcStatus) -> None:
    """
    Calls Qt's 'void QGrpcStatus::swap(QGrpcStatus &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstatus.html#swap

    Parameters
    ----------

    other : QGrpcStatus
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGrpcStatus::swap(QGrpcStatus &other)
    self.uglySide.call(
        'ritual_ZN11QGrpcStatus4swapERS_', self._valueOf(other),
    )
