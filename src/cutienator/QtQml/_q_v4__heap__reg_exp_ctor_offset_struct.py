"""
QV4::Heap::RegExpCtorOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4regexpobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::RegExpCtorOffsetStruct to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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


class RegExpCtorOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::RegExpCtorOffsetStruct: a plain Python
  object standing in front of one C++ QV4::Heap::RegExpCtorOffsetStruct.

  C++ hands a QV4::Heap::RegExpCtorOffsetStruct around as a copy, so every
  C++ QV4::Heap::RegExpCtorOffsetStruct behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::RegExpCtorOffsetStruct yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::RegExpCtorOffsetStruct that Python can read are attributes, 2 in
  all: 'lastMatchStart', 'lastMatchEnd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::RegExpCtorOffsetStruct::~RegExpCtorOffsetStruct()': the
    destructor: Python removes its C++ QV4::Heap::RegExpCtorOffsetStruct by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::RegExpCtorOffsetStruct is created at the first use,
    not by 'QV4::Heap::RegExpCtorOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::RegExpCtorOffsetStruct back gives a copy
    the ritual made for Python, in a new cute
    QV4::Heap::RegExpCtorOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::RegExpCtorOffsetStruct'

  #  Qt's '~QV4::Heap::RegExpCtorOffsetStruct()'. Naming it makes this a
  #  value class: Python owns every C++ QV4::Heap::RegExpCtorOffsetStruct
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap22RegExpCtorOffsetStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::RegExpCtorOffsetStruct, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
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
    Reads Qt's data member 'int
    QV4::Heap::RegExpCtorOffsetStruct::lastMatchStart'.
    """
    #  reads the data member int
    #      QV4::Heap::RegExpCtorOffsetStruct::lastMatchStart
    return self._callAs(
        'QV4::Heap::RegExpCtorOffsetStruct',
        'ritual_get_3QV44Heap22RegExpCtorOffsetStruct14lastMatchStart',
    )

  @lastMatchEnd.GET
  def _getLastMatchEnd(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::Heap::RegExpCtorOffsetStruct::lastMatchEnd'.
    """
    #  reads the data member int
    #      QV4::Heap::RegExpCtorOffsetStruct::lastMatchEnd
    return self._callAs(
        'QV4::Heap::RegExpCtorOffsetStruct',
        'ritual_get_3QV44Heap22RegExpCtorOffsetStruct12lastMatchEnd',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastMatchStart.SET
  def _setLastMatchStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::Heap::RegExpCtorOffsetStruct::lastMatchStart'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastMatchStart', value, int)
    #  writes the data member int
    #      QV4::Heap::RegExpCtorOffsetStruct::lastMatchStart
    self._callAs(
        'QV4::Heap::RegExpCtorOffsetStruct',
        'ritual_set_3QV44Heap22RegExpCtorOffsetStruct14lastMatchStart',
        value,
    )

  @lastMatchEnd.SET
  def _setLastMatchEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::Heap::RegExpCtorOffsetStruct::lastMatchEnd'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastMatchEnd', value, int)
    #  writes the data member int
    #      QV4::Heap::RegExpCtorOffsetStruct::lastMatchEnd
    self._callAs(
        'QV4::Heap::RegExpCtorOffsetStruct',
        'ritual_set_3QV44Heap22RegExpCtorOffsetStruct12lastMatchEnd',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegExpCtorOffsetStruct:
    """
    Gives a new QV4::Heap::RegExpCtorOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::RegExpCtorOffsetStruct of its own, which
    Python owns, holding what this one holds.
    """
    return RegExpCtorOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> RegExpCtorOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::RegExpCtorOffsetStruct whole."""
    return RegExpCtorOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::RegExpCtorOffsetStruct::RegExpCtorOffsetStruct()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-regexpctoroffsetstruct.html
    """
    #  QV4::Heap::RegExpCtorOffsetStruct::RegExpCtorOffsetStruct()
    self._noteCreation(RegExpCtorOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap22RegExpCtorOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegExpCtorOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::RegExpCtorOffsetStruct::RegExpCtorOffsetStruct(const
    QV4::Heap::RegExpCtorOffsetStruct &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-regexpctoroffsetstruct.html

    Parameters
    ----------

    other : RegExpCtorOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::RegExpCtorOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::RegExpCtorOffsetStruct::RegExpCtorOffsetStruct(const
    #      QV4::Heap::RegExpCtorOffsetStruct &other)
    self._noteCreation(RegExpCtorOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap22RegExpCtorOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::RegExpCtorOffsetStruct'),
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
