"""
QtGrpc::RpcDescriptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qtgrpcnamespace.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import QtGrpc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class RpcDescriptor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtGrpc::RpcDescriptor: a plain Python object standing
  in front of one C++ QtGrpc::RpcDescriptor.

  C++ hands a QtGrpc::RpcDescriptor around as a copy, so every C++
  QtGrpc::RpcDescriptor behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtGrpc::RpcDescriptor that has a ritual and that
  Python can call so far, 7 names in all: '__eq__', '__ne__', '__lt__',
  '__gt__', '__le__', '__ge__', '__rlshift__'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QtGrpc::RpcDescriptor that
  Python can read are attributes, 3 in all: 'service', 'method', 'type'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtGrpc::RpcDescriptor::~RpcDescriptor()': the destructor: Python
    removes its C++ QtGrpc::RpcDescriptor by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QtGrpc::RpcDescriptor is created by 'QtGrpc::RpcDescriptor(...)'
    at once where it is handed a cute object, a list, a map or memory, which
    Qt reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtGrpc::RpcDescriptor back gives a copy the ritual
    made for Python, in a new cute QtGrpc::RpcDescriptor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtGrpc::RpcDescriptor'

  #  Qt's '~QtGrpc::RpcDescriptor()'. Naming it makes this a value class:
  #  Python owns every C++ QtGrpc::RpcDescriptor behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QtGrpc13RpcDescriptorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtGrpc::RpcDescriptor, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  service = Field()
  method = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @service.GET
  def _getService(self) -> QLatin1String:
    """
    Reads Qt's data member 'QLatin1StringView QtGrpc::RpcDescriptor::service'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtGrpc::RpcDescriptor. It keeps this object alive
    while it is held.
    """
    #  reads the data member QLatin1StringView QtGrpc::RpcDescriptor::service
    address = self.uglySide.call('ritual_get_6QtGrpc13RpcDescriptor7service')
    from ..QtCore import QLatin1String
    return QLatin1String._cuteInside(address, self)

  @method.GET
  def _getMethod(self) -> QLatin1String:
    """
    Reads Qt's data member 'QLatin1StringView QtGrpc::RpcDescriptor::method'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtGrpc::RpcDescriptor. It keeps this object alive
    while it is held.
    """
    #  reads the data member QLatin1StringView QtGrpc::RpcDescriptor::method
    address = self.uglySide.call('ritual_get_6QtGrpc13RpcDescriptor6method')
    from ..QtCore import QLatin1String
    return QLatin1String._cuteInside(address, self)

  @type.GET
  def _getType(self) -> QtGrpc.RpcType:
    """
    Reads Qt's data member 'QtGrpc::RpcType QtGrpc::RpcDescriptor::type'.
    """
    #  reads the data member RpcType QtGrpc::RpcDescriptor::type
    return QtGrpc.RpcType(self.uglySide.call(
        'ritual_get_6QtGrpc13RpcDescriptor4type',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @service.SET
  def _setService(self, value: QLatin1String) -> None:
    """
    Writes Qt's data member 'QLatin1StringView
    QtGrpc::RpcDescriptor::service'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QLatin1String
    if not isinstance(value, QLatin1String):
      raise TypeException('service', value, QLatin1String)
    #  writes the data member QLatin1StringView
    #      QtGrpc::RpcDescriptor::service
    self.uglySide.call(
        'ritual_set_6QtGrpc13RpcDescriptor7service', self._valueOf(value),
    )

  @method.SET
  def _setMethod(self, value: QLatin1String) -> None:
    """
    Writes Qt's data member 'QLatin1StringView
    QtGrpc::RpcDescriptor::method'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QLatin1String
    if not isinstance(value, QLatin1String):
      raise TypeException('method', value, QLatin1String)
    #  writes the data member QLatin1StringView QtGrpc::RpcDescriptor::method
    self.uglySide.call(
        'ritual_set_6QtGrpc13RpcDescriptor6method', self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: QtGrpc.RpcType) -> None:
    """
    Writes Qt's data member 'QtGrpc::RpcType QtGrpc::RpcDescriptor::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtGrpc.RpcType):
      raise TypeException('type', value, QtGrpc.RpcType)
    #  writes the data member RpcType QtGrpc::RpcDescriptor::type
    self.uglySide.call('ritual_set_6QtGrpc13RpcDescriptor4type', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RpcDescriptor:
    """
    Gives a new QtGrpc::RpcDescriptor made by Qt's copy constructor: a C++
    QtGrpc::RpcDescriptor of its own, which Python owns, holding what this
    one holds.
    """
    return RpcDescriptor(self)

  def __deepcopy__(self, memo: dict) -> RpcDescriptor:
    """As '__copy__': C++ copies a QtGrpc::RpcDescriptor whole."""
    return RpcDescriptor(self)

  @overload(THIS)
  def __eq__(self, rhs: RpcDescriptor) -> bool:
    """
    Calls Qt's 'bool operator==(const RpcDescriptor &lhs, const RpcDescriptor
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpc-rpcdescriptor.html#operator==

    Parameters
    ----------

    rhs : RpcDescriptor
      Passed on as a value: Qt reads the C++ QtGrpc::RpcDescriptor, which
      stays Python's own.
    """
    #  bool operator==(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN6QtGrpceqERKNS_13RpcDescriptorES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: RpcDescriptor) -> bool:
    """
    Calls Qt's 'bool operator!=(const RpcDescriptor &lhs, const RpcDescriptor
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpc-rpcdescriptor.html#operator!=

    Parameters
    ----------

    rhs : RpcDescriptor
      Passed on as a value: Qt reads the C++ QtGrpc::RpcDescriptor, which
      stays Python's own.
    """
    #  bool operator!=(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN6QtGrpcneERKNS_13RpcDescriptorES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: RpcDescriptor) -> bool:
    """
    Calls Qt's 'bool operator<(const RpcDescriptor &lhs, const RpcDescriptor
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpc-rpcdescriptor.html#operator<

    Parameters
    ----------

    rhs : RpcDescriptor
      Passed on as a value: Qt reads the C++ QtGrpc::RpcDescriptor, which
      stays Python's own.
    """
    #  bool operator<(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN6QtGrpcltERKNS_13RpcDescriptorES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: RpcDescriptor) -> bool:
    """
    Calls Qt's 'bool operator>(const RpcDescriptor &lhs, const RpcDescriptor
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpc-rpcdescriptor.html#operator>

    Parameters
    ----------

    rhs : RpcDescriptor
      Passed on as a value: Qt reads the C++ QtGrpc::RpcDescriptor, which
      stays Python's own.
    """
    #  bool operator>(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN6QtGrpcgtERKNS_13RpcDescriptorES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: RpcDescriptor) -> bool:
    """
    Calls Qt's 'bool operator<=(const RpcDescriptor &lhs, const RpcDescriptor
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpc-rpcdescriptor.html#operator<=

    Parameters
    ----------

    rhs : RpcDescriptor
      Passed on as a value: Qt reads the C++ QtGrpc::RpcDescriptor, which
      stays Python's own.
    """
    #  bool operator<=(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN6QtGrpcleERKNS_13RpcDescriptorES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: RpcDescriptor) -> bool:
    """
    Calls Qt's 'bool operator>=(const RpcDescriptor &lhs, const RpcDescriptor
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpc-rpcdescriptor.html#operator>=

    Parameters
    ----------

    rhs : RpcDescriptor
      Passed on as a value: Qt reads the C++ QtGrpc::RpcDescriptor, which
      stays Python's own.
    """
    #  bool operator>=(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN6QtGrpcgeERKNS_13RpcDescriptorES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, debug: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug debug, const RpcDescriptor
    &description)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpc-rpcdescriptor.html#operator<<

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
    #  QDebug operator<<(QDebug debug, const RpcDescriptor &description)
    address = Rituals.callFrom(
        'QtGrpc', 'ritual_ZN6QtGrpclsE6QDebugRKNS_13RpcDescriptorE',
        CuteMixin._valueOf(debug), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtGrpc::RpcDescriptor::RpcDescriptor()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpc-rpcdescriptor.html#RpcDescriptor
    """
    #  QtGrpc::RpcDescriptor::RpcDescriptor()
    self._noteCreation(RpcDescriptor, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN6QtGrpc13RpcDescriptorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RpcDescriptor) -> None:
    """
    Calls Qt's 'QtGrpc::RpcDescriptor::RpcDescriptor(const
    QtGrpc::RpcDescriptor &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpc-rpcdescriptor.html#RpcDescriptor

    Parameters
    ----------

    other : RpcDescriptor
      Passed on as a value: Qt reads the C++ QtGrpc::RpcDescriptor, which
      stays Python's own.
    """
    #  QtGrpc::RpcDescriptor::RpcDescriptor(const QtGrpc::RpcDescriptor
    #      &other)
    self._noteCreation(RpcDescriptor, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN6QtGrpc13RpcDescriptorC1ERKS0_',
        self._valueOf(other),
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
