"""
Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qnormaldiffusespecularmapmaterial_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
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


class QNormalDiffuseSpecularMapMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate:
  a plain Python object standing in front of one C++
  Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate
  that has a ritual and that Python can call so far, 8 names in all: 'init',
  'handleAmbientChanged', 'handleDiffuseChanged', 'handleNormalChanged',
  'handleSpecularChanged', 'handleShininessChanged',
  'handleTextureScaleChanged', 'q_func'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate that Python can read
  are attributes, 25 in all: 'm_normalDiffuseSpecularEffect',
  'm_diffuseTexture', 'm_normalTexture', 'm_specularTexture',
  'm_ambientParameter', 'm_diffuseParameter', 'm_normalParameter',
  'm_specularParameter', 'm_shininessParameter', 'm_textureScaleParameter',
  'm_normalDiffuseSpecularGL3Technique',
  'm_normalDiffuseSpecularGL2Technique',
  'm_normalDiffuseSpecularES2Technique',
  'm_normalDiffuseSpecularRHITechnique',
  'm_normalDiffuseSpecularGL3RenderPass',
  'm_normalDiffuseSpecularGL2RenderPass',
  'm_normalDiffuseSpecularES2RenderPass',
  'm_normalDiffuseSpecularRHIRenderPass', 'm_normalDiffuseSpecularGL3Shader',
  'm_normalDiffuseSpecularGL3ShaderBuilder',
  'm_normalDiffuseSpecularGL2ES2Shader',
  'm_normalDiffuseSpecularGL2ES2ShaderBuilder',
  'm_normalDiffuseSpecularRHIShader',
  'm_normalDiffuseSpecularRHIShaderBuilder', 'm_filterKey'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QNormalDiffuseSpecularMapMaterial
    *Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::q_func() const':
    takes in Python what 'QNormalDiffuseSpecularMapMaterial
    *Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate is created
    at the first use, not by
    'Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate'

  #  A C++ Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate Python makes
  #  is of a Cute++ class, in which Python can take functions over. This
  #  ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QNormalDiffuseSpecularMapMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_normalDiffuseSpecularEffect = Field()
  m_diffuseTexture = Field()
  m_normalTexture = Field()
  m_specularTexture = Field()
  m_ambientParameter = Field()
  m_diffuseParameter = Field()
  m_normalParameter = Field()
  m_specularParameter = Field()
  m_shininessParameter = Field()
  m_textureScaleParameter = Field()
  m_normalDiffuseSpecularGL3Technique = Field()
  m_normalDiffuseSpecularGL2Technique = Field()
  m_normalDiffuseSpecularES2Technique = Field()
  m_normalDiffuseSpecularRHITechnique = Field()
  m_normalDiffuseSpecularGL3RenderPass = Field()
  m_normalDiffuseSpecularGL2RenderPass = Field()
  m_normalDiffuseSpecularES2RenderPass = Field()
  m_normalDiffuseSpecularRHIRenderPass = Field()
  m_normalDiffuseSpecularGL3Shader = Field()
  m_normalDiffuseSpecularGL3ShaderBuilder = Field()
  m_normalDiffuseSpecularGL2ES2Shader = Field()
  m_normalDiffuseSpecularGL2ES2ShaderBuilder = Field()
  m_normalDiffuseSpecularRHIShader = Field()
  m_normalDiffuseSpecularRHIShaderBuilder = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_normalDiffuseSpecularEffect.GET
  def _getM_normalDiffuseSpecularEffect(
      self,
  ) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularEffect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularEffect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate2'
        '9m_normalDiffuseSpecularEffect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_diffuseTexture.GET
  def _getM_diffuseTexture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_diffuseTexture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '6m_diffuseTexture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_normalTexture.GET
  def _getM_normalTexture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalTexture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '5m_normalTexture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_specularTexture.GET
  def _getM_specularTexture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_specularTexture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_specularTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '7m_specularTexture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_ambientParameter.GET
  def _getM_ambientParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_ambientParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_ambientParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '8m_ambientParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseParameter.GET
  def _getM_diffuseParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_diffuseParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '8m_diffuseParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_normalParameter.GET
  def _getM_normalParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '7m_normalParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_specularParameter.GET
  def _getM_specularParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_specularParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_specularParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '9m_specularParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_shininessParameter.GET
  def _getM_shininessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_shininessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_shininessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate2'
        '0m_shininessParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureScaleParameter.GET
  def _getM_textureScaleParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_textureScaleParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_textureScaleParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate2'
        '3m_textureScaleParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_normalDiffuseSpecularGL3Technique.GET
  def _getM_normalDiffuseSpecularGL3Technique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularGL3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_normalDiffuseSpecularGL2Technique.GET
  def _getM_normalDiffuseSpecularGL2Technique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularGL2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_normalDiffuseSpecularES2Technique.GET
  def _getM_normalDiffuseSpecularES2Technique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularES2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularES2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularES2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_normalDiffuseSpecularRHITechnique.GET
  def _getM_normalDiffuseSpecularRHITechnique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularRHITechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularRHITechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularRHITechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_normalDiffuseSpecularGL3RenderPass.GET
  def _getM_normalDiffuseSpecularGL3RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '6m_normalDiffuseSpecularGL3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_normalDiffuseSpecularGL2RenderPass.GET
  def _getM_normalDiffuseSpecularGL2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '6m_normalDiffuseSpecularGL2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_normalDiffuseSpecularES2RenderPass.GET
  def _getM_normalDiffuseSpecularES2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularES2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularES2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '6m_normalDiffuseSpecularES2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_normalDiffuseSpecularRHIRenderPass.GET
  def _getM_normalDiffuseSpecularRHIRenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularRHIRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularRHIRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '6m_normalDiffuseSpecularRHIRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_normalDiffuseSpecularGL3Shader.GET
  def _getM_normalDiffuseSpecularGL3Shader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '2m_normalDiffuseSpecularGL3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_normalDiffuseSpecularGL3ShaderBuilder.GET
  def _getM_normalDiffuseSpecularGL3ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL3ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL3ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '9m_normalDiffuseSpecularGL3ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_normalDiffuseSpecularGL2ES2Shader.GET
  def _getM_normalDiffuseSpecularGL2ES2Shader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL2ES2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL2ES2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularGL2ES2Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_normalDiffuseSpecularGL2ES2ShaderBuilder.GET
  def _getM_normalDiffuseSpecularGL2ES2ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL2ES2ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL2ES2ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate4'
        '2m_normalDiffuseSpecularGL2ES2ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_normalDiffuseSpecularRHIShader.GET
  def _getM_normalDiffuseSpecularRHIShader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularRHIShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularRHIShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '2m_normalDiffuseSpecularRHIShader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_normalDiffuseSpecularRHIShaderBuilder.GET
  def _getM_normalDiffuseSpecularRHIShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularRHIShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularRHIShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '9m_normalDiffuseSpecularRHIShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '1m_filterKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_normalDiffuseSpecularEffect.SET
  def _setM_normalDiffuseSpecularEffect(
      self,
      value: Qt3DRender.QEffect,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularEffect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularEffect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularEffect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate2'
        '9m_normalDiffuseSpecularEffect',
        self._addressOf(value),
    )

  @m_diffuseTexture.SET
  def _setM_diffuseTexture(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_diffuseTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_diffuseTexture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '6m_diffuseTexture',
        self._addressOf(value),
    )

  @m_normalTexture.SET
  def _setM_normalTexture(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_normalTexture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '5m_normalTexture',
        self._addressOf(value),
    )

  @m_specularTexture.SET
  def _setM_specularTexture(
      self,
      value: Qt3DRender.QAbstractTexture,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_specularTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_specularTexture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_specularTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '7m_specularTexture',
        self._addressOf(value),
    )

  @m_ambientParameter.SET
  def _setM_ambientParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_ambientParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_ambientParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_ambientParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '8m_ambientParameter',
        self._addressOf(value),
    )

  @m_diffuseParameter.SET
  def _setM_diffuseParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_diffuseParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_diffuseParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '8m_diffuseParameter',
        self._addressOf(value),
    )

  @m_normalParameter.SET
  def _setM_normalParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_normalParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '7m_normalParameter',
        self._addressOf(value),
    )

  @m_specularParameter.SET
  def _setM_specularParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_specularParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_specularParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_specularParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '9m_specularParameter',
        self._addressOf(value),
    )

  @m_shininessParameter.SET
  def _setM_shininessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_shininessParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_shininessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_shininessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate2'
        '0m_shininessParameter',
        self._addressOf(value),
    )

  @m_textureScaleParameter.SET
  def _setM_textureScaleParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_textureScaleParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureScaleParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_textureScaleParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate2'
        '3m_textureScaleParameter',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularGL3Technique.SET
  def _setM_normalDiffuseSpecularGL3Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL3Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularGL3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularGL3Technique',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularGL2Technique.SET
  def _setM_normalDiffuseSpecularGL2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularGL2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularGL2Technique',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularES2Technique.SET
  def _setM_normalDiffuseSpecularES2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularES2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularES2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularES2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularES2Technique',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularRHITechnique.SET
  def _setM_normalDiffuseSpecularRHITechnique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularRHITechnique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularRHITechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularRHITechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularRHITechnique',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularGL3RenderPass.SET
  def _setM_normalDiffuseSpecularGL3RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL3RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularGL3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '6m_normalDiffuseSpecularGL3RenderPass',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularGL2RenderPass.SET
  def _setM_normalDiffuseSpecularGL2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularGL2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '6m_normalDiffuseSpecularGL2RenderPass',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularES2RenderPass.SET
  def _setM_normalDiffuseSpecularES2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularES2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularES2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularES2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '6m_normalDiffuseSpecularES2RenderPass',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularRHIRenderPass.SET
  def _setM_normalDiffuseSpecularRHIRenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularRHIRenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularRHIRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularRHIRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '6m_normalDiffuseSpecularRHIRenderPass',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularGL3Shader.SET
  def _setM_normalDiffuseSpecularGL3Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL3Shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularGL3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '2m_normalDiffuseSpecularGL3Shader',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularGL3ShaderBuilder.SET
  def _setM_normalDiffuseSpecularGL3ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL3ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularGL3ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL3ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '9m_normalDiffuseSpecularGL3ShaderBuilder',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularGL2ES2Shader.SET
  def _setM_normalDiffuseSpecularGL2ES2Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL2ES2Shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularGL2ES2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL2ES2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '5m_normalDiffuseSpecularGL2ES2Shader',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularGL2ES2ShaderBuilder.SET
  def _setM_normalDiffuseSpecularGL2ES2ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularGL2ES2ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularGL2ES2ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularGL2ES2ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate4'
        '2m_normalDiffuseSpecularGL2ES2ShaderBuilder',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularRHIShader.SET
  def _setM_normalDiffuseSpecularRHIShader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularRHIShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularRHIShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularRHIShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '2m_normalDiffuseSpecularRHIShader',
        self._addressOf(value),
    )

  @m_normalDiffuseSpecularRHIShaderBuilder.SET
  def _setM_normalDiffuseSpecularRHIShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_normalDiffuseSpecularRHIShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_normalDiffuseSpecularRHIShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      m_normalDiffuseSpecularRHIShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate3'
        '9m_normalDiffuseSpecularRHIShaderBuilder',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_filterKey'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate1'
        '1m_filterKey',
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
    'Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    QNormalDiffuseSpecularMapMaterialPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusespecularmapmaterialprivate.html
    """
    #  Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      QNormalDiffuseSpecularMapMaterialPrivate()
    self._noteCreation(
        QNormalDiffuseSpecularMapMaterialPrivate, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivat'
            'eC1Ev',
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
    Calls Qt's 'void
    Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusespecularmapmaterialprivate.html
    """
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate4in'
        'itEv',
    )

  @overload(QVariant)
  def handleAmbientChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    handleAmbientChanged(const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      handleAmbientChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate20h'
        'andleAmbientChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleDiffuseChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    handleDiffuseChanged(const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      handleDiffuseChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate20h'
        'andleDiffuseChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleNormalChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    handleNormalChanged(const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      handleNormalChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate19h'
        'andleNormalChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleSpecularChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    handleSpecularChanged(const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      handleSpecularChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate21h'
        'andleSpecularChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleShininessChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    handleShininessChanged(const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      handleShininessChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate22h'
        'andleShininessChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleTextureScaleChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    handleTextureScaleChanged(const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::
    #      handleTextureScaleChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate25h'
        'andleTextureScaleChangedERK8QVariant',
        self._valueOf(var),
    )

  def q_func(self) -> Optional[Qt3DExtras.QNormalDiffuseSpecularMapMaterial]:
    """
    Calls Qt's 'QNormalDiffuseSpecularMapMaterial
    *Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusespecularmapmaterialprivate.html

    Returns
    -------

    Optional[Qt3DExtras.QNormalDiffuseSpecularMapMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNormalDiffuseSpecularMapMaterial
    #      *Qt3DExtras::QNormalDiffuseSpecularMapMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras40QNormalDiffuseSpecularMapMaterialPrivate6q_'
        'funcEv',
    )
    return Qt3DExtras.QNormalDiffuseSpecularMapMaterial._cuteAt(address)
