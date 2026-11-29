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
  can be made from Python, in 1 way; see '__init__'.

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
        QStencilOperationArgumentsPrivate, lambda: Rituals.call(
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
