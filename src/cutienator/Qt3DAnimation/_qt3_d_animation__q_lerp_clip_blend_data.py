"""
Qt3DAnimation::QLerpClipBlendData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qlerpclipblend_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QLerpClipBlendData to be private: it declares the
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


class QLerpClipBlendData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QLerpClipBlendData: a plain Python
  object standing in front of one C++ Qt3DAnimation::QLerpClipBlendData.

  C++ hands a Qt3DAnimation::QLerpClipBlendData around as a copy, so every
  C++ Qt3DAnimation::QLerpClipBlendData behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QLerpClipBlendData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QLerpClipBlendData that Python can read are attributes, 3 in
  all: 'startClipId', 'endClipId', 'blendFactor'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::QLerpClipBlendData::~QLerpClipBlendData()': the
    destructor: Python removes its C++ Qt3DAnimation::QLerpClipBlendData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QLerpClipBlendData is created at the first use,
    not by 'Qt3DAnimation::QLerpClipBlendData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QLerpClipBlendData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::QLerpClipBlendData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QLerpClipBlendData'

  #  Qt's '~Qt3DAnimation::QLerpClipBlendData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::QLerpClipBlendData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation18QLerpClipBlendDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QLerpClipBlendData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  startClipId = Field()
  endClipId = Field()
  blendFactor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startClipId.GET
  def _getStartClipId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QLerpClipBlendData::startClipId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::QLerpClipBlendData. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QLerpClipBlendData::startClipId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation18QLerpClipBlendData11startClipId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @endClipId.GET
  def _getEndClipId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QLerpClipBlendData::endClipId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::QLerpClipBlendData. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QLerpClipBlendData::endClipId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation18QLerpClipBlendData9endClipId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @blendFactor.GET
  def _getBlendFactor(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QLerpClipBlendData::blendFactor'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QLerpClipBlendData::blendFactor
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation18QLerpClipBlendData11blendFactor',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startClipId.SET
  def _setStartClipId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QLerpClipBlendData::startClipId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('startClipId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QLerpClipBlendData::startClipId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation18QLerpClipBlendData11startClipId',
        self._valueOf(value),
    )

  @endClipId.SET
  def _setEndClipId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QLerpClipBlendData::endClipId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('endClipId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QLerpClipBlendData::endClipId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation18QLerpClipBlendData9endClipId',
        self._valueOf(value),
    )

  @blendFactor.SET
  def _setBlendFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QLerpClipBlendData::blendFactor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('blendFactor', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QLerpClipBlendData::blendFactor
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation18QLerpClipBlendData11blendFactor', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLerpClipBlendData:
    """
    Gives a new Qt3DAnimation::QLerpClipBlendData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QLerpClipBlendData of its own, which
    Python owns, holding what this one holds.
    """
    return QLerpClipBlendData(self)

  def __deepcopy__(self, memo: dict) -> QLerpClipBlendData:
    """As '__copy__': C++ copies a Qt3DAnimation::QLerpClipBlendData whole."""
    return QLerpClipBlendData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QLerpClipBlendData::QLerpClipBlendData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qlerpclipblenddata.html
    """
    #  Qt3DAnimation::QLerpClipBlendData::QLerpClipBlendData()
    self._noteCreation(QLerpClipBlendData, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation18QLerpClipBlendDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLerpClipBlendData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QLerpClipBlendData::QLerpClipBlendData(const
    Qt3DAnimation::QLerpClipBlendData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qlerpclipblenddata.html

    Parameters
    ----------

    other : QLerpClipBlendData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QLerpClipBlendData, which stays Python's own.
    """
    #  Qt3DAnimation::QLerpClipBlendData::QLerpClipBlendData(const
    #      Qt3DAnimation::QLerpClipBlendData &other)
    self._noteCreation(QLerpClipBlendData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation18QLerpClipBlendDataC1ERKS0_',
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
