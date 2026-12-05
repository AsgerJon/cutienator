"""
QV4::Heap::GeneratorObjectOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4generatorobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::GeneratorObjectOffsetStruct to be private: it declares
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
from . import QV4


class GeneratorObjectOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::GeneratorObjectOffsetStruct: a plain
  Python object standing in front of one C++
  QV4::Heap::GeneratorObjectOffsetStruct.

  C++ hands a QV4::Heap::GeneratorObjectOffsetStruct around as a copy, so
  every C++ QV4::Heap::GeneratorObjectOffsetStruct behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::GeneratorObjectOffsetStruct yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::GeneratorObjectOffsetStruct that Python can read are attributes,
  2 in all: 'state', 'cppFrame'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QV4::Heap::GeneratorObjectOffsetStruct::~GeneratorObjectOffsetStruct()':
    the destructor: Python removes its C++
    QV4::Heap::GeneratorObjectOffsetStruct by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QV4::Heap::GeneratorObjectOffsetStruct is created at the first
    use, not by 'QV4::Heap::GeneratorObjectOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::GeneratorObjectOffsetStruct back gives a
    copy the ritual made for Python, in a new cute
    QV4::Heap::GeneratorObjectOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::GeneratorObjectOffsetStruct'

  #  Qt's '~QV4::Heap::GeneratorObjectOffsetStruct()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QV4::Heap::GeneratorObjectOffsetStruct behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap27GeneratorObjectOffsetStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::GeneratorObjectOffsetStruct, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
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
    QV4::Heap::GeneratorObjectOffsetStruct::state'.
    """
    #  reads the data member GeneratorState
    #      QV4::Heap::GeneratorObjectOffsetStruct::state
    return QV4.GeneratorState(self._callAs(
        'QV4::Heap::GeneratorObjectOffsetStruct',
        'ritual_get_3QV44Heap27GeneratorObjectOffsetStruct5state',
    ))

  @cppFrame.GET
  def _getCppFrame(self) -> QV4.JSTypesStackFrame:
    """
    Reads Qt's data member 'QV4::JSTypesStackFrame
    QV4::Heap::GeneratorObjectOffsetStruct::cppFrame' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::Heap::GeneratorObjectOffsetStruct. It keeps this object alive while
    it is held.
    """
    #  reads the data member JSTypesStackFrame
    #      QV4::Heap::GeneratorObjectOffsetStruct::cppFrame
    address = self._callAs(
        'QV4::Heap::GeneratorObjectOffsetStruct',
        'ritual_get_3QV44Heap27GeneratorObjectOffsetStruct8cppFrame',
    )
    return QV4.JSTypesStackFrame._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: QV4.GeneratorState) -> None:
    """
    Writes Qt's data member 'QV4::GeneratorState
    QV4::Heap::GeneratorObjectOffsetStruct::state'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.GeneratorState):
      raise TypeException('state', value, QV4.GeneratorState)
    #  writes the data member GeneratorState
    #      QV4::Heap::GeneratorObjectOffsetStruct::state
    self._callAs(
        'QV4::Heap::GeneratorObjectOffsetStruct',
        'ritual_set_3QV44Heap27GeneratorObjectOffsetStruct5state',
        value.value,
    )

  @cppFrame.SET
  def _setCppFrame(self, value: QV4.JSTypesStackFrame) -> None:
    """
    Writes Qt's data member 'QV4::JSTypesStackFrame
    QV4::Heap::GeneratorObjectOffsetStruct::cppFrame'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.JSTypesStackFrame):
      raise TypeException('cppFrame', value, QV4.JSTypesStackFrame)
    #  writes the data member JSTypesStackFrame
    #      QV4::Heap::GeneratorObjectOffsetStruct::cppFrame
    self._callAs(
        'QV4::Heap::GeneratorObjectOffsetStruct',
        'ritual_set_3QV44Heap27GeneratorObjectOffsetStruct8cppFrame',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GeneratorObjectOffsetStruct:
    """
    Gives a new QV4::Heap::GeneratorObjectOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::GeneratorObjectOffsetStruct of its own,
    which Python owns, holding what this one holds.
    """
    return GeneratorObjectOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> GeneratorObjectOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::GeneratorObjectOffsetStruct whole."""
    return GeneratorObjectOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::GeneratorObjectOffsetStruct::GeneratorObjectOffsetStruct()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-generatorobjectoffsetstruct.html
    """
    #  QV4::Heap::GeneratorObjectOffsetStruct::GeneratorObjectOffsetStruct()
    self._noteCreation(GeneratorObjectOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap27GeneratorObjectOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GeneratorObjectOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::GeneratorObjectOffsetStruct::GeneratorObjectOffsetStruct(
    const QV4::Heap::GeneratorObjectOffsetStruct &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-generatorobjectoffsetstruct.html

    Parameters
    ----------

    other : GeneratorObjectOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::GeneratorObjectOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::GeneratorObjectOffsetStruct::
    #      GeneratorObjectOffsetStruct(const
    #      QV4::Heap::GeneratorObjectOffsetStruct &other)
    self._noteCreation(GeneratorObjectOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap27GeneratorObjectOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::GeneratorObjectOffsetStruct'),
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
