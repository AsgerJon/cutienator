"""
Qt3DAnimation::QAbstractChannelMappingData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qabstractchannelmapping_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAbstractChannelMappingData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAbstractChannelMappingData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QAbstractChannelMappingData: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAbstractChannelMappingData.

  C++ hands a Qt3DAnimation::QAbstractChannelMappingData around as a copy, so
  every C++ Qt3DAnimation::QAbstractChannelMappingData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QAbstractChannelMappingData yet. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::QAbstractChannelMappingData::
    ~QAbstractChannelMappingData()': the destructor: Python removes its C++
    Qt3DAnimation::QAbstractChannelMappingData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAbstractChannelMappingData is created at the
    first use, not by 'Qt3DAnimation::QAbstractChannelMappingData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QAbstractChannelMappingData back gives
    a copy the ritual made for Python, in a new cute
    Qt3DAnimation::QAbstractChannelMappingData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAbstractChannelMappingData'

  #  Qt's '~Qt3DAnimation::QAbstractChannelMappingData()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DAnimation::QAbstractChannelMappingData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation27QAbstractChannelMappingDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAbstractChannelMappingData:
    """
    Gives a new Qt3DAnimation::QAbstractChannelMappingData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QAbstractChannelMappingData of its own,
    which Python owns, holding what this one holds.
    """
    return QAbstractChannelMappingData(self)

  def __deepcopy__(self, memo: dict) -> QAbstractChannelMappingData:
    """As '__copy__': C++ copies a Qt3DAnimation::QAbstractChannelMappingData whole."""
    return QAbstractChannelMappingData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAbstractChannelMappingData::QAbstractChannelMappingData(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractchannelmappingdata.html
    """
    #  Qt3DAnimation::QAbstractChannelMappingData::
    #      QAbstractChannelMappingData()
    self._noteCreation(QAbstractChannelMappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation27QAbstractChannelMappingDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAbstractChannelMappingData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAbstractChannelMappingData::QAbstractChannelMappingData(
    const Qt3DAnimation::QAbstractChannelMappingData &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractchannelmappingdata.html

    Parameters
    ----------

    other : QAbstractChannelMappingData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAbstractChannelMappingData, which stays Python's own.
    """
    #  Qt3DAnimation::QAbstractChannelMappingData::
    #      QAbstractChannelMappingData(const
    #      Qt3DAnimation::QAbstractChannelMappingData &other)
    self._noteCreation(QAbstractChannelMappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation27QAbstractChannelMappingDataC1ERKS0_',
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
