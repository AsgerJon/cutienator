"""
Qt3DAnimation::QAdditiveClipBlendData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qadditiveclipblend_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAdditiveClipBlendData to be private: it declares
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


class QAdditiveClipBlendData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QAdditiveClipBlendData: a plain Python
  object standing in front of one C++ Qt3DAnimation::QAdditiveClipBlendData.

  C++ hands a Qt3DAnimation::QAdditiveClipBlendData around as a copy, so
  every C++ Qt3DAnimation::QAdditiveClipBlendData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QAdditiveClipBlendData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QAdditiveClipBlendData that Python can read are attributes,
  3 in all: 'baseClipId', 'additiveClipId', 'additiveFactor'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::QAdditiveClipBlendData::~QAdditiveClipBlendData()':
    the destructor: Python removes its C++
    Qt3DAnimation::QAdditiveClipBlendData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAdditiveClipBlendData is created at the first
    use, not by 'Qt3DAnimation::QAdditiveClipBlendData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QAdditiveClipBlendData back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::QAdditiveClipBlendData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAdditiveClipBlendData'

  #  Qt's '~Qt3DAnimation::QAdditiveClipBlendData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::QAdditiveClipBlendData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation22QAdditiveClipBlendDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAdditiveClipBlendData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  baseClipId = Field()
  additiveClipId = Field()
  additiveFactor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @baseClipId.GET
  def _getBaseClipId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QAdditiveClipBlendData::baseClipId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QAdditiveClipBlendData. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QAdditiveClipBlendData::baseClipId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation22QAdditiveClipBlendData10baseClipId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @additiveClipId.GET
  def _getAdditiveClipId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QAdditiveClipBlendData::additiveClipId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QAdditiveClipBlendData. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QAdditiveClipBlendData::additiveClipId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation22QAdditiveClipBlendData14additiveClipId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @additiveFactor.GET
  def _getAdditiveFactor(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAdditiveClipBlendData::additiveFactor'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAdditiveClipBlendData::additiveFactor
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation22QAdditiveClipBlendData14additiveFactor',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @baseClipId.SET
  def _setBaseClipId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QAdditiveClipBlendData::baseClipId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('baseClipId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QAdditiveClipBlendData::baseClipId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation22QAdditiveClipBlendData10baseClipId',
        self._valueOf(value),
    )

  @additiveClipId.SET
  def _setAdditiveClipId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QAdditiveClipBlendData::additiveClipId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('additiveClipId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QAdditiveClipBlendData::additiveClipId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation22QAdditiveClipBlendData14additiveClipId',
        self._valueOf(value),
    )

  @additiveFactor.SET
  def _setAdditiveFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAdditiveClipBlendData::additiveFactor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('additiveFactor', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAdditiveClipBlendData::additiveFactor
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation22QAdditiveClipBlendData14additiveFactor',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAdditiveClipBlendData:
    """
    Gives a new Qt3DAnimation::QAdditiveClipBlendData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QAdditiveClipBlendData of its own,
    which Python owns, holding what this one holds.
    """
    return QAdditiveClipBlendData(self)

  def __deepcopy__(self, memo: dict) -> QAdditiveClipBlendData:
    """As '__copy__': C++ copies a Qt3DAnimation::QAdditiveClipBlendData whole."""
    return QAdditiveClipBlendData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAdditiveClipBlendData::QAdditiveClipBlendData()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qadditiveclipblenddata.html
    """
    #  Qt3DAnimation::QAdditiveClipBlendData::QAdditiveClipBlendData()
    self._noteCreation(QAdditiveClipBlendData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation22QAdditiveClipBlendDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAdditiveClipBlendData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAdditiveClipBlendData::QAdditiveClipBlendData(const
    Qt3DAnimation::QAdditiveClipBlendData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qadditiveclipblenddata.html

    Parameters
    ----------

    other : QAdditiveClipBlendData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAdditiveClipBlendData, which stays Python's own.
    """
    #  Qt3DAnimation::QAdditiveClipBlendData::QAdditiveClipBlendData(const
    #      Qt3DAnimation::QAdditiveClipBlendData &other)
    self._noteCreation(QAdditiveClipBlendData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation22QAdditiveClipBlendDataC1ERKS0_',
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
