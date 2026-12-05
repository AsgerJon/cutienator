"""
QV4::InternalClassEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::InternalClassEntry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class InternalClassEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::InternalClassEntry: a plain Python object
  standing in front of one C++ QV4::InternalClassEntry.

  C++ hands a QV4::InternalClassEntry around as a copy, so every C++
  QV4::InternalClassEntry behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::InternalClassEntry that has a ritual and that
  Python can call so far, 1 name in all: 'isValid'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::InternalClassEntry that Python can read are attributes, 3 in all:
  'index', 'setterIndex', 'attributes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::InternalClassEntry::~InternalClassEntry()': the destructor:
    Python removes its C++ QV4::InternalClassEntry by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QV4::InternalClassEntry is created at the first use, not by
    'QV4::InternalClassEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::InternalClassEntry back gives a copy the ritual
    made for Python, in a new cute QV4::InternalClassEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::InternalClassEntry'

  #  Qt's '~QV4::InternalClassEntry()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::InternalClassEntry behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV418InternalClassEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::InternalClassEntry, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  index = Field()
  setterIndex = Field()
  attributes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'uint QV4::InternalClassEntry::index'.
    """
    #  reads the data member uint QV4::InternalClassEntry::index
    return self.uglySide.call('ritual_get_3QV418InternalClassEntry5index')

  @setterIndex.GET
  def _getSetterIndex(self) -> int:
    """
    Reads Qt's data member 'uint QV4::InternalClassEntry::setterIndex'.
    """
    #  reads the data member uint QV4::InternalClassEntry::setterIndex
    return self.uglySide.call(
        'ritual_get_3QV418InternalClassEntry11setterIndex',
    )

  @attributes.GET
  def _getAttributes(self) -> QV4.PropertyAttributes:
    """
    Reads Qt's data member 'QV4::PropertyAttributes
    QV4::InternalClassEntry::attributes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::InternalClassEntry. It keeps this object alive while it is held.
    """
    #  reads the data member PropertyAttributes
    #      QV4::InternalClassEntry::attributes
    address = self.uglySide.call(
        'ritual_get_3QV418InternalClassEntry10attributes',
    )
    return QV4.PropertyAttributes._cuteInside(address, self)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QV4::InternalClassEntry::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-internalclassentry.html#isValid
    """
    #  bool QV4::InternalClassEntry::isValid() const
    return self.uglySide.call('ritual_ZNK3QV418InternalClassEntry7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::InternalClassEntry::index'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member uint QV4::InternalClassEntry::index
    self.uglySide.call('ritual_set_3QV418InternalClassEntry5index', value)

  @setterIndex.SET
  def _setSetterIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::InternalClassEntry::setterIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('setterIndex', value, int)
    #  writes the data member uint QV4::InternalClassEntry::setterIndex
    self.uglySide.call(
        'ritual_set_3QV418InternalClassEntry11setterIndex', value,
    )

  @attributes.SET
  def _setAttributes(self, value: QV4.PropertyAttributes) -> None:
    """
    Writes Qt's data member 'QV4::PropertyAttributes
    QV4::InternalClassEntry::attributes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PropertyAttributes):
      raise TypeException('attributes', value, QV4.PropertyAttributes)
    #  writes the data member PropertyAttributes
    #      QV4::InternalClassEntry::attributes
    self.uglySide.call(
        'ritual_set_3QV418InternalClassEntry10attributes',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> InternalClassEntry:
    """
    Gives a new QV4::InternalClassEntry made by Qt's copy constructor: a C++
    QV4::InternalClassEntry of its own, which Python owns, holding what this
    one holds.
    """
    return InternalClassEntry(self)

  def __deepcopy__(self, memo: dict) -> InternalClassEntry:
    """As '__copy__': C++ copies a QV4::InternalClassEntry whole."""
    return InternalClassEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::InternalClassEntry::InternalClassEntry()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-internalclassentry.html#InternalClassEntry
    """
    #  QV4::InternalClassEntry::InternalClassEntry()
    self._noteCreation(InternalClassEntry, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV418InternalClassEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: InternalClassEntry) -> None:
    """
    Notes what was given, for Qt's
    'QV4::InternalClassEntry::InternalClassEntry(const
    QV4::InternalClassEntry &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-internalclassentry.html#InternalClassEntry

    Parameters
    ----------

    other : InternalClassEntry
      Passed on as a value: Qt reads the C++ QV4::InternalClassEntry, which
      stays Python's own.
    """
    #  QV4::InternalClassEntry::InternalClassEntry(const
    #      QV4::InternalClassEntry &other)
    self._noteCreation(InternalClassEntry, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV418InternalClassEntryC1ERKS0_',
        self._valueOf(other),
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
