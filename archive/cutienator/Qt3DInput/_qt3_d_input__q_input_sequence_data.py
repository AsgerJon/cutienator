"""
Qt3DInput::QInputSequenceData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qinputsequence_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QInputSequenceData to be private: it declares the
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


class QInputSequenceData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QInputSequenceData: a plain Python object
  standing in front of one C++ Qt3DInput::QInputSequenceData.

  C++ hands a Qt3DInput::QInputSequenceData around as a copy, so every C++
  Qt3DInput::QInputSequenceData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QInputSequenceData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QInputSequenceData that Python can read are attributes, 3 in
  all: 'sequenceIds', 'timeout', 'buttonInterval'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QInputSequenceData::~QInputSequenceData()': the
    destructor: Python removes its C++ Qt3DInput::QInputSequenceData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QInputSequenceData is created at the first use, not by
    'Qt3DInput::QInputSequenceData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QInputSequenceData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QInputSequenceData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QInputSequenceData'

  #  Qt's '~Qt3DInput::QInputSequenceData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QInputSequenceData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput18QInputSequenceDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QInputSequenceData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sequenceIds = Field()
  timeout = Field()
  buttonInterval = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sequenceIds.GET
  def _getSequenceIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DInput::QInputSequenceData::sequenceIds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::QInputSequenceData. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DInput::QInputSequenceData::sequenceIds
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput18QInputSequenceData11sequenceIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @timeout.GET
  def _getTimeout(self) -> int:
    """
    Reads Qt's data member 'int Qt3DInput::QInputSequenceData::timeout'.
    """
    #  reads the data member int Qt3DInput::QInputSequenceData::timeout
    return self.uglySide.call(
        'ritual_get_9Qt3DInput18QInputSequenceData7timeout',
    )

  @buttonInterval.GET
  def _getButtonInterval(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DInput::QInputSequenceData::buttonInterval'.
    """
    #  reads the data member int
    #      Qt3DInput::QInputSequenceData::buttonInterval
    return self.uglySide.call(
        'ritual_get_9Qt3DInput18QInputSequenceData14buttonInterval',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sequenceIds.SET
  def _setSequenceIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DInput::QInputSequenceData::sequenceIds'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('sequenceIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DInput::QInputSequenceData::sequenceIds
    self.uglySide.call(
        'ritual_set_9Qt3DInput18QInputSequenceData11sequenceIds',
        self._valueOf(value),
    )

  @timeout.SET
  def _setTimeout(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DInput::QInputSequenceData::timeout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timeout', value, int)
    #  writes the data member int Qt3DInput::QInputSequenceData::timeout
    self.uglySide.call(
        'ritual_set_9Qt3DInput18QInputSequenceData7timeout', value,
    )

  @buttonInterval.SET
  def _setButtonInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DInput::QInputSequenceData::buttonInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('buttonInterval', value, int)
    #  writes the data member int
    #      Qt3DInput::QInputSequenceData::buttonInterval
    self.uglySide.call(
        'ritual_set_9Qt3DInput18QInputSequenceData14buttonInterval', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QInputSequenceData:
    """
    Gives a new Qt3DInput::QInputSequenceData made by Qt's copy constructor:
    a C++ Qt3DInput::QInputSequenceData of its own, which Python owns,
    holding what this one holds.
    """
    return QInputSequenceData(self)

  def __deepcopy__(self, memo: dict) -> QInputSequenceData:
    """As '__copy__': C++ copies a Qt3DInput::QInputSequenceData whole."""
    return QInputSequenceData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QInputSequenceData::QInputSequenceData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequencedata.html
    """
    #  Qt3DInput::QInputSequenceData::QInputSequenceData()
    self._noteCreation(QInputSequenceData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput18QInputSequenceDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QInputSequenceData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QInputSequenceData::QInputSequenceData(const
    Qt3DInput::QInputSequenceData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequencedata.html

    Parameters
    ----------

    other : QInputSequenceData
      Passed on as a value: Qt reads the C++ Qt3DInput::QInputSequenceData,
      which stays Python's own.
    """
    #  Qt3DInput::QInputSequenceData::QInputSequenceData(const
    #      Qt3DInput::QInputSequenceData &other)
    self._noteCreation(QInputSequenceData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput18QInputSequenceDataC1ERKS0_',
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
