"""
QV4::Heap::GeneratorObjectData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4generatorobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::GeneratorObjectData to be private: it declares the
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
from . import QV4


class GeneratorObjectData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::GeneratorObjectData: a plain Python object
  standing in front of one C++ QV4::Heap::GeneratorObjectData.

  C++ hands a QV4::Heap::GeneratorObjectData around as a copy, so every C++
  QV4::Heap::GeneratorObjectData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::GeneratorObjectData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::GeneratorObjectData that Python can read are attributes, 2 in
  all: 'state', 'cppFrame'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::GeneratorObjectData::~GeneratorObjectData()': the
    destructor: Python removes its C++ QV4::Heap::GeneratorObjectData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::GeneratorObjectData is created at the first use, not
    by 'QV4::Heap::GeneratorObjectData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::GeneratorObjectData back gives a copy the
    ritual made for Python, in a new cute QV4::Heap::GeneratorObjectData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::GeneratorObjectData'

  #  Qt's '~QV4::Heap::GeneratorObjectData()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Heap::GeneratorObjectData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap19GeneratorObjectDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::GeneratorObjectData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  state = Field()
  cppFrame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> QV4.GeneratorState:
    """
    Reads Qt's data member 'QV4::GeneratorState
    QV4::Heap::GeneratorObjectData::state'.
    """
    #  reads the data member GeneratorState
    #      QV4::Heap::GeneratorObjectData::state
    return QV4.GeneratorState(self._callAs(
        'QV4::Heap::GeneratorObjectData',
        'ritual_get_3QV44Heap19GeneratorObjectData5state',
    ))

  @cppFrame.GET
  def _getCppFrame(self) -> QV4.JSTypesStackFrame:
    """
    Reads Qt's data member 'QV4::JSTypesStackFrame
    QV4::Heap::GeneratorObjectData::cppFrame' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Heap::GeneratorObjectData. It keeps this object alive while it is
    held.
    """
    #  reads the data member JSTypesStackFrame
    #      QV4::Heap::GeneratorObjectData::cppFrame
    address = self._callAs(
        'QV4::Heap::GeneratorObjectData',
        'ritual_get_3QV44Heap19GeneratorObjectData8cppFrame',
    )
    return QV4.JSTypesStackFrame._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: QV4.GeneratorState) -> None:
    """
    Writes Qt's data member 'QV4::GeneratorState
    QV4::Heap::GeneratorObjectData::state'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.GeneratorState):
      raise TypeException('state', value, QV4.GeneratorState)
    #  writes the data member GeneratorState
    #      QV4::Heap::GeneratorObjectData::state
    self._callAs(
        'QV4::Heap::GeneratorObjectData',
        'ritual_set_3QV44Heap19GeneratorObjectData5state',
        value.value,
    )

  @cppFrame.SET
  def _setCppFrame(self, value: QV4.JSTypesStackFrame) -> None:
    """
    Writes Qt's data member 'QV4::JSTypesStackFrame
    QV4::Heap::GeneratorObjectData::cppFrame'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.JSTypesStackFrame):
      raise TypeException('cppFrame', value, QV4.JSTypesStackFrame)
    #  writes the data member JSTypesStackFrame
    #      QV4::Heap::GeneratorObjectData::cppFrame
    self._callAs(
        'QV4::Heap::GeneratorObjectData',
        'ritual_set_3QV44Heap19GeneratorObjectData8cppFrame',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GeneratorObjectData:
    """
    Gives a new QV4::Heap::GeneratorObjectData made by Qt's copy constructor:
    a C++ QV4::Heap::GeneratorObjectData of its own, which Python owns,
    holding what this one holds.
    """
    return GeneratorObjectData(self)

  def __deepcopy__(self, memo: dict) -> GeneratorObjectData:
    """As '__copy__': C++ copies a QV4::Heap::GeneratorObjectData whole."""
    return GeneratorObjectData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::GeneratorObjectData::GeneratorObjectData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-generatorobjectdata.html
    """
    #  QV4::Heap::GeneratorObjectData::GeneratorObjectData()
    self._noteCreation(GeneratorObjectData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap19GeneratorObjectDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GeneratorObjectData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::GeneratorObjectData::GeneratorObjectData(const
    QV4::Heap::GeneratorObjectData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-generatorobjectdata.html

    Parameters
    ----------

    other : GeneratorObjectData
      Passed on as a value: Qt reads the C++ QV4::Heap::GeneratorObjectData,
      which stays Python's own.
    """
    #  QV4::Heap::GeneratorObjectData::GeneratorObjectData(const
    #      QV4::Heap::GeneratorObjectData &other)
    self._noteCreation(GeneratorObjectData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap19GeneratorObjectDataC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::GeneratorObjectData'),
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
