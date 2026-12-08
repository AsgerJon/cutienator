"""
QSSGSceneDesc::Light binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Light to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QSSGSceneDesc
from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject


class Light(QSSGSceneDesc.Node):
  """
  The cute side of Qt's QSSGSceneDesc::Light: a plain Python object standing
  in front of one C++ QSSGSceneDesc::Light.

  It is built on the cute 'QSSGSceneDesc::Node', as Qt's QSSGSceneDesc::Light
  is built on Qt's QSSGSceneDesc::Node, and has everything that class has.

  C++ hands a QSSGSceneDesc::Light around as a copy, so every C++
  QSSGSceneDesc::Light behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::Light yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Light::~Light()': the destructor: Python removes its
    C++ QSSGSceneDesc::Light by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Light is created at the first use, not by
    'QSSGSceneDesc::Light(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Light back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::Light.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Light'

  #  Qt's '~QSSGSceneDesc::Light()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Light behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc5LightD1Ev'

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

  def __copy__(self) -> Light:
    """
    Gives a new QSSGSceneDesc::Light made by Qt's copy constructor: a C++
    QSSGSceneDesc::Light of its own, which Python owns, holding what this one
    holds.
    """
    return Light(self)

  def __deepcopy__(self, memo: dict) -> Light:
    """As '__copy__': C++ copies a QSSGSceneDesc::Light whole."""
    return Light(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderGraphObject.Type)
  def __init__(self, rt: QSSGRenderGraphObject.Type) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Light::Light(RuntimeType
    rt)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-light.html#Light

    Parameters
    ----------

    rt : QSSGRenderGraphObject.Type
      Passed on as its number.
    """
    #  QSSGSceneDesc::Light::Light(RuntimeType rt)
    self._noteCreation(Light, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils',
        'ritual_ZN13QSSGSceneDesc5LightC1EN21QSSGRenderGraphObject4TypeE',
        rt.value,
    ))

  @overload(THIS)
  def __init__(self, other: Light) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Light::Light(const
    QSSGSceneDesc::Light &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-light.html#Light

    Parameters
    ----------

    other : Light
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Light, which
      stays Python's own.
    """
    #  QSSGSceneDesc::Light::Light(const QSSGSceneDesc::Light &other)
    self._noteCreation(Light, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc5LightC1ERKS0_',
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
