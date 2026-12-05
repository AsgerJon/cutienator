"""
QV4::Heap::RegExpCtorData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4regexpobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::RegExpCtorData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class RegExpCtorData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::RegExpCtorData: a plain Python object
  standing in front of one C++ QV4::Heap::RegExpCtorData.

  C++ hands a QV4::Heap::RegExpCtorData around as a copy, so every C++
  QV4::Heap::RegExpCtorData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::RegExpCtorData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::RegExpCtorData that Python can read are attributes, 2 in all:
  'lastMatchStart', 'lastMatchEnd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::RegExpCtorData::~RegExpCtorData()': the destructor:
    Python removes its C++ QV4::Heap::RegExpCtorData by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::RegExpCtorData is created at the first use, not by
    'QV4::Heap::RegExpCtorData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::RegExpCtorData back gives a copy the
    ritual made for Python, in a new cute QV4::Heap::RegExpCtorData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::RegExpCtorData'

  #  Qt's '~QV4::Heap::RegExpCtorData()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::Heap::RegExpCtorData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap14RegExpCtorDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::RegExpCtorData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  lastMatchStart = Field()
  lastMatchEnd = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastMatchStart.GET
  def _getLastMatchStart(self) -> int:
    """
    Reads Qt's data member 'int QV4::Heap::RegExpCtorData::lastMatchStart'.
    """
    #  reads the data member int QV4::Heap::RegExpCtorData::lastMatchStart
    return self._callAs(
        'QV4::Heap::RegExpCtorData',
        'ritual_get_3QV44Heap14RegExpCtorData14lastMatchStart',
    )

  @lastMatchEnd.GET
  def _getLastMatchEnd(self) -> int:
    """
    Reads Qt's data member 'int QV4::Heap::RegExpCtorData::lastMatchEnd'.
    """
    #  reads the data member int QV4::Heap::RegExpCtorData::lastMatchEnd
    return self._callAs(
        'QV4::Heap::RegExpCtorData',
        'ritual_get_3QV44Heap14RegExpCtorData12lastMatchEnd',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastMatchStart.SET
  def _setLastMatchStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Heap::RegExpCtorData::lastMatchStart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastMatchStart', value, int)
    #  writes the data member int QV4::Heap::RegExpCtorData::lastMatchStart
    self._callAs(
        'QV4::Heap::RegExpCtorData',
        'ritual_set_3QV44Heap14RegExpCtorData14lastMatchStart',
        value,
    )

  @lastMatchEnd.SET
  def _setLastMatchEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Heap::RegExpCtorData::lastMatchEnd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastMatchEnd', value, int)
    #  writes the data member int QV4::Heap::RegExpCtorData::lastMatchEnd
    self._callAs(
        'QV4::Heap::RegExpCtorData',
        'ritual_set_3QV44Heap14RegExpCtorData12lastMatchEnd',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegExpCtorData:
    """
    Gives a new QV4::Heap::RegExpCtorData made by Qt's copy constructor: a
    C++ QV4::Heap::RegExpCtorData of its own, which Python owns, holding what
    this one holds.
    """
    return RegExpCtorData(self)

  def __deepcopy__(self, memo: dict) -> RegExpCtorData:
    """As '__copy__': C++ copies a QV4::Heap::RegExpCtorData whole."""
    return RegExpCtorData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::RegExpCtorData::RegExpCtorData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-regexpctordata.html#RegExpCtorData
    """
    #  QV4::Heap::RegExpCtorData::RegExpCtorData()
    self._noteCreation(RegExpCtorData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap14RegExpCtorDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegExpCtorData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::RegExpCtorData::RegExpCtorData(const
    QV4::Heap::RegExpCtorData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-regexpctordata.html#RegExpCtorData

    Parameters
    ----------

    other : RegExpCtorData
      Passed on as a value: Qt reads the C++ QV4::Heap::RegExpCtorData, which
      stays Python's own.
    """
    #  QV4::Heap::RegExpCtorData::RegExpCtorData(const
    #      QV4::Heap::RegExpCtorData &other)
    self._noteCreation(RegExpCtorData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap14RegExpCtorDataC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::RegExpCtorData'),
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
