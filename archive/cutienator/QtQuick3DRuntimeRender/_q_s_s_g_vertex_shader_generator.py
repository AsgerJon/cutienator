"""
QSSGVertexShaderGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercodegenerator_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGVertexShaderGenerator to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QSSGStageGeneratorBase


class QSSGVertexShaderGenerator(QSSGStageGeneratorBase):
  """
  The cute side of Qt's QSSGVertexShaderGenerator: a plain Python object
  standing in front of one C++ QSSGVertexShaderGenerator.

  It is built on the cute 'QSSGStageGeneratorBase', as Qt's
  QSSGVertexShaderGenerator is built on Qt's QSSGStageGeneratorBase, and has
  everything that class has.

  C++ hands a QSSGVertexShaderGenerator around as a copy, so every C++
  QSSGVertexShaderGenerator behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGVertexShaderGenerator yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGVertexShaderGenerator::~QSSGVertexShaderGenerator()': the
    destructor: Python removes its C++ QSSGVertexShaderGenerator by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGVertexShaderGenerator is created at the first use, not by
    'QSSGVertexShaderGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGVertexShaderGenerator back gives a copy the
    ritual made for Python, in a new cute QSSGVertexShaderGenerator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGVertexShaderGenerator'

  #  Qt's '~QSSGVertexShaderGenerator()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGVertexShaderGenerator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QSSGVertexShaderGeneratorD1Ev'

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

  def __copy__(self) -> QSSGVertexShaderGenerator:
    """
    Gives a new QSSGVertexShaderGenerator made by Qt's copy constructor: a
    C++ QSSGVertexShaderGenerator of its own, which Python owns, holding what
    this one holds.
    """
    return QSSGVertexShaderGenerator(self)

  def __deepcopy__(self, memo: dict) -> QSSGVertexShaderGenerator:
    """As '__copy__': C++ copies a QSSGVertexShaderGenerator whole."""
    return QSSGVertexShaderGenerator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGVertexShaderGenerator::QSSGVertexShaderGenerator()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgvertexshadergenerator.html
    """
    #  QSSGVertexShaderGenerator::QSSGVertexShaderGenerator()
    self._noteCreation(QSSGVertexShaderGenerator, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN25QSSGVertexShaderGeneratorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGVertexShaderGenerator) -> None:
    """
    Notes what was given, for Qt's
    'QSSGVertexShaderGenerator::QSSGVertexShaderGenerator(const
    QSSGVertexShaderGenerator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgvertexshadergenerator.html

    Parameters
    ----------

    other : QSSGVertexShaderGenerator
      Passed on as a value: Qt reads the C++ QSSGVertexShaderGenerator, which
      stays Python's own.
    """
    #  QSSGVertexShaderGenerator::QSSGVertexShaderGenerator(const
    #      QSSGVertexShaderGenerator &other)
    self._noteCreation(QSSGVertexShaderGenerator, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGVertexShaderGeneratorC1ERKS_',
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
