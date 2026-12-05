"""
QSSGShaderLightsUniformData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderLightsUniformData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGShaderLightsUniformData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderLightsUniformData: a plain Python object
  standing in front of one C++ QSSGShaderLightsUniformData.

  C++ hands a QSSGShaderLightsUniformData around as a copy, so every C++
  QSSGShaderLightsUniformData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGShaderLightsUniformData yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderLightsUniformData::~QSSGShaderLightsUniformData()': the
    destructor: Python removes its C++ QSSGShaderLightsUniformData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGShaderLightsUniformData is created at the first use, not by
    'QSSGShaderLightsUniformData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderLightsUniformData back gives a copy the
    ritual made for Python, in a new cute QSSGShaderLightsUniformData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderLightsUniformData'

  #  Qt's '~QSSGShaderLightsUniformData()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGShaderLightsUniformData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QSSGShaderLightsUniformDataD1Ev'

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

  def __copy__(self) -> QSSGShaderLightsUniformData:
    """
    Gives a new QSSGShaderLightsUniformData made by Qt's copy constructor: a
    C++ QSSGShaderLightsUniformData of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGShaderLightsUniformData(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderLightsUniformData:
    """As '__copy__': C++ copies a QSSGShaderLightsUniformData whole."""
    return QSSGShaderLightsUniformData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderLightsUniformData::QSSGShaderLightsUniformData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlightsuniformdata.html
    """
    #  QSSGShaderLightsUniformData::QSSGShaderLightsUniformData()
    self._noteCreation(QSSGShaderLightsUniformData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN27QSSGShaderLightsUniformDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderLightsUniformData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderLightsUniformData::QSSGShaderLightsUniformData(const
    QSSGShaderLightsUniformData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlightsuniformdata.html

    Parameters
    ----------

    other : QSSGShaderLightsUniformData
      Passed on as a value: Qt reads the C++ QSSGShaderLightsUniformData,
      which stays Python's own.
    """
    #  QSSGShaderLightsUniformData::QSSGShaderLightsUniformData(const
    #      QSSGShaderLightsUniformData &other)
    self._noteCreation(QSSGShaderLightsUniformData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN27QSSGShaderLightsUniformDataC1ERKS_',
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
