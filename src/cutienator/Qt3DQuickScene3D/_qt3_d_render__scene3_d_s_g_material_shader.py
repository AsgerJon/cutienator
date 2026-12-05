"""
Qt3DRender::Scene3DSGMaterialShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3dsgmaterialshader_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Scene3DSGMaterialShader to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtQuick import QSGMaterialShader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtQuick import QSGMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGMaterial = WAIT['QSGMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scene3DSGMaterialShader(QSGMaterialShader):
  """
  The cute side of Qt's Qt3DRender::Scene3DSGMaterialShader: a plain Python
  object standing in front of one C++ Qt3DRender::Scene3DSGMaterialShader.

  It is built on the cute 'QSGMaterialShader', as Qt's
  Qt3DRender::Scene3DSGMaterialShader is built on Qt's QSGMaterialShader, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Scene3DSGMaterialShader that has a
  ritual and that Python can call so far, 2 names in all:
  'updateUniformData', 'updateSampledImage'. It can be made from Python, in 1
  way; see '__init__'.

  What to expect
  --------------

  - The C++ Qt3DRender::Scene3DSGMaterialShader is created at the first use,
    not by 'Qt3DRender::Scene3DSGMaterialShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Scene3DSGMaterialShader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Scene3DSGMaterialShader'

  #  A C++ Qt3DRender::Scene3DSGMaterialShader Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Scene3DSGMaterialShader'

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Scene3DSGMaterialShader::Scene3DSGMaterialShader()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3dsgmaterialshader.html
    """
    #  Qt3DRender::Scene3DSGMaterialShader::Scene3DSGMaterialShader()
    self._noteCreation(Scene3DSGMaterialShader, lambda: Rituals.callFrom(
        'Qt3DQuickScene3D',
        'ritual_ZN10Qt3DRender23Scene3DSGMaterialShaderC1Ev',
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

  @overload(QSGMaterialShader.RenderState, QSGMaterial, QSGMaterial)
  @overload(QSGMaterialShader.RenderState, QSGMaterial, NoneType)
  @overload(QSGMaterialShader.RenderState, NoneType, QSGMaterial)
  @overload(QSGMaterialShader.RenderState, NoneType, NoneType)
  def updateUniformData(
      self,
      state: QSGMaterialShader.RenderState,
      newMaterial: Optional[QSGMaterial],
      oldMaterial: Optional[QSGMaterial],
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Scene3DSGMaterialShader::updateUniformData(RenderState
    &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3dsgmaterialshader.html

    Parameters
    ----------

    state : QSGMaterialShader.RenderState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    newMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool
    #      Qt3DRender::Scene3DSGMaterialShader::updateUniformData(RenderState
    #      &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender23Scene3DSGMaterialShader17updateUniformDataE'
        'RN17QSGMaterialShader11RenderStateEP11QSGMaterialS5_',
        self._addressOf(state), self._addressOf(newMaterial),
        self._addressOf(oldMaterial),
    )

  @overload(
      QSGMaterialShader.RenderState, int, object, QSGMaterial, QSGMaterial,
  )
  @overload(
      QSGMaterialShader.RenderState, int, object, QSGMaterial, NoneType,
  )
  @overload(
      QSGMaterialShader.RenderState, int, object, NoneType, QSGMaterial,
  )
  @overload(QSGMaterialShader.RenderState, int, object, NoneType, NoneType)
  def updateSampledImage(
      self,
      state: QSGMaterialShader.RenderState,
      binding: int,
      texture: object,
      newMaterial: Optional[QSGMaterial],
      oldMaterial: Optional[QSGMaterial],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Scene3DSGMaterialShader::updateSampledImage(RenderState
    &state, int binding, QSGTexture **texture, QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3dsgmaterialshader.html

    Parameters
    ----------

    state : QSGMaterialShader.RenderState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    binding : int
      Passed on as it is.

    texture : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    newMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Scene3DSGMaterialShader::updateSampledImage(
    #      RenderState &state, int binding, QSGTexture **texture, QSGMaterial
    #      *newMaterial, QSGMaterial *oldMaterial)
    texture = self._memoryOf(texture, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender23Scene3DSGMaterialShader18updateSampledImage'
        'ERN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS'
        '8_',
        self._addressOf(state), binding, texture[0],
        self._addressOf(newMaterial), self._addressOf(oldMaterial),
    )
