"""
QHostInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhostinfo_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QHostInfoPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QHostInfo

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QHostInfoPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHostInfoPrivate: a plain Python object standing in
  front of one C++ QHostInfoPrivate.

  C++ hands a QHostInfoPrivate around as a copy, so every C++
  QHostInfoPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QHostInfoPrivate yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QHostInfoPrivate that Python
  can read are attributes, 5 in all: 'err', 'errorStr', 'addrs', 'hostName',
  'lookupId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHostInfoPrivate::~QHostInfoPrivate()': the destructor: Python
    removes its C++ QHostInfoPrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QHostInfoPrivate is created at the first use, not by
    'QHostInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHostInfoPrivate back gives a copy the ritual made
    for Python, in a new cute QHostInfoPrivate.
  - Each name of Qt's QHostInfoPrivate that has no cute function yet,
    'lookupHostImpl', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHostInfoPrivate'

  #  Qt's '~QHostInfoPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QHostInfoPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QHostInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHostInfoPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  err = Field()
  errorStr = Field()
  addrs = Field()
  hostName = Field()
  lookupId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @err.GET
  def _getErr(self) -> QHostInfo.HostInfoError:
    """
    Reads Qt's data member 'QHostInfo::HostInfoError QHostInfoPrivate::err'.
    """
    #  reads the data member QHostInfo::HostInfoError QHostInfoPrivate::err
    return QHostInfo.HostInfoError(self.uglySide.call(
        'ritual_get_16QHostInfoPrivate3err',
    ))

  @errorStr.GET
  def _getErrorStr(self) -> str:
    """
    Reads Qt's data member 'QString QHostInfoPrivate::errorStr'.
    """
    #  reads the data member QString QHostInfoPrivate::errorStr
    return self.uglySide.call('ritual_get_16QHostInfoPrivate8errorStr')

  @addrs.GET
  def _getAddrs(self) -> QList[QHostAddress]:
    """
    Reads Qt's data member 'QList<QHostAddress> QHostInfoPrivate::addrs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHostInfoPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QHostAddress> QHostInfoPrivate::addrs
    address = self.uglySide.call('ritual_get_16QHostInfoPrivate5addrs')
    from . import QHostAddress
    return QList[QHostAddress]._cuteInside(address, self)

  @hostName.GET
  def _getHostName(self) -> str:
    """
    Reads Qt's data member 'QString QHostInfoPrivate::hostName'.
    """
    #  reads the data member QString QHostInfoPrivate::hostName
    return self.uglySide.call('ritual_get_16QHostInfoPrivate8hostName')

  @lookupId.GET
  def _getLookupId(self) -> int:
    """
    Reads Qt's data member 'int QHostInfoPrivate::lookupId'.
    """
    #  reads the data member int QHostInfoPrivate::lookupId
    return self.uglySide.call('ritual_get_16QHostInfoPrivate8lookupId')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @err.SET
  def _setErr(self, value: QHostInfo.HostInfoError) -> None:
    """
    Writes Qt's data member 'QHostInfo::HostInfoError QHostInfoPrivate::err'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QHostInfo.HostInfoError):
      raise TypeException('err', value, QHostInfo.HostInfoError)
    #  writes the data member QHostInfo::HostInfoError QHostInfoPrivate::err
    self.uglySide.call('ritual_set_16QHostInfoPrivate3err', value.value)

  @errorStr.SET
  def _setErrorStr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHostInfoPrivate::errorStr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorStr', value, str)
    #  writes the data member QString QHostInfoPrivate::errorStr
    self.uglySide.call('ritual_set_16QHostInfoPrivate8errorStr', value)

  @addrs.SET
  def _setAddrs(self, value: QList[QHostAddress]) -> None:
    """
    Writes Qt's data member 'QList<QHostAddress> QHostInfoPrivate::addrs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QHostAddress
    if isinstance(value, (list, tuple)):
      value = QList[QHostAddress](value)
    if not isinstance(value, QList[QHostAddress]):
      raise TypeException('addrs', value, QList[QHostAddress])
    #  writes the data member QList<QHostAddress> QHostInfoPrivate::addrs
    self.uglySide.call(
        'ritual_set_16QHostInfoPrivate5addrs', self._valueOf(value),
    )

  @hostName.SET
  def _setHostName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHostInfoPrivate::hostName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('hostName', value, str)
    #  writes the data member QString QHostInfoPrivate::hostName
    self.uglySide.call('ritual_set_16QHostInfoPrivate8hostName', value)

  @lookupId.SET
  def _setLookupId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHostInfoPrivate::lookupId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lookupId', value, int)
    #  writes the data member int QHostInfoPrivate::lookupId
    self.uglySide.call('ritual_set_16QHostInfoPrivate8lookupId', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHostInfoPrivate:
    """
    Gives a new QHostInfoPrivate made by Qt's copy constructor: a C++
    QHostInfoPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QHostInfoPrivate(self)

  def __deepcopy__(self, memo: dict) -> QHostInfoPrivate:
    """As '__copy__': C++ copies a QHostInfoPrivate whole."""
    return QHostInfoPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QHostInfoPrivate::QHostInfoPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostinfoprivate.html#QHostInfoPrivate
    """
    #  QHostInfoPrivate::QHostInfoPrivate()
    self._noteCreation(QHostInfoPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN16QHostInfoPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHostInfoPrivate) -> None:
    """
    Notes what was given, for Qt's 'QHostInfoPrivate::QHostInfoPrivate(const
    QHostInfoPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostinfoprivate.html#QHostInfoPrivate

    Parameters
    ----------

    other : QHostInfoPrivate
      Passed on as a value: Qt reads the C++ QHostInfoPrivate, which stays
      Python's own.
    """
    #  QHostInfoPrivate::QHostInfoPrivate(const QHostInfoPrivate &other)
    self._noteCreation(QHostInfoPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN16QHostInfoPrivateC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def lookupHostImpl(*__, **_) -> Never:
    """
    Qt's 'int QHostInfoPrivate::lookupHostImpl(const QString &name, const
    QObject *receiver, QtPrivate::QSlotObjectBase *slotObj, const char
    *member)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QHostInfoPrivate.lookupHostImpl' has no cute function yet. Qt's "
        "'int QHostInfoPrivate::lookupHostImpl(const QString &name, const "
        "QObject *receiver, QtPrivate::QSlotObjectBase *slotObj, const char "
        "*member)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
