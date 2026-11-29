"""
QtPrivate::BindingFunctionVTable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class BindingFunctionVTable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::BindingFunctionVTable: a plain Python
  object standing in front of one C++ QtPrivate::BindingFunctionVTable.

  C++ hands a QtPrivate::BindingFunctionVTable around as a copy, so every C++
  QtPrivate::BindingFunctionVTable behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::BindingFunctionVTable yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QtPrivate::BindingFunctionVTable that Python can read are attributes, 1 in
  all: 'size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::BindingFunctionVTable::~BindingFunctionVTable()': the
    destructor: Python removes its C++ QtPrivate::BindingFunctionVTable by
    it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 1 a template; 1 the compiler refuses its
  ritual as it would be written here.

  What to expect
  --------------

  - The C++ QtPrivate::BindingFunctionVTable is created at the first use, not
    by 'QtPrivate::BindingFunctionVTable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::BindingFunctionVTable back gives a copy
    the ritual made for Python, in a new cute
    QtPrivate::BindingFunctionVTable.
  - Each name of Qt's QtPrivate::BindingFunctionVTable that has no cute
    function yet, 'createFor', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::BindingFunctionVTable'

  #  Qt's '~QtPrivate::BindingFunctionVTable()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::BindingFunctionVTable behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate21BindingFunctionVTableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::BindingFunctionVTable, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QtPrivate::BindingFunctionVTable::size'.
    """
    #  reads the data member const qsizetype
    #      QtPrivate::BindingFunctionVTable::size
    return self.uglySide.call(
        'ritual_get_9QtPrivate21BindingFunctionVTable4size',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BindingFunctionVTable:
    """
    Gives a new QtPrivate::BindingFunctionVTable made by Qt's copy
    constructor: a C++ QtPrivate::BindingFunctionVTable of its own, which
    Python owns, holding what this one holds.
    """
    return BindingFunctionVTable(self)

  def __deepcopy__(self, memo: dict) -> BindingFunctionVTable:
    """As '__copy__': C++ copies a QtPrivate::BindingFunctionVTable whole."""
    return BindingFunctionVTable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: BindingFunctionVTable) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::BindingFunctionVTable::BindingFunctionVTable(const
    QtPrivate::BindingFunctionVTable &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-bindingfunctionvtable.html

    Parameters
    ----------

    other : BindingFunctionVTable
      Passed on as a value: Qt reads the C++
      QtPrivate::BindingFunctionVTable, which stays Python's own.
    """
    #  QtPrivate::BindingFunctionVTable::BindingFunctionVTable(const
    #      QtPrivate::BindingFunctionVTable &other)
    self._noteCreation(BindingFunctionVTable, lambda: Rituals.call(
        'ritual_ZN9QtPrivate21BindingFunctionVTableC1ERKS0_',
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

  @staticmethod
  def createFor(*__, **_) -> Never:
    """
    Qt's 'QtPrivate::BindingFunctionVTable::createFor': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QtPrivate.BindingFunctionVTable.createFor' has no cute function "
        "yet. Qt's 'QtPrivate::BindingFunctionVTable::createFor': a "
        "template: a pattern and no single function.")
