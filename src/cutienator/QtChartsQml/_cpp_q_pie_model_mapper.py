"""
CppQPieModelMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means CppQPieModelMapper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class CppQPieModelMapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CppQPieModelMapper: a plain Python object standing in
  front of one C++ CppQPieModelMapper.

  C++ hands a CppQPieModelMapper around as a copy, so every C++
  CppQPieModelMapper behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's CppQPieModelMapper yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void CppQPieModelMapper::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'void CppQPieModelMapper::qt_qmlMarker_uncreatable()': one of Qt's
    own inner workings.
  - Qt's 'CppQPieModelMapper::~CppQPieModelMapper()': the destructor: Python
    removes its C++ CppQPieModelMapper by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ CppQPieModelMapper is created at the first use, not by
    'CppQPieModelMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CppQPieModelMapper back gives a copy the ritual made
    for Python, in a new cute CppQPieModelMapper.
  """

  #  The enums Qt writes inside CppQPieModelMapper, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'CppQPieModelMapper::QmlIsUncreatable' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CppQPieModelMapper'

  #  Qt's '~CppQPieModelMapper()'. Naming it makes this a value class: Python
  #  owns every C++ CppQPieModelMapper behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18CppQPieModelMapperD1Ev'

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

  def __copy__(self) -> CppQPieModelMapper:
    """
    Gives a new CppQPieModelMapper made by Qt's copy constructor: a C++
    CppQPieModelMapper of its own, which Python owns, holding what this one
    holds.
    """
    return CppQPieModelMapper(self)

  def __deepcopy__(self, memo: dict) -> CppQPieModelMapper:
    """As '__copy__': C++ copies a CppQPieModelMapper whole."""
    return CppQPieModelMapper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'CppQPieModelMapper::CppQPieModelMapper()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/cppqpiemodelmapper.html#CppQPieModelMapper
    """
    #  CppQPieModelMapper::CppQPieModelMapper()
    self._noteCreation(CppQPieModelMapper, lambda: Rituals.callFrom(
        'QtChartsQml', 'ritual_ZN18CppQPieModelMapperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CppQPieModelMapper) -> None:
    """
    Notes what was given, for Qt's
    'CppQPieModelMapper::CppQPieModelMapper(const CppQPieModelMapper
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/cppqpiemodelmapper.html#CppQPieModelMapper

    Parameters
    ----------

    other : CppQPieModelMapper
      Passed on as a value: Qt reads the C++ CppQPieModelMapper, which stays
      Python's own.
    """
    #  CppQPieModelMapper::CppQPieModelMapper(const CppQPieModelMapper
    #      &other)
    self._noteCreation(CppQPieModelMapper, lambda: Rituals.callFrom(
        'QtChartsQml', 'ritual_ZN18CppQPieModelMapperC1ERKS_',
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
