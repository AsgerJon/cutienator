"""
Qt3DExtras::QMorphPhongMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qmorphphongmaterial_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QMorphPhongMaterialPrivate to be private: it declares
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


class QMorphPhongMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QMorphPhongMaterialPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QMorphPhongMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QMorphPhongMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QMorphPhongMaterialPrivate that has a
  ritual and that Python can call so far, 7 names in all: 'init',
  'handleAmbientChanged', 'handleDiffuseChanged', 'handleSpecularChanged',
  'handleShininessChanged', 'handleInterpolatorChanged', 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QMorphPhongMaterialPrivate that Python can read are attributes,
  21 in all: 'm_phongEffect', 'm_ambientParameter', 'm_diffuseParameter',
  'm_specularParameter', 'm_shininessParameter', 'm_interpolatorParameter',
  'm_phongGL3Technique', 'm_phongGL2Technique', 'm_phongES2Technique',
  'm_phongRHITechnique', 'm_phongGL3RenderPass', 'm_phongGL2RenderPass',
  'm_phongES2RenderPass', 'm_phongRHIRenderPass', 'm_phongGL3Shader',
  'm_phongGL2ES2Shader', 'm_phongRHIShader', 'm_phongGL3ShaderBuilder',
  'm_phongGL2ES2ShaderBuilder', 'm_phongRHIShaderBuilder', 'm_filterKey'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMorphPhongMaterial
    *Qt3DExtras::QMorphPhongMaterialPrivate::q_func() const': takes in Python
    what 'QMorphPhongMaterial
    *Qt3DExtras::QMorphPhongMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QMorphPhongMaterialPrivate is created at the first
    use, not by 'Qt3DExtras::QMorphPhongMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QMorphPhongMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QMorphPhongMaterialPrivate'

  #  A C++ Qt3DExtras::QMorphPhongMaterialPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QMorphPhongMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QMorphPhongMaterialPrivate, each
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
  m_interpolatorParameter = Field()
  m_phongGL3Technique = Field()
  m_phongGL2Technique = Field()
  m_phongES2Technique = Field()
  m_phongRHITechnique = Field()
  m_phongGL3RenderPass = Field()
  m_phongGL2RenderPass = Field()
  m_phongES2RenderPass = Field()
  m_phongRHIRenderPass = Field()
  m_phongGL3Shader = Field()
  m_phongGL2ES2Shader = Field()
  m_phongRHIShader = Field()
  m_phongGL3ShaderBuilder = Field()
  m_phongGL2ES2ShaderBuilder = Field()
  m_phongRHIShaderBuilder = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_phongEffect.GET
  def _getM_phongEffect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongEffect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongEffect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate13m_phongEffect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_ambientParameter.GET
  def _getM_ambientParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_ambientParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_ambientParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate18m_ambientPara'
        'meter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_diffuseParameter.GET
  def _getM_diffuseParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_diffuseParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_diffuseParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate18m_diffusePara'
        'meter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_specularParameter.GET
  def _getM_specularParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_specularParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_specularParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate19m_specularPar'
        'ameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_shininessParameter.GET
  def _getM_shininessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_shininessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_shininessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate20m_shininessPa'
        'rameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_interpolatorParameter.GET
  def _getM_interpolatorParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_interpolatorParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_interpolatorParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate23m_interpolato'
        'rParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_phongGL3Technique.GET
  def _getM_phongGL3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongGL3Tec'
        'hnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_phongGL2Technique.GET
  def _getM_phongGL2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongGL2Tec'
        'hnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_phongES2Technique.GET
  def _getM_phongES2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongES2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongES2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongES2Tec'
        'hnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_phongRHITechnique.GET
  def _getM_phongRHITechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHITechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHITechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongRHITec'
        'hnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_phongGL3RenderPass.GET
  def _getM_phongGL3RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate20m_phongGL3Ren'
        'derPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_phongGL2RenderPass.GET
  def _getM_phongGL2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate20m_phongGL2Ren'
        'derPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_phongES2RenderPass.GET
  def _getM_phongES2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongES2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongES2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate20m_phongES2Ren'
        'derPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_phongRHIRenderPass.GET
  def _getM_phongRHIRenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate20m_phongRHIRen'
        'derPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_phongGL3Shader.GET
  def _getM_phongGL3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate16m_phongGL3Sha'
        'der',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_phongGL2ES2Shader.GET
  def _getM_phongGL2ES2Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2ES2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2ES2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongGL2ES2'
        'Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_phongRHIShader.GET
  def _getM_phongRHIShader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate16m_phongRHISha'
        'der',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_phongGL3ShaderBuilder.GET
  def _getM_phongGL3ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate23m_phongGL3Sha'
        'derBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_phongGL2ES2ShaderBuilder.GET
  def _getM_phongGL2ES2ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2ES2ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2ES2ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate26m_phongGL2ES2'
        'ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_phongRHIShaderBuilder.GET
  def _getM_phongRHIShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate23m_phongRHISha'
        'derBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMorphPhongMaterialPrivate11m_filterKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_phongEffect.SET
  def _setM_phongEffect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongEffect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException(
          'm_phongEffect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongEffect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate13m_phongEffect',
        self._addressOf(value),
    )

  @m_ambientParameter.SET
  def _setM_ambientParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_ambientParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_ambientParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_ambientParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate18m_ambientPara'
        'meter',
        self._addressOf(value),
    )

  @m_diffuseParameter.SET
  def _setM_diffuseParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_diffuseParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_diffuseParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_diffuseParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate18m_diffusePara'
        'meter',
        self._addressOf(value),
    )

  @m_specularParameter.SET
  def _setM_specularParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_specularParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_specularParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_specularParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate19m_specularPar'
        'ameter',
        self._addressOf(value),
    )

  @m_shininessParameter.SET
  def _setM_shininessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_shininessParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_shininessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_shininessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate20m_shininessPa'
        'rameter',
        self._addressOf(value),
    )

  @m_interpolatorParameter.SET
  def _setM_interpolatorParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_interpolatorParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_interpolatorParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_interpolatorParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate23m_interpolato'
        'rParameter',
        self._addressOf(value),
    )

  @m_phongGL3Technique.SET
  def _setM_phongGL3Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3Technique'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_phongGL3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongGL3Tec'
        'hnique',
        self._addressOf(value),
    )

  @m_phongGL2Technique.SET
  def _setM_phongGL2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2Technique'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_phongGL2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongGL2Tec'
        'hnique',
        self._addressOf(value),
    )

  @m_phongES2Technique.SET
  def _setM_phongES2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongES2Technique'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_phongES2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongES2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongES2Tec'
        'hnique',
        self._addressOf(value),
    )

  @m_phongRHITechnique.SET
  def _setM_phongRHITechnique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHITechnique'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_phongRHITechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHITechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongRHITec'
        'hnique',
        self._addressOf(value),
    )

  @m_phongGL3RenderPass.SET
  def _setM_phongGL3RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3RenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_phongGL3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate20m_phongGL3Ren'
        'derPass',
        self._addressOf(value),
    )

  @m_phongGL2RenderPass.SET
  def _setM_phongGL2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2RenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_phongGL2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate20m_phongGL2Ren'
        'derPass',
        self._addressOf(value),
    )

  @m_phongES2RenderPass.SET
  def _setM_phongES2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongES2RenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_phongES2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongES2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate20m_phongES2Ren'
        'derPass',
        self._addressOf(value),
    )

  @m_phongRHIRenderPass.SET
  def _setM_phongRHIRenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIRenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_phongRHIRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate20m_phongRHIRen'
        'derPass',
        self._addressOf(value),
    )

  @m_phongGL3Shader.SET
  def _setM_phongGL3Shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3Shader'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_phongGL3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate16m_phongGL3Sha'
        'der',
        self._addressOf(value),
    )

  @m_phongGL2ES2Shader.SET
  def _setM_phongGL2ES2Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2ES2Shader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_phongGL2ES2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2ES2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate19m_phongGL2ES2'
        'Shader',
        self._addressOf(value),
    )

  @m_phongRHIShader.SET
  def _setM_phongRHIShader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIShader'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_phongRHIShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate16m_phongRHISha'
        'der',
        self._addressOf(value),
    )

  @m_phongGL3ShaderBuilder.SET
  def _setM_phongGL3ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_phongGL3ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL3ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate23m_phongGL3Sha'
        'derBuilder',
        self._addressOf(value),
    )

  @m_phongGL2ES2ShaderBuilder.SET
  def _setM_phongGL2ES2ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2ES2ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_phongGL2ES2ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongGL2ES2ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate26m_phongGL2ES2'
        'ShaderBuilder',
        self._addressOf(value),
    )

  @m_phongRHIShaderBuilder.SET
  def _setM_phongRHIShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_phongRHIShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_phongRHIShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate23m_phongRHISha'
        'derBuilder',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QMorphPhongMaterialPrivate::m_filterKey'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QMorphPhongMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMorphPhongMaterialPrivate11m_filterKey',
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
    'Qt3DExtras::QMorphPhongMaterialPrivate::QMorphPhongMaterialPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmorphphongmaterialprivate.html
    """
    #  Qt3DExtras::QMorphPhongMaterialPrivate::QMorphPhongMaterialPrivate()
    self._noteCreation(QMorphPhongMaterialPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras26QMorphPhongMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QMorphPhongMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmorphphongmaterialprivate.html#init
    """
    #  void Qt3DExtras::QMorphPhongMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMorphPhongMaterialPrivate4initEv',
    )

  @overload(QVariant)
  def handleAmbientChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QMorphPhongMaterialPrivate::handleAmbientChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmorphphongmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QMorphPhongMaterialPrivate::handleAmbientChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMorphPhongMaterialPrivate20handleAmbientCh'
        'angedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleDiffuseChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QMorphPhongMaterialPrivate::handleDiffuseChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmorphphongmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QMorphPhongMaterialPrivate::handleDiffuseChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMorphPhongMaterialPrivate20handleDiffuseCh'
        'angedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleSpecularChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QMorphPhongMaterialPrivate::handleSpecularChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmorphphongmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QMorphPhongMaterialPrivate::handleSpecularChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMorphPhongMaterialPrivate21handleSpecularC'
        'hangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleShininessChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QMorphPhongMaterialPrivate::handleShininessChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmorphphongmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QMorphPhongMaterialPrivate::handleShininessChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMorphPhongMaterialPrivate22handleShininess'
        'ChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleInterpolatorChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QMorphPhongMaterialPrivate::handleInterpolatorChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmorphphongmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QMorphPhongMaterialPrivate::handleInterpolatorChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMorphPhongMaterialPrivate25handleInterpola'
        'torChangedERK8QVariant',
        self._valueOf(var),
    )

  def q_func(self) -> Optional[Qt3DExtras.QMorphPhongMaterial]:
    """
    Calls Qt's 'QMorphPhongMaterial
    *Qt3DExtras::QMorphPhongMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmorphphongmaterialprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QMorphPhongMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMorphPhongMaterial *Qt3DExtras::QMorphPhongMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMorphPhongMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QMorphPhongMaterial._cuteAt(address)
