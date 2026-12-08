"""
Qt3DExtras::QDiffuseMapMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qdiffusemapmaterial_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QDiffuseMapMaterialPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDiffuseMapMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QDiffuseMapMaterialPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QDiffuseMapMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QDiffuseMapMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QDiffuseMapMaterialPrivate that has a
  ritual and that Python can call so far, 7 names in all: 'init',
  'handleAmbientChanged', 'handleDiffuseChanged', 'handleSpecularChanged',
  'handleShininessChanged', 'handleTextureScaleChanged', 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QDiffuseMapMaterialPrivate that Python can read are attributes,
  22 in all: 'm_diffuseMapEffect', 'm_diffuseTexture', 'm_ambientParameter',
  'm_diffuseParameter', 'm_specularParameter', 'm_shininessParameter',
  'm_textureScaleParameter', 'm_diffuseMapGL3Technique',
  'm_diffuseMapGL2Technique', 'm_diffuseMapES2Technique',
  'm_diffuseMapRHITechnique', 'm_diffuseMapGL3RenderPass',
  'm_diffuseMapGL2RenderPass', 'm_diffuseMapES2RenderPass',
  'm_diffuseMapRHIRenderPass', 'm_diffuseMapGL3Shader',
  'm_diffuseMapGL3ShaderBuilder', 'm_diffuseMapGL2ES2Shader',
  'm_diffuseMapGL2ES2ShaderBuilder', 'm_diffuseMapRHIShader',
  'm_diffuseMapRHIShaderBuilder', 'm_filterKey'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QDiffuseMapMaterial
    *Qt3DExtras::QDiffuseMapMaterialPrivate::q_func() const': takes in Python
    what 'QDiffuseMapMaterial
    *Qt3DExtras::QDiffuseMapMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QDiffuseMapMaterialPrivate is created at the first
    use, not by 'Qt3DExtras::QDiffuseMapMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QDiffuseMapMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QDiffuseMapMaterialPrivate'

  #  A C++ Qt3DExtras::QDiffuseMapMaterialPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QDiffuseMapMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QDiffuseMapMaterialPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_diffuseMapEffect = Field()
  m_diffuseTexture = Field()
  m_ambientParameter = Field()
  m_diffuseParameter = Field()
  m_specularParameter = Field()
  m_shininessParameter = Field()
  m_textureScaleParameter = Field()
  m_diffuseMapGL3Technique = Field()
  m_diffuseMapGL2Technique = Field()
  m_diffuseMapES2Technique = Field()
  m_diffuseMapRHITechnique = Field()
  m_diffuseMapGL3RenderPass = Field()
  m_diffuseMapGL2RenderPass = Field()
  m_diffuseMapES2RenderPass = Field()
  m_diffuseMapRHIRenderPass = Field()
  m_diffuseMapGL3Shader = Field()
  m_diffuseMapGL3ShaderBuilder = Field()
  m_diffuseMapGL2ES2Shader = Field()
  m_diffuseMapGL2ES2ShaderBuilder = Field()
  m_diffuseMapRHIShader = Field()
  m_diffuseMapRHIShaderBuilder = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_diffuseMapEffect.GET
  def _getM_diffuseMapEffect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapEffect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapEffect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_diffuseMapE'
        'ffect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_diffuseTexture.GET
  def _getM_diffuseTexture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseTexture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate16m_diffuseText'
        'ure',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_ambientParameter.GET
  def _getM_ambientParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_ambientParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_ambientParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_ambientPara'
        'meter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseParameter.GET
  def _getM_diffuseParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_diffusePara'
        'meter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_specularParameter.GET
  def _getM_specularParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_specularParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_specularParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate19m_specularPar'
        'ameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_shininessParameter.GET
  def _getM_shininessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_shininessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_shininessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate20m_shininessPa'
        'rameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureScaleParameter.GET
  def _getM_textureScaleParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_textureScaleParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_textureScaleParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate23m_textureScal'
        'eParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseMapGL3Technique.GET
  def _getM_diffuseMapGL3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapG'
        'L3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_diffuseMapGL2Technique.GET
  def _getM_diffuseMapGL2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapG'
        'L2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_diffuseMapES2Technique.GET
  def _getM_diffuseMapES2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapE'
        'S2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_diffuseMapRHITechnique.GET
  def _getM_diffuseMapRHITechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHITechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHITechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapR'
        'HITechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_diffuseMapGL3RenderPass.GET
  def _getM_diffuseMapGL3RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapG'
        'L3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_diffuseMapGL2RenderPass.GET
  def _getM_diffuseMapGL2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapG'
        'L2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_diffuseMapES2RenderPass.GET
  def _getM_diffuseMapES2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapE'
        'S2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_diffuseMapRHIRenderPass.GET
  def _getM_diffuseMapRHIRenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapR'
        'HIRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_diffuseMapGL3Shader.GET
  def _getM_diffuseMapGL3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate21m_diffuseMapG'
        'L3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_diffuseMapGL3ShaderBuilder.GET
  def _getM_diffuseMapGL3ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::
    #      m_diffuseMapGL3ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate28m_diffuseMapG'
        'L3ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_diffuseMapGL2ES2Shader.GET
  def _getM_diffuseMapGL2ES2Shader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapG'
        'L2ES2Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_diffuseMapGL2ES2ShaderBuilder.GET
  def _getM_diffuseMapGL2ES2ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::
    #      m_diffuseMapGL2ES2ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate31m_diffuseMapG'
        'L2ES2ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_diffuseMapRHIShader.GET
  def _getM_diffuseMapRHIShader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate21m_diffuseMapR'
        'HIShader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_diffuseMapRHIShaderBuilder.GET
  def _getM_diffuseMapRHIShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::
    #      m_diffuseMapRHIShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate28m_diffuseMapR'
        'HIShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate11m_filterKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_diffuseMapEffect.SET
  def _setM_diffuseMapEffect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapEffect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException(
          'm_diffuseMapEffect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapEffect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_diffuseMapE'
        'ffect',
        self._addressOf(value),
    )

  @m_diffuseTexture.SET
  def _setM_diffuseTexture(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseTexture'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_diffuseTexture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate16m_diffuseText'
        'ure',
        self._addressOf(value),
    )

  @m_ambientParameter.SET
  def _setM_ambientParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_ambientParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_ambientParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_ambientParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_ambientPara'
        'meter',
        self._addressOf(value),
    )

  @m_diffuseParameter.SET
  def _setM_diffuseParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_diffuseParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_diffusePara'
        'meter',
        self._addressOf(value),
    )

  @m_specularParameter.SET
  def _setM_specularParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_specularParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_specularParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_specularParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate19m_specularPar'
        'ameter',
        self._addressOf(value),
    )

  @m_shininessParameter.SET
  def _setM_shininessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_shininessParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_shininessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_shininessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate20m_shininessPa'
        'rameter',
        self._addressOf(value),
    )

  @m_textureScaleParameter.SET
  def _setM_textureScaleParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_textureScaleParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureScaleParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_textureScaleParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate23m_textureScal'
        'eParameter',
        self._addressOf(value),
    )

  @m_diffuseMapGL3Technique.SET
  def _setM_diffuseMapGL3Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_diffuseMapGL3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapG'
        'L3Technique',
        self._addressOf(value),
    )

  @m_diffuseMapGL2Technique.SET
  def _setM_diffuseMapGL2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_diffuseMapGL2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapG'
        'L2Technique',
        self._addressOf(value),
    )

  @m_diffuseMapES2Technique.SET
  def _setM_diffuseMapES2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_diffuseMapES2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapE'
        'S2Technique',
        self._addressOf(value),
    )

  @m_diffuseMapRHITechnique.SET
  def _setM_diffuseMapRHITechnique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHITechnique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_diffuseMapRHITechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHITechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapR'
        'HITechnique',
        self._addressOf(value),
    )

  @m_diffuseMapGL3RenderPass.SET
  def _setM_diffuseMapGL3RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_diffuseMapGL3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapG'
        'L3RenderPass',
        self._addressOf(value),
    )

  @m_diffuseMapGL2RenderPass.SET
  def _setM_diffuseMapGL2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_diffuseMapGL2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapG'
        'L2RenderPass',
        self._addressOf(value),
    )

  @m_diffuseMapES2RenderPass.SET
  def _setM_diffuseMapES2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_diffuseMapES2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapE'
        'S2RenderPass',
        self._addressOf(value),
    )

  @m_diffuseMapRHIRenderPass.SET
  def _setM_diffuseMapRHIRenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIRenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_diffuseMapRHIRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapR'
        'HIRenderPass',
        self._addressOf(value),
    )

  @m_diffuseMapGL3Shader.SET
  def _setM_diffuseMapGL3Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Shader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_diffuseMapGL3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate21m_diffuseMapG'
        'L3Shader',
        self._addressOf(value),
    )

  @m_diffuseMapGL3ShaderBuilder.SET
  def _setM_diffuseMapGL3ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_diffuseMapGL3ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::
    #      m_diffuseMapGL3ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate28m_diffuseMapG'
        'L3ShaderBuilder',
        self._addressOf(value),
    )

  @m_diffuseMapGL2ES2Shader.SET
  def _setM_diffuseMapGL2ES2Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2Shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_diffuseMapGL2ES2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapG'
        'L2ES2Shader',
        self._addressOf(value),
    )

  @m_diffuseMapGL2ES2ShaderBuilder.SET
  def _setM_diffuseMapGL2ES2ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_diffuseMapGL2ES2ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::
    #      m_diffuseMapGL2ES2ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate31m_diffuseMapG'
        'L2ES2ShaderBuilder',
        self._addressOf(value),
    )

  @m_diffuseMapRHIShader.SET
  def _setM_diffuseMapRHIShader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_diffuseMapRHIShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate21m_diffuseMapR'
        'HIShader',
        self._addressOf(value),
    )

  @m_diffuseMapRHIShaderBuilder.SET
  def _setM_diffuseMapRHIShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_diffuseMapRHIShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::
    #      m_diffuseMapRHIShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate28m_diffuseMapR'
        'HIShaderBuilder',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QDiffuseMapMaterialPrivate::m_filterKey'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate11m_filterKey',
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
    'Qt3DExtras::QDiffuseMapMaterialPrivate::QDiffuseMapMaterialPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusemapmaterialprivate.html
    """
    #  Qt3DExtras::QDiffuseMapMaterialPrivate::QDiffuseMapMaterialPrivate()
    self._noteCreation(QDiffuseMapMaterialPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QDiffuseMapMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusemapmaterialprivate.html#init
    """
    #  void Qt3DExtras::QDiffuseMapMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate4initEv',
    )

  @overload(QVariant)
  def handleAmbientChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseMapMaterialPrivate::handleAmbientChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::handleAmbientChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate20handleAmbientCh'
        'angedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleDiffuseChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseMapMaterialPrivate::handleDiffuseChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::handleDiffuseChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate20handleDiffuseCh'
        'angedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleSpecularChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseMapMaterialPrivate::handleSpecularChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QDiffuseMapMaterialPrivate::handleSpecularChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate21handleSpecularC'
        'hangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleShininessChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseMapMaterialPrivate::handleShininessChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QDiffuseMapMaterialPrivate::handleShininessChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate22handleShininess'
        'ChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleTextureScaleChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseMapMaterialPrivate::handleTextureScaleChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QDiffuseMapMaterialPrivate::handleTextureScaleChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate25handleTextureSc'
        'aleChangedERK8QVariant',
        self._valueOf(var),
    )

  def q_func(self) -> Optional[Qt3DExtras.QDiffuseMapMaterial]:
    """
    Calls Qt's 'QDiffuseMapMaterial
    *Qt3DExtras::QDiffuseMapMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusemapmaterialprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QDiffuseMapMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDiffuseMapMaterial *Qt3DExtras::QDiffuseMapMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QDiffuseMapMaterial._cuteAt(address)
