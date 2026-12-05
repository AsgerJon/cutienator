"""
Qt3DExtras::QNormalDiffuseMapMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qnormaldiffusemapmaterial_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::QNormalDiffuseMapMaterialPrivate to be private: it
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


class QNormalDiffuseMapMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QNormalDiffuseMapMaterialPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QNormalDiffuseMapMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QNormalDiffuseMapMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QNormalDiffuseMapMaterialPrivate that
  has a ritual and that Python can call so far, 8 names in all: 'init',
  'handleAmbientChanged', 'handleDiffuseChanged', 'handleNormalChanged',
  'handleSpecularChanged', 'handleShininessChanged',
  'handleTextureScaleChanged', 'q_func'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DExtras::QNormalDiffuseMapMaterialPrivate that Python can read are
  attributes, 24 in all: 'm_normalDiffuseEffect', 'm_diffuseTexture',
  'm_normalTexture', 'm_ambientParameter', 'm_diffuseParameter',
  'm_normalParameter', 'm_specularParameter', 'm_shininessParameter',
  'm_textureScaleParameter', 'm_normalDiffuseGL3Technique',
  'm_normalDiffuseGL2Technique', 'm_normalDiffuseES2Technique',
  'm_normalDiffuseRHITechnique', 'm_normalDiffuseGL3RenderPass',
  'm_normalDiffuseGL2RenderPass', 'm_normalDiffuseES2RenderPass',
  'm_normalDiffuseRHIRenderPass', 'm_normalDiffuseGL3Shader',
  'm_normalDiffuseGL3ShaderBuilder', 'm_normalDiffuseGL2ES2Shader',
  'm_normalDiffuseGL2ES2ShaderBuilder', 'm_normalDiffuseRHIShader',
  'm_normalDiffuseRHIShaderBuilder', 'm_filterKey'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QNormalDiffuseMapMaterial
    *Qt3DExtras::QNormalDiffuseMapMaterialPrivate::q_func() const': takes in
    Python what 'QNormalDiffuseMapMaterial
    *Qt3DExtras::QNormalDiffuseMapMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QNormalDiffuseMapMaterialPrivate is created at the
    first use, not by 'Qt3DExtras::QNormalDiffuseMapMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QNormalDiffuseMapMaterialPrivate'

  #  A C++ Qt3DExtras::QNormalDiffuseMapMaterialPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QNormalDiffuseMapMaterialPrivate'

  #  The functions Qt calls itself that
  #  Qt3DExtras::QNormalDiffuseMapMaterialPrivate is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'init': (
          ('_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate4initEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QNormalDiffuseMapMaterialPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_normalDiffuseEffect = Field()
  m_diffuseTexture = Field()
  m_normalTexture = Field()
  m_ambientParameter = Field()
  m_diffuseParameter = Field()
  m_normalParameter = Field()
  m_specularParameter = Field()
  m_shininessParameter = Field()
  m_textureScaleParameter = Field()
  m_normalDiffuseGL3Technique = Field()
  m_normalDiffuseGL2Technique = Field()
  m_normalDiffuseES2Technique = Field()
  m_normalDiffuseRHITechnique = Field()
  m_normalDiffuseGL3RenderPass = Field()
  m_normalDiffuseGL2RenderPass = Field()
  m_normalDiffuseES2RenderPass = Field()
  m_normalDiffuseRHIRenderPass = Field()
  m_normalDiffuseGL3Shader = Field()
  m_normalDiffuseGL3ShaderBuilder = Field()
  m_normalDiffuseGL2ES2Shader = Field()
  m_normalDiffuseGL2ES2ShaderBuilder = Field()
  m_normalDiffuseRHIShader = Field()
  m_normalDiffuseRHIShaderBuilder = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_normalDiffuseEffect.GET
  def _getM_normalDiffuseEffect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseEffect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseEffect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate21m_norma'
        'lDiffuseEffect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_diffuseTexture.GET
  def _getM_diffuseTexture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseTexture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate16m_diffu'
        'seTexture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_normalTexture.GET
  def _getM_normalTexture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalTexture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate15m_norma'
        'lTexture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_ambientParameter.GET
  def _getM_ambientParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_ambientParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_ambientParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate18m_ambie'
        'ntParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseParameter.GET
  def _getM_diffuseParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate18m_diffu'
        'seParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_normalParameter.GET
  def _getM_normalParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate17m_norma'
        'lParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_specularParameter.GET
  def _getM_specularParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_specularParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_specularParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate19m_specu'
        'larParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_shininessParameter.GET
  def _getM_shininessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_shininessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_shininessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20m_shini'
        'nessParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureScaleParameter.GET
  def _getM_textureScaleParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_textureScaleParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_textureScaleParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate23m_textu'
        'reScaleParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_normalDiffuseGL3Technique.GET
  def _getM_normalDiffuseGL3Technique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseGL3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_normalDiffuseGL2Technique.GET
  def _getM_normalDiffuseGL2Technique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseGL2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_normalDiffuseES2Technique.GET
  def _getM_normalDiffuseES2Technique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseES2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseES2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseES2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_normalDiffuseRHITechnique.GET
  def _getM_normalDiffuseRHITechnique(
      self,
  ) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHITechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseRHITechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseRHITechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_normalDiffuseGL3RenderPass.GET
  def _getM_normalDiffuseGL3RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_norma'
        'lDiffuseGL3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_normalDiffuseGL2RenderPass.GET
  def _getM_normalDiffuseGL2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_norma'
        'lDiffuseGL2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_normalDiffuseES2RenderPass.GET
  def _getM_normalDiffuseES2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseES2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseES2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_norma'
        'lDiffuseES2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_normalDiffuseRHIRenderPass.GET
  def _getM_normalDiffuseRHIRenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHIRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseRHIRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_norma'
        'lDiffuseRHIRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_normalDiffuseGL3Shader.GET
  def _getM_normalDiffuseGL3Shader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate24m_norma'
        'lDiffuseGL3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_normalDiffuseGL3ShaderBuilder.GET
  def _getM_normalDiffuseGL3ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL3ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate31m_norma'
        'lDiffuseGL3ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_normalDiffuseGL2ES2Shader.GET
  def _getM_normalDiffuseGL2ES2Shader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2ES2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL2ES2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseGL2ES2Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_normalDiffuseGL2ES2ShaderBuilder.GET
  def _getM_normalDiffuseGL2ES2ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2ES2ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL2ES2ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate34m_norma'
        'lDiffuseGL2ES2ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_normalDiffuseRHIShader.GET
  def _getM_normalDiffuseRHIShader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHIShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseRHIShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate24m_norma'
        'lDiffuseRHIShader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_normalDiffuseRHIShaderBuilder.GET
  def _getM_normalDiffuseRHIShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHIShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseRHIShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate31m_norma'
        'lDiffuseRHIShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate11m_filte'
        'rKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_normalDiffuseEffect.SET
  def _setM_normalDiffuseEffect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseEffect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException(
          'm_normalDiffuseEffect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseEffect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate21m_norma'
        'lDiffuseEffect',
        self._addressOf(value),
    )

  @m_diffuseTexture.SET
  def _setM_diffuseTexture(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseTexture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_diffuseTexture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate16m_diffu'
        'seTexture',
        self._addressOf(value),
    )

  @m_normalTexture.SET
  def _setM_normalTexture(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalTexture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_normalTexture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate15m_norma'
        'lTexture',
        self._addressOf(value),
    )

  @m_ambientParameter.SET
  def _setM_ambientParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_ambientParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_ambientParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_ambientParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate18m_ambie'
        'ntParameter',
        self._addressOf(value),
    )

  @m_diffuseParameter.SET
  def _setM_diffuseParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_diffuseParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate18m_diffu'
        'seParameter',
        self._addressOf(value),
    )

  @m_normalParameter.SET
  def _setM_normalParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_normalParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate17m_norma'
        'lParameter',
        self._addressOf(value),
    )

  @m_specularParameter.SET
  def _setM_specularParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_specularParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_specularParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_specularParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate19m_specu'
        'larParameter',
        self._addressOf(value),
    )

  @m_shininessParameter.SET
  def _setM_shininessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_shininessParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_shininessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_shininessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20m_shini'
        'nessParameter',
        self._addressOf(value),
    )

  @m_textureScaleParameter.SET
  def _setM_textureScaleParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_textureScaleParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureScaleParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_textureScaleParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate23m_textu'
        'reScaleParameter',
        self._addressOf(value),
    )

  @m_normalDiffuseGL3Technique.SET
  def _setM_normalDiffuseGL3Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_normalDiffuseGL3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseGL3Technique',
        self._addressOf(value),
    )

  @m_normalDiffuseGL2Technique.SET
  def _setM_normalDiffuseGL2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_normalDiffuseGL2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseGL2Technique',
        self._addressOf(value),
    )

  @m_normalDiffuseES2Technique.SET
  def _setM_normalDiffuseES2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseES2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_normalDiffuseES2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseES2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseES2Technique',
        self._addressOf(value),
    )

  @m_normalDiffuseRHITechnique.SET
  def _setM_normalDiffuseRHITechnique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHITechnique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_normalDiffuseRHITechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseRHITechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseRHITechnique',
        self._addressOf(value),
    )

  @m_normalDiffuseGL3RenderPass.SET
  def _setM_normalDiffuseGL3RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_normalDiffuseGL3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_norma'
        'lDiffuseGL3RenderPass',
        self._addressOf(value),
    )

  @m_normalDiffuseGL2RenderPass.SET
  def _setM_normalDiffuseGL2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_normalDiffuseGL2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_norma'
        'lDiffuseGL2RenderPass',
        self._addressOf(value),
    )

  @m_normalDiffuseES2RenderPass.SET
  def _setM_normalDiffuseES2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseES2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_normalDiffuseES2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseES2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_norma'
        'lDiffuseES2RenderPass',
        self._addressOf(value),
    )

  @m_normalDiffuseRHIRenderPass.SET
  def _setM_normalDiffuseRHIRenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHIRenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_normalDiffuseRHIRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseRHIRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_norma'
        'lDiffuseRHIRenderPass',
        self._addressOf(value),
    )

  @m_normalDiffuseGL3Shader.SET
  def _setM_normalDiffuseGL3Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3Shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_normalDiffuseGL3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate24m_norma'
        'lDiffuseGL3Shader',
        self._addressOf(value),
    )

  @m_normalDiffuseGL3ShaderBuilder.SET
  def _setM_normalDiffuseGL3ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_normalDiffuseGL3ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL3ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate31m_norma'
        'lDiffuseGL3ShaderBuilder',
        self._addressOf(value),
    )

  @m_normalDiffuseGL2ES2Shader.SET
  def _setM_normalDiffuseGL2ES2Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2ES2Shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_normalDiffuseGL2ES2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL2ES2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_norma'
        'lDiffuseGL2ES2Shader',
        self._addressOf(value),
    )

  @m_normalDiffuseGL2ES2ShaderBuilder.SET
  def _setM_normalDiffuseGL2ES2ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2ES2ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_normalDiffuseGL2ES2ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseGL2ES2ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate34m_norma'
        'lDiffuseGL2ES2ShaderBuilder',
        self._addressOf(value),
    )

  @m_normalDiffuseRHIShader.SET
  def _setM_normalDiffuseRHIShader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHIShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_normalDiffuseRHIShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseRHIShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate24m_norma'
        'lDiffuseRHIShader',
        self._addressOf(value),
    )

  @m_normalDiffuseRHIShaderBuilder.SET
  def _setM_normalDiffuseRHIShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHIShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_normalDiffuseRHIShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      m_normalDiffuseRHIShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate31m_norma'
        'lDiffuseRHIShaderBuilder',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_filterKey'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate11m_filte'
        'rKey',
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
    'Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    QNormalDiffuseMapMaterialPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapmaterialprivate.html
    """
    #  Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      QNormalDiffuseMapMaterialPrivate()
    self._noteCreation(
        QNormalDiffuseMapMaterialPrivate, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapmaterialprivate.html
    """
    #  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::init()
    ritual = 'ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate4initEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate4init'
          'Ev')
    self.uglySide.call(ritual)

  @overload(QVariant)
  def handleAmbientChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleAmbientChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      handleAmbientChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20handleAmb'
        'ientChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleDiffuseChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleDiffuseChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      handleDiffuseChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20handleDif'
        'fuseChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleNormalChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleNormalChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleNormalChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate19handleNor'
        'malChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleSpecularChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleSpecularChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      handleSpecularChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate21handleSpe'
        'cularChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleShininessChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleShininessChanged(
    const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      handleShininessChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate22handleShi'
        'ninessChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleTextureScaleChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleTextureScaleChanged(
    const QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::
    #      handleTextureScaleChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate25handleTex'
        'tureScaleChangedERK8QVariant',
        self._valueOf(var),
    )

  def q_func(self) -> Optional[Qt3DExtras.QNormalDiffuseMapMaterial]:
    """
    Calls Qt's 'QNormalDiffuseMapMaterial
    *Qt3DExtras::QNormalDiffuseMapMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapmaterialprivate.html

    Returns
    -------

    Optional[Qt3DExtras.QNormalDiffuseMapMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNormalDiffuseMapMaterial
    #      *Qt3DExtras::QNormalDiffuseMapMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QNormalDiffuseMapMaterial._cuteAt(address)
