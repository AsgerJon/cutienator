"""
QV4::Heap::ResolveWrapperOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4promiseobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::ResolveWrapperOffsetStruct to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ResolveWrapperOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::ResolveWrapperOffsetStruct: a plain Python
  object standing in front of one C++ QV4::Heap::ResolveWrapperOffsetStruct.

  C++ hands a QV4::Heap::ResolveWrapperOffsetStruct around as a copy, so
  every C++ QV4::Heap::ResolveWrapperOffsetStruct behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::ResolveWrapperOffsetStruct yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QV4::Heap::ResolveWrapperOffsetStruct::~ResolveWrapperOffsetStruct()':
    the destructor: Python removes its C++
    QV4::Heap::ResolveWrapperOffsetStruct by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::ResolveWrapperOffsetStruct is created at the first
    use, not by 'QV4::Heap::ResolveWrapperOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::ResolveWrapperOffsetStruct back gives a
    copy the ritual made for Python, in a new cute
    QV4::Heap::ResolveWrapperOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ResolveWrapperOffsetStruct'

  #  Qt's '~QV4::Heap::ResolveWrapperOffsetStruct()'. Naming it makes this a
  #  value class: Python owns every C++ QV4::Heap::ResolveWrapperOffsetStruct
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap26ResolveWrapperOffsetStructD1Ev'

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

  def __copy__(self) -> ResolveWrapperOffsetStruct:
    """
    Gives a new QV4::Heap::ResolveWrapperOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::ResolveWrapperOffsetStruct of its own,
    which Python owns, holding what this one holds.
    """
    return ResolveWrapperOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> ResolveWrapperOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::ResolveWrapperOffsetStruct whole."""
    return ResolveWrapperOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ResolveWrapperOffsetStruct::ResolveWrapperOffsetStruct()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-resolvewrapperoffsetstruct.html
    """
    #  QV4::Heap::ResolveWrapperOffsetStruct::ResolveWrapperOffsetStruct()
    self._noteCreation(ResolveWrapperOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap26ResolveWrapperOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ResolveWrapperOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ResolveWrapperOffsetStruct::ResolveWrapperOffsetStruct(const
    QV4::Heap::ResolveWrapperOffsetStruct &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-resolvewrapperoffsetstruct.html

    Parameters
    ----------

    other : ResolveWrapperOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::ResolveWrapperOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::ResolveWrapperOffsetStruct::ResolveWrapperOffsetStruct(
    #      const QV4::Heap::ResolveWrapperOffsetStruct &other)
    self._noteCreation(ResolveWrapperOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap26ResolveWrapperOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::ResolveWrapperOffsetStruct'),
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
