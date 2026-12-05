"""
Qt3DAnimation::QAbstractClipAnimatorData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qabstractclipanimator_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAbstractClipAnimatorData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class QAbstractClipAnimatorData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QAbstractClipAnimatorData: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAbstractClipAnimatorData.

  C++ hands a Qt3DAnimation::QAbstractClipAnimatorData around as a copy, so
  every C++ Qt3DAnimation::QAbstractClipAnimatorData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QAbstractClipAnimatorData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QAbstractClipAnimatorData that Python can read are
  attributes, 5 in all: 'mapperId', 'clockId', 'running', 'normalizedTime',
  'loops'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DAnimation::QAbstractClipAnimatorData::~QAbstractClipAnimatorData()':
    the destructor: Python removes its C++
    Qt3DAnimation::QAbstractClipAnimatorData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAbstractClipAnimatorData is created at the first
    use, not by 'Qt3DAnimation::QAbstractClipAnimatorData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QAbstractClipAnimatorData back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::QAbstractClipAnimatorData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAbstractClipAnimatorData'

  #  Qt's '~Qt3DAnimation::QAbstractClipAnimatorData()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DAnimation::QAbstractClipAnimatorData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation25QAbstractClipAnimatorDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAbstractClipAnimatorData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  mapperId = Field()
  clockId = Field()
  running = Field()
  normalizedTime = Field()
  loops = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mapperId.GET
  def _getMapperId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QAbstractClipAnimatorData::mapperId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QAbstractClipAnimatorData. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QAbstractClipAnimatorData::mapperId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData8mapperId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @clockId.GET
  def _getClockId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QAbstractClipAnimatorData::clockId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QAbstractClipAnimatorData. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QAbstractClipAnimatorData::clockId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData7clockId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @running.GET
  def _getRunning(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DAnimation::QAbstractClipAnimatorData::running'.
    """
    #  reads the data member bool
    #      Qt3DAnimation::QAbstractClipAnimatorData::running
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData7running',
    )

  @normalizedTime.GET
  def _getNormalizedTime(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAbstractClipAnimatorData::normalizedTime'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAbstractClipAnimatorData::normalizedTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData14normalizedT'
        'ime',
    )

  @loops.GET
  def _getLoops(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::QAbstractClipAnimatorData::loops'.
    """
    #  reads the data member int
    #      Qt3DAnimation::QAbstractClipAnimatorData::loops
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAbstractClipAnimatorData5loops',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mapperId.SET
  def _setMapperId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QAbstractClipAnimatorData::mapperId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('mapperId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QAbstractClipAnimatorData::mapperId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData8mapperId',
        self._valueOf(value),
    )

  @clockId.SET
  def _setClockId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QAbstractClipAnimatorData::clockId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('clockId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QAbstractClipAnimatorData::clockId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData7clockId',
        self._valueOf(value),
    )

  @running.SET
  def _setRunning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DAnimation::QAbstractClipAnimatorData::running'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('running', value, bool)
    #  writes the data member bool
    #      Qt3DAnimation::QAbstractClipAnimatorData::running
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData7running',
        value,
    )

  @normalizedTime.SET
  def _setNormalizedTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAbstractClipAnimatorData::normalizedTime'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('normalizedTime', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAbstractClipAnimatorData::normalizedTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData14normalizedT'
        'ime',
        value,
    )

  @loops.SET
  def _setLoops(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::QAbstractClipAnimatorData::loops'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('loops', value, int)
    #  writes the data member int
    #      Qt3DAnimation::QAbstractClipAnimatorData::loops
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAbstractClipAnimatorData5loops', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAbstractClipAnimatorData:
    """
    Gives a new Qt3DAnimation::QAbstractClipAnimatorData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QAbstractClipAnimatorData of its own,
    which Python owns, holding what this one holds.
    """
    return QAbstractClipAnimatorData(self)

  def __deepcopy__(self, memo: dict) -> QAbstractClipAnimatorData:
    """As '__copy__': C++ copies a Qt3DAnimation::QAbstractClipAnimatorData whole."""
    return QAbstractClipAnimatorData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAbstractClipAnimatorData::QAbstractClipAnimatorData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractclipanimatordata.html
    """
    #  Qt3DAnimation::QAbstractClipAnimatorData::QAbstractClipAnimatorData()
    self._noteCreation(QAbstractClipAnimatorData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation25QAbstractClipAnimatorDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAbstractClipAnimatorData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAbstractClipAnimatorData::QAbstractClipAnimatorData(
    const Qt3DAnimation::QAbstractClipAnimatorData &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractclipanimatordata.html

    Parameters
    ----------

    other : QAbstractClipAnimatorData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAbstractClipAnimatorData, which stays Python's own.
    """
    #  Qt3DAnimation::QAbstractClipAnimatorData::
    #      QAbstractClipAnimatorData(const
    #      Qt3DAnimation::QAbstractClipAnimatorData &other)
    self._noteCreation(QAbstractClipAnimatorData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation25QAbstractClipAnimatorDataC1ERKS0_',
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
