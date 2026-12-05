"""
QV4::Heap::DynamicFunctionObjectOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::DynamicFunctionObjectOffsetStruct to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class DynamicFunctionObjectOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::DynamicFunctionObjectOffsetStruct: a plain
  Python object standing in front of one C++
  QV4::Heap::DynamicFunctionObjectOffsetStruct.

  C++ hands a QV4::Heap::DynamicFunctionObjectOffsetStruct around as a copy,
  so every C++ QV4::Heap::DynamicFunctionObjectOffsetStruct behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::DynamicFunctionObjectOffsetStruct yet. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QV4::Heap::DynamicFunctionObjectOffsetStruct that Python can read are
  attributes, 1 in all: 'jsCall'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::DynamicFunctionObjectOffsetStruct::
    ~DynamicFunctionObjectOffsetStruct()': the destructor: Python removes its
    C++ QV4::Heap::DynamicFunctionObjectOffsetStruct by it, and has no other
    use for it.
  - Qt's 'writes the data member VTable::Call
    QV4::Heap::DynamicFunctionObjectOffsetStruct::jsCall': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QV4::Heap::DynamicFunctionObjectOffsetStruct is created at the
    first use, not by 'QV4::Heap::DynamicFunctionObjectOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::DynamicFunctionObjectOffsetStruct back
    gives a copy the ritual made for Python, in a new cute
    QV4::Heap::DynamicFunctionObjectOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::DynamicFunctionObjectOffsetStruct'

  #  Qt's '~QV4::Heap::DynamicFunctionObjectOffsetStruct()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QV4::Heap::DynamicFunctionObjectOffsetStruct behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN3QV44Heap33DynamicFunctionObjectOffsetStructD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::DynamicFunctionObjectOffsetStruct,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  jsCall = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @jsCall.GET
  def _getJsCall(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::Call
    QV4::Heap::DynamicFunctionObjectOffsetStruct::jsCall'.
    """
    #  reads the data member VTable::Call
    #      QV4::Heap::DynamicFunctionObjectOffsetStruct::jsCall
    return self._callAs(
        'QV4::Heap::DynamicFunctionObjectOffsetStruct',
        'ritual_get_3QV44Heap33DynamicFunctionObjectOffsetStruct6jsCall',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DynamicFunctionObjectOffsetStruct:
    """
    Gives a new QV4::Heap::DynamicFunctionObjectOffsetStruct made by Qt's
    copy constructor: a C++ QV4::Heap::DynamicFunctionObjectOffsetStruct of
    its own, which Python owns, holding what this one holds.
    """
    return DynamicFunctionObjectOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> DynamicFunctionObjectOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::DynamicFunctionObjectOffsetStruct whole."""
    return DynamicFunctionObjectOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::DynamicFunctionObjectOffsetStruct::
    DynamicFunctionObjectOffsetStruct()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-dynamicfunctionobjectoffsetstruct.html
    """
    #  QV4::Heap::DynamicFunctionObjectOffsetStruct::
    #      DynamicFunctionObjectOffsetStruct()
    self._noteCreation(
        DynamicFunctionObjectOffsetStruct, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV44Heap33DynamicFunctionObjectOffsetStructC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: DynamicFunctionObjectOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::DynamicFunctionObjectOffsetStruct::
    DynamicFunctionObjectOffsetStruct(const
    QV4::Heap::DynamicFunctionObjectOffsetStruct &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-dynamicfunctionobjectoffsetstruct.html

    Parameters
    ----------

    other : DynamicFunctionObjectOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::DynamicFunctionObjectOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::DynamicFunctionObjectOffsetStruct::
    #      DynamicFunctionObjectOffsetStruct(const
    #      QV4::Heap::DynamicFunctionObjectOffsetStruct &other)
    self._noteCreation(
        DynamicFunctionObjectOffsetStruct, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV44Heap33DynamicFunctionObjectOffsetStructC1ERKS1_',
            self._valueOf(other,
            'QV4::Heap::DynamicFunctionObjectOffsetStruct'),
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
