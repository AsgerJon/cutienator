"""
QSGOpaqueTextureMaterialRhiShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgtexturematerial_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGOpaqueTextureMaterialRhiShader to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QSGMaterialShader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSGMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGMaterial = WAIT['QSGMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGOpaqueTextureMaterialRhiShader(QSGMaterialShader):
  """
  The cute side of Qt's QSGOpaqueTextureMaterialRhiShader: a plain Python
  object standing in front of one C++ QSGOpaqueTextureMaterialRhiShader.

  It is built on the cute 'QSGMaterialShader', as Qt's
  QSGOpaqueTextureMaterialRhiShader is built on Qt's QSGMaterialShader, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGOpaqueTextureMaterialRhiShader that has a ritual
  and that Python can call so far, 2 names in all: 'updateUniformData',
  'updateSampledImage'. It can be made from Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QSGOpaqueTextureMaterialRhiShader is created at the first use,
    not by 'QSGOpaqueTextureMaterialRhiShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGOpaqueTextureMaterialRhiShader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGOpaqueTextureMaterialRhiShader'

  #  What C++ makes a QSGOpaqueTextureMaterialRhiShader of, unasked, where a
  #  QSGOpaqueTextureMaterialRhiShader is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QSGOpaqueTextureMaterialRhiShader is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  A C++ QSGOpaqueTextureMaterialRhiShader Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGOpaqueTextureMaterialRhiShader'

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

  @overload(int)
  def __init__(self, viewCount: int) -> None:
    """
    Notes what was given, for Qt's
    'QSGOpaqueTextureMaterialRhiShader::QSGOpaqueTextureMaterialRhiShader(int
    viewCount)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerialrhishader.html

    Parameters
    ----------

    viewCount : int
      Passed on as it is.
    """
    #  QSGOpaqueTextureMaterialRhiShader::
    #      QSGOpaqueTextureMaterialRhiShader(int viewCount)
    self._noteCreation(
        QSGOpaqueTextureMaterialRhiShader, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN33QSGOpaqueTextureMaterialRhiShaderC1Ei',
            viewCount,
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
    QSGOpaqueTextureMaterialRhiShader::updateUniformData(RenderState &state,
    QSGMaterial *newMaterial, QSGMaterial *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerialrhishader.html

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
    #  bool QSGOpaqueTextureMaterialRhiShader::updateUniformData(RenderState
    #      &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
    ritual = (
        'ritual_ZN33QSGOpaqueTextureMaterialRhiShader17updateUniformDataERN'
        '17QSGMaterialShader11RenderStateEP11QSGMaterialS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN33QSGOpaqueTextureMaterialRhiShader17updateUniformD'
          'ataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_')
    return self.uglySide.call(
        ritual,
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
    QSGOpaqueTextureMaterialRhiShader::updateSampledImage(RenderState &state,
    int binding, QSGTexture **texture, QSGMaterial *newMaterial, QSGMaterial
    *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerialrhishader.html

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
    #  void QSGOpaqueTextureMaterialRhiShader::updateSampledImage(RenderState
    #      &state, int binding, QSGTexture **texture, QSGMaterial
    #      *newMaterial, QSGMaterial *oldMaterial)
    texture = self._memoryOf(texture, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN33QSGOpaqueTextureMaterialRhiShader18updateSampledImageER'
        'N17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS7_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN33QSGOpaqueTextureMaterialRhiShader18updateSampledI'
          'mageERN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMat'
          'erialS7_')
    self.uglySide.call(
        ritual,
        self._addressOf(state), binding, texture[0],
        self._addressOf(newMaterial), self._addressOf(oldMaterial),
    )
