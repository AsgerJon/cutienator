"""
Qt3DRender::QComputeCommandData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qcomputecommand_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QComputeCommandData to be private: it declares the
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
from . import Qt3DRender


class QComputeCommandData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QComputeCommandData: a plain Python
  object standing in front of one C++ Qt3DRender::QComputeCommandData.

  C++ hands a Qt3DRender::QComputeCommandData around as a copy, so every C++
  Qt3DRender::QComputeCommandData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QComputeCommandData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QComputeCommandData that Python can read are attributes, 5 in
  all: 'workGroupX', 'workGroupY', 'workGroupZ', 'runType', 'frameCount'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QComputeCommandData::~QComputeCommandData()': the
    destructor: Python removes its C++ Qt3DRender::QComputeCommandData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QComputeCommandData is created at the first use, not
    by 'Qt3DRender::QComputeCommandData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QComputeCommandData back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QComputeCommandData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QComputeCommandData'

  #  Qt's '~Qt3DRender::QComputeCommandData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QComputeCommandData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender19QComputeCommandDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QComputeCommandData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  workGroupX = Field()
  workGroupY = Field()
  workGroupZ = Field()
  runType = Field()
  frameCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @workGroupX.GET
  def _getWorkGroupX(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QComputeCommandData::workGroupX'.
    """
    #  reads the data member int Qt3DRender::QComputeCommandData::workGroupX
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QComputeCommandData10workGroupX',
    )

  @workGroupY.GET
  def _getWorkGroupY(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QComputeCommandData::workGroupY'.
    """
    #  reads the data member int Qt3DRender::QComputeCommandData::workGroupY
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QComputeCommandData10workGroupY',
    )

  @workGroupZ.GET
  def _getWorkGroupZ(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QComputeCommandData::workGroupZ'.
    """
    #  reads the data member int Qt3DRender::QComputeCommandData::workGroupZ
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QComputeCommandData10workGroupZ',
    )

  @runType.GET
  def _getRunType(self) -> Qt3DRender.QComputeCommand.RunType:
    """
    Reads Qt's data member 'Qt3DRender::QComputeCommand::RunType
    Qt3DRender::QComputeCommandData::runType'.
    """
    #  reads the data member QComputeCommand::RunType
    #      Qt3DRender::QComputeCommandData::runType
    return Qt3DRender.QComputeCommand.RunType(self.uglySide.call(
        'ritual_get_10Qt3DRender19QComputeCommandData7runType',
    ))

  @frameCount.GET
  def _getFrameCount(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QComputeCommandData::frameCount'.
    """
    #  reads the data member int Qt3DRender::QComputeCommandData::frameCount
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QComputeCommandData10frameCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @workGroupX.SET
  def _setWorkGroupX(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QComputeCommandData::workGroupX'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('workGroupX', value, int)
    #  writes the data member int Qt3DRender::QComputeCommandData::workGroupX
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QComputeCommandData10workGroupX', value,
    )

  @workGroupY.SET
  def _setWorkGroupY(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QComputeCommandData::workGroupY'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('workGroupY', value, int)
    #  writes the data member int Qt3DRender::QComputeCommandData::workGroupY
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QComputeCommandData10workGroupY', value,
    )

  @workGroupZ.SET
  def _setWorkGroupZ(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QComputeCommandData::workGroupZ'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('workGroupZ', value, int)
    #  writes the data member int Qt3DRender::QComputeCommandData::workGroupZ
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QComputeCommandData10workGroupZ', value,
    )

  @runType.SET
  def _setRunType(self, value: Qt3DRender.QComputeCommand.RunType) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QComputeCommand::RunType
    Qt3DRender::QComputeCommandData::runType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QComputeCommand.RunType):
      raise TypeException(
          'runType', value, Qt3DRender.QComputeCommand.RunType)
    #  writes the data member QComputeCommand::RunType
    #      Qt3DRender::QComputeCommandData::runType
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QComputeCommandData7runType', value.value,
    )

  @frameCount.SET
  def _setFrameCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QComputeCommandData::frameCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameCount', value, int)
    #  writes the data member int Qt3DRender::QComputeCommandData::frameCount
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QComputeCommandData10frameCount', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QComputeCommandData:
    """
    Gives a new Qt3DRender::QComputeCommandData made by Qt's copy
    constructor: a C++ Qt3DRender::QComputeCommandData of its own, which
    Python owns, holding what this one holds.
    """
    return QComputeCommandData(self)

  def __deepcopy__(self, memo: dict) -> QComputeCommandData:
    """As '__copy__': C++ copies a Qt3DRender::QComputeCommandData whole."""
    return QComputeCommandData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QComputeCommandData::QComputeCommandData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcomputecommanddata.html
    """
    #  Qt3DRender::QComputeCommandData::QComputeCommandData()
    self._noteCreation(QComputeCommandData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QComputeCommandDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QComputeCommandData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QComputeCommandData::QComputeCommandData(const
    Qt3DRender::QComputeCommandData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcomputecommanddata.html

    Parameters
    ----------

    other : QComputeCommandData
      Passed on as a value: Qt reads the C++ Qt3DRender::QComputeCommandData,
      which stays Python's own.
    """
    #  Qt3DRender::QComputeCommandData::QComputeCommandData(const
    #      Qt3DRender::QComputeCommandData &other)
    self._noteCreation(QComputeCommandData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QComputeCommandDataC1ERKS0_',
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
