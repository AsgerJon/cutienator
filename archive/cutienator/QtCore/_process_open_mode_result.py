"""
ProcessOpenModeResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfsfileengine_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means ProcessOpenModeResult to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QIODeviceBase


class ProcessOpenModeResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ProcessOpenModeResult: a plain Python object standing
  in front of one C++ ProcessOpenModeResult.

  C++ hands a ProcessOpenModeResult around as a copy, so every C++
  ProcessOpenModeResult behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ProcessOpenModeResult yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's ProcessOpenModeResult
  that Python can read are attributes, 3 in all: 'ok', 'openMode', 'error';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ProcessOpenModeResult::~ProcessOpenModeResult()': the destructor:
    Python removes its C++ ProcessOpenModeResult by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ ProcessOpenModeResult is created at the first use, not by
    'ProcessOpenModeResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ProcessOpenModeResult back gives a copy the ritual
    made for Python, in a new cute ProcessOpenModeResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ProcessOpenModeResult'

  #  Qt's '~ProcessOpenModeResult()'. Naming it makes this a value class:
  #  Python owns every C++ ProcessOpenModeResult behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21ProcessOpenModeResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ProcessOpenModeResult, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ok = Field()
  openMode = Field()
  error = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ok.GET
  def _getOk(self) -> bool:
    """
    Reads Qt's data member 'bool ProcessOpenModeResult::ok'.
    """
    #  reads the data member bool ProcessOpenModeResult::ok
    return self.uglySide.call('ritual_get_21ProcessOpenModeResult2ok')

  @openMode.GET
  def _getOpenMode(self) -> QIODeviceBase.OpenMode:
    """
    Reads Qt's data member 'QIODevice::OpenMode
    ProcessOpenModeResult::openMode'.
    """
    #  reads the data member QIODevice::OpenMode
    #      ProcessOpenModeResult::openMode
    return QIODeviceBase.OpenMode(self.uglySide.call(
        'ritual_get_21ProcessOpenModeResult8openMode',
    ))

  @error.GET
  def _getError(self) -> str:
    """
    Reads Qt's data member 'QString ProcessOpenModeResult::error'.
    """
    #  reads the data member QString ProcessOpenModeResult::error
    return self.uglySide.call('ritual_get_21ProcessOpenModeResult5error')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ok.SET
  def _setOk(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ProcessOpenModeResult::ok'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ok', value, bool)
    #  writes the data member bool ProcessOpenModeResult::ok
    self.uglySide.call('ritual_set_21ProcessOpenModeResult2ok', value)

  @openMode.SET
  def _setOpenMode(self, value: QIODeviceBase.OpenMode) -> None:
    """
    Writes Qt's data member 'QIODevice::OpenMode
    ProcessOpenModeResult::openMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QIODeviceBase.OpenMode):
      raise TypeException('openMode', value, QIODeviceBase.OpenMode)
    #  writes the data member QIODevice::OpenMode
    #      ProcessOpenModeResult::openMode
    self.uglySide.call(
        'ritual_set_21ProcessOpenModeResult8openMode', value.value,
    )

  @error.SET
  def _setError(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ProcessOpenModeResult::error'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('error', value, str)
    #  writes the data member QString ProcessOpenModeResult::error
    self.uglySide.call('ritual_set_21ProcessOpenModeResult5error', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ProcessOpenModeResult:
    """
    Gives a new ProcessOpenModeResult made by Qt's copy constructor: a C++
    ProcessOpenModeResult of its own, which Python owns, holding what this
    one holds.
    """
    return ProcessOpenModeResult(self)

  def __deepcopy__(self, memo: dict) -> ProcessOpenModeResult:
    """As '__copy__': C++ copies a ProcessOpenModeResult whole."""
    return ProcessOpenModeResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ProcessOpenModeResult::ProcessOpenModeResult()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/processopenmoderesult.html#ProcessOpenModeResult
    """
    #  ProcessOpenModeResult::ProcessOpenModeResult()
    self._noteCreation(ProcessOpenModeResult, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21ProcessOpenModeResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ProcessOpenModeResult) -> None:
    """
    Notes what was given, for Qt's
    'ProcessOpenModeResult::ProcessOpenModeResult(const ProcessOpenModeResult
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/processopenmoderesult.html#ProcessOpenModeResult

    Parameters
    ----------

    other : ProcessOpenModeResult
      Passed on as a value: Qt reads the C++ ProcessOpenModeResult, which
      stays Python's own.
    """
    #  ProcessOpenModeResult::ProcessOpenModeResult(const
    #      ProcessOpenModeResult &other)
    self._noteCreation(ProcessOpenModeResult, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21ProcessOpenModeResultC1ERKS_',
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
