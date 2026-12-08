"""
QtTemporalPattern::TemporalField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qttemporalpattern_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QtTemporalPattern::TemporalField to be private: it declares the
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
from . import QtTemporalPattern, QList


class TemporalField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTemporalPattern::TemporalField: a plain Python
  object standing in front of one C++ QtTemporalPattern::TemporalField.

  C++ hands a QtTemporalPattern::TemporalField around as a copy, so every C++
  QtTemporalPattern::TemporalField behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtTemporalPattern::TemporalField that has a ritual
  and that Python can call so far, 3 names in all: 'part', '__eq__',
  '__ne__'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QtTemporalPattern::TemporalField that Python can read are
  attributes, 4 in all: 'literal', 'width', 'options', 'category'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTemporalPattern::TemporalField::~TemporalField()': the
    destructor: Python removes its C++ QtTemporalPattern::TemporalField by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtTemporalPattern::TemporalField is created at the first use, not
    by 'QtTemporalPattern::TemporalField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTemporalPattern::TemporalField back gives a copy
    the ritual made for Python, in a new cute
    QtTemporalPattern::TemporalField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTemporalPattern::TemporalField'

  #  Qt's '~QtTemporalPattern::TemporalField()'. Naming it makes this a value
  #  class: Python owns every C++ QtTemporalPattern::TemporalField behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN17QtTemporalPattern13TemporalFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtTemporalPattern::TemporalField, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  literal = Field()
  width = Field()
  options = Field()
  category = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @literal.GET
  def _getLiteral(self) -> str:
    """
    Reads Qt's data member 'QString
    QtTemporalPattern::TemporalField::literal'.
    """
    #  reads the data member QString
    #      QtTemporalPattern::TemporalField::literal
    return self.uglySide.call(
        'ritual_get_17QtTemporalPattern13TemporalField7literal',
    )

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QtTemporalPattern::TemporalField::width'.
    """
    #  reads the data member qsizetype
    #      QtTemporalPattern::TemporalField::width
    return self.uglySide.call(
        'ritual_get_17QtTemporalPattern13TemporalField5width',
    )

  @options.GET
  def _getOptions(self) -> QtTemporalPattern.TemporalFieldFlags:
    """
    Reads Qt's data member 'QtTemporalPattern::TemporalFieldFlags
    QtTemporalPattern::TemporalField::options'.
    """
    #  reads the data member TemporalFieldFlags
    #      QtTemporalPattern::TemporalField::options
    return QtTemporalPattern.TemporalFieldFlags(self.uglySide.call(
        'ritual_get_17QtTemporalPattern13TemporalField7options',
    ))

  @category.GET
  def _getCategory(self) -> QtTemporalPattern.TemporalFieldCategory:
    """
    Reads Qt's data member 'QtTemporalPattern::TemporalFieldCategory
    QtTemporalPattern::TemporalField::category'.
    """
    #  reads the data member TemporalFieldCategory
    #      QtTemporalPattern::TemporalField::category
    return QtTemporalPattern.TemporalFieldCategory(self.uglySide.call(
        'ritual_get_17QtTemporalPattern13TemporalField8category',
    ))

  def part(self) -> QtTemporalPattern.DateTimePart:
    """
    Calls Qt's 'DateTimePart QtTemporalPattern::TemporalField::part() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttemporalpattern-temporalfield.html#part

    Returns
    -------

    QtTemporalPattern.DateTimePart
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtTemporalPattern.DateTimePart(number)' gives.
    """
    #  DateTimePart QtTemporalPattern::TemporalField::part() const
    return QtTemporalPattern.DateTimePart(self.uglySide.call(
        'ritual_ZNK17QtTemporalPattern13TemporalField4partEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @literal.SET
  def _setLiteral(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QtTemporalPattern::TemporalField::literal'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('literal', value, str)
    #  writes the data member QString
    #      QtTemporalPattern::TemporalField::literal
    self.uglySide.call(
        'ritual_set_17QtTemporalPattern13TemporalField7literal', value,
    )

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QtTemporalPattern::TemporalField::width'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member qsizetype
    #      QtTemporalPattern::TemporalField::width
    self.uglySide.call(
        'ritual_set_17QtTemporalPattern13TemporalField5width', value,
    )

  @options.SET
  def _setOptions(self, value: QtTemporalPattern.TemporalFieldFlags) -> None:
    """
    Writes Qt's data member 'QtTemporalPattern::TemporalFieldFlags
    QtTemporalPattern::TemporalField::options'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtTemporalPattern.TemporalFieldFlags):
      raise TypeException(
          'options', value, QtTemporalPattern.TemporalFieldFlags)
    #  writes the data member TemporalFieldFlags
    #      QtTemporalPattern::TemporalField::options
    self.uglySide.call(
        'ritual_set_17QtTemporalPattern13TemporalField7options', value.value,
    )

  @category.SET
  def _setCategory(
      self,
      value: QtTemporalPattern.TemporalFieldCategory,
  ) -> None:
    """
    Writes Qt's data member 'QtTemporalPattern::TemporalFieldCategory
    QtTemporalPattern::TemporalField::category'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtTemporalPattern.TemporalFieldCategory):
      raise TypeException(
          'category', value, QtTemporalPattern.TemporalFieldCategory)
    #  writes the data member TemporalFieldCategory
    #      QtTemporalPattern::TemporalField::category
    self.uglySide.call(
        'ritual_set_17QtTemporalPattern13TemporalField8category',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TemporalField:
    """
    Gives a new QtTemporalPattern::TemporalField made by Qt's copy
    constructor: a C++ QtTemporalPattern::TemporalField of its own, which
    Python owns, holding what this one holds.
    """
    return TemporalField(self)

  def __deepcopy__(self, memo: dict) -> TemporalField:
    """As '__copy__': C++ copies a QtTemporalPattern::TemporalField whole."""
    return TemporalField(self)

  @overload(THIS)
  def __eq__(self, rhs: TemporalField) -> bool:
    """
    Calls Qt's 'bool operator==(const TemporalField &lhs, const TemporalField
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttemporalpattern-temporalfield.html#operator==

    Parameters
    ----------

    rhs : TemporalField
      Passed on as a value: Qt reads the C++
      QtTemporalPattern::TemporalField, which stays Python's own.
    """
    #  bool operator==(const TemporalField &lhs, const TemporalField &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN17QtTemporalPatterneqERKNS_13TemporalFieldES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: TemporalField) -> bool:
    """
    Calls Qt's 'bool operator!=(const TemporalField &lhs, const TemporalField
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttemporalpattern-temporalfield.html#operator!=

    Parameters
    ----------

    rhs : TemporalField
      Passed on as a value: Qt reads the C++
      QtTemporalPattern::TemporalField, which stays Python's own.
    """
    #  bool operator!=(const TemporalField &lhs, const TemporalField &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN17QtTemporalPatternneERKNS_13TemporalFieldES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtTemporalPattern::TemporalField::TemporalField()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttemporalpattern-temporalfield.html#TemporalField
    """
    #  QtTemporalPattern::TemporalField::TemporalField()
    self._noteCreation(TemporalField, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QtTemporalPattern13TemporalFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TemporalField) -> None:
    """
    Notes what was given, for Qt's
    'QtTemporalPattern::TemporalField::TemporalField(const
    QtTemporalPattern::TemporalField &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttemporalpattern-temporalfield.html#TemporalField

    Parameters
    ----------

    other : TemporalField
      Passed on as a value: Qt reads the C++
      QtTemporalPattern::TemporalField, which stays Python's own.
    """
    #  QtTemporalPattern::TemporalField::TemporalField(const
    #      QtTemporalPattern::TemporalField &other)
    self._noteCreation(TemporalField, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QtTemporalPattern13TemporalFieldC1ERKS0_',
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


#  Qt's 'QList<QtTemporalPattern::TemporalField>': the list of
#  QtTemporalPattern::TemporalField, which 'QList[TemporalField]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QtTemporalPattern::TemporalField.
QList.createSpecialization(
    TemporalField, 'value',
    make='ritual_list_make_QtTemporalPattern__TemporalField',
    add='ritual_list_add_QtTemporalPattern__TemporalField',
    size='ritual_list_size_QtTemporalPattern__TemporalField',
    at='ritual_list_at_QtTemporalPattern__TemporalField',
    drop='ritual_list_drop_QtTemporalPattern__TemporalField',
)
