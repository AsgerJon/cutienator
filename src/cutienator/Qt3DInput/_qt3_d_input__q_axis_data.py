"""
Qt3DInput::QAxisData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qaxis_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means Qt3DInput::QAxisData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class QAxisData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QAxisData: a plain Python object standing
  in front of one C++ Qt3DInput::QAxisData.

  C++ hands a Qt3DInput::QAxisData around as a copy, so every C++
  Qt3DInput::QAxisData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QAxisData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's Qt3DInput::QAxisData
  that Python can read are attributes, 1 in all: 'inputIds'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QAxisData::~QAxisData()': the destructor: Python removes
    its C++ Qt3DInput::QAxisData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QAxisData is created at the first use, not by
    'Qt3DInput::QAxisData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QAxisData back gives a copy the ritual
    made for Python, in a new cute Qt3DInput::QAxisData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAxisData'

  #  Qt's '~Qt3DInput::QAxisData()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DInput::QAxisData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput9QAxisDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAxisData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  inputIds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inputIds.GET
  def _getInputIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::QAxisData::inputIds' in place: what it gives stands for the
    member itself, and a change made through it changes this
    Qt3DInput::QAxisData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::QAxisData::inputIds
    address = self.uglySide.call('ritual_get_9Qt3DInput9QAxisData8inputIds')
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inputIds.SET
  def _setInputIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::QAxisData::inputIds'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('inputIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::QAxisData::inputIds
    self.uglySide.call(
        'ritual_set_9Qt3DInput9QAxisData8inputIds', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAxisData:
    """
    Gives a new Qt3DInput::QAxisData made by Qt's copy constructor: a C++
    Qt3DInput::QAxisData of its own, which Python owns, holding what this one
    holds.
    """
    return QAxisData(self)

  def __deepcopy__(self, memo: dict) -> QAxisData:
    """As '__copy__': C++ copies a Qt3DInput::QAxisData whole."""
    return QAxisData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DInput::QAxisData::QAxisData()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dinput-qaxisdata.html#QAxisData
    """
    #  Qt3DInput::QAxisData::QAxisData()
    self._noteCreation(QAxisData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput9QAxisDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAxisData) -> None:
    """
    Notes what was given, for Qt's 'Qt3DInput::QAxisData::QAxisData(const
    Qt3DInput::QAxisData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dinput-qaxisdata.html#QAxisData

    Parameters
    ----------

    other : QAxisData
      Passed on as a value: Qt reads the C++ Qt3DInput::QAxisData, which
      stays Python's own.
    """
    #  Qt3DInput::QAxisData::QAxisData(const Qt3DInput::QAxisData &other)
    self._noteCreation(QAxisData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput9QAxisDataC1ERKS0_',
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
