"""
ProxyReplicaInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectnode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means ProxyReplicaInfo to be private: it declares the class in a header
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
from ..QtCore import QHash
from . import ProxyInfo

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ProxyReplicaInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ProxyReplicaInfo: a plain Python object standing in
  front of one C++ ProxyReplicaInfo.

  C++ hands a ProxyReplicaInfo around as a copy, so every C++
  ProxyReplicaInfo behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ProxyReplicaInfo yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's ProxyReplicaInfo that Python
  can read are attributes, 2 in all: 'replica', 'direction'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ProxyReplicaInfo::~ProxyReplicaInfo()': the destructor: Python
    removes its C++ ProxyReplicaInfo by it, and has no other use for it.

  What to expect
  --------------

  - The C++ ProxyReplicaInfo is created at the first use, not by
    'ProxyReplicaInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ProxyReplicaInfo back gives a copy the ritual made
    for Python, in a new cute ProxyReplicaInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ProxyReplicaInfo'

  #  Qt's '~ProxyReplicaInfo()'. Naming it makes this a value class: Python
  #  owns every C++ ProxyReplicaInfo behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16ProxyReplicaInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ProxyReplicaInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  replica = Field()
  direction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @replica.GET
  def _getReplica(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * ProxyReplicaInfo::replica'.
    """
    #  reads the data member QObject * ProxyReplicaInfo::replica
    address = self.uglySide.call('ritual_get_16ProxyReplicaInfo7replica')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @direction.GET
  def _getDirection(self) -> ProxyInfo.ProxyDirection:
    """
    Reads Qt's data member 'ProxyInfo::ProxyDirection
    ProxyReplicaInfo::direction'.
    """
    #  reads the data member ProxyInfo::ProxyDirection
    #      ProxyReplicaInfo::direction
    return ProxyInfo.ProxyDirection(self.uglySide.call(
        'ritual_get_16ProxyReplicaInfo9direction',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @replica.SET
  def _setReplica(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * ProxyReplicaInfo::replica'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('replica', value, QObject, NoneType)
    #  writes the data member QObject * ProxyReplicaInfo::replica
    self.uglySide.call(
        'ritual_set_16ProxyReplicaInfo7replica',
        self._addressOf(value, 'QObject'),
    )

  @direction.SET
  def _setDirection(self, value: ProxyInfo.ProxyDirection) -> None:
    """
    Writes Qt's data member 'ProxyInfo::ProxyDirection
    ProxyReplicaInfo::direction'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, ProxyInfo.ProxyDirection):
      raise TypeException('direction', value, ProxyInfo.ProxyDirection)
    #  writes the data member ProxyInfo::ProxyDirection
    #      ProxyReplicaInfo::direction
    self.uglySide.call(
        'ritual_set_16ProxyReplicaInfo9direction', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ProxyReplicaInfo:
    """
    Gives a new ProxyReplicaInfo made by Qt's copy constructor: a C++
    ProxyReplicaInfo of its own, which Python owns, holding what this one
    holds.
    """
    return ProxyReplicaInfo(self)

  def __deepcopy__(self, memo: dict) -> ProxyReplicaInfo:
    """As '__copy__': C++ copies a ProxyReplicaInfo whole."""
    return ProxyReplicaInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'ProxyReplicaInfo::ProxyReplicaInfo()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/proxyreplicainfo.html#ProxyReplicaInfo
    """
    #  ProxyReplicaInfo::ProxyReplicaInfo()
    self._noteCreation(ProxyReplicaInfo, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN16ProxyReplicaInfoC1Ev'))

  @overload(THIS)
  def __init__(self, other: ProxyReplicaInfo) -> None:
    """
    Notes what was given, for Qt's 'ProxyReplicaInfo::ProxyReplicaInfo(const
    ProxyReplicaInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/proxyreplicainfo.html#ProxyReplicaInfo

    Parameters
    ----------

    other : ProxyReplicaInfo
      Passed on as a value: Qt reads the C++ ProxyReplicaInfo, which stays
      Python's own.
    """
    #  ProxyReplicaInfo::ProxyReplicaInfo(const ProxyReplicaInfo &other)
    self._noteCreation(ProxyReplicaInfo, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN16ProxyReplicaInfoC1ERKS_',
        self._valueOf(other)))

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


#  Qt's 'QHash<QString, ProxyReplicaInfo *>': the QHash from text to
#  ProxyReplicaInfo, which 'QHash[str, ProxyReplicaInfo]' gives. It is
#  completed here, in the file of the class of its values.
QHash.createKind(
    str, ProxyReplicaInfo, 'address',
    make='ritual_map_make_QHash_QString_ProxyReplicaInfo_ptr',
    put='ritual_map_put_QHash_QString_ProxyReplicaInfo_ptr',
    size='ritual_map_size_QHash_QString_ProxyReplicaInfo_ptr',
    key='ritual_map_key_QHash_QString_ProxyReplicaInfo_ptr',
    value='ritual_map_value_QHash_QString_ProxyReplicaInfo_ptr',
    has='ritual_map_has_QHash_QString_ProxyReplicaInfo_ptr',
    get='ritual_map_get_QHash_QString_ProxyReplicaInfo_ptr',
    drop='ritual_map_drop_QHash_QString_ProxyReplicaInfo_ptr',
)
