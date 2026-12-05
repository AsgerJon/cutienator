"""
Qt3DRender::QBlendEquationData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qblendequation_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QBlendEquationData to be private: it declares the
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
from . import Qt3DRender


class QBlendEquationData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QBlendEquationData: a plain Python object
  standing in front of one C++ Qt3DRender::QBlendEquationData.

  C++ hands a Qt3DRender::QBlendEquationData around as a copy, so every C++
  Qt3DRender::QBlendEquationData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QBlendEquationData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QBlendEquationData that Python can read are attributes, 1 in
  all: 'blendFunction'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QBlendEquationData::~QBlendEquationData()': the
    destructor: Python removes its C++ Qt3DRender::QBlendEquationData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QBlendEquationData is created at the first use, not
    by 'Qt3DRender::QBlendEquationData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QBlendEquationData back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QBlendEquationData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QBlendEquationData'

  #  Qt's '~Qt3DRender::QBlendEquationData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QBlendEquationData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender18QBlendEquationDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QBlendEquationData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  blendFunction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @blendFunction.GET
  def _getBlendFunction(self) -> Qt3DRender.QBlendEquation.BlendFunction:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquation::BlendFunction
    Qt3DRender::QBlendEquationData::blendFunction'.
    """
    #  reads the data member QBlendEquation::BlendFunction
    #      Qt3DRender::QBlendEquationData::blendFunction
    return Qt3DRender.QBlendEquation.BlendFunction(self.uglySide.call(
        'ritual_get_10Qt3DRender18QBlendEquationData13blendFunction',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @blendFunction.SET
  def _setBlendFunction(
      self,
      value: Qt3DRender.QBlendEquation.BlendFunction,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquation::BlendFunction
    Qt3DRender::QBlendEquationData::blendFunction'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QBlendEquation.BlendFunction):
      raise TypeException(
          'blendFunction', value, Qt3DRender.QBlendEquation.BlendFunction)
    #  writes the data member QBlendEquation::BlendFunction
    #      Qt3DRender::QBlendEquationData::blendFunction
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QBlendEquationData13blendFunction',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBlendEquationData:
    """
    Gives a new Qt3DRender::QBlendEquationData made by Qt's copy constructor:
    a C++ Qt3DRender::QBlendEquationData of its own, which Python owns,
    holding what this one holds.
    """
    return QBlendEquationData(self)

  def __deepcopy__(self, memo: dict) -> QBlendEquationData:
    """As '__copy__': C++ copies a Qt3DRender::QBlendEquationData whole."""
    return QBlendEquationData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QBlendEquationData::QBlendEquationData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qblendequationdata.html
    """
    #  Qt3DRender::QBlendEquationData::QBlendEquationData()
    self._noteCreation(QBlendEquationData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QBlendEquationDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBlendEquationData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QBlendEquationData::QBlendEquationData(const
    Qt3DRender::QBlendEquationData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qblendequationdata.html

    Parameters
    ----------

    other : QBlendEquationData
      Passed on as a value: Qt reads the C++ Qt3DRender::QBlendEquationData,
      which stays Python's own.
    """
    #  Qt3DRender::QBlendEquationData::QBlendEquationData(const
    #      Qt3DRender::QBlendEquationData &other)
    self._noteCreation(QBlendEquationData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QBlendEquationDataC1ERKS0_',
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
