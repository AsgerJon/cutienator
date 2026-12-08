"""
Qt3DExtras::QText2DMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qtext2dmaterial_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QText2DMaterialPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DRender import Qt3DRender
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QText2DMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QText2DMaterialPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QText2DMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QText2DMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QText2DMaterialPrivate that has a ritual
  and that Python can call so far, 2 names in all: 'init', 'q_func'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QText2DMaterialPrivate that Python can read are attributes, 19
  in all: 'm_effect', 'm_distanceFieldTexture', 'm_textureParameter',
  'm_textureSizeParameter', 'm_colorParameter', 'm_gl3Technique',
  'm_gl2Technique', 'm_es2Technique', 'm_rhiTechnique', 'm_gl3RenderPass',
  'm_gl2RenderPass', 'm_es2RenderPass', 'm_rhiRenderPass',
  'm_rhiShaderProgram', 'm_gl3ShaderProgram', 'm_gl2es2ShaderProgram',
  'm_blend', 'm_blendArgs', 'm_depthTest'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QText2DMaterial *Qt3DExtras::QText2DMaterialPrivate::q_func()
    const': takes in Python what 'QText2DMaterial
    *Qt3DExtras::QText2DMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QText2DMaterialPrivate is created at the first use,
    not by 'Qt3DExtras::QText2DMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QText2DMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QText2DMaterialPrivate'

  #  A C++ Qt3DExtras::QText2DMaterialPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QText2DMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QText2DMaterialPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_effect = Field()
  m_distanceFieldTexture = Field()
  m_textureParameter = Field()
  m_textureSizeParameter = Field()
  m_colorParameter = Field()
  m_gl3Technique = Field()
  m_gl2Technique = Field()
  m_es2Technique = Field()
  m_rhiTechnique = Field()
  m_gl3RenderPass = Field()
  m_gl2RenderPass = Field()
  m_es2RenderPass = Field()
  m_rhiRenderPass = Field()
  m_rhiShaderProgram = Field()
  m_gl3ShaderProgram = Field()
  m_gl2es2ShaderProgram = Field()
  m_blend = Field()
  m_blendArgs = Field()
  m_depthTest = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effect.GET
  def _getM_effect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QText2DMaterialPrivate::m_effect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QText2DMaterialPrivate::m_effect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate8m_effect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_distanceFieldTexture.GET
  def _getM_distanceFieldTexture(
      self,
  ) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QText2DMaterialPrivate::m_distanceFieldTexture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QText2DMaterialPrivate::m_distanceFieldTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate22m_distanceFieldTe'
        'xture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_textureParameter.GET
  def _getM_textureParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QText2DMaterialPrivate::m_textureParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QText2DMaterialPrivate::m_textureParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate18m_textureParamete'
        'r',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureSizeParameter.GET
  def _getM_textureSizeParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QText2DMaterialPrivate::m_textureSizeParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QText2DMaterialPrivate::m_textureSizeParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate22m_textureSizePara'
        'meter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_colorParameter.GET
  def _getM_colorParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QText2DMaterialPrivate::m_colorParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QText2DMaterialPrivate::m_colorParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate16m_colorParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_gl3Technique.GET
  def _getM_gl3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QText2DMaterialPrivate::m_gl3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate14m_gl3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_gl2Technique.GET
  def _getM_gl2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QText2DMaterialPrivate::m_gl2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate14m_gl2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_es2Technique.GET
  def _getM_es2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QText2DMaterialPrivate::m_es2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QText2DMaterialPrivate::m_es2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate14m_es2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_rhiTechnique.GET
  def _getM_rhiTechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QText2DMaterialPrivate::m_rhiTechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QText2DMaterialPrivate::m_rhiTechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate14m_rhiTechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_gl3RenderPass.GET
  def _getM_gl3RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QText2DMaterialPrivate::m_gl3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate15m_gl3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_gl2RenderPass.GET
  def _getM_gl2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QText2DMaterialPrivate::m_gl2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate15m_gl2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_es2RenderPass.GET
  def _getM_es2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QText2DMaterialPrivate::m_es2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QText2DMaterialPrivate::m_es2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate15m_es2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_rhiRenderPass.GET
  def _getM_rhiRenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QText2DMaterialPrivate::m_rhiRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QText2DMaterialPrivate::m_rhiRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate15m_rhiRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_rhiShaderProgram.GET
  def _getM_rhiShaderProgram(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QText2DMaterialPrivate::m_rhiShaderProgram'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QText2DMaterialPrivate::m_rhiShaderProgram
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate18m_rhiShaderProgra'
        'm',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_gl3ShaderProgram.GET
  def _getM_gl3ShaderProgram(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QText2DMaterialPrivate::m_gl3ShaderProgram'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl3ShaderProgram
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate18m_gl3ShaderProgra'
        'm',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_gl2es2ShaderProgram.GET
  def _getM_gl2es2ShaderProgram(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QText2DMaterialPrivate::m_gl2es2ShaderProgram'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl2es2ShaderProgram
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate21m_gl2es2ShaderPro'
        'gram',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_blend.GET
  def _getM_blend(self) -> Optional[Qt3DRender.QBlendEquation]:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquation *
    Qt3DExtras::QText2DMaterialPrivate::m_blend'.
    """
    #  reads the data member Qt3DRender::QBlendEquation *
    #      Qt3DExtras::QText2DMaterialPrivate::m_blend
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate7m_blend',
    )
    return Qt3DRender.QBlendEquation._cuteAt(address)

  @m_blendArgs.GET
  def _getM_blendArgs(self) -> Optional[Qt3DRender.QBlendEquationArguments]:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquationArguments *
    Qt3DExtras::QText2DMaterialPrivate::m_blendArgs'.
    """
    #  reads the data member Qt3DRender::QBlendEquationArguments *
    #      Qt3DExtras::QText2DMaterialPrivate::m_blendArgs
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate11m_blendArgs',
    )
    return Qt3DRender.QBlendEquationArguments._cuteAt(address)

  @m_depthTest.GET
  def _getM_depthTest(self) -> Optional[Qt3DRender.QDepthTest]:
    """
    Reads Qt's data member 'Qt3DRender::QDepthTest *
    Qt3DExtras::QText2DMaterialPrivate::m_depthTest'.
    """
    #  reads the data member Qt3DRender::QDepthTest *
    #      Qt3DExtras::QText2DMaterialPrivate::m_depthTest
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QText2DMaterialPrivate11m_depthTest',
    )
    return Qt3DRender.QDepthTest._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effect.SET
  def _setM_effect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QText2DMaterialPrivate::m_effect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException('m_effect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QText2DMaterialPrivate::m_effect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate8m_effect',
        self._addressOf(value),
    )

  @m_distanceFieldTexture.SET
  def _setM_distanceFieldTexture(
      self,
      value: Qt3DRender.QAbstractTexture,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QText2DMaterialPrivate::m_distanceFieldTexture'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_distanceFieldTexture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QText2DMaterialPrivate::m_distanceFieldTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate22m_distanceFieldTe'
        'xture',
        self._addressOf(value),
    )

  @m_textureParameter.SET
  def _setM_textureParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QText2DMaterialPrivate::m_textureParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QText2DMaterialPrivate::m_textureParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate18m_textureParamete'
        'r',
        self._addressOf(value),
    )

  @m_textureSizeParameter.SET
  def _setM_textureSizeParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QText2DMaterialPrivate::m_textureSizeParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureSizeParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QText2DMaterialPrivate::m_textureSizeParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate22m_textureSizePara'
        'meter',
        self._addressOf(value),
    )

  @m_colorParameter.SET
  def _setM_colorParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QText2DMaterialPrivate::m_colorParameter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_colorParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QText2DMaterialPrivate::m_colorParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate16m_colorParameter',
        self._addressOf(value),
    )

  @m_gl3Technique.SET
  def _setM_gl3Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QText2DMaterialPrivate::m_gl3Technique'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_gl3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate14m_gl3Technique',
        self._addressOf(value),
    )

  @m_gl2Technique.SET
  def _setM_gl2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QText2DMaterialPrivate::m_gl2Technique'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_gl2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate14m_gl2Technique',
        self._addressOf(value),
    )

  @m_es2Technique.SET
  def _setM_es2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QText2DMaterialPrivate::m_es2Technique'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_es2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QText2DMaterialPrivate::m_es2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate14m_es2Technique',
        self._addressOf(value),
    )

  @m_rhiTechnique.SET
  def _setM_rhiTechnique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QText2DMaterialPrivate::m_rhiTechnique'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_rhiTechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QText2DMaterialPrivate::m_rhiTechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate14m_rhiTechnique',
        self._addressOf(value),
    )

  @m_gl3RenderPass.SET
  def _setM_gl3RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QText2DMaterialPrivate::m_gl3RenderPass'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_gl3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate15m_gl3RenderPass',
        self._addressOf(value),
    )

  @m_gl2RenderPass.SET
  def _setM_gl2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QText2DMaterialPrivate::m_gl2RenderPass'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_gl2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate15m_gl2RenderPass',
        self._addressOf(value),
    )

  @m_es2RenderPass.SET
  def _setM_es2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QText2DMaterialPrivate::m_es2RenderPass'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_es2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QText2DMaterialPrivate::m_es2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate15m_es2RenderPass',
        self._addressOf(value),
    )

  @m_rhiRenderPass.SET
  def _setM_rhiRenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QText2DMaterialPrivate::m_rhiRenderPass'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_rhiRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QText2DMaterialPrivate::m_rhiRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate15m_rhiRenderPass',
        self._addressOf(value),
    )

  @m_rhiShaderProgram.SET
  def _setM_rhiShaderProgram(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QText2DMaterialPrivate::m_rhiShaderProgram'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_rhiShaderProgram', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QText2DMaterialPrivate::m_rhiShaderProgram
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate18m_rhiShaderProgra'
        'm',
        self._addressOf(value),
    )

  @m_gl3ShaderProgram.SET
  def _setM_gl3ShaderProgram(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QText2DMaterialPrivate::m_gl3ShaderProgram'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_gl3ShaderProgram', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl3ShaderProgram
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate18m_gl3ShaderProgra'
        'm',
        self._addressOf(value),
    )

  @m_gl2es2ShaderProgram.SET
  def _setM_gl2es2ShaderProgram(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QText2DMaterialPrivate::m_gl2es2ShaderProgram'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_gl2es2ShaderProgram', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QText2DMaterialPrivate::m_gl2es2ShaderProgram
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate21m_gl2es2ShaderPro'
        'gram',
        self._addressOf(value),
    )

  @m_blend.SET
  def _setM_blend(self, value: Qt3DRender.QBlendEquation) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquation *
    Qt3DExtras::QText2DMaterialPrivate::m_blend'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QBlendEquation, NoneType)):
      raise TypeException(
          'm_blend', value, Qt3DRender.QBlendEquation, NoneType)
    #  writes the data member Qt3DRender::QBlendEquation *
    #      Qt3DExtras::QText2DMaterialPrivate::m_blend
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate7m_blend',
        self._addressOf(value),
    )

  @m_blendArgs.SET
  def _setM_blendArgs(
      self,
      value: Qt3DRender.QBlendEquationArguments,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquationArguments *
    Qt3DExtras::QText2DMaterialPrivate::m_blendArgs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QBlendEquationArguments, NoneType)):
      raise TypeException(
          'm_blendArgs', value, Qt3DRender.QBlendEquationArguments, NoneType)
    #  writes the data member Qt3DRender::QBlendEquationArguments *
    #      Qt3DExtras::QText2DMaterialPrivate::m_blendArgs
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate11m_blendArgs',
        self._addressOf(value),
    )

  @m_depthTest.SET
  def _setM_depthTest(self, value: Qt3DRender.QDepthTest) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QDepthTest *
    Qt3DExtras::QText2DMaterialPrivate::m_depthTest'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QDepthTest, NoneType)):
      raise TypeException(
          'm_depthTest', value, Qt3DRender.QDepthTest, NoneType)
    #  writes the data member Qt3DRender::QDepthTest *
    #      Qt3DExtras::QText2DMaterialPrivate::m_depthTest
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QText2DMaterialPrivate11m_depthTest',
        self._addressOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QText2DMaterialPrivate::QText2DMaterialPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtext2dmaterialprivate.html
    """
    #  Qt3DExtras::QText2DMaterialPrivate::QText2DMaterialPrivate()
    self._noteCreation(QText2DMaterialPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras22QText2DMaterialPrivateC1Ev',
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

  def init(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QText2DMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtext2dmaterialprivate.html#init
    """
    #  void Qt3DExtras::QText2DMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras22QText2DMaterialPrivate4initEv',
    )

  def q_func(self) -> Optional[Qt3DExtras.QText2DMaterial]:
    """
    Calls Qt's 'QText2DMaterial
    *Qt3DExtras::QText2DMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtext2dmaterialprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QText2DMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QText2DMaterial *Qt3DExtras::QText2DMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras22QText2DMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QText2DMaterial._cuteAt(address)
