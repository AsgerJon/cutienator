"""
Qt3DInput::QKeyboardHandlerData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qkeyboardhandler_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::QKeyboardHandlerData to be private: it declares the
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


class QKeyboardHandlerData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QKeyboardHandlerData: a plain Python
  object standing in front of one C++ Qt3DInput::QKeyboardHandlerData.

  C++ hands a Qt3DInput::QKeyboardHandlerData around as a copy, so every C++
  Qt3DInput::QKeyboardHandlerData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QKeyboardHandlerData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QKeyboardHandlerData that Python can read are attributes, 2 in
  all: 'keyboardDeviceId', 'focus'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QKeyboardHandlerData::~QKeyboardHandlerData()': the
    destructor: Python removes its C++ Qt3DInput::QKeyboardHandlerData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QKeyboardHandlerData is created at the first use, not
    by 'Qt3DInput::QKeyboardHandlerData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QKeyboardHandlerData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QKeyboardHandlerData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QKeyboardHandlerData'

  #  Qt's '~Qt3DInput::QKeyboardHandlerData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QKeyboardHandlerData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput20QKeyboardHandlerDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QKeyboardHandlerData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  keyboardDeviceId = Field()
  focus = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @keyboardDeviceId.GET
  def _getKeyboardDeviceId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QKeyboardHandlerData::keyboardDeviceId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DInput::QKeyboardHandlerData. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DInput::QKeyboardHandlerData::keyboardDeviceId
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput20QKeyboardHandlerData16keyboardDeviceId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @focus.GET
  def _getFocus(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DInput::QKeyboardHandlerData::focus'.
    """
    #  reads the data member bool Qt3DInput::QKeyboardHandlerData::focus
    return self.uglySide.call(
        'ritual_get_9Qt3DInput20QKeyboardHandlerData5focus',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @keyboardDeviceId.SET
  def _setKeyboardDeviceId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QKeyboardHandlerData::keyboardDeviceId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('keyboardDeviceId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DInput::QKeyboardHandlerData::keyboardDeviceId
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QKeyboardHandlerData16keyboardDeviceId',
        self._valueOf(value),
    )

  @focus.SET
  def _setFocus(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DInput::QKeyboardHandlerData::focus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('focus', value, bool)
    #  writes the data member bool Qt3DInput::QKeyboardHandlerData::focus
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QKeyboardHandlerData5focus', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QKeyboardHandlerData:
    """
    Gives a new Qt3DInput::QKeyboardHandlerData made by Qt's copy
    constructor: a C++ Qt3DInput::QKeyboardHandlerData of its own, which
    Python owns, holding what this one holds.
    """
    return QKeyboardHandlerData(self)

  def __deepcopy__(self, memo: dict) -> QKeyboardHandlerData:
    """As '__copy__': C++ copies a Qt3DInput::QKeyboardHandlerData whole."""
    return QKeyboardHandlerData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QKeyboardHandlerData::QKeyboardHandlerData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qkeyboardhandlerdata.html
    """
    #  Qt3DInput::QKeyboardHandlerData::QKeyboardHandlerData()
    self._noteCreation(QKeyboardHandlerData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput20QKeyboardHandlerDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QKeyboardHandlerData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QKeyboardHandlerData::QKeyboardHandlerData(const
    Qt3DInput::QKeyboardHandlerData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qkeyboardhandlerdata.html

    Parameters
    ----------

    other : QKeyboardHandlerData
      Passed on as a value: Qt reads the C++ Qt3DInput::QKeyboardHandlerData,
      which stays Python's own.
    """
    #  Qt3DInput::QKeyboardHandlerData::QKeyboardHandlerData(const
    #      Qt3DInput::QKeyboardHandlerData &other)
    self._noteCreation(QKeyboardHandlerData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput20QKeyboardHandlerDataC1ERKS0_',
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
