"""
QSSGShaderDirectionalLightsUniformData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderDirectionalLightsUniformData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGShaderDirectionalLightsUniformData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderDirectionalLightsUniformData: a plain
  Python object standing in front of one C++
  QSSGShaderDirectionalLightsUniformData.

  C++ hands a QSSGShaderDirectionalLightsUniformData around as a copy, so
  every C++ QSSGShaderDirectionalLightsUniformData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGShaderDirectionalLightsUniformData yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderDirectionalLightsUniformData::
    ~QSSGShaderDirectionalLightsUniformData()': the destructor: Python
    removes its C++ QSSGShaderDirectionalLightsUniformData by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QSSGShaderDirectionalLightsUniformData is created at the first
    use, not by 'QSSGShaderDirectionalLightsUniformData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderDirectionalLightsUniformData back gives a
    copy the ritual made for Python, in a new cute
    QSSGShaderDirectionalLightsUniformData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderDirectionalLightsUniformData'

  #  Qt's '~QSSGShaderDirectionalLightsUniformData()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QSSGShaderDirectionalLightsUniformData behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QSSGShaderDirectionalLightsUniformDataD1Ev'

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

  def __copy__(self) -> QSSGShaderDirectionalLightsUniformData:
    """
    Gives a new QSSGShaderDirectionalLightsUniformData made by Qt's copy
    constructor: a C++ QSSGShaderDirectionalLightsUniformData of its own,
    which Python owns, holding what this one holds.
    """
    return QSSGShaderDirectionalLightsUniformData(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderDirectionalLightsUniformData:
    """As '__copy__': C++ copies a QSSGShaderDirectionalLightsUniformData whole."""
    return QSSGShaderDirectionalLightsUniformData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderDirectionalLightsUniformData::
    QSSGShaderDirectionalLightsUniformData()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderdirectionallightsuniformdata.html
    """
    #  QSSGShaderDirectionalLightsUniformData::
    #      QSSGShaderDirectionalLightsUniformData()
    self._noteCreation(
        QSSGShaderDirectionalLightsUniformData, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN38QSSGShaderDirectionalLightsUniformDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderDirectionalLightsUniformData) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderDirectionalLightsUniformData::
    QSSGShaderDirectionalLightsUniformData(const
    QSSGShaderDirectionalLightsUniformData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderdirectionallightsuniformdata.html

    Parameters
    ----------

    other : QSSGShaderDirectionalLightsUniformData
      Passed on as a value: Qt reads the C++
      QSSGShaderDirectionalLightsUniformData, which stays Python's own.
    """
    #  QSSGShaderDirectionalLightsUniformData::
    #      QSSGShaderDirectionalLightsUniformData(const
    #      QSSGShaderDirectionalLightsUniformData &other)
    self._noteCreation(
        QSSGShaderDirectionalLightsUniformData, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN38QSSGShaderDirectionalLightsUniformDataC1ERKS_',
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
