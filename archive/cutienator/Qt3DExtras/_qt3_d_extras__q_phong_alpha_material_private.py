"""
Qt3DExtras::QPhongAlphaMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qphongalphamaterial_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QPhongAlphaMaterialPrivate to be private: it declares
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


class QPhongAlphaMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QPhongAlphaMaterialPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QPhongAlphaMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QPhongAlphaMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QPhongAlphaMaterialPrivate that has a
  ritual and that Python can call so far, 6 names in all: 'init',
  'handleAmbientChanged', 'handleDiffuseChanged', 'handleSpecularChanged',
  'handleShininessChanged', 'q_func'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's
  Qt3DExtras::QPhongAlphaMaterialPrivate that Python can read are attributes,
  23 in all: 'm_phongEffect', 'm_ambientParameter', 'm_diffuseParameter',
  'm_specularParameter', 'm_shininessParameter', 'm_phongAlphaGL3Technique',
  'm_phongAlphaGL2Technique', 'm_phongAlphaES2Technique',
  'm_phongAlphaRHITechnique', 'm_phongAlphaGL3RenderPass',
  'm_phongAlphaGL2RenderPass', 'm_phongAlphaES2RenderPass',
  'm_phongAlphaRHIRenderPass', 'm_phongAlphaGL3Shader',
  'm_phongAlphaGL3ShaderBuilder', 'm_phongAlphaGL2ES2Shader',
  'm_phongAlphaGL2ES2ShaderBuilder', 'm_phongAlphaRHIShader',
  'm_phongAlphaRHIShaderBuilder', 'm_noDepthMask', 'm_blendState',
  'm_blendEquation', 'm_filterKey'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPhongAlphaMaterial
    *Qt3DExtras::QPhongAlphaMaterialPrivate::q_func() const': takes in Python
    what 'QPhongAlphaMaterial
    *Qt3DExtras::QPhongAlphaMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QPhongAlphaMaterialPrivate is created at the first
    use, not by 'Qt3DExtras::QPhongAlphaMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QPhongAlphaMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QPhongAlphaMaterialPrivate'

  #  A C++ Qt3DExtras::QPhongAlphaMaterialPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QPhongAlphaMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QPhongAlphaMaterialPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_phongEffect = Field()
  m_ambientParameter = Field()
  m_diffuseParameter = Field()
  m_specularParameter = Field()
  m_shininessParameter = Field()
  m_phongAlphaGL3Technique = Field()
  m_phongAlphaGL2Technique = Field()
  m_phongAlphaES2Technique = Field()
  m_phongAlphaRHITechnique = Field()
  m_phongAlphaGL3RenderPass = Field()
  m_phongAlphaGL2RenderPass = Field()
  m_phongAlphaES2RenderPass = Field()
  m_phongAlphaRHIRenderPass = Field()
  m_phongAlphaGL3Shader = Field()
  m_phongAlphaGL3ShaderBuilder = Field()
  m_phongAlphaGL2ES2Shader = Field()
  m_phongAlphaGL2ES2ShaderBuilder = Field()
  m_phongAlphaRHIShader = Field()
  m_phongAlphaRHIShaderBuilder = Field()
  m_noDepthMask = Field()
  m_blendState = Field()
  m_blendEquation = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_phongEffect.GET
  def _getM_phongEffect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongEffect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongEffect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate13m_phongEffect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_ambientParameter.GET
  def _getM_ambientParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_ambientParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_ambientParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate18m_ambientPara'
        'meter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseParameter.GET
  def _getM_diffuseParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_diffuseParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_diffuseParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate18m_diffusePara'
        'meter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_specularParameter.GET
  def _getM_specularParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_specularParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_specularParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate19m_specularPar'
        'ameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_shininessParameter.GET
  def _getM_shininessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_shininessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_shininessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate20m_shininessPa'
        'rameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_phongAlphaGL3Technique.GET
  def _getM_phongAlphaGL3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaG'
        'L3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_phongAlphaGL2Technique.GET
  def _getM_phongAlphaGL2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaG'
        'L2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_phongAlphaES2Technique.GET
  def _getM_phongAlphaES2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaE'
        'S2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_phongAlphaRHITechnique.GET
  def _getM_phongAlphaRHITechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHITechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHITechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaR'
        'HITechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_phongAlphaGL3RenderPass.GET
  def _getM_phongAlphaGL3RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaG'
        'L3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_phongAlphaGL2RenderPass.GET
  def _getM_phongAlphaGL2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaG'
        'L2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_phongAlphaES2RenderPass.GET
  def _getM_phongAlphaES2RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaE'
        'S2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_phongAlphaRHIRenderPass.GET
  def _getM_phongAlphaRHIRenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaR'
        'HIRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_phongAlphaGL3Shader.GET
  def _getM_phongAlphaGL3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate21m_phongAlphaG'
        'L3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_phongAlphaGL3ShaderBuilder.GET
  def _getM_phongAlphaGL3ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::
    #      m_phongAlphaGL3ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate28m_phongAlphaG'
        'L3ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_phongAlphaGL2ES2Shader.GET
  def _getM_phongAlphaGL2ES2Shader(
      self,
  ) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaG'
        'L2ES2Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_phongAlphaGL2ES2ShaderBuilder.GET
  def _getM_phongAlphaGL2ES2ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::
    #      m_phongAlphaGL2ES2ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate31m_phongAlphaG'
        'L2ES2ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_phongAlphaRHIShader.GET
  def _getM_phongAlphaRHIShader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate21m_phongAlphaR'
        'HIShader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_phongAlphaRHIShaderBuilder.GET
  def _getM_phongAlphaRHIShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::
    #      m_phongAlphaRHIShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate28m_phongAlphaR'
        'HIShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_noDepthMask.GET
  def _getM_noDepthMask(self) -> Optional[Qt3DRender.QNoDepthMask]:
    """
    Reads Qt's data member 'Qt3DRender::QNoDepthMask *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_noDepthMask'.
    """
    #  reads the data member Qt3DRender::QNoDepthMask *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_noDepthMask
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate13m_noDepthMask',
    )
    return Qt3DRender.QNoDepthMask._cuteAt(address)

  @m_blendState.GET
  def _getM_blendState(self) -> Optional[Qt3DRender.QBlendEquationArguments]:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquationArguments *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendState'.
    """
    #  reads the data member Qt3DRender::QBlendEquationArguments *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendState
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate12m_blendState',
    )
    return Qt3DRender.QBlendEquationArguments._cuteAt(address)

  @m_blendEquation.GET
  def _getM_blendEquation(self) -> Optional[Qt3DRender.QBlendEquation]:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquation *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendEquation'.
    """
    #  reads the data member Qt3DRender::QBlendEquation *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendEquation
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate15m_blendEquati'
        'on',
    )
    return Qt3DRender.QBlendEquation._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate11m_filterKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_phongEffect.SET
  def _setM_phongEffect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongEffect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException(
          'm_phongEffect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongEffect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate13m_phongEffect',
        self._addressOf(value),
    )

  @m_ambientParameter.SET
  def _setM_ambientParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_ambientParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_ambientParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_ambientParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate18m_ambientPara'
        'meter',
        self._addressOf(value),
    )

  @m_diffuseParameter.SET
  def _setM_diffuseParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_diffuseParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_diffuseParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_diffuseParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate18m_diffusePara'
        'meter',
        self._addressOf(value),
    )

  @m_specularParameter.SET
  def _setM_specularParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_specularParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_specularParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_specularParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate19m_specularPar'
        'ameter',
        self._addressOf(value),
    )

  @m_shininessParameter.SET
  def _setM_shininessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_shininessParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_shininessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_shininessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate20m_shininessPa'
        'rameter',
        self._addressOf(value),
    )

  @m_phongAlphaGL3Technique.SET
  def _setM_phongAlphaGL3Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_phongAlphaGL3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaG'
        'L3Technique',
        self._addressOf(value),
    )

  @m_phongAlphaGL2Technique.SET
  def _setM_phongAlphaGL2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_phongAlphaGL2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaG'
        'L2Technique',
        self._addressOf(value),
    )

  @m_phongAlphaES2Technique.SET
  def _setM_phongAlphaES2Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_phongAlphaES2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaE'
        'S2Technique',
        self._addressOf(value),
    )

  @m_phongAlphaRHITechnique.SET
  def _setM_phongAlphaRHITechnique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHITechnique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_phongAlphaRHITechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHITechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaR'
        'HITechnique',
        self._addressOf(value),
    )

  @m_phongAlphaGL3RenderPass.SET
  def _setM_phongAlphaGL3RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_phongAlphaGL3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaG'
        'L3RenderPass',
        self._addressOf(value),
    )

  @m_phongAlphaGL2RenderPass.SET
  def _setM_phongAlphaGL2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_phongAlphaGL2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaG'
        'L2RenderPass',
        self._addressOf(value),
    )

  @m_phongAlphaES2RenderPass.SET
  def _setM_phongAlphaES2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_phongAlphaES2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaE'
        'S2RenderPass',
        self._addressOf(value),
    )

  @m_phongAlphaRHIRenderPass.SET
  def _setM_phongAlphaRHIRenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIRenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_phongAlphaRHIRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaR'
        'HIRenderPass',
        self._addressOf(value),
    )

  @m_phongAlphaGL3Shader.SET
  def _setM_phongAlphaGL3Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Shader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_phongAlphaGL3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate21m_phongAlphaG'
        'L3Shader',
        self._addressOf(value),
    )

  @m_phongAlphaGL3ShaderBuilder.SET
  def _setM_phongAlphaGL3ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_phongAlphaGL3ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::
    #      m_phongAlphaGL3ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate28m_phongAlphaG'
        'L3ShaderBuilder',
        self._addressOf(value),
    )

  @m_phongAlphaGL2ES2Shader.SET
  def _setM_phongAlphaGL2ES2Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2Shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_phongAlphaGL2ES2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaG'
        'L2ES2Shader',
        self._addressOf(value),
    )

  @m_phongAlphaGL2ES2ShaderBuilder.SET
  def _setM_phongAlphaGL2ES2ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_phongAlphaGL2ES2ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::
    #      m_phongAlphaGL2ES2ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate31m_phongAlphaG'
        'L2ES2ShaderBuilder',
        self._addressOf(value),
    )

  @m_phongAlphaRHIShader.SET
  def _setM_phongAlphaRHIShader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_phongAlphaRHIShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate21m_phongAlphaR'
        'HIShader',
        self._addressOf(value),
    )

  @m_phongAlphaRHIShaderBuilder.SET
  def _setM_phongAlphaRHIShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_phongAlphaRHIShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::
    #      m_phongAlphaRHIShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate28m_phongAlphaR'
        'HIShaderBuilder',
        self._addressOf(value),
    )

  @m_noDepthMask.SET
  def _setM_noDepthMask(self, value: Qt3DRender.QNoDepthMask) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QNoDepthMask *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_noDepthMask'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QNoDepthMask, NoneType)):
      raise TypeException(
          'm_noDepthMask', value, Qt3DRender.QNoDepthMask, NoneType)
    #  writes the data member Qt3DRender::QNoDepthMask *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_noDepthMask
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate13m_noDepthMask',
        self._addressOf(value),
    )

  @m_blendState.SET
  def _setM_blendState(
      self,
      value: Qt3DRender.QBlendEquationArguments,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquationArguments *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendState'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QBlendEquationArguments, NoneType)):
      raise TypeException(
          'm_blendState', value, Qt3DRender.QBlendEquationArguments, NoneType)
    #  writes the data member Qt3DRender::QBlendEquationArguments *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendState
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate12m_blendState',
        self._addressOf(value),
    )

  @m_blendEquation.SET
  def _setM_blendEquation(self, value: Qt3DRender.QBlendEquation) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquation *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendEquation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QBlendEquation, NoneType)):
      raise TypeException(
          'm_blendEquation', value, Qt3DRender.QBlendEquation, NoneType)
    #  writes the data member Qt3DRender::QBlendEquation *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendEquation
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate15m_blendEquati'
        'on',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QPhongAlphaMaterialPrivate::m_filterKey'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate11m_filterKey',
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
    'Qt3DExtras::QPhongAlphaMaterialPrivate::QPhongAlphaMaterialPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qphongalphamaterialprivate.html
    """
    #  Qt3DExtras::QPhongAlphaMaterialPrivate::QPhongAlphaMaterialPrivate()
    self._noteCreation(QPhongAlphaMaterialPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QPhongAlphaMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qphongalphamaterialprivate.html#init
    """
    #  void Qt3DExtras::QPhongAlphaMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate4initEv',
    )

  @overload(QVariant)
  def handleAmbientChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QPhongAlphaMaterialPrivate::handleAmbientChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qphongalphamaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::handleAmbientChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate20handleAmbientCh'
        'angedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleDiffuseChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QPhongAlphaMaterialPrivate::handleDiffuseChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qphongalphamaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QPhongAlphaMaterialPrivate::handleDiffuseChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate20handleDiffuseCh'
        'angedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleSpecularChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QPhongAlphaMaterialPrivate::handleSpecularChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qphongalphamaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QPhongAlphaMaterialPrivate::handleSpecularChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate21handleSpecularC'
        'hangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleShininessChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QPhongAlphaMaterialPrivate::handleShininessChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qphongalphamaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QPhongAlphaMaterialPrivate::handleShininessChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate22handleShininess'
        'ChangedERK8QVariant',
        self._valueOf(var),
    )

  def q_func(self) -> Optional[Qt3DExtras.QPhongAlphaMaterial]:
    """
    Calls Qt's 'QPhongAlphaMaterial
    *Qt3DExtras::QPhongAlphaMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qphongalphamaterialprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QPhongAlphaMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPhongAlphaMaterial *Qt3DExtras::QPhongAlphaMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QPhongAlphaMaterial._cuteAt(address)
