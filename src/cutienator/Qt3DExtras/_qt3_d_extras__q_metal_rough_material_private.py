"""
Qt3DExtras::QMetalRoughMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qmetalroughmaterial_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QMetalRoughMaterialPrivate to be private: it declares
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
from ..QtCore import QStringList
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


class QMetalRoughMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QMetalRoughMaterialPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QMetalRoughMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QMetalRoughMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QMetalRoughMaterialPrivate that has a
  ritual and that Python can call so far, 5 names in all: 'init',
  'handleTextureScaleChanged', 'updateLayersOnTechnique',
  'updateVertexShaderBasedOnLayers', 'q_func'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QMetalRoughMaterialPrivate that Python can read are attributes,
  23 in all: 'm_baseColorParameter', 'm_metalnessParameter',
  'm_roughnessParameter', 'm_baseColorMapParameter',
  'm_metalnessMapParameter', 'm_roughnessMapParameter',
  'm_ambientOcclusionMapParameter', 'm_normalMapParameter',
  'm_textureScaleParameter', 'm_metalRoughEffect',
  'm_metalRoughGL3Technique', 'm_metalRoughGL3RenderPass',
  'm_metalRoughGL3Shader', 'm_metalRoughGL3ShaderBuilder',
  'm_metalRoughES3Technique', 'm_metalRoughES3RenderPass',
  'm_metalRoughES3Shader', 'm_metalRoughES3ShaderBuilder',
  'm_metalRoughRHITechnique', 'm_metalRoughRHIRenderPass',
  'm_metalRoughRHIShader', 'm_metalRoughRHIShaderBuilder', 'm_filterKey'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMetalRoughMaterial
    *Qt3DExtras::QMetalRoughMaterialPrivate::q_func() const': takes in Python
    what 'QMetalRoughMaterial
    *Qt3DExtras::QMetalRoughMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QMetalRoughMaterialPrivate is created at the first
    use, not by 'Qt3DExtras::QMetalRoughMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QMetalRoughMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QMetalRoughMaterialPrivate'

  #  A C++ Qt3DExtras::QMetalRoughMaterialPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QMetalRoughMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QMetalRoughMaterialPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_baseColorParameter = Field()
  m_metalnessParameter = Field()
  m_roughnessParameter = Field()
  m_baseColorMapParameter = Field()
  m_metalnessMapParameter = Field()
  m_roughnessMapParameter = Field()
  m_ambientOcclusionMapParameter = Field()
  m_normalMapParameter = Field()
  m_textureScaleParameter = Field()
  m_metalRoughEffect = Field()
  m_metalRoughGL3Technique = Field()
  m_metalRoughGL3RenderPass = Field()
  m_metalRoughGL3Shader = Field()
  m_metalRoughGL3ShaderBuilder = Field()
  m_metalRoughES3Technique = Field()
  m_metalRoughES3RenderPass = Field()
  m_metalRoughES3Shader = Field()
  m_metalRoughES3ShaderBuilder = Field()
  m_metalRoughRHITechnique = Field()
  m_metalRoughRHIRenderPass = Field()
  m_metalRoughRHIShader = Field()
  m_metalRoughRHIShaderBuilder = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseColorParameter.GET
  def _getM_baseColorParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_baseColorParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_baseColorParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate20m_baseColorPa'
        'rameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_metalnessParameter.GET
  def _getM_metalnessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalnessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalnessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate20m_metalnessPa'
        'rameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_roughnessParameter.GET
  def _getM_roughnessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_roughnessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_roughnessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate20m_roughnessPa'
        'rameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_baseColorMapParameter.GET
  def _getM_baseColorMapParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_baseColorMapParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_baseColorMapParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate23m_baseColorMa'
        'pParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_metalnessMapParameter.GET
  def _getM_metalnessMapParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalnessMapParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalnessMapParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate23m_metalnessMa'
        'pParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_roughnessMapParameter.GET
  def _getM_roughnessMapParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_roughnessMapParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_roughnessMapParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate23m_roughnessMa'
        'pParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_ambientOcclusionMapParameter.GET
  def _getM_ambientOcclusionMapParameter(
      self,
  ) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_ambientOcclusionMapParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::
    #      m_ambientOcclusionMapParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate30m_ambientOccl'
        'usionMapParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_normalMapParameter.GET
  def _getM_normalMapParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_normalMapParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_normalMapParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate20m_normalMapPa'
        'rameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureScaleParameter.GET
  def _getM_textureScaleParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_textureScaleParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_textureScaleParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate23m_textureScal'
        'eParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_metalRoughEffect.GET
  def _getM_metalRoughEffect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughEffect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughEffect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate18m_metalRoughE'
        'ffect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_metalRoughGL3Technique.GET
  def _getM_metalRoughGL3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate24m_metalRoughG'
        'L3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_metalRoughGL3RenderPass.GET
  def _getM_metalRoughGL3RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate25m_metalRoughG'
        'L3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_metalRoughGL3Shader.GET
  def _getM_metalRoughGL3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate21m_metalRoughG'
        'L3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_metalRoughGL3ShaderBuilder.GET
  def _getM_metalRoughGL3ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::
    #      m_metalRoughGL3ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate28m_metalRoughG'
        'L3ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_metalRoughES3Technique.GET
  def _getM_metalRoughES3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate24m_metalRoughE'
        'S3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_metalRoughES3RenderPass.GET
  def _getM_metalRoughES3RenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate25m_metalRoughE'
        'S3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_metalRoughES3Shader.GET
  def _getM_metalRoughES3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate21m_metalRoughE'
        'S3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_metalRoughES3ShaderBuilder.GET
  def _getM_metalRoughES3ShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3ShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::
    #      m_metalRoughES3ShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate28m_metalRoughE'
        'S3ShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_metalRoughRHITechnique.GET
  def _getM_metalRoughRHITechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHITechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHITechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate24m_metalRoughR'
        'HITechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_metalRoughRHIRenderPass.GET
  def _getM_metalRoughRHIRenderPass(
      self,
  ) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate25m_metalRoughR'
        'HIRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_metalRoughRHIShader.GET
  def _getM_metalRoughRHIShader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate21m_metalRoughR'
        'HIShader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_metalRoughRHIShaderBuilder.GET
  def _getM_metalRoughRHIShaderBuilder(
      self,
  ) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIShaderBuilder'.
    """
    #  reads the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::
    #      m_metalRoughRHIShaderBuilder
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate28m_metalRoughR'
        'HIShaderBuilder',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras26QMetalRoughMaterialPrivate11m_filterKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseColorParameter.SET
  def _setM_baseColorParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_baseColorParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_baseColorParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_baseColorParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate20m_baseColorPa'
        'rameter',
        self._addressOf(value),
    )

  @m_metalnessParameter.SET
  def _setM_metalnessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalnessParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_metalnessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalnessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate20m_metalnessPa'
        'rameter',
        self._addressOf(value),
    )

  @m_roughnessParameter.SET
  def _setM_roughnessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_roughnessParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_roughnessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_roughnessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate20m_roughnessPa'
        'rameter',
        self._addressOf(value),
    )

  @m_baseColorMapParameter.SET
  def _setM_baseColorMapParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_baseColorMapParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_baseColorMapParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_baseColorMapParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate23m_baseColorMa'
        'pParameter',
        self._addressOf(value),
    )

  @m_metalnessMapParameter.SET
  def _setM_metalnessMapParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalnessMapParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_metalnessMapParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalnessMapParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate23m_metalnessMa'
        'pParameter',
        self._addressOf(value),
    )

  @m_roughnessMapParameter.SET
  def _setM_roughnessMapParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_roughnessMapParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_roughnessMapParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_roughnessMapParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate23m_roughnessMa'
        'pParameter',
        self._addressOf(value),
    )

  @m_ambientOcclusionMapParameter.SET
  def _setM_ambientOcclusionMapParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_ambientOcclusionMapParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_ambientOcclusionMapParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::
    #      m_ambientOcclusionMapParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate30m_ambientOccl'
        'usionMapParameter',
        self._addressOf(value),
    )

  @m_normalMapParameter.SET
  def _setM_normalMapParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_normalMapParameter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_normalMapParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_normalMapParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate20m_normalMapPa'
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
    Qt3DExtras::QMetalRoughMaterialPrivate::m_textureScaleParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureScaleParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_textureScaleParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate23m_textureScal'
        'eParameter',
        self._addressOf(value),
    )

  @m_metalRoughEffect.SET
  def _setM_metalRoughEffect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughEffect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException(
          'm_metalRoughEffect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughEffect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate18m_metalRoughE'
        'ffect',
        self._addressOf(value),
    )

  @m_metalRoughGL3Technique.SET
  def _setM_metalRoughGL3Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_metalRoughGL3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate24m_metalRoughG'
        'L3Technique',
        self._addressOf(value),
    )

  @m_metalRoughGL3RenderPass.SET
  def _setM_metalRoughGL3RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_metalRoughGL3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate25m_metalRoughG'
        'L3RenderPass',
        self._addressOf(value),
    )

  @m_metalRoughGL3Shader.SET
  def _setM_metalRoughGL3Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3Shader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_metalRoughGL3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate21m_metalRoughG'
        'L3Shader',
        self._addressOf(value),
    )

  @m_metalRoughGL3ShaderBuilder.SET
  def _setM_metalRoughGL3ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughGL3ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_metalRoughGL3ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::
    #      m_metalRoughGL3ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate28m_metalRoughG'
        'L3ShaderBuilder',
        self._addressOf(value),
    )

  @m_metalRoughES3Technique.SET
  def _setM_metalRoughES3Technique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_metalRoughES3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate24m_metalRoughE'
        'S3Technique',
        self._addressOf(value),
    )

  @m_metalRoughES3RenderPass.SET
  def _setM_metalRoughES3RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_metalRoughES3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate25m_metalRoughE'
        'S3RenderPass',
        self._addressOf(value),
    )

  @m_metalRoughES3Shader.SET
  def _setM_metalRoughES3Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3Shader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_metalRoughES3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate21m_metalRoughE'
        'S3Shader',
        self._addressOf(value),
    )

  @m_metalRoughES3ShaderBuilder.SET
  def _setM_metalRoughES3ShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughES3ShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_metalRoughES3ShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::
    #      m_metalRoughES3ShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate28m_metalRoughE'
        'S3ShaderBuilder',
        self._addressOf(value),
    )

  @m_metalRoughRHITechnique.SET
  def _setM_metalRoughRHITechnique(
      self,
      value: Qt3DRender.QTechnique,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHITechnique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_metalRoughRHITechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHITechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate24m_metalRoughR'
        'HITechnique',
        self._addressOf(value),
    )

  @m_metalRoughRHIRenderPass.SET
  def _setM_metalRoughRHIRenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIRenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_metalRoughRHIRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate25m_metalRoughR'
        'HIRenderPass',
        self._addressOf(value),
    )

  @m_metalRoughRHIShader.SET
  def _setM_metalRoughRHIShader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIShader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_metalRoughRHIShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate21m_metalRoughR'
        'HIShader',
        self._addressOf(value),
    )

  @m_metalRoughRHIShaderBuilder.SET
  def _setM_metalRoughRHIShaderBuilder(
      self,
      value: Qt3DRender.QShaderProgramBuilder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgramBuilder *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_metalRoughRHIShaderBuilder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgramBuilder, NoneType)):
      raise TypeException(
          'm_metalRoughRHIShaderBuilder', value, Qt3DRender.QShaderProgramBuilder, NoneType)
    #  writes the data member Qt3DRender::QShaderProgramBuilder *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::
    #      m_metalRoughRHIShaderBuilder
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate28m_metalRoughR'
        'HIShaderBuilder',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QMetalRoughMaterialPrivate::m_filterKey'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QMetalRoughMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras26QMetalRoughMaterialPrivate11m_filterKey',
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
    'Qt3DExtras::QMetalRoughMaterialPrivate::QMetalRoughMaterialPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmetalroughmaterialprivate.html
    """
    #  Qt3DExtras::QMetalRoughMaterialPrivate::QMetalRoughMaterialPrivate()
    self._noteCreation(QMetalRoughMaterialPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras26QMetalRoughMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QMetalRoughMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmetalroughmaterialprivate.html#init
    """
    #  void Qt3DExtras::QMetalRoughMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMetalRoughMaterialPrivate4initEv',
    )

  @overload(QVariant)
  def handleTextureScaleChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QMetalRoughMaterialPrivate::handleTextureScaleChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmetalroughmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void
    #      Qt3DExtras::QMetalRoughMaterialPrivate::handleTextureScaleChanged(
    #      const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMetalRoughMaterialPrivate25handleTextureSc'
        'aleChangedERK8QVariant',
        self._valueOf(var),
    )

  @overload(QStringList)
  def updateLayersOnTechnique(self, layers: QStringList) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QMetalRoughMaterialPrivate::updateLayersOnTechnique(const
    QStringList &layers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmetalroughmaterialprivate.html

    Parameters
    ----------

    layers : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DExtras::QMetalRoughMaterialPrivate::updateLayersOnTechnique(
    #      const QStringList &layers)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMetalRoughMaterialPrivate23updateLayersOnT'
        'echniqueERK5QListI7QStringE',
        self._valueOf(layers),
    )

  @overload(QStringList)
  def updateVertexShaderBasedOnLayers(self, layers: QStringList) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QMetalRoughMaterialPrivate::updateVertexShaderBasedOnLayers(
    const QStringList &layers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmetalroughmaterialprivate.html

    Parameters
    ----------

    layers : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DExtras::QMetalRoughMaterialPrivate::
    #      updateVertexShaderBasedOnLayers(const QStringList &layers)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMetalRoughMaterialPrivate31updateVertexSha'
        'derBasedOnLayersERK5QListI7QStringE',
        self._valueOf(layers),
    )

  def q_func(self) -> Optional[Qt3DExtras.QMetalRoughMaterial]:
    """
    Calls Qt's 'QMetalRoughMaterial
    *Qt3DExtras::QMetalRoughMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qmetalroughmaterialprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QMetalRoughMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMetalRoughMaterial *Qt3DExtras::QMetalRoughMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras26QMetalRoughMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QMetalRoughMaterial._cuteAt(address)
