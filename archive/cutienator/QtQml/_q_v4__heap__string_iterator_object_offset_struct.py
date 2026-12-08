"""
QV4::Heap::StringIteratorObjectOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4stringiterator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::StringIteratorObjectOffsetStruct to be private: it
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


class StringIteratorObjectOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::StringIteratorObjectOffsetStruct: a plain
  Python object standing in front of one C++
  QV4::Heap::StringIteratorObjectOffsetStruct.

  C++ hands a QV4::Heap::StringIteratorObjectOffsetStruct around as a copy,
  so every C++ QV4::Heap::StringIteratorObjectOffsetStruct behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::StringIteratorObjectOffsetStruct yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::StringIteratorObjectOffsetStruct that Python can read are
  attributes, 1 in all: 'nextIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::StringIteratorObjectOffsetStruct::
    ~StringIteratorObjectOffsetStruct()': the destructor: Python removes its
    C++ QV4::Heap::StringIteratorObjectOffsetStruct by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::StringIteratorObjectOffsetStruct is created at the
    first use, not by 'QV4::Heap::StringIteratorObjectOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::StringIteratorObjectOffsetStruct back
    gives a copy the ritual made for Python, in a new cute
    QV4::Heap::StringIteratorObjectOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::StringIteratorObjectOffsetStruct'

  #  Qt's '~QV4::Heap::StringIteratorObjectOffsetStruct()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QV4::Heap::StringIteratorObjectOffsetStruct behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN3QV44Heap32StringIteratorObjectOffsetStructD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::StringIteratorObjectOffsetStruct,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  nextIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nextIndex.GET
  def _getNextIndex(self) -> int:
    """
    Reads Qt's data member 'quint32
    QV4::Heap::StringIteratorObjectOffsetStruct::nextIndex'.
    """
    #  reads the data member quint32
    #      QV4::Heap::StringIteratorObjectOffsetStruct::nextIndex
    return self._callAs(
        'QV4::Heap::StringIteratorObjectOffsetStruct',
        'ritual_get_3QV44Heap32StringIteratorObjectOffsetStruct9nextIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nextIndex.SET
  def _setNextIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QV4::Heap::StringIteratorObjectOffsetStruct::nextIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nextIndex', value, int)
    #  writes the data member quint32
    #      QV4::Heap::StringIteratorObjectOffsetStruct::nextIndex
    self._callAs(
        'QV4::Heap::StringIteratorObjectOffsetStruct',
        'ritual_set_3QV44Heap32StringIteratorObjectOffsetStruct9nextIndex',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> StringIteratorObjectOffsetStruct:
    """
    Gives a new QV4::Heap::StringIteratorObjectOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::StringIteratorObjectOffsetStruct of its
    own, which Python owns, holding what this one holds.
    """
    return StringIteratorObjectOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> StringIteratorObjectOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::StringIteratorObjectOffsetStruct whole."""
    return StringIteratorObjectOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::StringIteratorObjectOffsetStruct::
    StringIteratorObjectOffsetStruct()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-stringiteratorobjectoffsetstruct.html
    """
    #  QV4::Heap::StringIteratorObjectOffsetStruct::
    #      StringIteratorObjectOffsetStruct()
    self._noteCreation(
        StringIteratorObjectOffsetStruct, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV44Heap32StringIteratorObjectOffsetStructC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: StringIteratorObjectOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::StringIteratorObjectOffsetStruct::
    StringIteratorObjectOffsetStruct(const
    QV4::Heap::StringIteratorObjectOffsetStruct &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-stringiteratorobjectoffsetstruct.html

    Parameters
    ----------

    other : StringIteratorObjectOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::StringIteratorObjectOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::StringIteratorObjectOffsetStruct::
    #      StringIteratorObjectOffsetStruct(const
    #      QV4::Heap::StringIteratorObjectOffsetStruct &other)
    self._noteCreation(
        StringIteratorObjectOffsetStruct, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV44Heap32StringIteratorObjectOffsetStructC1ERKS1_',
            self._valueOf(other,
            'QV4::Heap::StringIteratorObjectOffsetStruct'),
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
