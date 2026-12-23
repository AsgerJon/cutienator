"""
QDBusPendingReplyBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/qdbuspendingreply.h, Qt 6.12.0. Changes made here are lost, save
#  'setMetaTypes', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QDBusPendingCall

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaType, QVariant
  from . import QDBusMessage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusMessage = WAIT['QDBusMessage']
  QMetaType = WAIT['QMetaType']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusPendingReplyBase(QDBusPendingCall):
  """
  The cute side of Qt's QDBusPendingReplyBase: a plain Python object standing
  in front of one C++ QDBusPendingReplyBase.

  It is built on the cute 'QDBusPendingCall', as Qt's QDBusPendingReplyBase
  is built on Qt's QDBusPendingCall, and has everything that class has.

  C++ hands a QDBusPendingReplyBase around as a copy, so every C++
  QDBusPendingReplyBase behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusPendingReplyBase that has a ritual and that
  Python can call so far, 3 names in all: 'assign', 'argumentAt',
  'setMetaTypes'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusPendingReplyBase::~QDBusPendingReplyBase()': the destructor:
    Python removes its C++ QDBusPendingReplyBase by it, and has no other use
    for it.
  - Qt's 'QDBusPendingReplyBase &QDBusPendingReplyBase::operator=(const
    QDBusPendingReplyBase &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QDBusPendingReplyBase::QDBusPendingReplyBase(QDBusPendingReplyBase
    &&a0)': takes a type Python has no way to hand over yet.
  - Qt's 'QDBusPendingReplyBase
    &QDBusPendingReplyBase::operator=(QDBusPendingReplyBase &&a0)':
    assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QDBusPendingReplyBase is created by 'QDBusPendingReplyBase(...)'
    at once where it is handed a cute object, a list, a map or memory, which
    Qt reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusPendingReplyBase back gives a copy the ritual
    made for Python, in a new cute QDBusPendingReplyBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusPendingReplyBase'

  #  Qt's '~QDBusPendingReplyBase()'. Naming it makes this a value class:
  #  Python owns every C++ QDBusPendingReplyBase behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QDBusPendingReplyBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def argumentAt(self, index: int) -> QVariant:
    """
    Calls Qt's 'QVariant QDBusPendingReplyBase::argumentAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingreplybase.html#argumentAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QDBusPendingReplyBase::argumentAt(int index) const
    address = self.uglySide.call(
        'ritual_ZNK21QDBusPendingReplyBase10argumentAtEi', index,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, QMetaType)
  @overload(int, NoneType)
  def setMetaTypes(self, count: int, metaTypes: Optional[QMetaType]) -> None:
    """
    Calls Qt's 'void QDBusPendingReplyBase::setMetaTypes(int count, const
    QMetaType *metaTypes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingreplybase.html#setMetaTypes

    Parameters
    ----------

    count : int
      Passed on as it is.

    metaTypes : Optional[QMetaType]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusPendingReplyBase::setMetaTypes(int count, const QMetaType
    #      *metaTypes)
    from . import QDBusError
    error = QDBusPendingReplyBase.error(self).type()
    if error == QDBusError.ErrorType.Disconnected:
      raise RuntimeError('This QDBusPendingReplyBase stands for no call')
    if count not in (0, 1) or (count and metaTypes is None):
      infoSpec = """Qt reads %d types here, and %d is given"""
      raise ValueError(infoSpec % (count, 0 if metaTypes is None else 1))
    self.uglySide.call(
        'ritual_ZN21QDBusPendingReplyBase12setMetaTypesEiPK9QMetaType',
        count, self._addressOf(metaTypes),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusPendingReplyBase:
    """
    Gives a new QDBusPendingReplyBase made by Qt's copy constructor: a C++
    QDBusPendingReplyBase of its own, which Python owns, holding what this
    one holds.
    """
    return QDBusPendingReplyBase(self)

  def __deepcopy__(self, memo: dict) -> QDBusPendingReplyBase:
    """As '__copy__': C++ copies a QDBusPendingReplyBase whole."""
    return QDBusPendingReplyBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDBusPendingReplyBase::QDBusPendingReplyBase()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingreplybase.html#QDBusPendingReplyBase
    """
    #  QDBusPendingReplyBase::QDBusPendingReplyBase()
    self._noteCreation(QDBusPendingReplyBase, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN21QDBusPendingReplyBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QDBusPendingReplyBase) -> None:
    """
    Calls Qt's 'QDBusPendingReplyBase::QDBusPendingReplyBase(const
    QDBusPendingReplyBase &a0)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingreplybase.html#QDBusPendingReplyBase

    Parameters
    ----------

    a0 : QDBusPendingReplyBase
      Passed on as a value: Qt reads the C++ QDBusPendingReplyBase, which
      stays Python's own.
    """
    #  QDBusPendingReplyBase::QDBusPendingReplyBase(const
    #      QDBusPendingReplyBase &a0)
    self._noteCreation(QDBusPendingReplyBase, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN21QDBusPendingReplyBaseC1ERKS_',
        self._valueOf(a0),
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

  @overload(QDBusPendingCall)
  def assign(self, call: QDBusPendingCall) -> None:
    """
    Calls Qt's 'void QDBusPendingReplyBase::assign(const QDBusPendingCall
    &call)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuspendingreplybase.html#assign

    Parameters
    ----------

    call : QDBusPendingCall
      Passed on as a value: Qt reads the C++ QDBusPendingCall, which stays
      Python's own.
    """
    #  void QDBusPendingReplyBase::assign(const QDBusPendingCall &call)
    self.uglySide.call(
        'ritual_ZN21QDBusPendingReplyBase6assignERK16QDBusPendingCall',
        self._valueOf(call, 'QDBusPendingCall'),
    )

  @overload(QDBusMessage)
  def assign(self, message: QDBusMessage) -> None:
    """
    Calls Qt's 'void QDBusPendingReplyBase::assign(const QDBusMessage
    &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuspendingreplybase.html#assign

    Parameters
    ----------

    message : QDBusMessage
      Passed on as a value: Qt reads the C++ QDBusMessage, which stays
      Python's own.
    """
    #  void QDBusPendingReplyBase::assign(const QDBusMessage &message)
    self.uglySide.call(
        'ritual_ZN21QDBusPendingReplyBase6assignERK12QDBusMessage',
        self._valueOf(message),
    )
