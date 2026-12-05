"""
Qt3DRender::QAlphaTestData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qalphatest_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QAlphaTestData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import Qt3DRender


class QAlphaTestData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QAlphaTestData: a plain Python object
  standing in front of one C++ Qt3DRender::QAlphaTestData.

  C++ hands a Qt3DRender::QAlphaTestData around as a copy, so every C++
  Qt3DRender::QAlphaTestData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QAlphaTestData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QAlphaTestData that Python can read are attributes, 2 in all:
  'alphaFunction', 'referenceValue'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QAlphaTestData::~QAlphaTestData()': the destructor:
    Python removes its C++ Qt3DRender::QAlphaTestData by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QAlphaTestData is created at the first use, not by
    'Qt3DRender::QAlphaTestData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QAlphaTestData back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QAlphaTestData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QAlphaTestData'

  #  Qt's '~Qt3DRender::QAlphaTestData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QAlphaTestData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender14QAlphaTestDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QAlphaTestData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  alphaFunction = Field()
  referenceValue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @alphaFunction.GET
  def _getAlphaFunction(self) -> Qt3DRender.QAlphaTest.AlphaFunction:
    """
    Reads Qt's data member 'Qt3DRender::QAlphaTest::AlphaFunction
    Qt3DRender::QAlphaTestData::alphaFunction'.
    """
    #  reads the data member QAlphaTest::AlphaFunction
    #      Qt3DRender::QAlphaTestData::alphaFunction
    return Qt3DRender.QAlphaTest.AlphaFunction(self.uglySide.call(
        'ritual_get_10Qt3DRender14QAlphaTestData13alphaFunction',
    ))

  @referenceValue.GET
  def _getReferenceValue(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QAlphaTestData::referenceValue'.
    """
    #  reads the data member float Qt3DRender::QAlphaTestData::referenceValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender14QAlphaTestData14referenceValue',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @alphaFunction.SET
  def _setAlphaFunction(
      self,
      value: Qt3DRender.QAlphaTest.AlphaFunction,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAlphaTest::AlphaFunction
    Qt3DRender::QAlphaTestData::alphaFunction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAlphaTest.AlphaFunction):
      raise TypeException(
          'alphaFunction', value, Qt3DRender.QAlphaTest.AlphaFunction)
    #  writes the data member QAlphaTest::AlphaFunction
    #      Qt3DRender::QAlphaTestData::alphaFunction
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QAlphaTestData13alphaFunction',
        value.value,
    )

  @referenceValue.SET
  def _setReferenceValue(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QAlphaTestData::referenceValue'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('referenceValue', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QAlphaTestData::referenceValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QAlphaTestData14referenceValue', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAlphaTestData:
    """
    Gives a new Qt3DRender::QAlphaTestData made by Qt's copy constructor: a
    C++ Qt3DRender::QAlphaTestData of its own, which Python owns, holding
    what this one holds.
    """
    return QAlphaTestData(self)

  def __deepcopy__(self, memo: dict) -> QAlphaTestData:
    """As '__copy__': C++ copies a Qt3DRender::QAlphaTestData whole."""
    return QAlphaTestData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QAlphaTestData::QAlphaTestData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qalphatestdata.html#QAlphaTestData
    """
    #  Qt3DRender::QAlphaTestData::QAlphaTestData()
    self._noteCreation(QAlphaTestData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender14QAlphaTestDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAlphaTestData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QAlphaTestData::QAlphaTestData(const
    Qt3DRender::QAlphaTestData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qalphatestdata.html#QAlphaTestData

    Parameters
    ----------

    other : QAlphaTestData
      Passed on as a value: Qt reads the C++ Qt3DRender::QAlphaTestData,
      which stays Python's own.
    """
    #  Qt3DRender::QAlphaTestData::QAlphaTestData(const
    #      Qt3DRender::QAlphaTestData &other)
    self._noteCreation(QAlphaTestData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender14QAlphaTestDataC1ERKS0_',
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
