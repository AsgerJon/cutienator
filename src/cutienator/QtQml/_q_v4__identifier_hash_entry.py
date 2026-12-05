"""
QV4::IdentifierHashEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4identifierhashdata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QV4::IdentifierHashEntry to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class IdentifierHashEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::IdentifierHashEntry: a plain Python object
  standing in front of one C++ QV4::IdentifierHashEntry.

  C++ hands a QV4::IdentifierHashEntry around as a copy, so every C++
  QV4::IdentifierHashEntry behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::IdentifierHashEntry yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::IdentifierHashEntry that Python can read are attributes, 2 in all:
  'identifier', 'value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::IdentifierHashEntry::~IdentifierHashEntry()': the destructor:
    Python removes its C++ QV4::IdentifierHashEntry by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QV4::IdentifierHashEntry is created at the first use, not by
    'QV4::IdentifierHashEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::IdentifierHashEntry back gives a copy the ritual
    made for Python, in a new cute QV4::IdentifierHashEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::IdentifierHashEntry'

  #  Qt's '~QV4::IdentifierHashEntry()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::IdentifierHashEntry behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV419IdentifierHashEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::IdentifierHashEntry, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  identifier = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifier.GET
  def _getIdentifier(self) -> QV4.PropertyKey:
    """
    Reads Qt's data member 'QV4::PropertyKey
    QV4::IdentifierHashEntry::identifier' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::IdentifierHashEntry. It keeps this object alive while it is held.
    """
    #  reads the data member PropertyKey QV4::IdentifierHashEntry::identifier
    address = self.uglySide.call(
        'ritual_get_3QV419IdentifierHashEntry10identifier',
    )
    return QV4.PropertyKey._cuteInside(address, self)

  @value.GET
  def _getValue(self) -> int:
    """
    Reads Qt's data member 'int QV4::IdentifierHashEntry::value'.
    """
    #  reads the data member int QV4::IdentifierHashEntry::value
    return self.uglySide.call('ritual_get_3QV419IdentifierHashEntry5value')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifier.SET
  def _setIdentifier(self, value: QV4.PropertyKey) -> None:
    """
    Writes Qt's data member 'QV4::PropertyKey
    QV4::IdentifierHashEntry::identifier'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PropertyKey):
      raise TypeException('identifier', value, QV4.PropertyKey)
    #  writes the data member PropertyKey
    #      QV4::IdentifierHashEntry::identifier
    self.uglySide.call(
        'ritual_set_3QV419IdentifierHashEntry10identifier',
        self._valueOf(value),
    )

  @value.SET
  def _setValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::IdentifierHashEntry::value'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('value', value, int)
    #  writes the data member int QV4::IdentifierHashEntry::value
    self.uglySide.call('ritual_set_3QV419IdentifierHashEntry5value', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> IdentifierHashEntry:
    """
    Gives a new QV4::IdentifierHashEntry made by Qt's copy constructor: a C++
    QV4::IdentifierHashEntry of its own, which Python owns, holding what this
    one holds.
    """
    return IdentifierHashEntry(self)

  def __deepcopy__(self, memo: dict) -> IdentifierHashEntry:
    """As '__copy__': C++ copies a QV4::IdentifierHashEntry whole."""
    return IdentifierHashEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::IdentifierHashEntry::IdentifierHashEntry()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifierhashentry.html#IdentifierHashEntry
    """
    #  QV4::IdentifierHashEntry::IdentifierHashEntry()
    self._noteCreation(IdentifierHashEntry, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV419IdentifierHashEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: IdentifierHashEntry) -> None:
    """
    Notes what was given, for Qt's
    'QV4::IdentifierHashEntry::IdentifierHashEntry(const
    QV4::IdentifierHashEntry &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifierhashentry.html#IdentifierHashEntry

    Parameters
    ----------

    other : IdentifierHashEntry
      Passed on as a value: Qt reads the C++ QV4::IdentifierHashEntry, which
      stays Python's own.
    """
    #  QV4::IdentifierHashEntry::IdentifierHashEntry(const
    #      QV4::IdentifierHashEntry &other)
    self._noteCreation(IdentifierHashEntry, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV419IdentifierHashEntryC1ERKS0_',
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
