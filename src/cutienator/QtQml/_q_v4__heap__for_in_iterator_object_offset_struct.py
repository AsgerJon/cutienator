"""
QV4::Heap::ForInIteratorObjectOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4objectiterator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::ForInIteratorObjectOffsetStruct to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ForInIteratorObjectOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::ForInIteratorObjectOffsetStruct: a plain
  Python object standing in front of one C++
  QV4::Heap::ForInIteratorObjectOffsetStruct.

  C++ hands a QV4::Heap::ForInIteratorObjectOffsetStruct around as a copy, so
  every C++ QV4::Heap::ForInIteratorObjectOffsetStruct behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::ForInIteratorObjectOffsetStruct yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::ForInIteratorObjectOffsetStruct that Python can read are
  attributes, 1 in all: 'iterator'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::ForInIteratorObjectOffsetStruct::
    ~ForInIteratorObjectOffsetStruct()': the destructor: Python removes its
    C++ QV4::Heap::ForInIteratorObjectOffsetStruct by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::ForInIteratorObjectOffsetStruct is created at the
    first use, not by 'QV4::Heap::ForInIteratorObjectOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::ForInIteratorObjectOffsetStruct back gives
    a copy the ritual made for Python, in a new cute
    QV4::Heap::ForInIteratorObjectOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ForInIteratorObjectOffsetStruct'

  #  Qt's '~QV4::Heap::ForInIteratorObjectOffsetStruct()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QV4::Heap::ForInIteratorObjectOffsetStruct behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN3QV44Heap31ForInIteratorObjectOffsetStructD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::ForInIteratorObjectOffsetStruct,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  iterator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iterator.GET
  def _getIterator(self) -> Optional[QV4.OwnPropertyKeyIterator]:
    """
    Reads Qt's data member 'QV4::OwnPropertyKeyIterator *
    QV4::Heap::ForInIteratorObjectOffsetStruct::iterator'.
    """
    #  reads the data member OwnPropertyKeyIterator *
    #      QV4::Heap::ForInIteratorObjectOffsetStruct::iterator
    address = self._callAs(
        'QV4::Heap::ForInIteratorObjectOffsetStruct',
        'ritual_get_3QV44Heap31ForInIteratorObjectOffsetStruct8iterator',
    )
    return QV4.OwnPropertyKeyIterator._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iterator.SET
  def _setIterator(self, value: QV4.OwnPropertyKeyIterator) -> None:
    """
    Writes Qt's data member 'QV4::OwnPropertyKeyIterator *
    QV4::Heap::ForInIteratorObjectOffsetStruct::iterator'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.OwnPropertyKeyIterator, NoneType)):
      raise TypeException(
          'iterator', value, QV4.OwnPropertyKeyIterator, NoneType)
    #  writes the data member OwnPropertyKeyIterator *
    #      QV4::Heap::ForInIteratorObjectOffsetStruct::iterator
    self._callAs(
        'QV4::Heap::ForInIteratorObjectOffsetStruct',
        'ritual_set_3QV44Heap31ForInIteratorObjectOffsetStruct8iterator',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ForInIteratorObjectOffsetStruct:
    """
    Gives a new QV4::Heap::ForInIteratorObjectOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::ForInIteratorObjectOffsetStruct of its own,
    which Python owns, holding what this one holds.
    """
    return ForInIteratorObjectOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> ForInIteratorObjectOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::ForInIteratorObjectOffsetStruct whole."""
    return ForInIteratorObjectOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ForInIteratorObjectOffsetStruct::
    ForInIteratorObjectOffsetStruct()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-foriniteratorobjectoffsetstruct.html
    """
    #  QV4::Heap::ForInIteratorObjectOffsetStruct::
    #      ForInIteratorObjectOffsetStruct()
    self._noteCreation(
        ForInIteratorObjectOffsetStruct, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV44Heap31ForInIteratorObjectOffsetStructC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: ForInIteratorObjectOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ForInIteratorObjectOffsetStruct::
    ForInIteratorObjectOffsetStruct(const
    QV4::Heap::ForInIteratorObjectOffsetStruct &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-foriniteratorobjectoffsetstruct.html

    Parameters
    ----------

    other : ForInIteratorObjectOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::ForInIteratorObjectOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::ForInIteratorObjectOffsetStruct::
    #      ForInIteratorObjectOffsetStruct(const
    #      QV4::Heap::ForInIteratorObjectOffsetStruct &other)
    self._noteCreation(
        ForInIteratorObjectOffsetStruct, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV44Heap31ForInIteratorObjectOffsetStructC1ERKS1_',
            self._valueOf(other,
            'QV4::Heap::ForInIteratorObjectOffsetStruct'),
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
