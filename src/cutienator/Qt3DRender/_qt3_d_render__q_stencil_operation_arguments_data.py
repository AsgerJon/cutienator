"""
Qt3DRender::QStencilOperationArgumentsData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qstenciloperationarguments_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::QStencilOperationArgumentsData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import Qt3DRender


class QStencilOperationArgumentsData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QStencilOperationArgumentsData: a plain
  Python object standing in front of one C++
  Qt3DRender::QStencilOperationArgumentsData.

  C++ hands a Qt3DRender::QStencilOperationArgumentsData around as a copy, so
  every C++ Qt3DRender::QStencilOperationArgumentsData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QStencilOperationArgumentsData yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QStencilOperationArgumentsData that Python can read are
  attributes, 4 in all: 'face', 'stencilTestFailureOperation',
  'depthTestFailureOperation', 'allTestsPassOperation'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QStencilOperationArgumentsData::
    ~QStencilOperationArgumentsData()': the destructor: Python removes its
    C++ Qt3DRender::QStencilOperationArgumentsData by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QStencilOperationArgumentsData is created at the
    first use, not by 'Qt3DRender::QStencilOperationArgumentsData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QStencilOperationArgumentsData back gives
    a copy the ritual made for Python, in a new cute
    Qt3DRender::QStencilOperationArgumentsData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QStencilOperationArgumentsData'

  #  Qt's '~Qt3DRender::QStencilOperationArgumentsData()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DRender::QStencilOperationArgumentsData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender30QStencilOperationArgumentsDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QStencilOperationArgumentsData,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  face = Field()
  stencilTestFailureOperation = Field()
  depthTestFailureOperation = Field()
  allTestsPassOperation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @face.GET
  def _getFace(self) -> Qt3DRender.QStencilOperationArguments.FaceMode:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments::FaceMode
    Qt3DRender::QStencilOperationArgumentsData::face'.
    """
    #  reads the data member QStencilOperationArguments::FaceMode
    #      Qt3DRender::QStencilOperationArgumentsData::face
    return Qt3DRender.QStencilOperationArguments.FaceMode(self.uglySide.call(
        'ritual_get_10Qt3DRender30QStencilOperationArgumentsData4face',
    ))

  @stencilTestFailureOperation.GET
  def _getStencilTestFailureOperation(
      self,
  ) -> Qt3DRender.QStencilOperationArguments.Operation:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsData::stencilTestFailureOperation'.
    """
    #  reads the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsData::
    #      stencilTestFailureOperation
    return Qt3DRender.QStencilOperationArguments.Operation(
        self.uglySide.call(
            'ritual_get_10Qt3DRender30QStencilOperationArgumentsData27stenc'
            'ilTestFailureOperation',
        ))

  @depthTestFailureOperation.GET
  def _getDepthTestFailureOperation(
      self,
  ) -> Qt3DRender.QStencilOperationArguments.Operation:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsData::depthTestFailureOperation'.
    """
    #  reads the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsData::
    #      depthTestFailureOperation
    return Qt3DRender.QStencilOperationArguments.Operation(
        self.uglySide.call(
            'ritual_get_10Qt3DRender30QStencilOperationArgumentsData25depth'
            'TestFailureOperation',
        ))

  @allTestsPassOperation.GET
  def _getAllTestsPassOperation(
      self,
  ) -> Qt3DRender.QStencilOperationArguments.Operation:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsData::allTestsPassOperation'.
    """
    #  reads the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsData::allTestsPassOperation
    return Qt3DRender.QStencilOperationArguments.Operation(
        self.uglySide.call(
            'ritual_get_10Qt3DRender30QStencilOperationArgumentsData21allTe'
            'stsPassOperation',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @face.SET
  def _setFace(
      self,
      value: Qt3DRender.QStencilOperationArguments.FaceMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QStencilOperationArguments::FaceMode
    Qt3DRender::QStencilOperationArgumentsData::face'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArguments.FaceMode):
      raise TypeException(
          'face', value, Qt3DRender.QStencilOperationArguments.FaceMode)
    #  writes the data member QStencilOperationArguments::FaceMode
    #      Qt3DRender::QStencilOperationArgumentsData::face
    self.uglySide.call(
        'ritual_set_10Qt3DRender30QStencilOperationArgumentsData4face',
        value.value,
    )

  @stencilTestFailureOperation.SET
  def _setStencilTestFailureOperation(
      self,
      value: Qt3DRender.QStencilOperationArguments.Operation,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsData::stencilTestFailureOperation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArguments.Operation):
      raise TypeException(
          'stencilTestFailureOperation', value, Qt3DRender.QStencilOperationArguments.Operation)
    #  writes the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsData::
    #      stencilTestFailureOperation
    self.uglySide.call(
        'ritual_set_10Qt3DRender30QStencilOperationArgumentsData27stencilTe'
        'stFailureOperation',
        value.value,
    )

  @depthTestFailureOperation.SET
  def _setDepthTestFailureOperation(
      self,
      value: Qt3DRender.QStencilOperationArguments.Operation,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsData::depthTestFailureOperation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArguments.Operation):
      raise TypeException(
          'depthTestFailureOperation', value, Qt3DRender.QStencilOperationArguments.Operation)
    #  writes the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsData::
    #      depthTestFailureOperation
    self.uglySide.call(
        'ritual_set_10Qt3DRender30QStencilOperationArgumentsData25depthTest'
        'FailureOperation',
        value.value,
    )

  @allTestsPassOperation.SET
  def _setAllTestsPassOperation(
      self,
      value: Qt3DRender.QStencilOperationArguments.Operation,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsData::allTestsPassOperation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArguments.Operation):
      raise TypeException(
          'allTestsPassOperation', value, Qt3DRender.QStencilOperationArguments.Operation)
    #  writes the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsData::allTestsPassOperation
    self.uglySide.call(
        'ritual_set_10Qt3DRender30QStencilOperationArgumentsData21allTestsP'
        'assOperation',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStencilOperationArgumentsData:
    """
    Gives a new Qt3DRender::QStencilOperationArgumentsData made by Qt's copy
    constructor: a C++ Qt3DRender::QStencilOperationArgumentsData of its own,
    which Python owns, holding what this one holds.
    """
    return QStencilOperationArgumentsData(self)

  def __deepcopy__(self, memo: dict) -> QStencilOperationArgumentsData:
    """As '__copy__': C++ copies a Qt3DRender::QStencilOperationArgumentsData whole."""
    return QStencilOperationArgumentsData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilOperationArgumentsData::
    QStencilOperationArgumentsData()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciloperationargumentsdata.html
    """
    #  Qt3DRender::QStencilOperationArgumentsData::
    #      QStencilOperationArgumentsData()
    self._noteCreation(
        QStencilOperationArgumentsData, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender30QStencilOperationArgumentsDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QStencilOperationArgumentsData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilOperationArgumentsData::
    QStencilOperationArgumentsData(const
    Qt3DRender::QStencilOperationArgumentsData &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciloperationargumentsdata.html

    Parameters
    ----------

    other : QStencilOperationArgumentsData
      Passed on as a value: Qt reads the C++
      Qt3DRender::QStencilOperationArgumentsData, which stays Python's own.
    """
    #  Qt3DRender::QStencilOperationArgumentsData::
    #      QStencilOperationArgumentsData(const
    #      Qt3DRender::QStencilOperationArgumentsData &other)
    self._noteCreation(
        QStencilOperationArgumentsData, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender30QStencilOperationArgumentsDataC1ERKS0_',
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
