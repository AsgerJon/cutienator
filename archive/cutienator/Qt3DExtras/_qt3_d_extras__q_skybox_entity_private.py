"""
Qt3DExtras::QSkyboxEntityPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qskyboxentity_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DExtras::QSkyboxEntityPrivate to be private: it declares the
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
from ..Qt3DCore import Qt3DCore
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSkyboxEntityPrivate(Qt3DCore.QEntityPrivate):
  """
  The cute side of Qt's Qt3DExtras::QSkyboxEntityPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QSkyboxEntityPrivate.

  It is built on the cute 'Qt3DCore::QEntityPrivate', as Qt's
  Qt3DExtras::QSkyboxEntityPrivate is built on Qt's Qt3DCore::QEntityPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QSkyboxEntityPrivate that has a ritual
  and that Python can call so far, 3 names in all: 'init', 'reloadTexture',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DExtras::QSkyboxEntityPrivate that Python can read are
  attributes, 29 in all: 'm_effect', 'm_material', 'm_skyboxTexture',
  'm_loadedTexture', 'm_gl3Shader', 'm_gl2es2Shader', 'm_rhiShader',
  'm_gl2Technique', 'm_es2Technique', 'm_gl3Technique', 'm_rhiTechnique',
  'm_filterKey', 'm_gl2RenderPass', 'm_es2RenderPass', 'm_gl3RenderPass',
  'm_rhiRenderPass', 'm_mesh', 'm_gammaStrengthParameter',
  'm_textureParameter', 'm_posXImage', 'm_posYImage', 'm_posZImage',
  'm_negXImage', 'm_negYImage', 'm_negZImage', 'm_extension', 'm_baseName',
  'm_position', 'm_hasPendingReloadTextureCall'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSkyboxEntity *Qt3DExtras::QSkyboxEntityPrivate::q_func()
    const': takes in Python what 'QSkyboxEntity
    *Qt3DExtras::QSkyboxEntityPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QSkyboxEntityPrivate is created at the first use, not
    by 'Qt3DExtras::QSkyboxEntityPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QSkyboxEntityPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QSkyboxEntityPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QSkyboxEntityPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_effect = Field()
  m_material = Field()
  m_skyboxTexture = Field()
  m_loadedTexture = Field()
  m_gl3Shader = Field()
  m_gl2es2Shader = Field()
  m_rhiShader = Field()
  m_gl2Technique = Field()
  m_es2Technique = Field()
  m_gl3Technique = Field()
  m_rhiTechnique = Field()
  m_filterKey = Field()
  m_gl2RenderPass = Field()
  m_es2RenderPass = Field()
  m_gl3RenderPass = Field()
  m_rhiRenderPass = Field()
  m_mesh = Field()
  m_gammaStrengthParameter = Field()
  m_textureParameter = Field()
  m_posXImage = Field()
  m_posYImage = Field()
  m_posZImage = Field()
  m_negXImage = Field()
  m_negYImage = Field()
  m_negZImage = Field()
  m_extension = Field()
  m_baseName = Field()
  m_position = Field()
  m_hasPendingReloadTextureCall = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effect.GET
  def _getM_effect(self) -> Optional[Qt3DRender.QEffect]:
    """
    Reads Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QSkyboxEntityPrivate::m_effect'.
    """
    #  reads the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_effect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate8m_effect',
    )
    return Qt3DRender.QEffect._cuteAt(address)

  @m_material.GET
  def _getM_material(self) -> Optional[Qt3DRender.QMaterial]:
    """
    Reads Qt's data member 'Qt3DRender::QMaterial *
    Qt3DExtras::QSkyboxEntityPrivate::m_material'.
    """
    #  reads the data member Qt3DRender::QMaterial *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_material
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate10m_material',
    )
    return Qt3DRender.QMaterial._cuteAt(address)

  @m_skyboxTexture.GET
  def _getM_skyboxTexture(self) -> Optional[Qt3DRender.QTextureCubeMap]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureCubeMap *
    Qt3DExtras::QSkyboxEntityPrivate::m_skyboxTexture'.
    """
    #  reads the data member Qt3DRender::QTextureCubeMap *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_skyboxTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_skyboxTexture',
    )
    return Qt3DRender.QTextureCubeMap._cuteAt(address)

  @m_loadedTexture.GET
  def _getM_loadedTexture(self) -> Optional[Qt3DRender.QTextureLoader]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureLoader *
    Qt3DExtras::QSkyboxEntityPrivate::m_loadedTexture'.
    """
    #  reads the data member Qt3DRender::QTextureLoader *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_loadedTexture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_loadedTexture',
    )
    return Qt3DRender.QTextureLoader._cuteAt(address)

  @m_gl3Shader.GET
  def _getM_gl3Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl3Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl3Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_gl3Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_gl2es2Shader.GET
  def _getM_gl2es2Shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl2es2Shader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl2es2Shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_gl2es2Shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_rhiShader.GET
  def _getM_rhiShader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QSkyboxEntityPrivate::m_rhiShader'.
    """
    #  reads the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_rhiShader
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_rhiShader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_gl2Technique.GET
  def _getM_gl2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_gl2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_es2Technique.GET
  def _getM_es2Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QSkyboxEntityPrivate::m_es2Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_es2Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_es2Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_gl3Technique.GET
  def _getM_gl3Technique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl3Technique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl3Technique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_gl3Technique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_rhiTechnique.GET
  def _getM_rhiTechnique(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QSkyboxEntityPrivate::m_rhiTechnique'.
    """
    #  reads the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_rhiTechnique
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_rhiTechnique',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  @m_filterKey.GET
  def _getM_filterKey(self) -> Optional[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QSkyboxEntityPrivate::m_filterKey'.
    """
    #  reads the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_filterKey
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_filterKey',
    )
    return Qt3DRender.QFilterKey._cuteAt(address)

  @m_gl2RenderPass.GET
  def _getM_gl2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_gl2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_es2RenderPass.GET
  def _getM_es2RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QSkyboxEntityPrivate::m_es2RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_es2RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_es2RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_gl3RenderPass.GET
  def _getM_gl3RenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl3RenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl3RenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_gl3RenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_rhiRenderPass.GET
  def _getM_rhiRenderPass(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QSkyboxEntityPrivate::m_rhiRenderPass'.
    """
    #  reads the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_rhiRenderPass
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_rhiRenderPass',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)

  @m_mesh.GET
  def _getM_mesh(self) -> Optional[Qt3DExtras.QCuboidMesh]:
    """
    Reads Qt's data member 'Qt3DExtras::QCuboidMesh *
    Qt3DExtras::QSkyboxEntityPrivate::m_mesh'.
    """
    #  reads the data member QCuboidMesh *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_mesh
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate6m_mesh',
    )
    return Qt3DExtras.QCuboidMesh._cuteAt(address)

  @m_gammaStrengthParameter.GET
  def _getM_gammaStrengthParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QSkyboxEntityPrivate::m_gammaStrengthParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gammaStrengthParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate24m_gammaStrengthPara'
        'meter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_textureParameter.GET
  def _getM_textureParameter(self) -> Optional[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QSkyboxEntityPrivate::m_textureParameter'.
    """
    #  reads the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_textureParameter
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate18m_textureParameter',
    )
    return Qt3DRender.QParameter._cuteAt(address)

  @m_posXImage.GET
  def _getM_posXImage(self) -> Optional[Qt3DRender.QTextureImage]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_posXImage'.
    """
    #  reads the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_posXImage
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_posXImage',
    )
    return Qt3DRender.QTextureImage._cuteAt(address)

  @m_posYImage.GET
  def _getM_posYImage(self) -> Optional[Qt3DRender.QTextureImage]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_posYImage'.
    """
    #  reads the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_posYImage
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_posYImage',
    )
    return Qt3DRender.QTextureImage._cuteAt(address)

  @m_posZImage.GET
  def _getM_posZImage(self) -> Optional[Qt3DRender.QTextureImage]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_posZImage'.
    """
    #  reads the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_posZImage
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_posZImage',
    )
    return Qt3DRender.QTextureImage._cuteAt(address)

  @m_negXImage.GET
  def _getM_negXImage(self) -> Optional[Qt3DRender.QTextureImage]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_negXImage'.
    """
    #  reads the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_negXImage
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_negXImage',
    )
    return Qt3DRender.QTextureImage._cuteAt(address)

  @m_negYImage.GET
  def _getM_negYImage(self) -> Optional[Qt3DRender.QTextureImage]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_negYImage'.
    """
    #  reads the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_negYImage
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_negYImage',
    )
    return Qt3DRender.QTextureImage._cuteAt(address)

  @m_negZImage.GET
  def _getM_negZImage(self) -> Optional[Qt3DRender.QTextureImage]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_negZImage'.
    """
    #  reads the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_negZImage
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_negZImage',
    )
    return Qt3DRender.QTextureImage._cuteAt(address)

  @m_extension.GET
  def _getM_extension(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DExtras::QSkyboxEntityPrivate::m_extension'.
    """
    #  reads the data member QString
    #      Qt3DExtras::QSkyboxEntityPrivate::m_extension
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_extension',
    )

  @m_baseName.GET
  def _getM_baseName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DExtras::QSkyboxEntityPrivate::m_baseName'.
    """
    #  reads the data member QString
    #      Qt3DExtras::QSkyboxEntityPrivate::m_baseName
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate10m_baseName',
    )

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DExtras::QSkyboxEntityPrivate::m_position' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DExtras::QSkyboxEntityPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      Qt3DExtras::QSkyboxEntityPrivate::m_position
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate10m_position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_hasPendingReloadTextureCall.GET
  def _getM_hasPendingReloadTextureCall(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::QSkyboxEntityPrivate::m_hasPendingReloadTextureCall'.
    """
    #  reads the data member bool
    #      Qt3DExtras::QSkyboxEntityPrivate::m_hasPendingReloadTextureCall
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QSkyboxEntityPrivate29m_hasPendingReloadT'
        'extureCall',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effect.SET
  def _setM_effect(self, value: Qt3DRender.QEffect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QEffect *
    Qt3DExtras::QSkyboxEntityPrivate::m_effect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QEffect, NoneType)):
      raise TypeException('m_effect', value, Qt3DRender.QEffect, NoneType)
    #  writes the data member Qt3DRender::QEffect *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_effect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate8m_effect',
        self._addressOf(value),
    )

  @m_material.SET
  def _setM_material(self, value: Qt3DRender.QMaterial) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QMaterial *
    Qt3DExtras::QSkyboxEntityPrivate::m_material'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QMaterial, NoneType)):
      raise TypeException(
          'm_material', value, Qt3DRender.QMaterial, NoneType)
    #  writes the data member Qt3DRender::QMaterial *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_material
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate10m_material',
        self._addressOf(value),
    )

  @m_skyboxTexture.SET
  def _setM_skyboxTexture(self, value: Qt3DRender.QTextureCubeMap) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureCubeMap *
    Qt3DExtras::QSkyboxEntityPrivate::m_skyboxTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTextureCubeMap, NoneType)):
      raise TypeException(
          'm_skyboxTexture', value, Qt3DRender.QTextureCubeMap, NoneType)
    #  writes the data member Qt3DRender::QTextureCubeMap *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_skyboxTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_skyboxTexture',
        self._addressOf(value),
    )

  @m_loadedTexture.SET
  def _setM_loadedTexture(self, value: Qt3DRender.QTextureLoader) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureLoader *
    Qt3DExtras::QSkyboxEntityPrivate::m_loadedTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTextureLoader, NoneType)):
      raise TypeException(
          'm_loadedTexture', value, Qt3DRender.QTextureLoader, NoneType)
    #  writes the data member Qt3DRender::QTextureLoader *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_loadedTexture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_loadedTexture',
        self._addressOf(value),
    )

  @m_gl3Shader.SET
  def _setM_gl3Shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl3Shader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_gl3Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl3Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_gl3Shader',
        self._addressOf(value),
    )

  @m_gl2es2Shader.SET
  def _setM_gl2es2Shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl2es2Shader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_gl2es2Shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl2es2Shader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_gl2es2Shader',
        self._addressOf(value),
    )

  @m_rhiShader.SET
  def _setM_rhiShader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DExtras::QSkyboxEntityPrivate::m_rhiShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_rhiShader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member Qt3DRender::QShaderProgram *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_rhiShader
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_rhiShader',
        self._addressOf(value),
    )

  @m_gl2Technique.SET
  def _setM_gl2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl2Technique'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_gl2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_gl2Technique',
        self._addressOf(value),
    )

  @m_es2Technique.SET
  def _setM_es2Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QSkyboxEntityPrivate::m_es2Technique'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_es2Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_es2Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_es2Technique',
        self._addressOf(value),
    )

  @m_gl3Technique.SET
  def _setM_gl3Technique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl3Technique'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_gl3Technique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl3Technique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_gl3Technique',
        self._addressOf(value),
    )

  @m_rhiTechnique.SET
  def _setM_rhiTechnique(self, value: Qt3DRender.QTechnique) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTechnique *
    Qt3DExtras::QSkyboxEntityPrivate::m_rhiTechnique'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTechnique, NoneType)):
      raise TypeException(
          'm_rhiTechnique', value, Qt3DRender.QTechnique, NoneType)
    #  writes the data member Qt3DRender::QTechnique *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_rhiTechnique
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_rhiTechnique',
        self._addressOf(value),
    )

  @m_filterKey.SET
  def _setM_filterKey(self, value: Qt3DRender.QFilterKey) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFilterKey *
    Qt3DExtras::QSkyboxEntityPrivate::m_filterKey'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFilterKey, NoneType)):
      raise TypeException(
          'm_filterKey', value, Qt3DRender.QFilterKey, NoneType)
    #  writes the data member Qt3DRender::QFilterKey *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_filterKey
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_filterKey',
        self._addressOf(value),
    )

  @m_gl2RenderPass.SET
  def _setM_gl2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl2RenderPass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_gl2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_gl2RenderPass',
        self._addressOf(value),
    )

  @m_es2RenderPass.SET
  def _setM_es2RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QSkyboxEntityPrivate::m_es2RenderPass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_es2RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_es2RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_es2RenderPass',
        self._addressOf(value),
    )

  @m_gl3RenderPass.SET
  def _setM_gl3RenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QSkyboxEntityPrivate::m_gl3RenderPass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_gl3RenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gl3RenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_gl3RenderPass',
        self._addressOf(value),
    )

  @m_rhiRenderPass.SET
  def _setM_rhiRenderPass(self, value: Qt3DRender.QRenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderPass *
    Qt3DExtras::QSkyboxEntityPrivate::m_rhiRenderPass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderPass, NoneType)):
      raise TypeException(
          'm_rhiRenderPass', value, Qt3DRender.QRenderPass, NoneType)
    #  writes the data member Qt3DRender::QRenderPass *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_rhiRenderPass
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_rhiRenderPass',
        self._addressOf(value),
    )

  @m_mesh.SET
  def _setM_mesh(self, value: Qt3DExtras.QCuboidMesh) -> None:
    """
    Writes Qt's data member 'Qt3DExtras::QCuboidMesh *
    Qt3DExtras::QSkyboxEntityPrivate::m_mesh'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DExtras.QCuboidMesh, NoneType)):
      raise TypeException('m_mesh', value, Qt3DExtras.QCuboidMesh, NoneType)
    #  writes the data member QCuboidMesh *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_mesh
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate6m_mesh',
        self._addressOf(value),
    )

  @m_gammaStrengthParameter.SET
  def _setM_gammaStrengthParameter(
      self,
      value: Qt3DRender.QParameter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QSkyboxEntityPrivate::m_gammaStrengthParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_gammaStrengthParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_gammaStrengthParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate24m_gammaStrengthPara'
        'meter',
        self._addressOf(value),
    )

  @m_textureParameter.SET
  def _setM_textureParameter(self, value: Qt3DRender.QParameter) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QParameter *
    Qt3DExtras::QSkyboxEntityPrivate::m_textureParameter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QParameter, NoneType)):
      raise TypeException(
          'm_textureParameter', value, Qt3DRender.QParameter, NoneType)
    #  writes the data member Qt3DRender::QParameter *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_textureParameter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate18m_textureParameter',
        self._addressOf(value),
    )

  @m_posXImage.SET
  def _setM_posXImage(self, value: Qt3DRender.QTextureImage) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_posXImage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTextureImage, NoneType)):
      raise TypeException(
          'm_posXImage', value, Qt3DRender.QTextureImage, NoneType)
    #  writes the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_posXImage
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_posXImage',
        self._addressOf(value),
    )

  @m_posYImage.SET
  def _setM_posYImage(self, value: Qt3DRender.QTextureImage) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_posYImage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTextureImage, NoneType)):
      raise TypeException(
          'm_posYImage', value, Qt3DRender.QTextureImage, NoneType)
    #  writes the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_posYImage
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_posYImage',
        self._addressOf(value),
    )

  @m_posZImage.SET
  def _setM_posZImage(self, value: Qt3DRender.QTextureImage) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_posZImage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTextureImage, NoneType)):
      raise TypeException(
          'm_posZImage', value, Qt3DRender.QTextureImage, NoneType)
    #  writes the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_posZImage
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_posZImage',
        self._addressOf(value),
    )

  @m_negXImage.SET
  def _setM_negXImage(self, value: Qt3DRender.QTextureImage) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_negXImage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTextureImage, NoneType)):
      raise TypeException(
          'm_negXImage', value, Qt3DRender.QTextureImage, NoneType)
    #  writes the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_negXImage
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_negXImage',
        self._addressOf(value),
    )

  @m_negYImage.SET
  def _setM_negYImage(self, value: Qt3DRender.QTextureImage) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_negYImage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTextureImage, NoneType)):
      raise TypeException(
          'm_negYImage', value, Qt3DRender.QTextureImage, NoneType)
    #  writes the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_negYImage
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_negYImage',
        self._addressOf(value),
    )

  @m_negZImage.SET
  def _setM_negZImage(self, value: Qt3DRender.QTextureImage) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureImage *
    Qt3DExtras::QSkyboxEntityPrivate::m_negZImage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QTextureImage, NoneType)):
      raise TypeException(
          'm_negZImage', value, Qt3DRender.QTextureImage, NoneType)
    #  writes the data member Qt3DRender::QTextureImage *
    #      Qt3DExtras::QSkyboxEntityPrivate::m_negZImage
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_negZImage',
        self._addressOf(value),
    )

  @m_extension.SET
  def _setM_extension(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DExtras::QSkyboxEntityPrivate::m_extension'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_extension', value, str)
    #  writes the data member QString
    #      Qt3DExtras::QSkyboxEntityPrivate::m_extension
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_extension', value,
    )

  @m_baseName.SET
  def _setM_baseName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DExtras::QSkyboxEntityPrivate::m_baseName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_baseName', value, str)
    #  writes the data member QString
    #      Qt3DExtras::QSkyboxEntityPrivate::m_baseName
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate10m_baseName', value,
    )

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DExtras::QSkyboxEntityPrivate::m_position'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DExtras::QSkyboxEntityPrivate::m_position
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate10m_position',
        self._valueOf(value),
    )

  @m_hasPendingReloadTextureCall.SET
  def _setM_hasPendingReloadTextureCall(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::QSkyboxEntityPrivate::m_hasPendingReloadTextureCall'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasPendingReloadTextureCall', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::QSkyboxEntityPrivate::m_hasPendingReloadTextureCall
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QSkyboxEntityPrivate29m_hasPendingReloadT'
        'extureCall',
        value,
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
    'Qt3DExtras::QSkyboxEntityPrivate::QSkyboxEntityPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qskyboxentityprivate.html
    """
    #  Qt3DExtras::QSkyboxEntityPrivate::QSkyboxEntityPrivate()
    self._noteCreation(QSkyboxEntityPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras20QSkyboxEntityPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QSkyboxEntityPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qskyboxentityprivate.html#init
    """
    #  void Qt3DExtras::QSkyboxEntityPrivate::init()
    self.uglySide.call('ritual_ZN10Qt3DExtras20QSkyboxEntityPrivate4initEv')

  def reloadTexture(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSkyboxEntityPrivate::reloadTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qskyboxentityprivate.html#reloadTexture
    """
    #  void Qt3DExtras::QSkyboxEntityPrivate::reloadTexture()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QSkyboxEntityPrivate13reloadTextureEv',
    )

  def q_func(self) -> Optional[Qt3DExtras.QSkyboxEntity]:
    """
    Calls Qt's 'QSkyboxEntity *Qt3DExtras::QSkyboxEntityPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qskyboxentityprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QSkyboxEntity]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSkyboxEntity *Qt3DExtras::QSkyboxEntityPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QSkyboxEntityPrivate6q_funcEv',
    )
    return Qt3DExtras.QSkyboxEntity._cuteAt(address)
