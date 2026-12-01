"""
QV4::OwnPropertyKeyIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4vtable_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::OwnPropertyKeyIterator to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class OwnPropertyKeyIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::OwnPropertyKeyIterator: a plain Python object
  standing in front of one C++ QV4::OwnPropertyKeyIterator.

  What exists
  -----------

  Every function of Qt's QV4::OwnPropertyKeyIterator that has a ritual and
  that Python can call so far, 1 name in all: 'next'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::OwnPropertyKeyIterator::~OwnPropertyKeyIterator()': the
    destructor: Python never removes a C++ QV4::OwnPropertyKeyIterator.

  What to expect
  --------------

  - The C++ QV4::OwnPropertyKeyIterator is created at the first use, not by
    'QV4::OwnPropertyKeyIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::OwnPropertyKeyIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::OwnPropertyKeyIterator'

  #  A C++ QV4::OwnPropertyKeyIterator Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QV4_OwnPropertyKeyIterator'

  #  The functions Qt calls itself that QV4::OwnPropertyKeyIterator is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'next': (
          ('_ZN3QV422OwnPropertyKeyIterator4nextEPKNS_6ObjectEPNS_8Property'
           'EPNS_18PropertyAttributesE',
           ('address', 'value', 'QtQml:QV4.PropertyKey'),
           (
               ('address', 'address', 'QtQml:QV4.Object'),
               ('address', 'address', 'QtQml:QV4.Property'),
               ('address', 'address', 'QtQml:QV4.PropertyAttributes'),
           )),
      ),
  }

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::OwnPropertyKeyIterator::OwnPropertyKeyIterator()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-ownpropertykeyiterator.html
    """
    #  QV4::OwnPropertyKeyIterator::OwnPropertyKeyIterator()
    self._noteCreation(OwnPropertyKeyIterator, lambda: Rituals.call(
        'ritual_ZN3QV422OwnPropertyKeyIteratorC1Ev',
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

  @overload(WAIT['QV4.Object'])
  @overload(NoneType)
  @overload(WAIT['QV4.Object'], WAIT['QV4.Property'])
  @overload(WAIT['QV4.Object'], NoneType)
  @overload(NoneType, WAIT['QV4.Property'])
  @overload(NoneType, NoneType)
  @overload(
      WAIT['QV4.Object'], WAIT['QV4.Property'],
      WAIT['QV4.PropertyAttributes'],
  )
  @overload(WAIT['QV4.Object'], WAIT['QV4.Property'], NoneType)
  @overload(WAIT['QV4.Object'], NoneType, WAIT['QV4.PropertyAttributes'])
  @overload(WAIT['QV4.Object'], NoneType, NoneType)
  @overload(NoneType, WAIT['QV4.Property'], WAIT['QV4.PropertyAttributes'])
  @overload(NoneType, WAIT['QV4.Property'], NoneType)
  @overload(NoneType, NoneType, WAIT['QV4.PropertyAttributes'])
  @overload(NoneType, NoneType, NoneType)
  def next(
      self,
      o: Optional[QV4.Object],
      p: Optional[QV4.Property] = None,
      attrs: Optional[QV4.PropertyAttributes] = None,
  ) -> QV4.PropertyKey:
    """
    Calls Qt's 'PropertyKey QV4::OwnPropertyKeyIterator::next(const Object
    *o, Property *p, PropertyAttributes *attrs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-ownpropertykeyiterator.html#next

    Parameters
    ----------

    o : Optional[QV4.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : Optional[QV4.Property]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    attrs : Optional[QV4.PropertyAttributes]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QV4.PropertyKey
      A new cute QV4::PropertyKey around the copy Qt gave back. Python owns
      it.
    """
    #  PropertyKey QV4::OwnPropertyKeyIterator::next(const Object *o,
    #      Property *p, PropertyAttributes *attrs)
    address = self.uglySide.call(
        'ritual_ZN3QV422OwnPropertyKeyIterator4nextEPKNS_6ObjectEPNS_8Prope'
        'rtyEPNS_18PropertyAttributesE',
        self._addressOf(o), self._addressOf(p), self._addressOf(attrs),
    )
    return QV4.PropertyKey._cuteOwning(address)
