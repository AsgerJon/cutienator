"""
QtPrivate::ModelIndex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtPrivate::ModelIndex to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class ModelIndex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::ModelIndex: a plain Python object standing
  in front of one C++ QtPrivate::ModelIndex.

  C++ hands a QtPrivate::ModelIndex around as a copy, so every C++
  QtPrivate::ModelIndex behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::ModelIndex that has a ritual and that
  Python can call so far, 2 names in all: '__eq__', '__ne__'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QtPrivate::ModelIndex that Python can read are attributes, 2 in all: 'row',
  'column'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::ModelIndex::~ModelIndex()': the destructor: Python
    removes its C++ QtPrivate::ModelIndex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::ModelIndex is created at the first use, not by
    'QtPrivate::ModelIndex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::ModelIndex back gives a copy the ritual
    made for Python, in a new cute QtPrivate::ModelIndex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::ModelIndex'

  #  Qt's '~QtPrivate::ModelIndex()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::ModelIndex behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate10ModelIndexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::ModelIndex, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  row = Field()
  column = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @row.GET
  def _getRow(self) -> int:
    """
    Reads Qt's data member 'int QtPrivate::ModelIndex::row'.
    """
    #  reads the data member int QtPrivate::ModelIndex::row
    return self.uglySide.call('ritual_get_9QtPrivate10ModelIndex3row')

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'int QtPrivate::ModelIndex::column'.
    """
    #  reads the data member int QtPrivate::ModelIndex::column
    return self.uglySide.call('ritual_get_9QtPrivate10ModelIndex6column')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @row.SET
  def _setRow(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtPrivate::ModelIndex::row'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('row', value, int)
    #  writes the data member int QtPrivate::ModelIndex::row
    self.uglySide.call('ritual_set_9QtPrivate10ModelIndex3row', value)

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtPrivate::ModelIndex::column'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member int QtPrivate::ModelIndex::column
    self.uglySide.call('ritual_set_9QtPrivate10ModelIndex6column', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ModelIndex:
    """
    Gives a new QtPrivate::ModelIndex made by Qt's copy constructor: a C++
    QtPrivate::ModelIndex of its own, which Python owns, holding what this
    one holds.
    """
    return ModelIndex(self)

  def __deepcopy__(self, memo: dict) -> ModelIndex:
    """As '__copy__': C++ copies a QtPrivate::ModelIndex whole."""
    return ModelIndex(self)

  @overload(THIS)
  def __eq__(self, other: ModelIndex) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ModelIndex::operator==(const ModelIndex
    &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-modelindex.html#operator==

    Parameters
    ----------

    other : ModelIndex
      Passed on as a value: Qt reads the C++ QtPrivate::ModelIndex, which
      stays Python's own.
    """
    #  bool QtPrivate::ModelIndex::operator==(const ModelIndex &other) const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate10ModelIndexeqERKS0_', self._valueOf(other),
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
  def __ne__(self, other: ModelIndex) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ModelIndex::operator!=(const ModelIndex
    &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-modelindex.html#operator!=

    Parameters
    ----------

    other : ModelIndex
      Passed on as a value: Qt reads the C++ QtPrivate::ModelIndex, which
      stays Python's own.
    """
    #  bool QtPrivate::ModelIndex::operator!=(const ModelIndex &other) const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate10ModelIndexneERKS0_', self._valueOf(other),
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
    Notes what was given, for Qt's 'QtPrivate::ModelIndex::ModelIndex()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-modelindex.html#ModelIndex
    """
    #  QtPrivate::ModelIndex::ModelIndex()
    self._noteCreation(ModelIndex, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN9QtPrivate10ModelIndexC1Ev',
    ))

  @overload(int, int)
  def __init__(self, row_: int, column_: int) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::ModelIndex::ModelIndex(int
    row_, int column_)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-modelindex.html#ModelIndex

    Parameters
    ----------

    row_ : int
      Passed on as it is.

    column_ : int
      Passed on as it is.
    """
    #  QtPrivate::ModelIndex::ModelIndex(int row_, int column_)
    self._noteCreation(ModelIndex, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN9QtPrivate10ModelIndexC1Eii',
        row_, column_,
    ))

  @overload(THIS)
  def __init__(self, other: ModelIndex) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::ModelIndex::ModelIndex(const
    QtPrivate::ModelIndex &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-modelindex.html#ModelIndex

    Parameters
    ----------

    other : ModelIndex
      Passed on as a value: Qt reads the C++ QtPrivate::ModelIndex, which
      stays Python's own.
    """
    #  QtPrivate::ModelIndex::ModelIndex(const QtPrivate::ModelIndex &other)
    self._noteCreation(ModelIndex, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN9QtPrivate10ModelIndexC1ERKS0_',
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


#  Qt's 'QList<QtPrivate::ModelIndex>': the list of QtPrivate::ModelIndex,
#  which 'QList[ModelIndex]' gives. It is made here, so that there is one as
#  soon as there can be a QtPrivate::ModelIndex.
QList.createSpecialization(
    ModelIndex, 'value',
    make='ritual_list_make_QtPrivate__ModelIndex',
    add='ritual_list_add_QtPrivate__ModelIndex',
    size='ritual_list_size_QtPrivate__ModelIndex',
    at='ritual_list_at_QtPrivate__ModelIndex',
    drop='ritual_list_drop_QtPrivate__ModelIndex',
)
