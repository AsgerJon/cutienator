"""
ShaderHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/shaderhelper_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ShaderHelper to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from ..QtGui import QMatrix4x4, QVector2D, QVector3D, QVector4D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QObject = WAIT['QObject']
  QVector2D = WAIT['QVector2D']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ShaderHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ShaderHelper: a plain Python object standing in front
  of one C++ ShaderHelper.

  C++ hands a ShaderHelper around as a copy, so every C++ ShaderHelper behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ShaderHelper that has a ritual and that Python can
  call so far, 37 names in all: 'setShaders', 'setTextures', 'initialize',
  'testCompile', 'bind', 'release', 'setUniformValue',
  'setUniformValueArray', 'MVP', 'view', 'model', 'nModel', 'depth',
  'lightP', 'lightS', 'ambientS', 'shadowQ', 'color', 'texture', 'shadow',
  'gradientMin', 'gradientHeight', 'lightColor', 'volumeSliceIndices',
  'colorIndex', 'cameraPositionRelativeToModel', 'color8Bit',
  'textureDimensions', 'sampleCount', 'alphaMultiplier', 'preserveOpacity',
  'maxBounds', 'minBounds', 'sliceFrameWidth', 'posAtt', 'uvAtt',
  'normalAtt'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's ShaderHelper that Python can read are attributes, 36
  in all: 'm_caller', 'm_program', 'm_vertexShaderFile',
  'm_fragmentShaderFile', 'm_textureFile', 'm_depthTextureFile',
  'm_positionAttr', 'm_uvAttr', 'm_normalAttr', 'm_colorUniform',
  'm_viewMatrixUniform', 'm_modelMatrixUniform',
  'm_invTransModelMatrixUniform', 'm_depthMatrixUniform',
  'm_mvpMatrixUniform', 'm_lightPositionUniform', 'm_lightStrengthUniform',
  'm_ambientStrengthUniform', 'm_shadowQualityUniform', 'm_textureUniform',
  'm_shadowUniform', 'm_gradientMinUniform', 'm_gradientHeightUniform',
  'm_lightColorUniform', 'm_volumeSliceIndicesUniform',
  'm_colorIndexUniform', 'm_cameraPositionRelativeToModelUniform',
  'm_color8BitUniform', 'm_textureDimensionsUniform', 'm_sampleCountUniform',
  'm_alphaMultiplierUniform', 'm_preserveOpacityUniform',
  'm_minBoundsUniform', 'm_maxBoundsUniform', 'm_sliceFrameWidthUniform',
  'm_initialized'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ShaderHelper::~ShaderHelper()': the destructor: Python removes its
    C++ ShaderHelper by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 46 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ ShaderHelper is created at the first use, not by
    'ShaderHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ShaderHelper back gives a copy the ritual made for
    Python, in a new cute ShaderHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ShaderHelper'

  #  What C++ makes a ShaderHelper of, unasked, where a ShaderHelper is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a ShaderHelper is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Qt's '~ShaderHelper()'. Naming it makes this a value class: Python owns
  #  every C++ ShaderHelper behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12ShaderHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ShaderHelper, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_caller = Field()
  m_program = Field()
  m_vertexShaderFile = Field()
  m_fragmentShaderFile = Field()
  m_textureFile = Field()
  m_depthTextureFile = Field()
  m_positionAttr = Field()
  m_uvAttr = Field()
  m_normalAttr = Field()
  m_colorUniform = Field()
  m_viewMatrixUniform = Field()
  m_modelMatrixUniform = Field()
  m_invTransModelMatrixUniform = Field()
  m_depthMatrixUniform = Field()
  m_mvpMatrixUniform = Field()
  m_lightPositionUniform = Field()
  m_lightStrengthUniform = Field()
  m_ambientStrengthUniform = Field()
  m_shadowQualityUniform = Field()
  m_textureUniform = Field()
  m_shadowUniform = Field()
  m_gradientMinUniform = Field()
  m_gradientHeightUniform = Field()
  m_lightColorUniform = Field()
  m_volumeSliceIndicesUniform = Field()
  m_colorIndexUniform = Field()
  m_cameraPositionRelativeToModelUniform = Field()
  m_color8BitUniform = Field()
  m_textureDimensionsUniform = Field()
  m_sampleCountUniform = Field()
  m_alphaMultiplierUniform = Field()
  m_preserveOpacityUniform = Field()
  m_minBoundsUniform = Field()
  m_maxBoundsUniform = Field()
  m_sliceFrameWidthUniform = Field()
  m_initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_caller.GET
  def _getM_caller(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * ShaderHelper::m_caller'.
    """
    #  reads the data member QObject * ShaderHelper::m_caller
    address = self.uglySide.call('ritual_get_12ShaderHelper8m_caller')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_program.GET
  def _getM_program(self) -> Optional[QOpenGLShaderProgram]:
    """
    Reads Qt's data member 'QOpenGLShaderProgram * ShaderHelper::m_program'.
    """
    #  reads the data member QOpenGLShaderProgram * ShaderHelper::m_program
    address = self.uglySide.call('ritual_get_12ShaderHelper9m_program')
    from ..QtOpenGL import QOpenGLShaderProgram
    return QOpenGLShaderProgram._cuteAt(address)

  @m_vertexShaderFile.GET
  def _getM_vertexShaderFile(self) -> str:
    """
    Reads Qt's data member 'QString ShaderHelper::m_vertexShaderFile'.
    """
    #  reads the data member QString ShaderHelper::m_vertexShaderFile
    return self.uglySide.call(
        'ritual_get_12ShaderHelper18m_vertexShaderFile',
    )

  @m_fragmentShaderFile.GET
  def _getM_fragmentShaderFile(self) -> str:
    """
    Reads Qt's data member 'QString ShaderHelper::m_fragmentShaderFile'.
    """
    #  reads the data member QString ShaderHelper::m_fragmentShaderFile
    return self.uglySide.call(
        'ritual_get_12ShaderHelper20m_fragmentShaderFile',
    )

  @m_textureFile.GET
  def _getM_textureFile(self) -> str:
    """
    Reads Qt's data member 'QString ShaderHelper::m_textureFile'.
    """
    #  reads the data member QString ShaderHelper::m_textureFile
    return self.uglySide.call('ritual_get_12ShaderHelper13m_textureFile')

  @m_depthTextureFile.GET
  def _getM_depthTextureFile(self) -> str:
    """
    Reads Qt's data member 'QString ShaderHelper::m_depthTextureFile'.
    """
    #  reads the data member QString ShaderHelper::m_depthTextureFile
    return self.uglySide.call(
        'ritual_get_12ShaderHelper18m_depthTextureFile',
    )

  @m_positionAttr.GET
  def _getM_positionAttr(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_positionAttr'.
    """
    #  reads the data member GLint ShaderHelper::m_positionAttr
    return self.uglySide.call('ritual_get_12ShaderHelper14m_positionAttr')

  @m_uvAttr.GET
  def _getM_uvAttr(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_uvAttr'.
    """
    #  reads the data member GLint ShaderHelper::m_uvAttr
    return self.uglySide.call('ritual_get_12ShaderHelper8m_uvAttr')

  @m_normalAttr.GET
  def _getM_normalAttr(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_normalAttr'.
    """
    #  reads the data member GLint ShaderHelper::m_normalAttr
    return self.uglySide.call('ritual_get_12ShaderHelper12m_normalAttr')

  @m_colorUniform.GET
  def _getM_colorUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_colorUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_colorUniform
    return self.uglySide.call('ritual_get_12ShaderHelper14m_colorUniform')

  @m_viewMatrixUniform.GET
  def _getM_viewMatrixUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_viewMatrixUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_viewMatrixUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper19m_viewMatrixUniform',
    )

  @m_modelMatrixUniform.GET
  def _getM_modelMatrixUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_modelMatrixUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_modelMatrixUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper20m_modelMatrixUniform',
    )

  @m_invTransModelMatrixUniform.GET
  def _getM_invTransModelMatrixUniform(self) -> int:
    """
    Reads Qt's data member 'GLint
    ShaderHelper::m_invTransModelMatrixUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_invTransModelMatrixUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper28m_invTransModelMatrixUniform',
    )

  @m_depthMatrixUniform.GET
  def _getM_depthMatrixUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_depthMatrixUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_depthMatrixUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper20m_depthMatrixUniform',
    )

  @m_mvpMatrixUniform.GET
  def _getM_mvpMatrixUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_mvpMatrixUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_mvpMatrixUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper18m_mvpMatrixUniform',
    )

  @m_lightPositionUniform.GET
  def _getM_lightPositionUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_lightPositionUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_lightPositionUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper22m_lightPositionUniform',
    )

  @m_lightStrengthUniform.GET
  def _getM_lightStrengthUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_lightStrengthUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_lightStrengthUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper22m_lightStrengthUniform',
    )

  @m_ambientStrengthUniform.GET
  def _getM_ambientStrengthUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_ambientStrengthUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_ambientStrengthUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper24m_ambientStrengthUniform',
    )

  @m_shadowQualityUniform.GET
  def _getM_shadowQualityUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_shadowQualityUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_shadowQualityUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper22m_shadowQualityUniform',
    )

  @m_textureUniform.GET
  def _getM_textureUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_textureUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_textureUniform
    return self.uglySide.call('ritual_get_12ShaderHelper16m_textureUniform')

  @m_shadowUniform.GET
  def _getM_shadowUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_shadowUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_shadowUniform
    return self.uglySide.call('ritual_get_12ShaderHelper15m_shadowUniform')

  @m_gradientMinUniform.GET
  def _getM_gradientMinUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_gradientMinUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_gradientMinUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper20m_gradientMinUniform',
    )

  @m_gradientHeightUniform.GET
  def _getM_gradientHeightUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_gradientHeightUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_gradientHeightUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper23m_gradientHeightUniform',
    )

  @m_lightColorUniform.GET
  def _getM_lightColorUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_lightColorUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_lightColorUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper19m_lightColorUniform',
    )

  @m_volumeSliceIndicesUniform.GET
  def _getM_volumeSliceIndicesUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_volumeSliceIndicesUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_volumeSliceIndicesUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper27m_volumeSliceIndicesUniform',
    )

  @m_colorIndexUniform.GET
  def _getM_colorIndexUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_colorIndexUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_colorIndexUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper19m_colorIndexUniform',
    )

  @m_cameraPositionRelativeToModelUniform.GET
  def _getM_cameraPositionRelativeToModelUniform(self) -> int:
    """
    Reads Qt's data member 'GLint
    ShaderHelper::m_cameraPositionRelativeToModelUniform'.
    """
    #  reads the data member GLint
    #      ShaderHelper::m_cameraPositionRelativeToModelUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper38m_cameraPositionRelativeToModelUniform',
    )

  @m_color8BitUniform.GET
  def _getM_color8BitUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_color8BitUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_color8BitUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper18m_color8BitUniform',
    )

  @m_textureDimensionsUniform.GET
  def _getM_textureDimensionsUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_textureDimensionsUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_textureDimensionsUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper26m_textureDimensionsUniform',
    )

  @m_sampleCountUniform.GET
  def _getM_sampleCountUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_sampleCountUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_sampleCountUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper20m_sampleCountUniform',
    )

  @m_alphaMultiplierUniform.GET
  def _getM_alphaMultiplierUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_alphaMultiplierUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_alphaMultiplierUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper24m_alphaMultiplierUniform',
    )

  @m_preserveOpacityUniform.GET
  def _getM_preserveOpacityUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_preserveOpacityUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_preserveOpacityUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper24m_preserveOpacityUniform',
    )

  @m_minBoundsUniform.GET
  def _getM_minBoundsUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_minBoundsUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_minBoundsUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper18m_minBoundsUniform',
    )

  @m_maxBoundsUniform.GET
  def _getM_maxBoundsUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_maxBoundsUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_maxBoundsUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper18m_maxBoundsUniform',
    )

  @m_sliceFrameWidthUniform.GET
  def _getM_sliceFrameWidthUniform(self) -> int:
    """
    Reads Qt's data member 'GLint ShaderHelper::m_sliceFrameWidthUniform'.
    """
    #  reads the data member GLint ShaderHelper::m_sliceFrameWidthUniform
    return self.uglySide.call(
        'ritual_get_12ShaderHelper24m_sliceFrameWidthUniform',
    )

  @m_initialized.GET
  def _getM_initialized(self) -> int:
    """
    Reads Qt's data member 'GLboolean ShaderHelper::m_initialized'.
    """
    #  reads the data member GLboolean ShaderHelper::m_initialized
    return self.uglySide.call('ritual_get_12ShaderHelper13m_initialized')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_caller.SET
  def _setM_caller(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * ShaderHelper::m_caller'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_caller', value, QObject, NoneType)
    #  writes the data member QObject * ShaderHelper::m_caller
    self.uglySide.call(
        'ritual_set_12ShaderHelper8m_caller',
        self._addressOf(value, 'QObject'),
    )

  @m_program.SET
  def _setM_program(self, value: QOpenGLShaderProgram) -> None:
    """
    Writes Qt's data member 'QOpenGLShaderProgram * ShaderHelper::m_program'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLShaderProgram
    if not isinstance(value, (QOpenGLShaderProgram, NoneType)):
      raise TypeException('m_program', value, QOpenGLShaderProgram, NoneType)
    #  writes the data member QOpenGLShaderProgram * ShaderHelper::m_program
    self.uglySide.call(
        'ritual_set_12ShaderHelper9m_program', self._addressOf(value),
    )

  @m_vertexShaderFile.SET
  def _setM_vertexShaderFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ShaderHelper::m_vertexShaderFile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_vertexShaderFile', value, str)
    #  writes the data member QString ShaderHelper::m_vertexShaderFile
    self.uglySide.call(
        'ritual_set_12ShaderHelper18m_vertexShaderFile', value,
    )

  @m_fragmentShaderFile.SET
  def _setM_fragmentShaderFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ShaderHelper::m_fragmentShaderFile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_fragmentShaderFile', value, str)
    #  writes the data member QString ShaderHelper::m_fragmentShaderFile
    self.uglySide.call(
        'ritual_set_12ShaderHelper20m_fragmentShaderFile', value,
    )

  @m_textureFile.SET
  def _setM_textureFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ShaderHelper::m_textureFile'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_textureFile', value, str)
    #  writes the data member QString ShaderHelper::m_textureFile
    self.uglySide.call('ritual_set_12ShaderHelper13m_textureFile', value)

  @m_depthTextureFile.SET
  def _setM_depthTextureFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ShaderHelper::m_depthTextureFile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_depthTextureFile', value, str)
    #  writes the data member QString ShaderHelper::m_depthTextureFile
    self.uglySide.call(
        'ritual_set_12ShaderHelper18m_depthTextureFile', value,
    )

  @m_positionAttr.SET
  def _setM_positionAttr(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_positionAttr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_positionAttr', value, int)
    #  writes the data member GLint ShaderHelper::m_positionAttr
    self.uglySide.call('ritual_set_12ShaderHelper14m_positionAttr', value)

  @m_uvAttr.SET
  def _setM_uvAttr(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_uvAttr'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_uvAttr', value, int)
    #  writes the data member GLint ShaderHelper::m_uvAttr
    self.uglySide.call('ritual_set_12ShaderHelper8m_uvAttr', value)

  @m_normalAttr.SET
  def _setM_normalAttr(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_normalAttr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_normalAttr', value, int)
    #  writes the data member GLint ShaderHelper::m_normalAttr
    self.uglySide.call('ritual_set_12ShaderHelper12m_normalAttr', value)

  @m_colorUniform.SET
  def _setM_colorUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_colorUniform'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_colorUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_colorUniform
    self.uglySide.call('ritual_set_12ShaderHelper14m_colorUniform', value)

  @m_viewMatrixUniform.SET
  def _setM_viewMatrixUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_viewMatrixUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_viewMatrixUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_viewMatrixUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper19m_viewMatrixUniform', value,
    )

  @m_modelMatrixUniform.SET
  def _setM_modelMatrixUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_modelMatrixUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_modelMatrixUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_modelMatrixUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper20m_modelMatrixUniform', value,
    )

  @m_invTransModelMatrixUniform.SET
  def _setM_invTransModelMatrixUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint
    ShaderHelper::m_invTransModelMatrixUniform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_invTransModelMatrixUniform', value, int)
    #  writes the data member GLint
    #      ShaderHelper::m_invTransModelMatrixUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper28m_invTransModelMatrixUniform', value,
    )

  @m_depthMatrixUniform.SET
  def _setM_depthMatrixUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_depthMatrixUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_depthMatrixUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_depthMatrixUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper20m_depthMatrixUniform', value,
    )

  @m_mvpMatrixUniform.SET
  def _setM_mvpMatrixUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_mvpMatrixUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mvpMatrixUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_mvpMatrixUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper18m_mvpMatrixUniform', value,
    )

  @m_lightPositionUniform.SET
  def _setM_lightPositionUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_lightPositionUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lightPositionUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_lightPositionUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper22m_lightPositionUniform', value,
    )

  @m_lightStrengthUniform.SET
  def _setM_lightStrengthUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_lightStrengthUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lightStrengthUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_lightStrengthUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper22m_lightStrengthUniform', value,
    )

  @m_ambientStrengthUniform.SET
  def _setM_ambientStrengthUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_ambientStrengthUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_ambientStrengthUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_ambientStrengthUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper24m_ambientStrengthUniform', value,
    )

  @m_shadowQualityUniform.SET
  def _setM_shadowQualityUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_shadowQualityUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shadowQualityUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_shadowQualityUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper22m_shadowQualityUniform', value,
    )

  @m_textureUniform.SET
  def _setM_textureUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_textureUniform'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_textureUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_textureUniform
    self.uglySide.call('ritual_set_12ShaderHelper16m_textureUniform', value)

  @m_shadowUniform.SET
  def _setM_shadowUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_shadowUniform'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shadowUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_shadowUniform
    self.uglySide.call('ritual_set_12ShaderHelper15m_shadowUniform', value)

  @m_gradientMinUniform.SET
  def _setM_gradientMinUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_gradientMinUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_gradientMinUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_gradientMinUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper20m_gradientMinUniform', value,
    )

  @m_gradientHeightUniform.SET
  def _setM_gradientHeightUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_gradientHeightUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_gradientHeightUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_gradientHeightUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper23m_gradientHeightUniform', value,
    )

  @m_lightColorUniform.SET
  def _setM_lightColorUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_lightColorUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lightColorUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_lightColorUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper19m_lightColorUniform', value,
    )

  @m_volumeSliceIndicesUniform.SET
  def _setM_volumeSliceIndicesUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint
    ShaderHelper::m_volumeSliceIndicesUniform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_volumeSliceIndicesUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_volumeSliceIndicesUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper27m_volumeSliceIndicesUniform', value,
    )

  @m_colorIndexUniform.SET
  def _setM_colorIndexUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_colorIndexUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_colorIndexUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_colorIndexUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper19m_colorIndexUniform', value,
    )

  @m_cameraPositionRelativeToModelUniform.SET
  def _setM_cameraPositionRelativeToModelUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint
    ShaderHelper::m_cameraPositionRelativeToModelUniform'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException(
          'm_cameraPositionRelativeToModelUniform', value, int)
    #  writes the data member GLint
    #      ShaderHelper::m_cameraPositionRelativeToModelUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper38m_cameraPositionRelativeToModelUniform',
        value,
    )

  @m_color8BitUniform.SET
  def _setM_color8BitUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_color8BitUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_color8BitUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_color8BitUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper18m_color8BitUniform', value,
    )

  @m_textureDimensionsUniform.SET
  def _setM_textureDimensionsUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_textureDimensionsUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_textureDimensionsUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_textureDimensionsUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper26m_textureDimensionsUniform', value,
    )

  @m_sampleCountUniform.SET
  def _setM_sampleCountUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_sampleCountUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sampleCountUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_sampleCountUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper20m_sampleCountUniform', value,
    )

  @m_alphaMultiplierUniform.SET
  def _setM_alphaMultiplierUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_alphaMultiplierUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_alphaMultiplierUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_alphaMultiplierUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper24m_alphaMultiplierUniform', value,
    )

  @m_preserveOpacityUniform.SET
  def _setM_preserveOpacityUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_preserveOpacityUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_preserveOpacityUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_preserveOpacityUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper24m_preserveOpacityUniform', value,
    )

  @m_minBoundsUniform.SET
  def _setM_minBoundsUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_minBoundsUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minBoundsUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_minBoundsUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper18m_minBoundsUniform', value,
    )

  @m_maxBoundsUniform.SET
  def _setM_maxBoundsUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_maxBoundsUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxBoundsUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_maxBoundsUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper18m_maxBoundsUniform', value,
    )

  @m_sliceFrameWidthUniform.SET
  def _setM_sliceFrameWidthUniform(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint ShaderHelper::m_sliceFrameWidthUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sliceFrameWidthUniform', value, int)
    #  writes the data member GLint ShaderHelper::m_sliceFrameWidthUniform
    self.uglySide.call(
        'ritual_set_12ShaderHelper24m_sliceFrameWidthUniform', value,
    )

  @m_initialized.SET
  def _setM_initialized(self, value: int) -> None:
    """
    Writes Qt's data member 'GLboolean ShaderHelper::m_initialized'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_initialized', value, int)
    #  writes the data member GLboolean ShaderHelper::m_initialized
    self.uglySide.call('ritual_set_12ShaderHelper13m_initialized', value)

  @overload(str, str)
  def setShaders(self, vertexShader: str, fragmentShader: str) -> None:
    """
    Calls Qt's 'void ShaderHelper::setShaders(const QString &vertexShader,
    const QString &fragmentShader)'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#setShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void ShaderHelper::setShaders(const QString &vertexShader, const
    #      QString &fragmentShader)
    self.uglySide.call(
        'ritual_ZN12ShaderHelper10setShadersERK7QStringS2_',
        vertexShader, fragmentShader,
    )

  @overload(str, str)
  def setTextures(self, texture: str, depthTexture: str) -> None:
    """
    Calls Qt's 'void ShaderHelper::setTextures(const QString &texture, const
    QString &depthTexture)'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#setTextures

    Parameters
    ----------

    texture : str
      Passed on as it is: a QString is made of it for the call.

    depthTexture : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void ShaderHelper::setTextures(const QString &texture, const QString
    #      &depthTexture)
    self.uglySide.call(
        'ritual_ZN12ShaderHelper11setTexturesERK7QStringS2_',
        texture, depthTexture,
    )

  @overload(int, QVector2D)
  def setUniformValue(self, uniform: int, value: QVector2D) -> None:
    """
    Calls Qt's 'void ShaderHelper::setUniformValue(GLint uniform, const
    QVector2D &value)'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#setUniformValue

    Parameters
    ----------

    uniform : int
      Passed on as it is.

    value : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.
    """
    #  void ShaderHelper::setUniformValue(GLint uniform, const QVector2D
    #      &value)
    self.uglySide.call(
        'ritual_ZN12ShaderHelper15setUniformValueEiRK9QVector2D',
        uniform, self._valueOf(value),
    )

  @overload(int, QVector3D)
  def setUniformValue(self, uniform: int, value: QVector3D) -> None:
    """
    Calls Qt's 'void ShaderHelper::setUniformValue(GLint uniform, const
    QVector3D &value)'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#setUniformValue

    Parameters
    ----------

    uniform : int
      Passed on as it is.

    value : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void ShaderHelper::setUniformValue(GLint uniform, const QVector3D
    #      &value)
    self.uglySide.call(
        'ritual_ZN12ShaderHelper15setUniformValueEiRK9QVector3D',
        uniform, self._valueOf(value),
    )

  @overload(int, QVector4D)
  def setUniformValue(self, uniform: int, value: QVector4D) -> None:
    """
    Calls Qt's 'void ShaderHelper::setUniformValue(GLint uniform, const
    QVector4D &value)'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#setUniformValue

    Parameters
    ----------

    uniform : int
      Passed on as it is.

    value : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.
    """
    #  void ShaderHelper::setUniformValue(GLint uniform, const QVector4D
    #      &value)
    self.uglySide.call(
        'ritual_ZN12ShaderHelper15setUniformValueEiRK9QVector4D',
        uniform, self._valueOf(value),
    )

  @overload(int, QMatrix4x4)
  def setUniformValue(self, uniform: int, value: QMatrix4x4) -> None:
    """
    Calls Qt's 'void ShaderHelper::setUniformValue(GLint uniform, const
    QMatrix4x4 &value)'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#setUniformValue

    Parameters
    ----------

    uniform : int
      Passed on as it is.

    value : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void ShaderHelper::setUniformValue(GLint uniform, const QMatrix4x4
    #      &value)
    self.uglySide.call(
        'ritual_ZN12ShaderHelper15setUniformValueEiRK10QMatrix4x4',
        uniform, self._valueOf(value),
    )

  @overload(int, float)
  def setUniformValue(self, uniform: int, value: float) -> None:
    """
    Calls Qt's 'void ShaderHelper::setUniformValue(GLint uniform, GLfloat
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#setUniformValue

    Parameters
    ----------

    uniform : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void ShaderHelper::setUniformValue(GLint uniform, GLfloat value)
    self.uglySide.call(
        'ritual_ZN12ShaderHelper15setUniformValueEif', uniform, value,
    )

  @overload(int, int)
  def setUniformValue(self, uniform: int, value: int) -> None:
    """
    Calls Qt's 'void ShaderHelper::setUniformValue(GLint uniform, GLint
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#setUniformValue

    Parameters
    ----------

    uniform : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void ShaderHelper::setUniformValue(GLint uniform, GLint value)
    self.uglySide.call(
        'ritual_ZN12ShaderHelper15setUniformValueEii', uniform, value,
    )

  @overload(int, QVector4D, int)
  @overload(int, NoneType, int)
  def setUniformValueArray(
      self,
      uniform: int,
      values: Optional[QVector4D],
      count: int,
  ) -> None:
    """
    Calls Qt's 'void ShaderHelper::setUniformValueArray(GLint uniform, const
    QVector4D *values, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/shaderhelper.html#setUniformValueArray

    Parameters
    ----------

    uniform : int
      Passed on as it is.

    values : Optional[QVector4D]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    count : int
      Passed on as it is.
    """
    #  void ShaderHelper::setUniformValueArray(GLint uniform, const QVector4D
    #      *values, int count)
    self.uglySide.call(
        'ritual_ZN12ShaderHelper20setUniformValueArrayEiPK9QVector4Di',
        uniform, self._addressOf(values), count,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ShaderHelper:
    """
    Gives a new ShaderHelper made by Qt's copy constructor: a C++
    ShaderHelper of its own, which Python owns, holding what this one holds.
    """
    return ShaderHelper(self)

  def __deepcopy__(self, memo: dict) -> ShaderHelper:
    """As '__copy__': C++ copies a ShaderHelper whole."""
    return ShaderHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  @overload(QObject, str)
  @overload(NoneType, str)
  @overload(QObject, str, str)
  @overload(NoneType, str, str)
  @overload(QObject, str, str, str)
  @overload(NoneType, str, str, str)
  @overload(QObject, str, str, str, str)
  @overload(NoneType, str, str, str, str)
  def __init__(
      self,
      parent: Optional[QObject],
      vertexShader: str = '',
      fragmentShader: str = '',
      texture: str = '',
      depthTexture: str = '',
  ) -> None:
    """
    Notes what was given, for Qt's 'ShaderHelper::ShaderHelper(QObject
    *parent, const QString &vertexShader, const QString &fragmentShader,
    const QString &texture, const QString &depthTexture)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#ShaderHelper

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    vertexShader : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    texture : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    depthTexture : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  ShaderHelper::ShaderHelper(QObject *parent, const QString
    #      &vertexShader, const QString &fragmentShader, const QString
    #      &texture, const QString &depthTexture)
    self._noteCreation(ShaderHelper, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN12ShaderHelperC1EP7QObjectRK7QStringS4_S4_S4_',
        self._addressOf(parent, 'QObject'), vertexShader, fragmentShader,
        texture, depthTexture,
    ))

  @overload(THIS)
  def __init__(self, other: ShaderHelper) -> None:
    """
    Notes what was given, for Qt's 'ShaderHelper::ShaderHelper(const
    ShaderHelper &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#ShaderHelper

    Parameters
    ----------

    other : ShaderHelper
      Passed on as a value: Qt reads the C++ ShaderHelper, which stays
      Python's own.
    """
    #  ShaderHelper::ShaderHelper(const ShaderHelper &other)
    self._noteCreation(ShaderHelper, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN12ShaderHelperC1ERKS_',
        self._valueOf(other),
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

  def initialize(self) -> None:
    """
    Calls Qt's 'void ShaderHelper::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#initialize
    """
    #  void ShaderHelper::initialize()
    self.uglySide.call('ritual_ZN12ShaderHelper10initializeEv')

  def testCompile(self) -> bool:
    """
    Calls Qt's 'bool ShaderHelper::testCompile()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#testCompile
    """
    #  bool ShaderHelper::testCompile()
    return self.uglySide.call('ritual_ZN12ShaderHelper11testCompileEv')

  def bind(self) -> None:
    """
    Calls Qt's 'void ShaderHelper::bind()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#bind
    """
    #  void ShaderHelper::bind()
    self.uglySide.call('ritual_ZN12ShaderHelper4bindEv')

  def release(self) -> None:
    """
    Calls Qt's 'void ShaderHelper::release()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#release
    """
    #  void ShaderHelper::release()
    self.uglySide.call('ritual_ZN12ShaderHelper7releaseEv')

  def MVP(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::MVP()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#MVP
    """
    #  GLint ShaderHelper::MVP()
    return self.uglySide.call('ritual_ZN12ShaderHelper3MVPEv')

  def view(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::view()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#view
    """
    #  GLint ShaderHelper::view()
    return self.uglySide.call('ritual_ZN12ShaderHelper4viewEv')

  def model(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::model()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#model
    """
    #  GLint ShaderHelper::model()
    return self.uglySide.call('ritual_ZN12ShaderHelper5modelEv')

  def nModel(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::nModel()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#nModel
    """
    #  GLint ShaderHelper::nModel()
    return self.uglySide.call('ritual_ZN12ShaderHelper6nModelEv')

  def depth(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::depth()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#depth
    """
    #  GLint ShaderHelper::depth()
    return self.uglySide.call('ritual_ZN12ShaderHelper5depthEv')

  def lightP(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::lightP()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#lightP
    """
    #  GLint ShaderHelper::lightP()
    return self.uglySide.call('ritual_ZN12ShaderHelper6lightPEv')

  def lightS(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::lightS()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#lightS
    """
    #  GLint ShaderHelper::lightS()
    return self.uglySide.call('ritual_ZN12ShaderHelper6lightSEv')

  def ambientS(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::ambientS()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#ambientS
    """
    #  GLint ShaderHelper::ambientS()
    return self.uglySide.call('ritual_ZN12ShaderHelper8ambientSEv')

  def shadowQ(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::shadowQ()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#shadowQ
    """
    #  GLint ShaderHelper::shadowQ()
    return self.uglySide.call('ritual_ZN12ShaderHelper7shadowQEv')

  def color(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::color()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#color
    """
    #  GLint ShaderHelper::color()
    return self.uglySide.call('ritual_ZN12ShaderHelper5colorEv')

  def texture(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::texture()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#texture
    """
    #  GLint ShaderHelper::texture()
    return self.uglySide.call('ritual_ZN12ShaderHelper7textureEv')

  def shadow(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::shadow()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#shadow
    """
    #  GLint ShaderHelper::shadow()
    return self.uglySide.call('ritual_ZN12ShaderHelper6shadowEv')

  def gradientMin(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::gradientMin()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#gradientMin
    """
    #  GLint ShaderHelper::gradientMin()
    return self.uglySide.call('ritual_ZN12ShaderHelper11gradientMinEv')

  def gradientHeight(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::gradientHeight()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#gradientHeight
    """
    #  GLint ShaderHelper::gradientHeight()
    return self.uglySide.call('ritual_ZN12ShaderHelper14gradientHeightEv')

  def lightColor(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::lightColor()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#lightColor
    """
    #  GLint ShaderHelper::lightColor()
    return self.uglySide.call('ritual_ZN12ShaderHelper10lightColorEv')

  def volumeSliceIndices(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::volumeSliceIndices()'.

    Qt's own words:
    https://doc.qt.io/qt-6/shaderhelper.html#volumeSliceIndices
    """
    #  GLint ShaderHelper::volumeSliceIndices()
    return self.uglySide.call(
        'ritual_ZN12ShaderHelper18volumeSliceIndicesEv',
    )

  def colorIndex(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::colorIndex()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#colorIndex
    """
    #  GLint ShaderHelper::colorIndex()
    return self.uglySide.call('ritual_ZN12ShaderHelper10colorIndexEv')

  def cameraPositionRelativeToModel(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::cameraPositionRelativeToModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/shaderhelper.html#cameraPositionRelativeToModel
    """
    #  GLint ShaderHelper::cameraPositionRelativeToModel()
    return self.uglySide.call(
        'ritual_ZN12ShaderHelper29cameraPositionRelativeToModelEv',
    )

  def color8Bit(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::color8Bit()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#color8Bit
    """
    #  GLint ShaderHelper::color8Bit()
    return self.uglySide.call('ritual_ZN12ShaderHelper9color8BitEv')

  def textureDimensions(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::textureDimensions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/shaderhelper.html#textureDimensions
    """
    #  GLint ShaderHelper::textureDimensions()
    return self.uglySide.call('ritual_ZN12ShaderHelper17textureDimensionsEv')

  def sampleCount(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::sampleCount()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#sampleCount
    """
    #  GLint ShaderHelper::sampleCount()
    return self.uglySide.call('ritual_ZN12ShaderHelper11sampleCountEv')

  def alphaMultiplier(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::alphaMultiplier()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#alphaMultiplier
    """
    #  GLint ShaderHelper::alphaMultiplier()
    return self.uglySide.call('ritual_ZN12ShaderHelper15alphaMultiplierEv')

  def preserveOpacity(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::preserveOpacity()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#preserveOpacity
    """
    #  GLint ShaderHelper::preserveOpacity()
    return self.uglySide.call('ritual_ZN12ShaderHelper15preserveOpacityEv')

  def maxBounds(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::maxBounds()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#maxBounds
    """
    #  GLint ShaderHelper::maxBounds()
    return self.uglySide.call('ritual_ZN12ShaderHelper9maxBoundsEv')

  def minBounds(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::minBounds()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#minBounds
    """
    #  GLint ShaderHelper::minBounds()
    return self.uglySide.call('ritual_ZN12ShaderHelper9minBoundsEv')

  def sliceFrameWidth(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::sliceFrameWidth()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#sliceFrameWidth
    """
    #  GLint ShaderHelper::sliceFrameWidth()
    return self.uglySide.call('ritual_ZN12ShaderHelper15sliceFrameWidthEv')

  def posAtt(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::posAtt()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#posAtt
    """
    #  GLint ShaderHelper::posAtt()
    return self.uglySide.call('ritual_ZN12ShaderHelper6posAttEv')

  def uvAtt(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::uvAtt()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#uvAtt
    """
    #  GLint ShaderHelper::uvAtt()
    return self.uglySide.call('ritual_ZN12ShaderHelper5uvAttEv')

  def normalAtt(self) -> int:
    """
    Calls Qt's 'GLint ShaderHelper::normalAtt()'.

    Qt's own words: https://doc.qt.io/qt-6/shaderhelper.html#normalAtt
    """
    #  GLint ShaderHelper::normalAtt()
    return self.uglySide.call('ritual_ZN12ShaderHelper9normalAttEv')
