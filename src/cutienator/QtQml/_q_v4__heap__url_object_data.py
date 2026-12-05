"""
QV4::Heap::UrlObjectData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4urlobject_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::UrlObjectData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class UrlObjectData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::UrlObjectData: a plain Python object
  standing in front of one C++ QV4::Heap::UrlObjectData.

  C++ hands a QV4::Heap::UrlObjectData around as a copy, so every C++
  QV4::Heap::UrlObjectData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::UrlObjectData yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::UrlObjectData::~UrlObjectData()': the destructor: Python
    removes its C++ QV4::Heap::UrlObjectData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QV4::Heap::UrlObjectData is created at the first use, not by
    'QV4::Heap::UrlObjectData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::UrlObjectData back gives a copy the ritual
    made for Python, in a new cute QV4::Heap::UrlObjectData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::UrlObjectData'

  #  Qt's '~QV4::Heap::UrlObjectData()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::Heap::UrlObjectData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap13UrlObjectDataD1Ev'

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

  def __copy__(self) -> UrlObjectData:
    """
    Gives a new QV4::Heap::UrlObjectData made by Qt's copy constructor: a C++
    QV4::Heap::UrlObjectData of its own, which Python owns, holding what this
    one holds.
    """
    return UrlObjectData(self)

  def __deepcopy__(self, memo: dict) -> UrlObjectData:
    """As '__copy__': C++ copies a QV4::Heap::UrlObjectData whole."""
    return UrlObjectData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::UrlObjectData::UrlObjectData()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-urlobjectdata.html#UrlObjectData
    """
    #  QV4::Heap::UrlObjectData::UrlObjectData()
    self._noteCreation(UrlObjectData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap13UrlObjectDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: UrlObjectData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::UrlObjectData::UrlObjectData(const QV4::Heap::UrlObjectData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-urlobjectdata.html#UrlObjectData

    Parameters
    ----------

    other : UrlObjectData
      Passed on as a value: Qt reads the C++ QV4::Heap::UrlObjectData, which
      stays Python's own.
    """
    #  QV4::Heap::UrlObjectData::UrlObjectData(const QV4::Heap::UrlObjectData
    #      &other)
    self._noteCreation(UrlObjectData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap13UrlObjectDataC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::UrlObjectData'),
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
