"""
Qt3DRender::QStencilTestArgumentsData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qstenciltestarguments_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QStencilTestArgumentsData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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


class QStencilTestArgumentsData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QStencilTestArgumentsData: a plain Python
  object standing in front of one C++ Qt3DRender::QStencilTestArgumentsData.

  C++ hands a Qt3DRender::QStencilTestArgumentsData around as a copy, so
  every C++ Qt3DRender::QStencilTestArgumentsData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QStencilTestArgumentsData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QStencilTestArgumentsData that Python can read are attributes,
  4 in all: 'face', 'comparisonMask', 'referenceValue', 'stencilFunction';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::QStencilTestArgumentsData::~QStencilTestArgumentsData()':
    the destructor: Python removes its C++
    Qt3DRender::QStencilTestArgumentsData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QStencilTestArgumentsData is created at the first
    use, not by 'Qt3DRender::QStencilTestArgumentsData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QStencilTestArgumentsData back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::QStencilTestArgumentsData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QStencilTestArgumentsData'

  #  Qt's '~Qt3DRender::QStencilTestArgumentsData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::QStencilTestArgumentsData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender25QStencilTestArgumentsDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QStencilTestArgumentsData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  face = Field()
  comparisonMask = Field()
  referenceValue = Field()
  stencilFunction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @face.GET
  def _getFace(self) -> Qt3DRender.QStencilTestArguments.StencilFaceMode:
    """
    Reads Qt's data member
    'Qt3DRender::QStencilTestArguments::StencilFaceMode
    Qt3DRender::QStencilTestArgumentsData::face'.
    """
    #  reads the data member QStencilTestArguments::StencilFaceMode
    #      Qt3DRender::QStencilTestArgumentsData::face
    return Qt3DRender.QStencilTestArguments.StencilFaceMode(
        self.uglySide.call(
            'ritual_get_10Qt3DRender25QStencilTestArgumentsData4face',
        ))

  @comparisonMask.GET
  def _getComparisonMask(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::QStencilTestArgumentsData::comparisonMask'.
    """
    #  reads the data member uint
    #      Qt3DRender::QStencilTestArgumentsData::comparisonMask
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QStencilTestArgumentsData14comparisonMask',
    )

  @referenceValue.GET
  def _getReferenceValue(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QStencilTestArgumentsData::referenceValue'.
    """
    #  reads the data member int
    #      Qt3DRender::QStencilTestArgumentsData::referenceValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QStencilTestArgumentsData14referenceValue',
    )

  @stencilFunction.GET
  def _getStencilFunction(
      self,
  ) -> Qt3DRender.QStencilTestArguments.StencilFunction:
    """
    Reads Qt's data member
    'Qt3DRender::QStencilTestArguments::StencilFunction
    Qt3DRender::QStencilTestArgumentsData::stencilFunction'.
    """
    #  reads the data member QStencilTestArguments::StencilFunction
    #      Qt3DRender::QStencilTestArgumentsData::stencilFunction
    return Qt3DRender.QStencilTestArguments.StencilFunction(
        self.uglySide.call(
            'ritual_get_10Qt3DRender25QStencilTestArgumentsData15stencilFun'
            'ction',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @face.SET
  def _setFace(
      self,
      value: Qt3DRender.QStencilTestArguments.StencilFaceMode,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilTestArguments::StencilFaceMode
    Qt3DRender::QStencilTestArgumentsData::face'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilTestArguments.StencilFaceMode):
      raise TypeException(
          'face', value, Qt3DRender.QStencilTestArguments.StencilFaceMode)
    #  writes the data member QStencilTestArguments::StencilFaceMode
    #      Qt3DRender::QStencilTestArgumentsData::face
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QStencilTestArgumentsData4face',
        value.value,
    )

  @comparisonMask.SET
  def _setComparisonMask(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::QStencilTestArgumentsData::comparisonMask'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('comparisonMask', value, int)
    #  writes the data member uint
    #      Qt3DRender::QStencilTestArgumentsData::comparisonMask
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QStencilTestArgumentsData14comparisonMask',
        value,
    )

  @referenceValue.SET
  def _setReferenceValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QStencilTestArgumentsData::referenceValue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('referenceValue', value, int)
    #  writes the data member int
    #      Qt3DRender::QStencilTestArgumentsData::referenceValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QStencilTestArgumentsData14referenceValue',
        value,
    )

  @stencilFunction.SET
  def _setStencilFunction(
      self,
      value: Qt3DRender.QStencilTestArguments.StencilFunction,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilTestArguments::StencilFunction
    Qt3DRender::QStencilTestArgumentsData::stencilFunction'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilTestArguments.StencilFunction):
      raise TypeException(
          'stencilFunction', value, Qt3DRender.QStencilTestArguments.StencilFunction)
    #  writes the data member QStencilTestArguments::StencilFunction
    #      Qt3DRender::QStencilTestArgumentsData::stencilFunction
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QStencilTestArgumentsData15stencilFunctio'
        'n',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStencilTestArgumentsData:
    """
    Gives a new Qt3DRender::QStencilTestArgumentsData made by Qt's copy
    constructor: a C++ Qt3DRender::QStencilTestArgumentsData of its own,
    which Python owns, holding what this one holds.
    """
    return QStencilTestArgumentsData(self)

  def __deepcopy__(self, memo: dict) -> QStencilTestArgumentsData:
    """As '__copy__': C++ copies a Qt3DRender::QStencilTestArgumentsData whole."""
    return QStencilTestArgumentsData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilTestArgumentsData::QStencilTestArgumentsData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciltestargumentsdata.html
    """
    #  Qt3DRender::QStencilTestArgumentsData::QStencilTestArgumentsData()
    self._noteCreation(QStencilTestArgumentsData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender25QStencilTestArgumentsDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStencilTestArgumentsData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilTestArgumentsData::QStencilTestArgumentsData(const
    Qt3DRender::QStencilTestArgumentsData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciltestargumentsdata.html

    Parameters
    ----------

    other : QStencilTestArgumentsData
      Passed on as a value: Qt reads the C++
      Qt3DRender::QStencilTestArgumentsData, which stays Python's own.
    """
    #  Qt3DRender::QStencilTestArgumentsData::QStencilTestArgumentsData(const
    #      Qt3DRender::QStencilTestArgumentsData &other)
    self._noteCreation(QStencilTestArgumentsData, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender25QStencilTestArgumentsDataC1ERKS0_',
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
