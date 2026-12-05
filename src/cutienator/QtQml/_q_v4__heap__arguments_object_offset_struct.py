"""
QV4::Heap::ArgumentsObjectOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4argumentsobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::ArgumentsObjectOffsetStruct to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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


class ArgumentsObjectOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::ArgumentsObjectOffsetStruct: a plain
  Python object standing in front of one C++
  QV4::Heap::ArgumentsObjectOffsetStruct.

  C++ hands a QV4::Heap::ArgumentsObjectOffsetStruct around as a copy, so
  every C++ QV4::Heap::ArgumentsObjectOffsetStruct behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::ArgumentsObjectOffsetStruct yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::ArgumentsObjectOffsetStruct that Python can read are attributes,
  3 in all: 'fullyCreated', 'argCount', 'mapped'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QV4::Heap::ArgumentsObjectOffsetStruct::~ArgumentsObjectOffsetStruct()':
    the destructor: Python removes its C++
    QV4::Heap::ArgumentsObjectOffsetStruct by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QV4::Heap::ArgumentsObjectOffsetStruct is created at the first
    use, not by 'QV4::Heap::ArgumentsObjectOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::ArgumentsObjectOffsetStruct back gives a
    copy the ritual made for Python, in a new cute
    QV4::Heap::ArgumentsObjectOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ArgumentsObjectOffsetStruct'

  #  Qt's '~QV4::Heap::ArgumentsObjectOffsetStruct()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QV4::Heap::ArgumentsObjectOffsetStruct behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap27ArgumentsObjectOffsetStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::ArgumentsObjectOffsetStruct, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  fullyCreated = Field()
  argCount = Field()
  mapped = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fullyCreated.GET
  def _getFullyCreated(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Heap::ArgumentsObjectOffsetStruct::fullyCreated'.
    """
    #  reads the data member bool
    #      QV4::Heap::ArgumentsObjectOffsetStruct::fullyCreated
    return self._callAs(
        'QV4::Heap::ArgumentsObjectOffsetStruct',
        'ritual_get_3QV44Heap27ArgumentsObjectOffsetStruct12fullyCreated',
    )

  @argCount.GET
  def _getArgCount(self) -> int:
    """
    Reads Qt's data member 'uint
    QV4::Heap::ArgumentsObjectOffsetStruct::argCount'.
    """
    #  reads the data member uint
    #      QV4::Heap::ArgumentsObjectOffsetStruct::argCount
    return self._callAs(
        'QV4::Heap::ArgumentsObjectOffsetStruct',
        'ritual_get_3QV44Heap27ArgumentsObjectOffsetStruct8argCount',
    )

  @mapped.GET
  def _getMapped(self) -> int:
    """
    Reads Qt's data member 'quint64
    QV4::Heap::ArgumentsObjectOffsetStruct::mapped'.
    """
    #  reads the data member quint64
    #      QV4::Heap::ArgumentsObjectOffsetStruct::mapped
    return self._callAs(
        'QV4::Heap::ArgumentsObjectOffsetStruct',
        'ritual_get_3QV44Heap27ArgumentsObjectOffsetStruct6mapped',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fullyCreated.SET
  def _setFullyCreated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Heap::ArgumentsObjectOffsetStruct::fullyCreated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fullyCreated', value, bool)
    #  writes the data member bool
    #      QV4::Heap::ArgumentsObjectOffsetStruct::fullyCreated
    self._callAs(
        'QV4::Heap::ArgumentsObjectOffsetStruct',
        'ritual_set_3QV44Heap27ArgumentsObjectOffsetStruct12fullyCreated',
        value,
    )

  @argCount.SET
  def _setArgCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QV4::Heap::ArgumentsObjectOffsetStruct::argCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('argCount', value, int)
    #  writes the data member uint
    #      QV4::Heap::ArgumentsObjectOffsetStruct::argCount
    self._callAs(
        'QV4::Heap::ArgumentsObjectOffsetStruct',
        'ritual_set_3QV44Heap27ArgumentsObjectOffsetStruct8argCount',
        value,
    )

  @mapped.SET
  def _setMapped(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64
    QV4::Heap::ArgumentsObjectOffsetStruct::mapped'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mapped', value, int)
    #  writes the data member quint64
    #      QV4::Heap::ArgumentsObjectOffsetStruct::mapped
    self._callAs(
        'QV4::Heap::ArgumentsObjectOffsetStruct',
        'ritual_set_3QV44Heap27ArgumentsObjectOffsetStruct6mapped',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ArgumentsObjectOffsetStruct:
    """
    Gives a new QV4::Heap::ArgumentsObjectOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::ArgumentsObjectOffsetStruct of its own,
    which Python owns, holding what this one holds.
    """
    return ArgumentsObjectOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> ArgumentsObjectOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::ArgumentsObjectOffsetStruct whole."""
    return ArgumentsObjectOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ArgumentsObjectOffsetStruct::ArgumentsObjectOffsetStruct()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-argumentsobjectoffsetstruct.html
    """
    #  QV4::Heap::ArgumentsObjectOffsetStruct::ArgumentsObjectOffsetStruct()
    self._noteCreation(ArgumentsObjectOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap27ArgumentsObjectOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ArgumentsObjectOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ArgumentsObjectOffsetStruct::ArgumentsObjectOffsetStruct(
    const QV4::Heap::ArgumentsObjectOffsetStruct &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-argumentsobjectoffsetstruct.html

    Parameters
    ----------

    other : ArgumentsObjectOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::ArgumentsObjectOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::ArgumentsObjectOffsetStruct::
    #      ArgumentsObjectOffsetStruct(const
    #      QV4::Heap::ArgumentsObjectOffsetStruct &other)
    self._noteCreation(ArgumentsObjectOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap27ArgumentsObjectOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::ArgumentsObjectOffsetStruct'),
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
