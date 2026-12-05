"""
QSSGSceneDesc::Camera binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Camera to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QSSGSceneDesc
from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject


class Camera(QSSGSceneDesc.Node):
  """
  The cute side of Qt's QSSGSceneDesc::Camera: a plain Python object standing
  in front of one C++ QSSGSceneDesc::Camera.

  It is built on the cute 'QSSGSceneDesc::Node', as Qt's
  QSSGSceneDesc::Camera is built on Qt's QSSGSceneDesc::Node, and has
  everything that class has.

  C++ hands a QSSGSceneDesc::Camera around as a copy, so every C++
  QSSGSceneDesc::Camera behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::Camera yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Camera::~Camera()': the destructor: Python removes
    its C++ QSSGSceneDesc::Camera by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Camera is created at the first use, not by
    'QSSGSceneDesc::Camera(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Camera back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::Camera.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Camera'

  #  Qt's '~QSSGSceneDesc::Camera()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Camera behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc6CameraD1Ev'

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

  def __copy__(self) -> Camera:
    """
    Gives a new QSSGSceneDesc::Camera made by Qt's copy constructor: a C++
    QSSGSceneDesc::Camera of its own, which Python owns, holding what this
    one holds.
    """
    return Camera(self)

  def __deepcopy__(self, memo: dict) -> Camera:
    """As '__copy__': C++ copies a QSSGSceneDesc::Camera whole."""
    return Camera(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderGraphObject.Type)
  def __init__(self, rt: QSSGRenderGraphObject.Type) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Camera::Camera(RuntimeType
    rt)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-camera.html#Camera

    Parameters
    ----------

    rt : QSSGRenderGraphObject.Type
      Passed on as its number.
    """
    #  QSSGSceneDesc::Camera::Camera(RuntimeType rt)
    self._noteCreation(Camera, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils',
        'ritual_ZN13QSSGSceneDesc6CameraC1EN21QSSGRenderGraphObject4TypeE',
        rt.value,
    ))

  @overload(THIS)
  def __init__(self, other: Camera) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Camera::Camera(const
    QSSGSceneDesc::Camera &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-camera.html#Camera

    Parameters
    ----------

    other : Camera
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Camera, which
      stays Python's own.
    """
    #  QSSGSceneDesc::Camera::Camera(const QSSGSceneDesc::Camera &other)
    self._noteCreation(Camera, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc6CameraC1ERKS0_',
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
