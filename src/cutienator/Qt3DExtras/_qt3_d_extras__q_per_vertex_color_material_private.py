"""
Qt3DExtras::QPerVertexColorMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qpervertexcolormaterial_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::QPerVertexColorMaterialPrivate to be private: it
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPerVertexColorMaterialPrivate(Qt3DRender.QMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QPerVertexColorMaterialPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QPerVertexColorMaterialPrivate.

  It is built on the cute 'Qt3DRender::QMaterialPrivate', as Qt's
  Qt3DExtras::QPerVertexColorMaterialPrivate is built on Qt's
  Qt3DRender::QMaterialPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QPerVertexColorMaterialPrivate that has
  a ritual and that Python can call so far, 2 names in all: 'init', 'q_func'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's Qt3DExtras::QPerVertexColorMaterialPrivate that Python can read are
  attributes, 13 in all: 'm_vertexEffect', 'm_vertexGL3Technique',
  'm_vertexGL2Technique', 'm_vertexES2Technique', 'm_vertexRHITechnique',
  'm_vertexGL3RenderPass', 'm_vertexGL2RenderPass', 'm_vertexES2RenderPass',
  'm_vertexRHIRenderPass', 'm_vertexGL3Shader', 'm_vertexGL2ES2Shader',
  'm_vertexRHIShader', 'm_filterKey'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPerVertexColorMaterial
    *Qt3DExtras::QPerVertexColorMaterialPrivate::q_func() const': takes in
    Python what 'QPerVertexColorMaterial
    *Qt3DExtras::QPerVertexColorMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QPerVertexColorMaterialPrivate is created at the
    first use, not by 'Qt3DExtras::QPerVertexColorMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QPerVertexColorMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QPerVertexColorMaterialPrivate'

  #  A C++ Qt3DExtras::QPerVertexColorMaterialPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QPerVertexColorMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QPerVertexColorMaterialPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_vertexEffect = Field()
  m_vertexGL3Technique = Field()
  m_vertexGL2Technique = Field()
  m_vertexES2Technique = Field()
  m_vertexRHITechnique = Field()
  m_vertexGL3RenderPass = Field()
  m_vertexGL2RenderPass = Field()
  m_vertexES2RenderPass = Field()
  m_vertexRHIRenderPass = Field()
  m_vertexGL3Shader = Field()
  m_vertexGL2ES2Shader = Field()
  m_vertexRHIShader = Field()
  m_filterKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexEffect.GET
  def _getM_vertexEffect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexEffect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexEffect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate14m_vertexE'
        'ffect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_vertexGL3Technique.GET
  def _getM_vertexGL3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexG'
        'L3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_vertexGL2Technique.GET
  def _getM_vertexGL2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexG'
        'L2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_vertexES2Technique.GET
  def _getM_vertexES2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexES2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexES2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexE'
        'S2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_vertexRHITechnique.GET
  def _getM_vertexRHITechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHITechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHITechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexR'
        'HITechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_vertexGL3RenderPass.GET
  def _getM_vertexGL3RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate21m_vertexG'
        'L3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_vertexGL2RenderPass.GET
  def _getM_vertexGL2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate21m_vertexG'
        'L2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_vertexES2RenderPass.GET
  def _getM_vertexES2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexES2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexES2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate21m_vertexE'
        'S2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_vertexRHIRenderPass.GET
  def _getM_vertexRHIRenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHIRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHIRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate21m_vertexR'
        'HIRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_vertexGL3Shader.GET
  def _getM_vertexGL3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate17m_vertexG'
        'L3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_vertexGL2ES2Shader.GET
  def _getM_vertexGL2ES2Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2ES2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2ES2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexG'
        'L2ES2Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_vertexRHIShader.GET
  def _getM_vertexRHIShader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHIShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHIShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate17m_vertexR'
        'HIShader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras30QPerVertexColorMaterialPrivate11m_filterK'
        'ey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexEffect.SET
  def _setM_vertexEffect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexEffect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException(
          'm_vertexEffect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexEffect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate14m_vertexE'
        'ffect',
        self._addressOf(value),
    )

  @m_vertexGL3Technique.SET
  def _setM_vertexGL3Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_vertexGL3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexG'
        'L3Technique',
        self._addressOf(value),
    )

  @m_vertexGL2Technique.SET
  def _setM_vertexGL2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_vertexGL2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexG'
        'L2Technique',
        self._addressOf(value),
    )

  @m_vertexES2Technique.SET
  def _setM_vertexES2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexES2Technique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_vertexES2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexES2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexE'
        'S2Technique',
        self._addressOf(value),
    )

  @m_vertexRHITechnique.SET
  def _setM_vertexRHITechnique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHITechnique'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_vertexRHITechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHITechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexR'
        'HITechnique',
        self._addressOf(value),
    )

  @m_vertexGL3RenderPass.SET
  def _setM_vertexGL3RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_vertexGL3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate21m_vertexG'
        'L3RenderPass',
        self._addressOf(value),
    )

  @m_vertexGL2RenderPass.SET
  def _setM_vertexGL2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_vertexGL2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate21m_vertexG'
        'L2RenderPass',
        self._addressOf(value),
    )

  @m_vertexES2RenderPass.SET
  def _setM_vertexES2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexES2RenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_vertexES2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexES2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate21m_vertexE'
        'S2RenderPass',
        self._addressOf(value),
    )

  @m_vertexRHIRenderPass.SET
  def _setM_vertexRHIRenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHIRenderPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_vertexRHIRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHIRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate21m_vertexR'
        'HIRenderPass',
        self._addressOf(value),
    )

  @m_vertexGL3Shader.SET
  def _setM_vertexGL3Shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3Shader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_vertexGL3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate17m_vertexG'
        'L3Shader',
        self._addressOf(value),
    )

  @m_vertexGL2ES2Shader.SET
  def _setM_vertexGL2ES2Shader(
      self,
      value: Qt3DRender.QShaderProgram,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2ES2Shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_vertexGL2ES2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexGL2ES2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate20m_vertexG'
        'L2ES2Shader',
        self._addressOf(value),
    )

  @m_vertexRHIShader.SET
  def _setM_vertexRHIShader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHIShader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_vertexRHIShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_vertexRHIShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate17m_vertexR'
        'HIShader',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QPerVertexColorMaterialPrivate::m_filterKey'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QPerVertexColorMaterialPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras30QPerVertexColorMaterialPrivate11m_filterK'
        'ey',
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
    'Qt3DExtras::QPerVertexColorMaterialPrivate::
    QPerVertexColorMaterialPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qpervertexcolormaterialprivate.html
    """
    #  Qt3DExtras::QPerVertexColorMaterialPrivate::
    #      QPerVertexColorMaterialPrivate()
    self._noteCreation(
        QPerVertexColorMaterialPrivate, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras30QPerVertexColorMaterialPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QPerVertexColorMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qpervertexcolormaterialprivate.html
    """
    #  void Qt3DExtras::QPerVertexColorMaterialPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras30QPerVertexColorMaterialPrivate4initEv',
    )

  def q_func(self) -> Optional[Qt3DExtras.QPerVertexColorMaterial]:
    """
    Calls Qt's 'QPerVertexColorMaterial
    *Qt3DExtras::QPerVertexColorMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qpervertexcolormaterialprivate.html

    Returns
    -------

    Optional[Qt3DExtras.QPerVertexColorMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPerVertexColorMaterial
    #      *Qt3DExtras::QPerVertexColorMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras30QPerVertexColorMaterialPrivate6q_funcEv',
    )
    return Qt3DExtras.QPerVertexColorMaterial._cuteAt(address)
