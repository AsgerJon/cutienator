"""
Qt3DAnimation::QSkeletonMappingData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qskeletonmapping_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QSkeletonMappingData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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


class QSkeletonMappingData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QSkeletonMappingData: a plain Python
  object standing in front of one C++ Qt3DAnimation::QSkeletonMappingData.

  C++ hands a Qt3DAnimation::QSkeletonMappingData around as a copy, so every
  C++ Qt3DAnimation::QSkeletonMappingData behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QSkeletonMappingData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QSkeletonMappingData that Python can read are attributes, 1
  in all: 'skeletonId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::QSkeletonMappingData::~QSkeletonMappingData()': the
    destructor: Python removes its C++ Qt3DAnimation::QSkeletonMappingData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QSkeletonMappingData is created at the first use,
    not by 'Qt3DAnimation::QSkeletonMappingData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QSkeletonMappingData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::QSkeletonMappingData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QSkeletonMappingData'

  #  Qt's '~Qt3DAnimation::QSkeletonMappingData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::QSkeletonMappingData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation20QSkeletonMappingDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QSkeletonMappingData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  skeletonId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @skeletonId.GET
  def _getSkeletonId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QSkeletonMappingData::skeletonId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::QSkeletonMappingData. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QSkeletonMappingData::skeletonId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation20QSkeletonMappingData10skeletonId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @skeletonId.SET
  def _setSkeletonId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QSkeletonMappingData::skeletonId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('skeletonId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QSkeletonMappingData::skeletonId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation20QSkeletonMappingData10skeletonId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSkeletonMappingData:
    """
    Gives a new Qt3DAnimation::QSkeletonMappingData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QSkeletonMappingData of its own, which
    Python owns, holding what this one holds.
    """
    return QSkeletonMappingData(self)

  def __deepcopy__(self, memo: dict) -> QSkeletonMappingData:
    """As '__copy__': C++ copies a Qt3DAnimation::QSkeletonMappingData whole."""
    return QSkeletonMappingData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QSkeletonMappingData::QSkeletonMappingData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qskeletonmappingdata.html
    """
    #  Qt3DAnimation::QSkeletonMappingData::QSkeletonMappingData()
    self._noteCreation(QSkeletonMappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation20QSkeletonMappingDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSkeletonMappingData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QSkeletonMappingData::QSkeletonMappingData(const
    Qt3DAnimation::QSkeletonMappingData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qskeletonmappingdata.html

    Parameters
    ----------

    other : QSkeletonMappingData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QSkeletonMappingData, which stays Python's own.
    """
    #  Qt3DAnimation::QSkeletonMappingData::QSkeletonMappingData(const
    #      Qt3DAnimation::QSkeletonMappingData &other)
    self._noteCreation(QSkeletonMappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation20QSkeletonMappingDataC1ERKS0_',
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
