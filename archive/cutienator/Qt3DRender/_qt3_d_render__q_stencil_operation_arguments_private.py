"""
Qt3DRender::QStencilOperationArgumentsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qstenciloperationarguments_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::QStencilOperationArgumentsPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import Qt3DRender


class QStencilOperationArgumentsPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DRender::QStencilOperationArgumentsPrivate: a
  plain Python object standing in front of one C++
  Qt3DRender::QStencilOperationArgumentsPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DRender::QStencilOperationArgumentsPrivate is built on Qt's
  QObjectPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DRender::QStencilOperationArgumentsPrivate yet. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QStencilOperationArgumentsPrivate that Python can read are
  attributes, 4 in all: 'm_face', 'm_stencilTestFailureOperation',
  'm_depthTestFailureOperation', 'm_allTestsPassOperation'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QStencilOperationArgumentsPrivate::
    ~QStencilOperationArgumentsPrivate()': the destructor: Python never
    removes a C++ Qt3DRender::QStencilOperationArgumentsPrivate.

  What to expect
  --------------

  - The C++ Qt3DRender::QStencilOperationArgumentsPrivate is created at the
    first use, not by 'Qt3DRender::QStencilOperationArgumentsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::QStencilOperationArgumentsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QStencilOperationArgumentsPrivate'

  #  What C++ makes a Qt3DRender::QStencilOperationArgumentsPrivate of,
  #  unasked, where a Qt3DRender::QStencilOperationArgumentsPrivate is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a
  #  Qt3DRender::QStencilOperationArgumentsPrivate is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('Qt3DRender.QStencilOperationArguments.FaceMode',)

  #  A C++ Qt3DRender::QStencilOperationArgumentsPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QStencilOperationArgumentsPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QStencilOperationArgumentsPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_face = Field()
  m_stencilTestFailureOperation = Field()
  m_depthTestFailureOperation = Field()
  m_allTestsPassOperation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_face.GET
  def _getM_face(self) -> Qt3DRender.QStencilOperationArguments.FaceMode:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments::FaceMode
    Qt3DRender::QStencilOperationArgumentsPrivate::m_face'.
    """
    #  reads the data member QStencilOperationArguments::FaceMode
    #      Qt3DRender::QStencilOperationArgumentsPrivate::m_face
    return Qt3DRender.QStencilOperationArguments.FaceMode(self.uglySide.call(
        'ritual_get_10Qt3DRender33QStencilOperationArgumentsPrivate6m_face',
    ))

  @m_stencilTestFailureOperation.GET
  def _getM_stencilTestFailureOperation(
      self,
  ) -> Qt3DRender.QStencilOperationArguments.Operation:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsPrivate::m_stencilTestFailureOperation'.
    """
    #  reads the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsPrivate::
    #      m_stencilTestFailureOperation
    return Qt3DRender.QStencilOperationArguments.Operation(
        self.uglySide.call(
            'ritual_get_10Qt3DRender33QStencilOperationArgumentsPrivate29m_'
            'stencilTestFailureOperation',
        ))

  @m_depthTestFailureOperation.GET
  def _getM_depthTestFailureOperation(
      self,
  ) -> Qt3DRender.QStencilOperationArguments.Operation:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsPrivate::m_depthTestFailureOperation'.
    """
    #  reads the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsPrivate::
    #      m_depthTestFailureOperation
    return Qt3DRender.QStencilOperationArguments.Operation(
        self.uglySide.call(
            'ritual_get_10Qt3DRender33QStencilOperationArgumentsPrivate27m_'
            'depthTestFailureOperation',
        ))

  @m_allTestsPassOperation.GET
  def _getM_allTestsPassOperation(
      self,
  ) -> Qt3DRender.QStencilOperationArguments.Operation:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsPrivate::m_allTestsPassOperation'.
    """
    #  reads the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsPrivate::
    #      m_allTestsPassOperation
    return Qt3DRender.QStencilOperationArguments.Operation(
        self.uglySide.call(
            'ritual_get_10Qt3DRender33QStencilOperationArgumentsPrivate23m_'
            'allTestsPassOperation',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_face.SET
  def _setM_face(
      self,
      value: Qt3DRender.QStencilOperationArguments.FaceMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QStencilOperationArguments::FaceMode
    Qt3DRender::QStencilOperationArgumentsPrivate::m_face'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArguments.FaceMode):
      raise TypeException(
          'm_face', value, Qt3DRender.QStencilOperationArguments.FaceMode)
    #  writes the data member QStencilOperationArguments::FaceMode
    #      Qt3DRender::QStencilOperationArgumentsPrivate::m_face
    self.uglySide.call(
        'ritual_set_10Qt3DRender33QStencilOperationArgumentsPrivate6m_face',
        value.value,
    )

  @m_stencilTestFailureOperation.SET
  def _setM_stencilTestFailureOperation(
      self,
      value: Qt3DRender.QStencilOperationArguments.Operation,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsPrivate::m_stencilTestFailureOperation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArguments.Operation):
      raise TypeException(
          'm_stencilTestFailureOperation', value, Qt3DRender.QStencilOperationArguments.Operation)
    #  writes the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsPrivate::
    #      m_stencilTestFailureOperation
    self.uglySide.call(
        'ritual_set_10Qt3DRender33QStencilOperationArgumentsPrivate29m_sten'
        'cilTestFailureOperation',
        value.value,
    )

  @m_depthTestFailureOperation.SET
  def _setM_depthTestFailureOperation(
      self,
      value: Qt3DRender.QStencilOperationArguments.Operation,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsPrivate::m_depthTestFailureOperation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArguments.Operation):
      raise TypeException(
          'm_depthTestFailureOperation', value, Qt3DRender.QStencilOperationArguments.Operation)
    #  writes the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsPrivate::
    #      m_depthTestFailureOperation
    self.uglySide.call(
        'ritual_set_10Qt3DRender33QStencilOperationArgumentsPrivate27m_dept'
        'hTestFailureOperation',
        value.value,
    )

  @m_allTestsPassOperation.SET
  def _setM_allTestsPassOperation(
      self,
      value: Qt3DRender.QStencilOperationArguments.Operation,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilOperationArguments::Operation
    Qt3DRender::QStencilOperationArgumentsPrivate::m_allTestsPassOperation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArguments.Operation):
      raise TypeException(
          'm_allTestsPassOperation', value, Qt3DRender.QStencilOperationArguments.Operation)
    #  writes the data member QStencilOperationArguments::Operation
    #      Qt3DRender::QStencilOperationArgumentsPrivate::
    #      m_allTestsPassOperation
    self.uglySide.call(
        'ritual_set_10Qt3DRender33QStencilOperationArgumentsPrivate23m_allT'
        'estsPassOperation',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt3DRender.QStencilOperationArguments.FaceMode)
  def __init__(
      self,
      mode: Qt3DRender.QStencilOperationArguments.FaceMode,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilOperationArgumentsPrivate::
    QStencilOperationArgumentsPrivate(QStencilOperationArguments::FaceMode
    mode)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciloperationargumentsprivate.html

    Parameters
    ----------

    mode : Qt3DRender.QStencilOperationArguments.FaceMode
      Passed on as its number.
    """
    #  Qt3DRender::QStencilOperationArgumentsPrivate::
    #      QStencilOperationArgumentsPrivate(QStencilOperationArguments::
    #      FaceMode mode)
    self._noteCreation(
        QStencilOperationArgumentsPrivate, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender33QStencilOperationArgumentsPrivateC1ENS_'
            '26QStencilOperationArguments8FaceModeE',
            mode.value,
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
