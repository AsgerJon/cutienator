"""
Qt3DExtras::QDiffuseSpecularMapMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qdiffusespecularmapmaterial_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::QDiffuseSpecularMapMaterialPrivate to be private: it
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


class QDiffuseSpecularMapMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QDiffuseSpecularMapMaterialPrivate: a
  plain Python object standing in front of one C++
  Qt3DExtras::QDiffuseSpecularMapMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QDiffuseSpecularMapMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QDiffuseSpecularMapMaterialPrivate that
  has a ritual and that Python can call so far, 7 names in all: 'init',
  'handleAmbientChanged', 'handleDiffuseChanged', 'handleSpecularChanged',
  'handleShininessChanged', 'handleTextureScaleChanged', 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QDiffuseSpecularMapMaterialPrivate that Python can read are
  attributes, 23 in all: 'm_diffuseSpecularMapEffect', 'm_diffuseTexture',
  'm_specularTexture', 'm_ambientParameter', 'm_diffuseParameter',
  'm_specularParameter', 'm_shininessParameter', 'm_textureScaleParameter',
  'm_diffuseSpecularMapGL3Technique', 'm_diffuseSpecularMapGL2Technique',
  'm_diffuseSpecularMapES2Technique', 'm_diffuseSpecularMapRHITechnique',
  'm_diffuseSpecularMapGL3RenderPass', 'm_diffuseSpecularMapGL2RenderPass',
  'm_diffuseSpecularMapES2RenderPass', 'm_diffuseSpecularMapRHIRenderPass',
  'm_diffuseSpecularMapGL3Shader', 'm_diffuseSpecularMapGL3ShaderBuilder',
  'm_diffuseSpecularMapGL2ES2Shader',
  'm_diffuseSpecularMapGL2ES2ShaderBuilder', 'm_diffuseSpecularMapRHIShader',
  'm_diffuseSpecularMapRHIShaderBuilder', 'm_filterKey'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QDiffuseSpecularMapMaterial
    *Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::q_func() const': takes
    in Python what 'QDiffuseSpecularMapMaterial
    *Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QDiffuseSpecularMapMaterialPrivate is created at the
    first use, not by 'Qt3DExtras::QDiffuseSpecularMapMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QDiffuseSpecularMapMaterialPrivate'

  #  A C++ Qt3DExtras::QDiffuseSpecularMapMaterialPrivate Python makes is of
  #  a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QDiffuseSpecularMapMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QDiffuseSpecularMapMaterialPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_diffuseSpecularMapEffect = Field()
  m_diffuseTexture = Field()
  m_specularTexture = Field()
  m_ambientParameter = Field()
  m_diffuseParameter = Field()
  m_specularParameter = Field()
  m_shininessParameter = Field()
  m_textureScaleParameter = Field()
  m_diffuseSpecularMapGL3Technique = Field()
  m_diffuseSpecularMapGL2Technique = Field()
  m_diffuseSpecularMapES2Technique = Field()
  m_diffuseSpecularMapRHITechnique = Field()
  m_diffuseSpecularMapGL3RenderPass = Field()
  m_diffuseSpecularMapGL2RenderPass = Field()
  m_diffuseSpecularMapES2RenderPass = Field()
  m_diffuseSpecularMapRHIRenderPass = Field()
  m_diffuseSpecularMapGL3Shader = Field()
  m_diffuseSpecularMapGL3ShaderBuilder = Field()
  m_diffuseSpecularMapGL2ES2Shader = Field()
  m_diffuseSpecularMapGL2ES2ShaderBuilder = Field()
  m_diffuseSpecularMapRHIShader = Field()
  m_diffuseSpecularMapRHIShaderBuilder = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_diffuseSpecularMapEffect.GET
  def _getM_diffuseSpecularMapEffect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapEffect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapEffect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate26m_dif'
        'fuseSpecularMapEffect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_diffuseTexture.GET
  def _getM_diffuseTexture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseTexture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate16m_dif'
        'fuseTexture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_specularTexture.GET
  def _getM_specularTexture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_specularTexture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_specularTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate17m_spe'
        'cularTexture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_ambientParameter.GET
  def _getM_ambientParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_ambientParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_ambientParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate18m_amb'
        'ientParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseParameter.GET
  def _getM_diffuseParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate18m_dif'
        'fuseParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_specularParameter.GET
  def _getM_specularParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_specularParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_specularParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate19m_spe'
        'cularParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_shininessParameter.GET
  def _getM_shininessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_shininessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_shininessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate20m_shi'
        'ninessParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureScaleParameter.GET
  def _getM_textureScaleParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_textureScaleParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_textureScaleParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate23m_tex'
        'tureScaleParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseSpecularMapGL3Technique.GET
  def _getM_diffuseSpecularMapGL3Technique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapGL3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_diffuseSpecularMapGL2Technique.GET
  def _getM_diffuseSpecularMapGL2Technique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapGL2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_diffuseSpecularMapES2Technique.GET
  def _getM_diffuseSpecularMapES2Technique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapES2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapES2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapES2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_diffuseSpecularMapRHITechnique.GET
  def _getM_diffuseSpecularMapRHITechnique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapRHITechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapRHITechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapRHITechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_diffuseSpecularMapGL3RenderPass.GET
  def _getM_diffuseSpecularMapGL3RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate33m_dif'
        'fuseSpecularMapGL3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_diffuseSpecularMapGL2RenderPass.GET
  def _getM_diffuseSpecularMapGL2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate33m_dif'
        'fuseSpecularMapGL2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_diffuseSpecularMapES2RenderPass.GET
  def _getM_diffuseSpecularMapES2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapES2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapES2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate33m_dif'
        'fuseSpecularMapES2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_diffuseSpecularMapRHIRenderPass.GET
  def _getM_diffuseSpecularMapRHIRenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapRHIRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapRHIRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate33m_dif'
        'fuseSpecularMapRHIRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_diffuseSpecularMapGL3Shader.GET
  def _getM_diffuseSpecularMapGL3Shader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate29m_dif'
        'fuseSpecularMapGL3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_diffuseSpecularMapGL3ShaderBuilder.GET
  def _getM_diffuseSpecularMapGL3ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL3ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL3ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate36m_dif'
        'fuseSpecularMapGL3ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_diffuseSpecularMapGL2ES2Shader.GET
  def _getM_diffuseSpecularMapGL2ES2Shader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL2ES2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL2ES2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapGL2ES2Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_diffuseSpecularMapGL2ES2ShaderBuilder.GET
  def _getM_diffuseSpecularMapGL2ES2ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL2ES2ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL2ES2ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate39m_dif'
        'fuseSpecularMapGL2ES2ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_diffuseSpecularMapRHIShader.GET
  def _getM_diffuseSpecularMapRHIShader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapRHIShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapRHIShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate29m_dif'
        'fuseSpecularMapRHIShader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_diffuseSpecularMapRHIShaderBuilder.GET
  def _getM_diffuseSpecularMapRHIShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapRHIShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapRHIShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate36m_dif'
        'fuseSpecularMapRHIShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate11m_fil'
        'terKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_diffuseSpecularMapEffect.SET
  def _setM_diffuseSpecularMapEffect(
      self,
      value: Qt3DRender.QEffect,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapEffect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapEffect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapEffect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate26m_dif'
        'fuseSpecularMapEffect',
        self._addressOf(value),
    )

  @m_diffuseTexture.SET
  def _setM_diffuseTexture(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_diffuseTexture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate16m_dif'
        'fuseTexture',
        self._addressOf(value),
    )

  @m_specularTexture.SET
  def _setM_specularTexture(
      self,
      value: Qt3DRender.QAbstractTexture,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_specularTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_specularTexture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_specularTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate17m_spe'
        'cularTexture',
        self._addressOf(value),
    )

  @m_ambientParameter.SET
  def _setM_ambientParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_ambientParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_ambientParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_ambientParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate18m_amb'
        'ientParameter',
        self._addressOf(value),
    )

  @m_diffuseParameter.SET
  def _setM_diffuseParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_diffuseParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate18m_dif'
        'fuseParameter',
        self._addressOf(value),
    )

  @m_specularParameter.SET
  def _setM_specularParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_specularParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_specularParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_specularParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate19m_spe'
        'cularParameter',
        self._addressOf(value),
    )

  @m_shininessParameter.SET
  def _setM_shininessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_shininessParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_shininessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_shininessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate20m_shi'
        'ninessParameter',
        self._addressOf(value),
    )

  @m_textureScaleParameter.SET
  def _setM_textureScaleParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_textureScaleParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureScaleParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_textureScaleParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate23m_tex'
        'tureScaleParameter',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapGL3Technique.SET
  def _setM_diffuseSpecularMapGL3Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL3Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapGL3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapGL3Technique',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapGL2Technique.SET
  def _setM_diffuseSpecularMapGL2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapGL2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapGL2Technique',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapES2Technique.SET
  def _setM_diffuseSpecularMapES2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapES2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapES2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapES2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapES2Technique',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapRHITechnique.SET
  def _setM_diffuseSpecularMapRHITechnique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapRHITechnique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapRHITechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapRHITechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapRHITechnique',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapGL3RenderPass.SET
  def _setM_diffuseSpecularMapGL3RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL3RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapGL3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate33m_dif'
        'fuseSpecularMapGL3RenderPass',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapGL2RenderPass.SET
  def _setM_diffuseSpecularMapGL2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapGL2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate33m_dif'
        'fuseSpecularMapGL2RenderPass',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapES2RenderPass.SET
  def _setM_diffuseSpecularMapES2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapES2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapES2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapES2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate33m_dif'
        'fuseSpecularMapES2RenderPass',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapRHIRenderPass.SET
  def _setM_diffuseSpecularMapRHIRenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapRHIRenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapRHIRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapRHIRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate33m_dif'
        'fuseSpecularMapRHIRenderPass',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapGL3Shader.SET
  def _setM_diffuseSpecularMapGL3Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL3Shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapGL3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate29m_dif'
        'fuseSpecularMapGL3Shader',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapGL3ShaderBuilder.SET
  def _setM_diffuseSpecularMapGL3ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL3ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapGL3ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL3ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate36m_dif'
        'fuseSpecularMapGL3ShaderBuilder',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapGL2ES2Shader.SET
  def _setM_diffuseSpecularMapGL2ES2Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL2ES2Shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapGL2ES2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL2ES2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate32m_dif'
        'fuseSpecularMapGL2ES2Shader',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapGL2ES2ShaderBuilder.SET
  def _setM_diffuseSpecularMapGL2ES2ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapGL2ES2ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapGL2ES2ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapGL2ES2ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate39m_dif'
        'fuseSpecularMapGL2ES2ShaderBuilder',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapRHIShader.SET
  def _setM_diffuseSpecularMapRHIShader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapRHIShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapRHIShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapRHIShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate29m_dif'
        'fuseSpecularMapRHIShader',
        self._addressOf(value),
    )

  @m_diffuseSpecularMapRHIShaderBuilder.SET
  def _setM_diffuseSpecularMapRHIShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_diffuseSpecularMapRHIShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_diffuseSpecularMapRHIShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      m_diffuseSpecularMapRHIShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate36m_dif'
        'fuseSpecularMapRHIShaderBuilder',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_filterKey'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate11m_fil'
        'terKey',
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
    'Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    QDiffuseSpecularMapMaterialPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmapmaterialprivate.html
    """
    #  Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      QDiffuseSpecularMapMaterialPrivate()
    self._noteCreation(
        QDiffuseSpecularMapMaterialPrivate, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras34QDiffuseSpecularMapMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmapmaterialprivate.html
    """
    #  void Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate4initEv',
    )

  @overload(QVariant)
  def handleAmbientChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::handleAmbientChanged(
    const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      handleAmbientChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate20handleA'
        'mbientChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleDiffuseChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::handleDiffuseChanged(
    const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      handleDiffuseChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate20handleD'
        'iffuseChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleSpecularChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::handleSpecularChanged(
    const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      handleSpecularChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate21handleS'
        'pecularChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleShininessChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::handleShininessChanged(
    const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      handleShininessChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate22handleS'
        'hininessChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleTextureScaleChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    handleTextureScaleChanged(const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::
    #      handleTextureScaleChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate25handleT'
        'extureScaleChangedERK8QVariant',
        self._valueOf(var),
    )

  def q_func(self) -> Optional[Qt3DExtras.QDiffuseSpecularMapMaterial]:
    """
    Calls Qt's 'QDiffuseSpecularMapMaterial
    *Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdiffusespecularmapmaterialprivate.html

    Returns
    -------

    Optional[Qt3DExtras.QDiffuseSpecularMapMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDiffuseSpecularMapMaterial
    #      *Qt3DExtras::QDiffuseSpecularMapMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras34QDiffuseSpecularMapMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QDiffuseSpecularMapMaterial._cuteAt(address)
