"""
QV4::Heap::ArrayIteratorObjectOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4arrayiterator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::ArrayIteratorObjectOffsetStruct to be private: it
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
from . import QV4


class ArrayIteratorObjectOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::ArrayIteratorObjectOffsetStruct: a plain
  Python object standing in front of one C++
  QV4::Heap::ArrayIteratorObjectOffsetStruct.

  C++ hands a QV4::Heap::ArrayIteratorObjectOffsetStruct around as a copy, so
  every C++ QV4::Heap::ArrayIteratorObjectOffsetStruct behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::ArrayIteratorObjectOffsetStruct yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::ArrayIteratorObjectOffsetStruct that Python can read are
  attributes, 2 in all: 'iterationKind', 'nextIndex'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::ArrayIteratorObjectOffsetStruct::
    ~ArrayIteratorObjectOffsetStruct()': the destructor: Python removes its
    C++ QV4::Heap::ArrayIteratorObjectOffsetStruct by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::ArrayIteratorObjectOffsetStruct is created at the
    first use, not by 'QV4::Heap::ArrayIteratorObjectOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::ArrayIteratorObjectOffsetStruct back gives
    a copy the ritual made for Python, in a new cute
    QV4::Heap::ArrayIteratorObjectOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ArrayIteratorObjectOffsetStruct'

  #  Qt's '~QV4::Heap::ArrayIteratorObjectOffsetStruct()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QV4::Heap::ArrayIteratorObjectOffsetStruct behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN3QV44Heap31ArrayIteratorObjectOffsetStructD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::ArrayIteratorObjectOffsetStruct,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  iterationKind = Field()
  nextIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iterationKind.GET
  def _getIterationKind(self) -> QV4.IteratorKind:
    """
    Reads Qt's data member 'QV4::IteratorKind
    QV4::Heap::ArrayIteratorObjectOffsetStruct::iterationKind'.
    """
    #  reads the data member IteratorKind
    #      QV4::Heap::ArrayIteratorObjectOffsetStruct::iterationKind
    return QV4.IteratorKind(self._callAs(
        'QV4::Heap::ArrayIteratorObjectOffsetStruct',
        'ritual_get_3QV44Heap31ArrayIteratorObjectOffsetStruct13iterationKi'
        'nd',
    ))

  @nextIndex.GET
  def _getNextIndex(self) -> int:
    """
    Reads Qt's data member 'quint32
    QV4::Heap::ArrayIteratorObjectOffsetStruct::nextIndex'.
    """
    #  reads the data member quint32
    #      QV4::Heap::ArrayIteratorObjectOffsetStruct::nextIndex
    return self._callAs(
        'QV4::Heap::ArrayIteratorObjectOffsetStruct',
        'ritual_get_3QV44Heap31ArrayIteratorObjectOffsetStruct9nextIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iterationKind.SET
  def _setIterationKind(self, value: QV4.IteratorKind) -> None:
    """
    Writes Qt's data member 'QV4::IteratorKind
    QV4::Heap::ArrayIteratorObjectOffsetStruct::iterationKind'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.IteratorKind):
      raise TypeException('iterationKind', value, QV4.IteratorKind)
    #  writes the data member IteratorKind
    #      QV4::Heap::ArrayIteratorObjectOffsetStruct::iterationKind
    self._callAs(
        'QV4::Heap::ArrayIteratorObjectOffsetStruct',
        'ritual_set_3QV44Heap31ArrayIteratorObjectOffsetStruct13iterationKi'
        'nd',
        value.value,
    )

  @nextIndex.SET
  def _setNextIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QV4::Heap::ArrayIteratorObjectOffsetStruct::nextIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nextIndex', value, int)
    #  writes the data member quint32
    #      QV4::Heap::ArrayIteratorObjectOffsetStruct::nextIndex
    self._callAs(
        'QV4::Heap::ArrayIteratorObjectOffsetStruct',
        'ritual_set_3QV44Heap31ArrayIteratorObjectOffsetStruct9nextIndex',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ArrayIteratorObjectOffsetStruct:
    """
    Gives a new QV4::Heap::ArrayIteratorObjectOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::ArrayIteratorObjectOffsetStruct of its own,
    which Python owns, holding what this one holds.
    """
    return ArrayIteratorObjectOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> ArrayIteratorObjectOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::ArrayIteratorObjectOffsetStruct whole."""
    return ArrayIteratorObjectOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ArrayIteratorObjectOffsetStruct::
    ArrayIteratorObjectOffsetStruct()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-arrayiteratorobjectoffsetstruct.html
    """
    #  QV4::Heap::ArrayIteratorObjectOffsetStruct::
    #      ArrayIteratorObjectOffsetStruct()
    self._noteCreation(
        ArrayIteratorObjectOffsetStruct, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV44Heap31ArrayIteratorObjectOffsetStructC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: ArrayIteratorObjectOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ArrayIteratorObjectOffsetStruct::
    ArrayIteratorObjectOffsetStruct(const
    QV4::Heap::ArrayIteratorObjectOffsetStruct &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-arrayiteratorobjectoffsetstruct.html

    Parameters
    ----------

    other : ArrayIteratorObjectOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::ArrayIteratorObjectOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::ArrayIteratorObjectOffsetStruct::
    #      ArrayIteratorObjectOffsetStruct(const
    #      QV4::Heap::ArrayIteratorObjectOffsetStruct &other)
    self._noteCreation(
        ArrayIteratorObjectOffsetStruct, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV44Heap31ArrayIteratorObjectOffsetStructC1ERKS1_',
            self._valueOf(other,
            'QV4::Heap::ArrayIteratorObjectOffsetStruct'),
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
