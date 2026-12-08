"""
Qt3DAnimation::Animation::ComponentValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::ComponentValue to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class ComponentValue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::ComponentValue: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::ComponentValue.

  C++ hands a Qt3DAnimation::Animation::ComponentValue around as a copy, so
  every C++ Qt3DAnimation::Animation::ComponentValue behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::Animation::ComponentValue yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::ComponentValue that Python can read are
  attributes, 2 in all: 'componentIndex', 'value'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::ComponentValue::~ComponentValue()': the
    destructor: Python removes its C++
    Qt3DAnimation::Animation::ComponentValue by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::ComponentValue is created at the first
    use, not by 'Qt3DAnimation::Animation::ComponentValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::ComponentValue back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::ComponentValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::ComponentValue'

  #  Qt's '~Qt3DAnimation::Animation::ComponentValue()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DAnimation::Animation::ComponentValue behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation9Animation14ComponentValueD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::ComponentValue, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  componentIndex = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @componentIndex.GET
  def _getComponentIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    Qt3DAnimation::Animation::ComponentValue::componentIndex'.
    """
    #  reads the data member qsizetype
    #      Qt3DAnimation::Animation::ComponentValue::componentIndex
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ComponentValue14componentInd'
        'ex',
    )

  @value.GET
  def _getValue(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::Animation::ComponentValue::value'.
    """
    #  reads the data member float
    #      Qt3DAnimation::Animation::ComponentValue::value
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ComponentValue5value',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @componentIndex.SET
  def _setComponentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    Qt3DAnimation::Animation::ComponentValue::componentIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('componentIndex', value, int)
    #  writes the data member qsizetype
    #      Qt3DAnimation::Animation::ComponentValue::componentIndex
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ComponentValue14componentInd'
        'ex',
        value,
    )

  @value.SET
  def _setValue(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::Animation::ComponentValue::value'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('value', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::Animation::ComponentValue::value
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ComponentValue5value', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ComponentValue:
    """
    Gives a new Qt3DAnimation::Animation::ComponentValue made by Qt's copy
    constructor: a C++ Qt3DAnimation::Animation::ComponentValue of its own,
    which Python owns, holding what this one holds.
    """
    return ComponentValue(self)

  def __deepcopy__(self, memo: dict) -> ComponentValue:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::ComponentValue whole."""
    return ComponentValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ComponentValue::ComponentValue()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-componentvalue.html
    """
    #  Qt3DAnimation::Animation::ComponentValue::ComponentValue()
    self._noteCreation(ComponentValue, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation14ComponentValueC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ComponentValue) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ComponentValue::ComponentValue(const
    Qt3DAnimation::Animation::ComponentValue &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-componentvalue.html

    Parameters
    ----------

    other : ComponentValue
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::ComponentValue, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::ComponentValue::ComponentValue(const
    #      Qt3DAnimation::Animation::ComponentValue &other)
    self._noteCreation(ComponentValue, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation14ComponentValueC1ERKS1_',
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


#  Qt's 'QList<Qt3DAnimation::Animation::ComponentValue>': the list of
#  Qt3DAnimation::Animation::ComponentValue, which 'QList[ComponentValue]'
#  gives. It is made here, so that there is one as soon as there can be a
#  Qt3DAnimation::Animation::ComponentValue.
QList.createSpecialization(
    ComponentValue, 'value',
    make='ritual_list_make_Qt3DAnimation__Animation__ComponentValue',
    add='ritual_list_add_Qt3DAnimation__Animation__ComponentValue',
    size='ritual_list_size_Qt3DAnimation__Animation__ComponentValue',
    at='ritual_list_at_Qt3DAnimation__Animation__ComponentValue',
    drop='ritual_list_drop_Qt3DAnimation__Animation__ComponentValue',
)
