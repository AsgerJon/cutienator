"""
Qt3DExtras::QTextureMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qtexturematerial_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QTextureMaterialPrivate to be private: it declares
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


class QTextureMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QTextureMaterialPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QTextureMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QTextureMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QTextureMaterialPrivate that has a
  ritual and that Python can call so far, 4 names in all: 'init',
  'handleTextureChanged', 'handleTextureTransformChanged', 'q_func'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QTextureMaterialPrivate that Python can read are attributes, 18
  in all: 'm_textureEffect', 'm_textureParameter',
  'm_textureTransformParameter', 'm_textureGL3Technique',
  'm_textureGL2Technique', 'm_textureES2Technique', 'm_textureRHITechnique',
  'm_textureGL3RenderPass', 'm_textureGL2RenderPass',
  'm_textureES2RenderPass', 'm_textureRHIRenderPass', 'm_textureGL3Shader',
  'm_textureGL2ES2Shader', 'm_textureRHIShader', 'm_noDepthMask',
  'm_blendState', 'm_blendEquation', 'm_filterKey'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTextureMaterial
    *Qt3DExtras::QTextureMaterialPrivate::q_func() const': takes in Python
    what 'QTextureMaterial *Qt3DExtras::QTextureMaterialPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QTextureMaterialPrivate is created at the first use,
    not by 'Qt3DExtras::QTextureMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QTextureMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QTextureMaterialPrivate'

  #  A C++ Qt3DExtras::QTextureMaterialPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QTextureMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QTextureMaterialPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_textureEffect = Field()
  m_textureParameter = Field()
  m_textureTransformParameter = Field()
  m_textureGL3Technique = Field()
  m_textureGL2Technique = Field()
  m_textureES2Technique = Field()
  m_textureRHITechnique = Field()
  m_textureGL3RenderPass = Field()
  m_textureGL2RenderPass = Field()
  m_textureES2RenderPass = Field()
  m_textureRHIRenderPass = Field()
  m_textureGL3Shader = Field()
  m_textureGL2ES2Shader = Field()
  m_textureRHIShader = Field()
  m_noDepthMask = Field()
  m_blendState = Field()
  m_blendEquation = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureEffect.GET
  def _getM_textureEffect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QTextureMaterialPrivate::m_textureEffect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureEffect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate15m_textureEffect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_textureParameter.GET
  def _getM_textureParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QTextureMaterialPrivate::m_textureParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate18m_textureParamet'
        'er',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureTransformParameter.GET
  def _getM_textureTransformParameter(
      self,
  ) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QTextureMaterialPrivate::m_textureTransformParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureTransformParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate27m_textureTransfo'
        'rmParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureGL3Technique.GET
  def _getM_textureGL3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL3Tech'
        'nique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_textureGL2Technique.GET
  def _getM_textureGL2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL2Tech'
        'nique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_textureES2Technique.GET
  def _getM_textureES2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QTextureMaterialPrivate::m_textureES2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureES2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureES2Tech'
        'nique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_textureRHITechnique.GET
  def _getM_textureRHITechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QTextureMaterialPrivate::m_textureRHITechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureRHITechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureRHITech'
        'nique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_textureGL3RenderPass.GET
  def _getM_textureGL3RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate22m_textureGL3Rend'
        'erPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_textureGL2RenderPass.GET
  def _getM_textureGL2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate22m_textureGL2Rend'
        'erPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_textureES2RenderPass.GET
  def _getM_textureES2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QTextureMaterialPrivate::m_textureES2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureES2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate22m_textureES2Rend'
        'erPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_textureRHIRenderPass.GET
  def _getM_textureRHIRenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QTextureMaterialPrivate::m_textureRHIRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureRHIRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate22m_textureRHIRend'
        'erPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_textureGL3Shader.GET
  def _getM_textureGL3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate18m_textureGL3Shad'
        'er',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_textureGL2ES2Shader.GET
  def _getM_textureGL2ES2Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL2ES2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2ES2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL2ES2S'
        'hader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_textureRHIShader.GET
  def _getM_textureRHIShader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QTextureMaterialPrivate::m_textureRHIShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureRHIShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate18m_textureRHIShad'
        'er',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_noDepthMask.GET
  def _getM_noDepthMask(self) -> Optional[Qt3DRender.QNoDepthMask]:
    """
    Reads Qt's data member 'Qt3DRender::QNoDepthMask *
    Qt3DExtras::QTextureMaterialPrivate::m_noDepthMask'.
    """
    #  reads the data member Qt3DRender::QNoDepthMask *
    #      Qt3DExtras::QTextureMaterialPrivate::m_noDepthMask
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate13m_noDepthMask',
    )
    return Qt3DRender.QNoDepthMask._cuteAt(address)

  @m_blendState.GET
  def _getM_blendState(self) -> Optional[Qt3DRender.QBlendEquationArguments]:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquationArguments *
    Qt3DExtras::QTextureMaterialPrivate::m_blendState'.
    """
    #  reads the data member Qt3DRender::QBlendEquationArguments *
    #      Qt3DExtras::QTextureMaterialPrivate::m_blendState
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate12m_blendState',
    )
    return Qt3DRender.QBlendEquationArguments._cuteAt(address)

  @m_blendEquation.GET
  def _getM_blendEquation(self) -> Optional[Qt3DRender.QBlendEquation]:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquation *
    Qt3DExtras::QTextureMaterialPrivate::m_blendEquation'.
    """
    #  reads the data member Qt3DRender::QBlendEquation *
    #      Qt3DExtras::QTextureMaterialPrivate::m_blendEquation
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate15m_blendEquation',
    )
    return Qt3DRender.QBlendEquation._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QTextureMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QTextureMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QTextureMaterialPrivate11m_filterKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureEffect.SET
  def _setM_textureEffect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QTextureMaterialPrivate::m_textureEffect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException(
          'm_textureEffect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureEffect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate15m_textureEffect',
        self._addressOf(value),
    )

  @m_textureParameter.SET
  def _setM_textureParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QTextureMaterialPrivate::m_textureParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate18m_textureParamet'
        'er',
        self._addressOf(value),
    )

  @m_textureTransformParameter.SET
  def _setM_textureTransformParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QTextureMaterialPrivate::m_textureTransformParameter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureTransformParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureTransformParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate27m_textureTransfo'
        'rmParameter',
        self._addressOf(value),
    )

  @m_textureGL3Technique.SET
  def _setM_textureGL3Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Technique'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_textureGL3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL3Tech'
        'nique',
        self._addressOf(value),
    )

  @m_textureGL2Technique.SET
  def _setM_textureGL2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL2Technique'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_textureGL2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL2Tech'
        'nique',
        self._addressOf(value),
    )

  @m_textureES2Technique.SET
  def _setM_textureES2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QTextureMaterialPrivate::m_textureES2Technique'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_textureES2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureES2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureES2Tech'
        'nique',
        self._addressOf(value),
    )

  @m_textureRHITechnique.SET
  def _setM_textureRHITechnique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QTextureMaterialPrivate::m_textureRHITechnique'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_textureRHITechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureRHITechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureRHITech'
        'nique',
        self._addressOf(value),
    )

  @m_textureGL3RenderPass.SET
  def _setM_textureGL3RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL3RenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_textureGL3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate22m_textureGL3Rend'
        'erPass',
        self._addressOf(value),
    )

  @m_textureGL2RenderPass.SET
  def _setM_textureGL2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL2RenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_textureGL2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate22m_textureGL2Rend'
        'erPass',
        self._addressOf(value),
    )

  @m_textureES2RenderPass.SET
  def _setM_textureES2RenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QTextureMaterialPrivate::m_textureES2RenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_textureES2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureES2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate22m_textureES2Rend'
        'erPass',
        self._addressOf(value),
    )

  @m_textureRHIRenderPass.SET
  def _setM_textureRHIRenderPass(
      self,
      value: Qt3DRender.QRenderPass,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QTextureMaterialPrivate::m_textureRHIRenderPass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_textureRHIRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureRHIRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate22m_textureRHIRend'
        'erPass',
        self._addressOf(value),
    )

  @m_textureGL3Shader.SET
  def _setM_textureGL3Shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Shader'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_textureGL3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate18m_textureGL3Shad'
        'er',
        self._addressOf(value),
    )

  @m_textureGL2ES2Shader.SET
  def _setM_textureGL2ES2Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QTextureMaterialPrivate::m_textureGL2ES2Shader'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_textureGL2ES2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2ES2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL2ES2S'
        'hader',
        self._addressOf(value),
    )

  @m_textureRHIShader.SET
  def _setM_textureRHIShader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QTextureMaterialPrivate::m_textureRHIShader'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_textureRHIShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QTextureMaterialPrivate::m_textureRHIShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate18m_textureRHIShad'
        'er',
        self._addressOf(value),
    )

  @m_noDepthMask.SET
  def _setM_noDepthMask(self, value: Qt3DRender.QNoDepthMask) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QNoDepthMask *
    Qt3DExtras::QTextureMaterialPrivate::m_noDepthMask'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QNoDepthMask, NoneType)):
      raise TypeException(
          'm_noDepthMask', value, Qt3DRender.QNoDepthMask, NoneType)
    #  writes the data member Qt3DRender::QNoDepthMask *
    #      Qt3DExtras::QTextureMaterialPrivate::m_noDepthMask
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate13m_noDepthMask',
        self._addressOf(value),
    )

  @m_blendState.SET
  def _setM_blendState(
      self,
      value: Qt3DRender.QBlendEquationArguments,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquationArguments *
    Qt3DExtras::QTextureMaterialPrivate::m_blendState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QBlendEquationArguments, NoneType)):
      raise TypeException(
          'm_blendState', value, Qt3DRender.QBlendEquationArguments, NoneType)
    #  writes the data member Qt3DRender::QBlendEquationArguments *
    #      Qt3DExtras::QTextureMaterialPrivate::m_blendState
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate12m_blendState',
        self._addressOf(value),
    )

  @m_blendEquation.SET
  def _setM_blendEquation(self, value: Qt3DRender.QBlendEquation) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquation *
    Qt3DExtras::QTextureMaterialPrivate::m_blendEquation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QBlendEquation, NoneType)):
      raise TypeException(
          'm_blendEquation', value, Qt3DRender.QBlendEquation, NoneType)
    #  writes the data member Qt3DRender::QBlendEquation *
    #      Qt3DExtras::QTextureMaterialPrivate::m_blendEquation
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate15m_blendEquation',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QTextureMaterialPrivate::m_filterKey'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QTextureMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QTextureMaterialPrivate11m_filterKey',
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
    'Qt3DExtras::QTextureMaterialPrivate::QTextureMaterialPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtexturematerialprivate.html
    """
    #  Qt3DExtras::QTextureMaterialPrivate::QTextureMaterialPrivate()
    self._noteCreation(QTextureMaterialPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras23QTextureMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QTextureMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtexturematerialprivate.html#init
    """
    #  void Qt3DExtras::QTextureMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras23QTextureMaterialPrivate4initEv',
    )

  @overload(QVariant)
  def handleTextureChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QTextureMaterialPrivate::handleTextureChanged(const QVariant
    &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtexturematerialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QTextureMaterialPrivate::handleTextureChanged(const
    #      QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras23QTextureMaterialPrivate20handleTextureChang'
        'edERK8QVariant',
        self._valueOf(var),
    )

  @overload(QVariant)
  def handleTextureTransformChanged(self, var: QVariant) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QTextureMaterialPrivate::handleTextureTransformChanged(const
    QVariant &var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtexturematerialprivate.html

    Parameters
    ----------

    var : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DExtras::QTextureMaterialPrivate::
    #      handleTextureTransformChanged(const QVariant &var)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras23QTextureMaterialPrivate29handleTextureTrans'
        'formChangedERK8QVariant',
        self._valueOf(var),
    )

  def q_func(self) -> Optional[Qt3DExtras.QTextureMaterial]:
    """
    Calls Qt's 'QTextureMaterial
    *Qt3DExtras::QTextureMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtexturematerialprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QTextureMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextureMaterial *Qt3DExtras::QTextureMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras23QTextureMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QTextureMaterial._cuteAt(address)
