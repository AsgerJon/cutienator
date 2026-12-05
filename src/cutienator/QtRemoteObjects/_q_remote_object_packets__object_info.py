"""
QRemoteObjectPackets::ObjectInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectPackets::ObjectInfo to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class ObjectInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectPackets::ObjectInfo: a plain Python
  object standing in front of one C++ QRemoteObjectPackets::ObjectInfo.

  C++ hands a QRemoteObjectPackets::ObjectInfo around as a copy, so every C++
  QRemoteObjectPackets::ObjectInfo behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectPackets::ObjectInfo yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectPackets::ObjectInfo that Python can read are attributes, 3 in
  all: 'name', 'typeName', 'signature'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectPackets::ObjectInfo::~ObjectInfo()': the destructor:
    Python removes its C++ QRemoteObjectPackets::ObjectInfo by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QRemoteObjectPackets::ObjectInfo is created at the first use, not
    by 'QRemoteObjectPackets::ObjectInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectPackets::ObjectInfo back gives a copy
    the ritual made for Python, in a new cute
    QRemoteObjectPackets::ObjectInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectPackets::ObjectInfo'

  #  Qt's '~QRemoteObjectPackets::ObjectInfo()'. Naming it makes this a value
  #  class: Python owns every C++ QRemoteObjectPackets::ObjectInfo behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QRemoteObjectPackets10ObjectInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectPackets::ObjectInfo, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  typeName = Field()
  signature = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QRemoteObjectPackets::ObjectInfo::name'.
    """
    #  reads the data member QString QRemoteObjectPackets::ObjectInfo::name
    return self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets10ObjectInfo4name',
    )

  @typeName.GET
  def _getTypeName(self) -> str:
    """
    Reads Qt's data member 'QString
    QRemoteObjectPackets::ObjectInfo::typeName'.
    """
    #  reads the data member QString
    #      QRemoteObjectPackets::ObjectInfo::typeName
    return self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets10ObjectInfo8typeName',
    )

  @signature.GET
  def _getSignature(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectPackets::ObjectInfo::signature' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectPackets::ObjectInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectPackets::ObjectInfo::signature
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets10ObjectInfo9signature',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QRemoteObjectPackets::ObjectInfo::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QRemoteObjectPackets::ObjectInfo::name
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets10ObjectInfo4name', value,
    )

  @typeName.SET
  def _setTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QRemoteObjectPackets::ObjectInfo::typeName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeName', value, str)
    #  writes the data member QString
    #      QRemoteObjectPackets::ObjectInfo::typeName
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets10ObjectInfo8typeName', value,
    )

  @signature.SET
  def _setSignature(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectPackets::ObjectInfo::signature'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('signature', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectPackets::ObjectInfo::signature
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets10ObjectInfo9signature',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ObjectInfo:
    """
    Gives a new QRemoteObjectPackets::ObjectInfo made by Qt's copy
    constructor: a C++ QRemoteObjectPackets::ObjectInfo of its own, which
    Python owns, holding what this one holds.
    """
    return ObjectInfo(self)

  def __deepcopy__(self, memo: dict) -> ObjectInfo:
    """As '__copy__': C++ copies a QRemoteObjectPackets::ObjectInfo whole."""
    return ObjectInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectPackets::ObjectInfo::ObjectInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-objectinfo.html#ObjectInfo
    """
    #  QRemoteObjectPackets::ObjectInfo::ObjectInfo()
    self._noteCreation(ObjectInfo, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN20QRemoteObjectPackets10ObjectInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ObjectInfo) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectPackets::ObjectInfo::ObjectInfo(const
    QRemoteObjectPackets::ObjectInfo &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-objectinfo.html#ObjectInfo

    Parameters
    ----------

    other : ObjectInfo
      Passed on as a value: Qt reads the C++
      QRemoteObjectPackets::ObjectInfo, which stays Python's own.
    """
    #  QRemoteObjectPackets::ObjectInfo::ObjectInfo(const
    #      QRemoteObjectPackets::ObjectInfo &other)
    self._noteCreation(ObjectInfo, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN20QRemoteObjectPackets10ObjectInfoC1ERKS0_',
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


#  Qt's 'QList<QRemoteObjectPackets::ObjectInfo>': the list of
#  QRemoteObjectPackets::ObjectInfo, which 'QList[ObjectInfo]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QRemoteObjectPackets::ObjectInfo.
QList.createSpecialization(
    ObjectInfo, 'value',
    make='ritual_list_make_QRemoteObjectPackets__ObjectInfo',
    add='ritual_list_add_QRemoteObjectPackets__ObjectInfo',
    size='ritual_list_size_QRemoteObjectPackets__ObjectInfo',
    at='ritual_list_at_QRemoteObjectPackets__ObjectInfo',
    drop='ritual_list_drop_QRemoteObjectPackets__ObjectInfo',
)
