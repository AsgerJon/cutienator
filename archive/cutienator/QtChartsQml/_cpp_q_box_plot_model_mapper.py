"""
CppQBoxPlotModelMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means CppQBoxPlotModelMapper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class CppQBoxPlotModelMapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CppQBoxPlotModelMapper: a plain Python object
  standing in front of one C++ CppQBoxPlotModelMapper.

  C++ hands a CppQBoxPlotModelMapper around as a copy, so every C++
  CppQBoxPlotModelMapper behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's CppQBoxPlotModelMapper yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void CppQBoxPlotModelMapper::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'void CppQBoxPlotModelMapper::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'CppQBoxPlotModelMapper::~CppQBoxPlotModelMapper()': the destructor:
    Python removes its C++ CppQBoxPlotModelMapper by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ CppQBoxPlotModelMapper is created at the first use, not by
    'CppQBoxPlotModelMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CppQBoxPlotModelMapper back gives a copy the ritual
    made for Python, in a new cute CppQBoxPlotModelMapper.
  """

  #  The enums Qt writes inside CppQBoxPlotModelMapper, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'CppQBoxPlotModelMapper::QmlIsUncreatable' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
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
  __qt_class__ = 'CppQBoxPlotModelMapper'

  #  Qt's '~CppQBoxPlotModelMapper()'. Naming it makes this a value class:
  #  Python owns every C++ CppQBoxPlotModelMapper behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22CppQBoxPlotModelMapperD1Ev'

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

  def __copy__(self) -> CppQBoxPlotModelMapper:
    """
    Gives a new CppQBoxPlotModelMapper made by Qt's copy constructor: a C++
    CppQBoxPlotModelMapper of its own, which Python owns, holding what this
    one holds.
    """
    return CppQBoxPlotModelMapper(self)

  def __deepcopy__(self, memo: dict) -> CppQBoxPlotModelMapper:
    """As '__copy__': C++ copies a CppQBoxPlotModelMapper whole."""
    return CppQBoxPlotModelMapper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'CppQBoxPlotModelMapper::CppQBoxPlotModelMapper()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/cppqboxplotmodelmapper.html#CppQBoxPlotModelMapper
    """
    #  CppQBoxPlotModelMapper::CppQBoxPlotModelMapper()
    self._noteCreation(CppQBoxPlotModelMapper, lambda: Rituals.callFrom(
        'QtChartsQml', 'ritual_ZN22CppQBoxPlotModelMapperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CppQBoxPlotModelMapper) -> None:
    """
    Notes what was given, for Qt's
    'CppQBoxPlotModelMapper::CppQBoxPlotModelMapper(const
    CppQBoxPlotModelMapper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/cppqboxplotmodelmapper.html#CppQBoxPlotModelMapper

    Parameters
    ----------

    other : CppQBoxPlotModelMapper
      Passed on as a value: Qt reads the C++ CppQBoxPlotModelMapper, which
      stays Python's own.
    """
    #  CppQBoxPlotModelMapper::CppQBoxPlotModelMapper(const
    #      CppQBoxPlotModelMapper &other)
    self._noteCreation(CppQBoxPlotModelMapper, lambda: Rituals.callFrom(
        'QtChartsQml', 'ritual_ZN22CppQBoxPlotModelMapperC1ERKS_',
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
