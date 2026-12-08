"""
Qt3DAnimation::QChannelMapperData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qchannelmapper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QChannelMapperData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class QChannelMapperData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QChannelMapperData: a plain Python
  object standing in front of one C++ Qt3DAnimation::QChannelMapperData.

  C++ hands a Qt3DAnimation::QChannelMapperData around as a copy, so every
  C++ Qt3DAnimation::QChannelMapperData behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QChannelMapperData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QChannelMapperData that Python can read are attributes, 1 in
  all: 'mappingIds'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::QChannelMapperData::~QChannelMapperData()': the
    destructor: Python removes its C++ Qt3DAnimation::QChannelMapperData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QChannelMapperData is created at the first use,
    not by 'Qt3DAnimation::QChannelMapperData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QChannelMapperData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::QChannelMapperData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QChannelMapperData'

  #  Qt's '~Qt3DAnimation::QChannelMapperData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::QChannelMapperData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation18QChannelMapperDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QChannelMapperData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  mappingIds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mappingIds.GET
  def _getMappingIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::QChannelMapperData::mappingIds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::QChannelMapperData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::QChannelMapperData::mappingIds
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation18QChannelMapperData10mappingIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mappingIds.SET
  def _setMappingIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::QChannelMapperData::mappingIds'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('mappingIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::QChannelMapperData::mappingIds
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation18QChannelMapperData10mappingIds',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QChannelMapperData:
    """
    Gives a new Qt3DAnimation::QChannelMapperData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QChannelMapperData of its own, which
    Python owns, holding what this one holds.
    """
    return QChannelMapperData(self)

  def __deepcopy__(self, memo: dict) -> QChannelMapperData:
    """As '__copy__': C++ copies a Qt3DAnimation::QChannelMapperData whole."""
    return QChannelMapperData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QChannelMapperData::QChannelMapperData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelmapperdata.html
    """
    #  Qt3DAnimation::QChannelMapperData::QChannelMapperData()
    self._noteCreation(QChannelMapperData, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation18QChannelMapperDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QChannelMapperData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QChannelMapperData::QChannelMapperData(const
    Qt3DAnimation::QChannelMapperData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelmapperdata.html

    Parameters
    ----------

    other : QChannelMapperData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QChannelMapperData, which stays Python's own.
    """
    #  Qt3DAnimation::QChannelMapperData::QChannelMapperData(const
    #      Qt3DAnimation::QChannelMapperData &other)
    self._noteCreation(QChannelMapperData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation18QChannelMapperDataC1ERKS0_',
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
