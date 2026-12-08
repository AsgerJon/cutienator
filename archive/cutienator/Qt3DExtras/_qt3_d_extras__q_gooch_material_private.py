"""
Qt3DExtras::QGoochMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qgoochmaterial_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QGoochMaterialPrivate to be private: it declares the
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

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGoochMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QGoochMaterialPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QGoochMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QGoochMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QGoochMaterialPrivate that has a ritual
  and that Python can call so far, 9 names in all: 'init',
  'handleDiffuseChanged', 'handleSpecularChanged', 'handleCoolChanged',
  'handleWarmChanged', 'handleAlphaChanged', 'handleBetaChanged',
  'handleShininessChanged', 'q_func'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's Qt3DExtras::QGoochMaterialPrivate
  that Python can read are attributes, 20 in all: 'm_effect',
  'm_diffuseParameter', 'm_specularParameter', 'm_coolParameter',
  'm_warmParameter', 'm_alphaParameter', 'm_betaParameter',
  'm_shininessParameter', 'm_gl3Technique', 'm_gl2Technique',
  'm_es2Technique', 'm_rhiTechnique', 'm_gl3RenderPass', 'm_gl2RenderPass',
  'm_es2RenderPass', 'm_rhiRenderPass', 'm_gl3Shader', 'm_gl2ES2Shader',
  'm_rhiShader', 'm_filterKey'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGoochMaterial *Qt3DExtras::QGoochMaterialPrivate::q_func()
    const': takes in Python what 'QGoochMaterial
    *Qt3DExtras::QGoochMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QGoochMaterialPrivate is created at the first use,
    not by 'Qt3DExtras::QGoochMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QGoochMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QGoochMaterialPrivate'

  #  A C++ Qt3DExtras::QGoochMaterialPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QGoochMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QGoochMaterialPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_effect = Field()
  m_diffuseParameter = Field()
  m_specularParameter = Field()
  m_coolParameter = Field()
  m_warmParameter = Field()
  m_alphaParameter = Field()
  m_betaParameter = Field()
  m_shininessParameter = Field()
  m_gl3Technique = Field()
  m_gl2Technique = Field()
  m_es2Technique = Field()
  m_rhiTechnique = Field()
  m_gl3RenderPass = Field()
  m_gl2RenderPass = Field()
  m_es2RenderPass = Field()
  m_rhiRenderPass = Field()
  m_gl3Shader = Field()
  m_gl2ES2Shader = Field()
  m_rhiShader = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effect.GET
  def _getM_effect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QGoochMaterialPrivate::m_effect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QGoochMaterialPrivate::m_effect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate8m_effect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_diffuseParameter.GET
  def _getM_diffuseParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_diffuseParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_diffuseParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate18m_diffuseParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_specularParameter.GET
  def _getM_specularParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_specularParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_specularParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate19m_specularParamete'
        'r',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_coolParameter.GET
  def _getM_coolParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_coolParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_coolParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_coolParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_warmParameter.GET
  def _getM_warmParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_warmParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_warmParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_warmParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_alphaParameter.GET
  def _getM_alphaParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_alphaParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_alphaParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate16m_alphaParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_betaParameter.GET
  def _getM_betaParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_betaParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_betaParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_betaParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_shininessParameter.GET
  def _getM_shininessParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_shininessParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_shininessParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate20m_shininessParamet'
        'er',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_gl3Technique.GET
  def _getM_gl3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QGoochMaterialPrivate::m_gl3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_gl3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_gl2Technique.GET
  def _getM_gl2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QGoochMaterialPrivate::m_gl2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_gl2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_es2Technique.GET
  def _getM_es2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QGoochMaterialPrivate::m_es2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QGoochMaterialPrivate::m_es2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_es2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_rhiTechnique.GET
  def _getM_rhiTechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QGoochMaterialPrivate::m_rhiTechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QGoochMaterialPrivate::m_rhiTechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_rhiTechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_gl3RenderPass.GET
  def _getM_gl3RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QGoochMaterialPrivate::m_gl3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_gl3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_gl2RenderPass.GET
  def _getM_gl2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QGoochMaterialPrivate::m_gl2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_gl2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_es2RenderPass.GET
  def _getM_es2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QGoochMaterialPrivate::m_es2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QGoochMaterialPrivate::m_es2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_es2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_rhiRenderPass.GET
  def _getM_rhiRenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QGoochMaterialPrivate::m_rhiRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QGoochMaterialPrivate::m_rhiRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_rhiRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_gl3Shader.GET
  def _getM_gl3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QGoochMaterialPrivate::m_gl3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate11m_gl3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_gl2ES2Shader.GET
  def _getM_gl2ES2Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QGoochMaterialPrivate::m_gl2ES2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl2ES2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_gl2ES2Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_rhiShader.GET
  def _getM_rhiShader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QGoochMaterialPrivate::m_rhiShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QGoochMaterialPrivate::m_rhiShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate11m_rhiShader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QGoochMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QGoochMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QGoochMaterialPrivate11m_filterKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effect.SET
  def _setM_effect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QGoochMaterialPrivate::m_effect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException('m_effect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QGoochMaterialPrivate::m_effect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate8m_effect',
        self._addressOf(value),
    )

  @m_diffuseParameter.SET
  def _setM_diffuseParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_diffuseParameter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_diffuseParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_diffuseParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate18m_diffuseParameter',
        self._addressOf(value),
    )

  @m_specularParameter.SET
  def _setM_specularParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_specularParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_specularParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_specularParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate19m_specularParamete'
        'r',
        self._addressOf(value),
    )

  @m_coolParameter.SET
  def _setM_coolParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_coolParameter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_coolParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_coolParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_coolParameter',
        self._addressOf(value),
    )

  @m_warmParameter.SET
  def _setM_warmParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_warmParameter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_warmParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_warmParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_warmParameter',
        self._addressOf(value),
    )

  @m_alphaParameter.SET
  def _setM_alphaParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_alphaParameter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_alphaParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_alphaParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate16m_alphaParameter',
        self._addressOf(value),
    )

  @m_betaParameter.SET
  def _setM_betaParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_betaParameter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_betaParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_betaParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_betaParameter',
        self._addressOf(value),
    )

  @m_shininessParameter.SET
  def _setM_shininessParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QGoochMaterialPrivate::m_shininessParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_shininessParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QGoochMaterialPrivate::m_shininessParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate20m_shininessParamet'
        'er',
        self._addressOf(value),
    )

  @m_gl3Technique.SET
  def _setM_gl3Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QGoochMaterialPrivate::m_gl3Technique'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_gl3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_gl3Technique',
        self._addressOf(value),
    )

  @m_gl2Technique.SET
  def _setM_gl2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QGoochMaterialPrivate::m_gl2Technique'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_gl2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_gl2Technique',
        self._addressOf(value),
    )

  @m_es2Technique.SET
  def _setM_es2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QGoochMaterialPrivate::m_es2Technique'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_es2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QGoochMaterialPrivate::m_es2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_es2Technique',
        self._addressOf(value),
    )

  @m_rhiTechnique.SET
  def _setM_rhiTechnique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QGoochMaterialPrivate::m_rhiTechnique'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_rhiTechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QGoochMaterialPrivate::m_rhiTechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_rhiTechnique',
        self._addressOf(value),
    )

  @m_gl3RenderPass.SET
  def _setM_gl3RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QGoochMaterialPrivate::m_gl3RenderPass'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_gl3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_gl3RenderPass',
        self._addressOf(value),
    )

  @m_gl2RenderPass.SET
  def _setM_gl2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QGoochMaterialPrivate::m_gl2RenderPass'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_gl2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_gl2RenderPass',
        self._addressOf(value),
    )

  @m_es2RenderPass.SET
  def _setM_es2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QGoochMaterialPrivate::m_es2RenderPass'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_es2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QGoochMaterialPrivate::m_es2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_es2RenderPass',
        self._addressOf(value),
    )

  @m_rhiRenderPass.SET
  def _setM_rhiRenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QGoochMaterialPrivate::m_rhiRenderPass'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_rhiRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QGoochMaterialPrivate::m_rhiRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_rhiRenderPass',
        self._addressOf(value),
    )

  @m_gl3Shader.SET
  def _setM_gl3Shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QGoochMaterialPrivate::m_gl3Shader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_gl3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate11m_gl3Shader',
        self._addressOf(value),
    )

  @m_gl2ES2Shader.SET
  def _setM_gl2ES2Shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QGoochMaterialPrivate::m_gl2ES2Shader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_gl2ES2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QGoochMaterialPrivate::m_gl2ES2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_gl2ES2Shader',
        self._addressOf(value),
    )

  @m_rhiShader.SET
  def _setM_rhiShader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QGoochMaterialPrivate::m_rhiShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_rhiShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QGoochMaterialPrivate::m_rhiShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate11m_rhiShader',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QGoochMaterialPrivate::m_filterKey'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QGoochMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QGoochMaterialPrivate11m_filterKey',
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
    'Qt3DExtras::QGoochMaterialPrivate::QGoochMaterialPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html
    """
    #  Qt3DExtras::QGoochMaterialPrivate::QGoochMaterialPrivate()
    self._noteCreation(QGoochMaterialPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras21QGoochMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QGoochMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html#init
    """
    #  void Qt3DExtras::QGoochMaterialPrivate::init()
    self.uglySide.call('ritual_ZN10Qt3DExtras21QGoochMaterialPrivate4initEv')

  @overload(QVariant)
  def handleDiffuseChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QGoochMaterialPrivate::handleDiffuseChanged(const QVariant
    &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QGoochMaterialPrivate::handleDiffuseChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras21QGoochMaterialPrivate20handleDiffuseChanged'
        'ERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleSpecularChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QGoochMaterialPrivate::handleSpecularChanged(const QVariant
    &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QGoochMaterialPrivate::handleSpecularChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras21QGoochMaterialPrivate21handleSpecularChange'
        'dERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleCoolChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QGoochMaterialPrivate::handleCoolChanged(const QVariant
    &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QGoochMaterialPrivate::handleCoolChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras21QGoochMaterialPrivate17handleCoolChangedERK'
        '8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleWarmChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QGoochMaterialPrivate::handleWarmChanged(const QVariant
    &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QGoochMaterialPrivate::handleWarmChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras21QGoochMaterialPrivate17handleWarmChangedERK'
        '8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleAlphaChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QGoochMaterialPrivate::handleAlphaChanged(const QVariant
    &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QGoochMaterialPrivate::handleAlphaChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras21QGoochMaterialPrivate18handleAlphaChangedER'
        'K8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleBetaChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QGoochMaterialPrivate::handleBetaChanged(const QVariant
    &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QGoochMaterialPrivate::handleBetaChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras21QGoochMaterialPrivate17handleBetaChangedERK'
        '8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleShininessChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QGoochMaterialPrivate::handleShininessChanged(const QVariant
    &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QGoochMaterialPrivate::handleShininessChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras21QGoochMaterialPrivate22handleShininessChang'
        'edERK8QVariant',
        self._valueOf(var),
    )

  def q_func(self) -> Optional[Qt3DExtras.QGoochMaterial]:
    """
    Calls Qt's 'QGoochMaterial *Qt3DExtras::QGoochMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qgoochmaterialprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QGoochMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGoochMaterial *Qt3DExtras::QGoochMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras21QGoochMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QGoochMaterial._cuteAt(address)
