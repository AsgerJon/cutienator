"""
Qt3DExtras::QDiffuseSpecularMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qdiffusespecularmaterial_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::QDiffuseSpecularMaterialPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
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

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDiffuseSpecularMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QDiffuseSpecularMaterialPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QDiffuseSpecularMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QDiffuseSpecularMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QDiffuseSpecularMaterialPrivate that has
  a ritual and that Python can call so far, 5 names in all: 'init',
  'handleAmbientChanged', 'handleShininessChanged',
  'handleTextureScaleChanged', 'q_func'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DExtras::QDiffuseSpecularMaterialPrivate that Python can read are
  attributes, 27 in all: 'm_effect', 'm_ambientParameter',
  'm_diffuseParameter', 'm_specularParameter', 'm_diffuseTextureParameter',
  'm_specularTextureParameter', 'm_shininessParameter',
  'm_normalTextureParameter', 'm_textureScaleParameter', 'm_gl3Technique',
  'm_gl2Technique', 'm_es2Technique', 'm_rhiTechnique', 'm_gl3RenderPass',
  'm_gl2RenderPass', 'm_es2RenderPass', 'm_rhiRenderPass', 'm_gl3Shader',
  'm_gl3ShaderBuilder', 'm_gl2es2Shader', 'm_gl2es2ShaderBuilder',
  'm_rhiShader', 'm_rhiShaderBuilder', 'm_noDepthMask', 'm_blendState',
  'm_blendEquation', 'm_filterKey'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QDiffuseSpecularMaterial
    *Qt3DExtras::QDiffuseSpecularMaterialPrivate::q_func() const': takes in
    Python what 'QDiffuseSpecularMaterial
    *Qt3DExtras::QDiffuseSpecularMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QDiffuseSpecularMaterialPrivate is created at the
    first use, not by 'Qt3DExtras::QDiffuseSpecularMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QDiffuseSpecularMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QDiffuseSpecularMaterialPrivate'

  #  A C++ Qt3DExtras::QDiffuseSpecularMaterialPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QDiffuseSpecularMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QDiffuseSpecularMaterialPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_effect = Field()
  m_ambientParameter = Field()
  m_diffuseParameter = Field()
  m_specularParameter = Field()
  m_diffuseTextureParameter = Field()
  m_specularTextureParameter = Field()
  m_shininessParameter = Field()
  m_normalTextureParameter = Field()
  m_textureScaleParameter = Field()
  m_gl3Technique = Field()
  m_gl2Technique = Field()
  m_es2Technique = Field()
  m_rhiTechnique = Field()
  m_gl3RenderPass = Field()
  m_gl2RenderPass = Field()
  m_es2RenderPass = Field()
  m_rhiRenderPass = Field()
  m_gl3Shader = Field()
  m_gl3ShaderBuilder = Field()
  m_gl2es2Shader = Field()
  m_gl2es2ShaderBuilder = Field()
  m_rhiShader = Field()
  m_rhiShaderBuilder = Field()
  m_noDepthMask = Field()
  m_blendState = Field()
  m_blendEquation = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effect.GET
  def _getM_effect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_effect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_effect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate8m_effect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_ambientParameter.GET
  def _getM_ambientParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_ambientParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_ambientParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate18m_ambien'
        'tParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseParameter.GET
  def _getM_diffuseParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_diffuseParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_diffuseParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate18m_diffus'
        'eParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_specularParameter.GET
  def _getM_specularParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_specularParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_specularParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate19m_specul'
        'arParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseTextureParameter.GET
  def _getM_diffuseTextureParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_diffuseTextureParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      m_diffuseTextureParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate25m_diffus'
        'eTextureParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_specularTextureParameter.GET
  def _getM_specularTextureParameter(
      self,
  ) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_specularTextureParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      m_specularTextureParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate26m_specul'
        'arTextureParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_shininessParameter.GET
  def _getM_shininessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_shininessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_shininessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate20m_shinin'
        'essParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_normalTextureParameter.GET
  def _getM_normalTextureParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_normalTextureParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      m_normalTextureParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate24m_normal'
        'TextureParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureScaleParameter.GET
  def _getM_textureScaleParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_textureScaleParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      m_textureScaleParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate23m_textur'
        'eScaleParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_gl3Technique.GET
  def _getM_gl3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_gl3Tec'
        'hnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_gl2Technique.GET
  def _getM_gl2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_gl2Tec'
        'hnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_es2Technique.GET
  def _getM_es2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_es2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_es2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_es2Tec'
        'hnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_rhiTechnique.GET
  def _getM_rhiTechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiTechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiTechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_rhiTec'
        'hnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_gl3RenderPass.GET
  def _getM_gl3RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_gl3Ren'
        'derPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_gl2RenderPass.GET
  def _getM_gl2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_gl2Ren'
        'derPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_es2RenderPass.GET
  def _getM_es2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_es2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_es2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_es2Ren'
        'derPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_rhiRenderPass.GET
  def _getM_rhiRenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_rhiRen'
        'derPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_gl3Shader.GET
  def _getM_gl3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate11m_gl3Sha'
        'der',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_gl3ShaderBuilder.GET
  def _getM_gl3ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate18m_gl3Sha'
        'derBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_gl2es2Shader.GET
  def _getM_gl2es2Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2es2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2es2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_gl2es2'
        'Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_gl2es2ShaderBuilder.GET
  def _getM_gl2es2ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2es2ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2es2ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate21m_gl2es2'
        'ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_rhiShader.GET
  def _getM_rhiShader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate11m_rhiSha'
        'der',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_rhiShaderBuilder.GET
  def _getM_rhiShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate18m_rhiSha'
        'derBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_noDepthMask.GET
  def _getM_noDepthMask(self) -> Optional[Qt3DRender.QNoDepthMask]:
    """
    Reads Qt's data member 'Qt3DRender::QNoDepthMask *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_noDepthMask'.
    """
    #  reads the data member Qt3DRender::QNoDepthMask *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_noDepthMask
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate13m_noDept'
        'hMask',
    )
    return Qt3DRender.QNoDepthMask._cuteAt(address)

  @m_blendState.GET
  def _getM_blendState(self) -> Optional[Qt3DRender.QBlendEquationArguments]:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquationArguments *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_blendState'.
    """
    #  reads the data member Qt3DRender::QBlendEquationArguments *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_blendState
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate12m_blendS'
        'tate',
    )
    return Qt3DRender.QBlendEquationArguments._cuteAt(address)

  @m_blendEquation.GET
  def _getM_blendEquation(self) -> Optional[Qt3DRender.QBlendEquation]:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquation *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_blendEquation'.
    """
    #  reads the data member Qt3DRender::QBlendEquation *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_blendEquation
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_blendE'
        'quation',
    )
    return Qt3DRender.QBlendEquation._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras31QDiffuseSpecularMaterialPrivate11m_filter'
        'Key',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effect.SET
  def _setM_effect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_effect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException('m_effect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_effect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate8m_effect',
        self._addressOf(value),
    )

  @m_ambientParameter.SET
  def _setM_ambientParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_ambientParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_ambientParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_ambientParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate18m_ambien'
        'tParameter',
        self._addressOf(value),
    )

  @m_diffuseParameter.SET
  def _setM_diffuseParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_diffuseParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_diffuseParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_diffuseParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate18m_diffus'
        'eParameter',
        self._addressOf(value),
    )

  @m_specularParameter.SET
  def _setM_specularParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_specularParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_specularParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_specularParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate19m_specul'
        'arParameter',
        self._addressOf(value),
    )

  @m_diffuseTextureParameter.SET
  def _setM_diffuseTextureParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_diffuseTextureParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_diffuseTextureParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      m_diffuseTextureParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate25m_diffus'
        'eTextureParameter',
        self._addressOf(value),
    )

  @m_specularTextureParameter.SET
  def _setM_specularTextureParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_specularTextureParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_specularTextureParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      m_specularTextureParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate26m_specul'
        'arTextureParameter',
        self._addressOf(value),
    )

  @m_shininessParameter.SET
  def _setM_shininessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_shininessParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_shininessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_shininessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate20m_shinin'
        'essParameter',
        self._addressOf(value),
    )

  @m_normalTextureParameter.SET
  def _setM_normalTextureParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_normalTextureParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_normalTextureParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      m_normalTextureParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate24m_normal'
        'TextureParameter',
        self._addressOf(value),
    )

  @m_textureScaleParameter.SET
  def _setM_textureScaleParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_textureScaleParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureScaleParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      m_textureScaleParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate23m_textur'
        'eScaleParameter',
        self._addressOf(value),
    )

  @m_gl3Technique.SET
  def _setM_gl3Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3Technique'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_gl3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_gl3Tec'
        'hnique',
        self._addressOf(value),
    )

  @m_gl2Technique.SET
  def _setM_gl2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2Technique'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_gl2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_gl2Tec'
        'hnique',
        self._addressOf(value),
    )

  @m_es2Technique.SET
  def _setM_es2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_es2Technique'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_es2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_es2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_es2Tec'
        'hnique',
        self._addressOf(value),
    )

  @m_rhiTechnique.SET
  def _setM_rhiTechnique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiTechnique'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_rhiTechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiTechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_rhiTec'
        'hnique',
        self._addressOf(value),
    )

  @m_gl3RenderPass.SET
  def _setM_gl3RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3RenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_gl3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_gl3Ren'
        'derPass',
        self._addressOf(value),
    )

  @m_gl2RenderPass.SET
  def _setM_gl2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2RenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_gl2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_gl2Ren'
        'derPass',
        self._addressOf(value),
    )

  @m_es2RenderPass.SET
  def _setM_es2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_es2RenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_es2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_es2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_es2Ren'
        'derPass',
        self._addressOf(value),
    )

  @m_rhiRenderPass.SET
  def _setM_rhiRenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiRenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_rhiRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_rhiRen'
        'derPass',
        self._addressOf(value),
    )

  @m_gl3Shader.SET
  def _setM_gl3Shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3Shader'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_gl3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate11m_gl3Sha'
        'der',
        self._addressOf(value),
    )

  @m_gl3ShaderBuilder.SET
  def _setM_gl3ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_gl3ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl3ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate18m_gl3Sha'
        'derBuilder',
        self._addressOf(value),
    )

  @m_gl2es2Shader.SET
  def _setM_gl2es2Shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2es2Shader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_gl2es2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2es2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate14m_gl2es2'
        'Shader',
        self._addressOf(value),
    )

  @m_gl2es2ShaderBuilder.SET
  def _setM_gl2es2ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2es2ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_gl2es2ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_gl2es2ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate21m_gl2es2'
        'ShaderBuilder',
        self._addressOf(value),
    )

  @m_rhiShader.SET
  def _setM_rhiShader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiShader'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_rhiShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate11m_rhiSha'
        'der',
        self._addressOf(value),
    )

  @m_rhiShaderBuilder.SET
  def _setM_rhiShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_rhiShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_rhiShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate18m_rhiSha'
        'derBuilder',
        self._addressOf(value),
    )

  @m_noDepthMask.SET
  def _setM_noDepthMask(self, value: Qt3DRender.QNoDepthMask) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QNoDepthMask *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_noDepthMask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QNoDepthMask, NoneType)):
      raise TypeException(
          'm_noDepthMask', value, Qt3DRender.QNoDepthMask, NoneType)
    #  writes the data member Qt3DRender::QNoDepthMask *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_noDepthMask
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate13m_noDept'
        'hMask',
        self._addressOf(value),
    )

  @m_blendState.SET
  def _setM_blendState(
      self,
      value: Qt3DRender.QBlendEquationArguments,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquationArguments *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_blendState'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QBlendEquationArguments, NoneType)):
      raise TypeException(
          'm_blendState', value, Qt3DRender.QBlendEquationArguments, NoneType)
    #  writes the data member Qt3DRender::QBlendEquationArguments *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_blendState
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate12m_blendS'
        'tate',
        self._addressOf(value),
    )

  @m_blendEquation.SET
  def _setM_blendEquation(self, value: Qt3DRender.QBlendEquation) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquation *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_blendEquation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QBlendEquation, NoneType)):
      raise TypeException(
          'm_blendEquation', value, Qt3DRender.QBlendEquation, NoneType)
    #  writes the data member Qt3DRender::QBlendEquation *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_blendEquation
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate15m_blendE'
        'quation',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_filterKey'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras31QDiffuseSpecularMaterialPrivate11m_filter'
        'Key',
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
    'Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    QDiffuseSpecularMaterialPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmaterialprivate.html
    """
    #  Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      QDiffuseSpecularMaterialPrivate()
    self._noteCreation(
        QDiffuseSpecularMaterialPrivate, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras31QDiffuseSpecularMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QDiffuseSpecularMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmaterialprivate.html
    """
    #  void Qt3DExtras::QDiffuseSpecularMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras31QDiffuseSpecularMaterialPrivate4initEv',
    )

  @overload(QVariant)
  def handleAmbientChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::handleAmbientChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QDiffuseSpecularMaterialPrivate::handleAmbientChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras31QDiffuseSpecularMaterialPrivate20handleAmbi'
        'entChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleShininessChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::handleShininessChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      handleShininessChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras31QDiffuseSpecularMaterialPrivate22handleShin'
        'inessChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleTextureScaleChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseSpecularMaterialPrivate::handleTextureScaleChanged(
    const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QDiffuseSpecularMaterialPrivate::
    #      handleTextureScaleChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras31QDiffuseSpecularMaterialPrivate25handleText'
        'ureScaleChangedERK8QVariant',
        self._valueOf(var),
    )

  def q_func(self) -> Optional[Qt3DExtras.QDiffuseSpecularMaterial]:
    """
    Calls Qt's 'QDiffuseSpecularMaterial
    *Qt3DExtras::QDiffuseSpecularMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmaterialprivate.html

    Returns
    -------

    Optional[Qt3DExtras.QDiffuseSpecularMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDiffuseSpecularMaterial
    #      *Qt3DExtras::QDiffuseSpecularMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras31QDiffuseSpecularMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QDiffuseSpecularMaterial._cuteAt(address)
