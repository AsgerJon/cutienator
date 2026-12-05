"""
QV4::Heap::ReferenceObjectOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4referenceobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::ReferenceObjectOffsetStruct to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ReferenceObjectOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::ReferenceObjectOffsetStruct: a plain
  Python object standing in front of one C++
  QV4::Heap::ReferenceObjectOffsetStruct.

  C++ hands a QV4::Heap::ReferenceObjectOffsetStruct around as a copy, so
  every C++ QV4::Heap::ReferenceObjectOffsetStruct behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::ReferenceObjectOffsetStruct yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QV4::Heap::ReferenceObjectOffsetStruct::~ReferenceObjectOffsetStruct()':
    the destructor: Python removes its C++
    QV4::Heap::ReferenceObjectOffsetStruct by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QV4::Heap::ReferenceObjectOffsetStruct is created at the first
    use, not by 'QV4::Heap::ReferenceObjectOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::ReferenceObjectOffsetStruct back gives a
    copy the ritual made for Python, in a new cute
    QV4::Heap::ReferenceObjectOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ReferenceObjectOffsetStruct'

  #  Qt's '~QV4::Heap::ReferenceObjectOffsetStruct()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QV4::Heap::ReferenceObjectOffsetStruct behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap27ReferenceObjectOffsetStructD1Ev'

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

  def __copy__(self) -> ReferenceObjectOffsetStruct:
    """
    Gives a new QV4::Heap::ReferenceObjectOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::ReferenceObjectOffsetStruct of its own,
    which Python owns, holding what this one holds.
    """
    return ReferenceObjectOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> ReferenceObjectOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::ReferenceObjectOffsetStruct whole."""
    return ReferenceObjectOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ReferenceObjectOffsetStruct::ReferenceObjectOffsetStruct()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobjectoffsetstruct.html
    """
    #  QV4::Heap::ReferenceObjectOffsetStruct::ReferenceObjectOffsetStruct()
    self._noteCreation(ReferenceObjectOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap27ReferenceObjectOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ReferenceObjectOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ReferenceObjectOffsetStruct::ReferenceObjectOffsetStruct(
    const QV4::Heap::ReferenceObjectOffsetStruct &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobjectoffsetstruct.html

    Parameters
    ----------

    other : ReferenceObjectOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::ReferenceObjectOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::ReferenceObjectOffsetStruct::
    #      ReferenceObjectOffsetStruct(const
    #      QV4::Heap::ReferenceObjectOffsetStruct &other)
    self._noteCreation(ReferenceObjectOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap27ReferenceObjectOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::ReferenceObjectOffsetStruct'),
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
