"""
QV4::Heap::RegExpObjectOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4regexpobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::RegExpObjectOffsetStruct to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class RegExpObjectOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::RegExpObjectOffsetStruct: a plain Python
  object standing in front of one C++ QV4::Heap::RegExpObjectOffsetStruct.

  C++ hands a QV4::Heap::RegExpObjectOffsetStruct around as a copy, so every
  C++ QV4::Heap::RegExpObjectOffsetStruct behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::RegExpObjectOffsetStruct yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::RegExpObjectOffsetStruct::~RegExpObjectOffsetStruct()':
    the destructor: Python removes its C++
    QV4::Heap::RegExpObjectOffsetStruct by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::RegExpObjectOffsetStruct is created at the first use,
    not by 'QV4::Heap::RegExpObjectOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::RegExpObjectOffsetStruct back gives a copy
    the ritual made for Python, in a new cute
    QV4::Heap::RegExpObjectOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::RegExpObjectOffsetStruct'

  #  Qt's '~QV4::Heap::RegExpObjectOffsetStruct()'. Naming it makes this a
  #  value class: Python owns every C++ QV4::Heap::RegExpObjectOffsetStruct
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap24RegExpObjectOffsetStructD1Ev'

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

  def __copy__(self) -> RegExpObjectOffsetStruct:
    """
    Gives a new QV4::Heap::RegExpObjectOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::RegExpObjectOffsetStruct of its own, which
    Python owns, holding what this one holds.
    """
    return RegExpObjectOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> RegExpObjectOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::RegExpObjectOffsetStruct whole."""
    return RegExpObjectOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::RegExpObjectOffsetStruct::RegExpObjectOffsetStruct()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-regexpobjectoffsetstruct.html
    """
    #  QV4::Heap::RegExpObjectOffsetStruct::RegExpObjectOffsetStruct()
    self._noteCreation(RegExpObjectOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap24RegExpObjectOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegExpObjectOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::RegExpObjectOffsetStruct::RegExpObjectOffsetStruct(const
    QV4::Heap::RegExpObjectOffsetStruct &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-regexpobjectoffsetstruct.html

    Parameters
    ----------

    other : RegExpObjectOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::RegExpObjectOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::RegExpObjectOffsetStruct::RegExpObjectOffsetStruct(const
    #      QV4::Heap::RegExpObjectOffsetStruct &other)
    self._noteCreation(RegExpObjectOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap24RegExpObjectOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::RegExpObjectOffsetStruct'),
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
