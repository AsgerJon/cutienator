"""
QSSGRenderSkyMaterial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterial_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderSkyMaterial to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGRenderContextInterface, QSSGRhiShaderPipeline
  from . import QSSGShaderFeatures
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGShaderFeatures = WAIT['QSSGShaderFeatures']


class QSSGRenderSkyMaterial(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderSkyMaterial: a plain Python object standing
  in front of one C++ QSSGRenderSkyMaterial.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's
  QSSGRenderSkyMaterial is built on Qt's QSSGRenderGraphObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderSkyMaterial that has a ritual and that
  Python can call so far, 2 names in all: 'ensurePipeline',
  'ensureBackgroundPipeline'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSSGRenderSkyMaterial that Python can
  read are attributes, 19 in all: 'radianceMapSize', 'iblSampleCount',
  'iblSamplesPerFrame', 'iblRenderFrames', 'skyboxMode', 'wantsMoreFrames',
  'enableIBL', 'propertyUniforms', 'iblPassPipeline', 'backgroundPipeline',
  'fragmentShaderSource', 'shaderPathKey', 'isDirty',
  'isFragmentShaderDirty', 'isBackgroundShaderDirty', 'bindings',
  'backgroundBindings', 'm_backgroundTonemapKey', 'm_backgroundViewCount';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderSkyMaterial::~QSSGRenderSkyMaterial()': the destructor:
    Python never removes a C++ QSSGRenderSkyMaterial.
  - Qt's 'quint32 QSSGRenderSkyMaterial::updateUniforms(const
    QSSGRenderContextInterface &sgContext, const QMatrix4x4 &mvp, const
    QVarLengthArray<QMatrix4x4, 6> views)': takes a type Python has no way to
    hand over yet.
  - Qt's 'void QSSGRenderSkyMaterial::updateBackgroundUniforms(const
    QSSGRenderContextInterface &sgContext, const QVarLengthArray<QMatrix4x4,
    2> &inverseProjections, const QVarLengthArray<QMatrix4x4, 2>
    &viewRotations, float adjustY, float exposure)': names
    'QVarLengthArray<QMatrix4x4, 2>', which has no cute class yet.
  - Qt's 'QSSGRhiShaderPipelinePtr QSSGRenderSkyMaterial::buildPipeline(const
    QSSGRenderContextInterface &sgContext, QByteArray vertexShader, const
    QSSGShaderCustomMaterialAdapter::StringPairList
    &vertexViewDependentUniforms, const
    QSSGShaderCustomMaterialAdapter::StringPairList &vertexUniforms, const
    QByteArray &fragmentMainSnippet, const
    QSSGShaderCustomMaterialAdapter::StringPairList &fragmentUniforms, const
    QSSGShaderFeatures &features, int viewCount, const QByteArray
    &cacheKeyTag)': names 'QSSGShaderCustomMaterialAdapter::StringPairList',
    which has no cute class yet.
  - Qt's 'writes the data member QSSGRhiShaderPipelinePtr
    QSSGRenderSkyMaterial::iblPassPipeline': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QSSGRhiShaderPipelinePtr
    QSSGRenderSkyMaterial::backgroundPipeline': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGRenderSkyMaterial is created at the first use, not by
    'QSSGRenderSkyMaterial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderSkyMaterial.
  - Each name of Qt's QSSGRenderSkyMaterial that has no cute function yet,
    'buildPipeline', 'updateBackgroundUniforms', 'updateUniforms', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGRenderSkyMaterial, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class SkyboxMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderSkyMaterial::SkyboxMode' of Qt, with the 4 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Cubemap = Kee[int](0)
    ScreenSpaceFull = Kee[int](1)
    ScreenSpaceHalf = Kee[int](2)
    ScreenSpaceQuarter = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderSkyMaterial'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderSkyMaterial, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  radianceMapSize = Field()
  iblSampleCount = Field()
  iblSamplesPerFrame = Field()
  iblRenderFrames = Field()
  skyboxMode = Field()
  wantsMoreFrames = Field()
  enableIBL = Field()
  propertyUniforms = Field()
  iblPassPipeline = Field()
  backgroundPipeline = Field()
  fragmentShaderSource = Field()
  shaderPathKey = Field()
  isDirty = Field()
  isFragmentShaderDirty = Field()
  isBackgroundShaderDirty = Field()
  bindings = Field()
  backgroundBindings = Field()
  m_backgroundTonemapKey = Field()
  m_backgroundViewCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @radianceMapSize.GET
  def _getRadianceMapSize(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderSkyMaterial::radianceMapSize'.
    """
    #  reads the data member int QSSGRenderSkyMaterial::radianceMapSize
    return self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial15radianceMapSize',
    )

  @iblSampleCount.GET
  def _getIblSampleCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderSkyMaterial::iblSampleCount'.
    """
    #  reads the data member int QSSGRenderSkyMaterial::iblSampleCount
    return self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial14iblSampleCount',
    )

  @iblSamplesPerFrame.GET
  def _getIblSamplesPerFrame(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderSkyMaterial::iblSamplesPerFrame'.
    """
    #  reads the data member int QSSGRenderSkyMaterial::iblSamplesPerFrame
    return self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial18iblSamplesPerFrame',
    )

  @iblRenderFrames.GET
  def _getIblRenderFrames(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderSkyMaterial::iblRenderFrames'.
    """
    #  reads the data member int QSSGRenderSkyMaterial::iblRenderFrames
    return self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial15iblRenderFrames',
    )

  @skyboxMode.GET
  def _getSkyboxMode(self) -> SkyboxMode:
    """
    Reads Qt's data member 'QSSGRenderSkyMaterial::SkyboxMode
    QSSGRenderSkyMaterial::skyboxMode'.
    """
    #  reads the data member SkyboxMode QSSGRenderSkyMaterial::skyboxMode
    return QSSGRenderSkyMaterial.SkyboxMode(self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial10skyboxMode',
    ))

  @wantsMoreFrames.GET
  def _getWantsMoreFrames(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderSkyMaterial::wantsMoreFrames'.
    """
    #  reads the data member bool QSSGRenderSkyMaterial::wantsMoreFrames
    return self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial15wantsMoreFrames',
    )

  @enableIBL.GET
  def _getEnableIBL(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderSkyMaterial::enableIBL'.
    """
    #  reads the data member bool QSSGRenderSkyMaterial::enableIBL
    return self.uglySide.call('ritual_get_21QSSGRenderSkyMaterial9enableIBL')

  @propertyUniforms.GET
  def _getPropertyUniforms(self) -> QList[QSSGBaseTypeProperty]:
    """
    Reads Qt's data member 'QList<QSSGBaseTypeProperty>
    QSSGRenderSkyMaterial::propertyUniforms' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRenderSkyMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSSGBaseTypeProperty>
    #      QSSGRenderSkyMaterial::propertyUniforms
    address = self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial16propertyUniforms',
    )
    from ..QtQuick3DUtils import QSSGBaseTypeProperty
    return QList[QSSGBaseTypeProperty]._cuteInside(address, self)

  @iblPassPipeline.GET
  def _getIblPassPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Reads Qt's data member 'QSSGRhiShaderPipelinePtr
    QSSGRenderSkyMaterial::iblPassPipeline'.
    """
    #  reads the data member QSSGRhiShaderPipelinePtr
    #      QSSGRenderSkyMaterial::iblPassPipeline
    address = self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial15iblPassPipeline',
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderSkyMaterial__ssp_QSSGRhiShaderPipeline')

  @backgroundPipeline.GET
  def _getBackgroundPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Reads Qt's data member 'QSSGRhiShaderPipelinePtr
    QSSGRenderSkyMaterial::backgroundPipeline'.
    """
    #  reads the data member QSSGRhiShaderPipelinePtr
    #      QSSGRenderSkyMaterial::backgroundPipeline
    address = self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial18backgroundPipeline',
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderSkyMaterial__ssp_QSSGRhiShaderPipeline')

  @fragmentShaderSource.GET
  def _getFragmentShaderSource(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGRenderSkyMaterial::fragmentShaderSource' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderSkyMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGRenderSkyMaterial::fragmentShaderSource
    address = self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial20fragmentShaderSource',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @shaderPathKey.GET
  def _getShaderPathKey(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGRenderSkyMaterial::shaderPathKey'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderSkyMaterial. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QSSGRenderSkyMaterial::shaderPathKey
    address = self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial13shaderPathKey',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @isDirty.GET
  def _getIsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderSkyMaterial::isDirty'.
    """
    #  reads the data member bool QSSGRenderSkyMaterial::isDirty
    return self.uglySide.call('ritual_get_21QSSGRenderSkyMaterial7isDirty')

  @isFragmentShaderDirty.GET
  def _getIsFragmentShaderDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterial::isFragmentShaderDirty'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterial::isFragmentShaderDirty
    return self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial21isFragmentShaderDirty',
    )

  @isBackgroundShaderDirty.GET
  def _getIsBackgroundShaderDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterial::isBackgroundShaderDirty'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterial::isBackgroundShaderDirty
    return self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial23isBackgroundShaderDirty',
    )

  @bindings.GET
  def _getBindings(self) -> QSSGRhiShaderResourceBindingList:
    """
    Reads Qt's data member 'QSSGRhiShaderResourceBindingList
    QSSGRenderSkyMaterial::bindings' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderSkyMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiShaderResourceBindingList
    #      QSSGRenderSkyMaterial::bindings
    address = self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial8bindings',
    )
    from . import QSSGRhiShaderResourceBindingList
    return QSSGRhiShaderResourceBindingList._cuteInside(address, self)

  @backgroundBindings.GET
  def _getBackgroundBindings(self) -> QSSGRhiShaderResourceBindingList:
    """
    Reads Qt's data member 'QSSGRhiShaderResourceBindingList
    QSSGRenderSkyMaterial::backgroundBindings' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRenderSkyMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiShaderResourceBindingList
    #      QSSGRenderSkyMaterial::backgroundBindings
    address = self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial18backgroundBindings',
    )
    from . import QSSGRhiShaderResourceBindingList
    return QSSGRhiShaderResourceBindingList._cuteInside(address, self)

  @m_backgroundTonemapKey.GET
  def _getM_backgroundTonemapKey(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGRenderSkyMaterial::m_backgroundTonemapKey'.
    """
    #  reads the data member quint32
    #      QSSGRenderSkyMaterial::m_backgroundTonemapKey
    return self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial22m_backgroundTonemapKey',
    )

  @m_backgroundViewCount.GET
  def _getM_backgroundViewCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGRenderSkyMaterial::m_backgroundViewCount'.
    """
    #  reads the data member int QSSGRenderSkyMaterial::m_backgroundViewCount
    return self.uglySide.call(
        'ritual_get_21QSSGRenderSkyMaterial21m_backgroundViewCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @radianceMapSize.SET
  def _setRadianceMapSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderSkyMaterial::radianceMapSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('radianceMapSize', value, int)
    #  writes the data member int QSSGRenderSkyMaterial::radianceMapSize
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial15radianceMapSize', value,
    )

  @iblSampleCount.SET
  def _setIblSampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderSkyMaterial::iblSampleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('iblSampleCount', value, int)
    #  writes the data member int QSSGRenderSkyMaterial::iblSampleCount
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial14iblSampleCount', value,
    )

  @iblSamplesPerFrame.SET
  def _setIblSamplesPerFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderSkyMaterial::iblSamplesPerFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('iblSamplesPerFrame', value, int)
    #  writes the data member int QSSGRenderSkyMaterial::iblSamplesPerFrame
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial18iblSamplesPerFrame', value,
    )

  @iblRenderFrames.SET
  def _setIblRenderFrames(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderSkyMaterial::iblRenderFrames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('iblRenderFrames', value, int)
    #  writes the data member int QSSGRenderSkyMaterial::iblRenderFrames
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial15iblRenderFrames', value,
    )

  @skyboxMode.SET
  def _setSkyboxMode(self, value: SkyboxMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderSkyMaterial::SkyboxMode
    QSSGRenderSkyMaterial::skyboxMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderSkyMaterial.SkyboxMode):
      raise TypeException(
          'skyboxMode', value, QSSGRenderSkyMaterial.SkyboxMode)
    #  writes the data member SkyboxMode QSSGRenderSkyMaterial::skyboxMode
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial10skyboxMode', value.value,
    )

  @wantsMoreFrames.SET
  def _setWantsMoreFrames(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderSkyMaterial::wantsMoreFrames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wantsMoreFrames', value, bool)
    #  writes the data member bool QSSGRenderSkyMaterial::wantsMoreFrames
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial15wantsMoreFrames', value,
    )

  @enableIBL.SET
  def _setEnableIBL(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderSkyMaterial::enableIBL'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enableIBL', value, bool)
    #  writes the data member bool QSSGRenderSkyMaterial::enableIBL
    self.uglySide.call('ritual_set_21QSSGRenderSkyMaterial9enableIBL', value)

  @propertyUniforms.SET
  def _setPropertyUniforms(self, value: QList[QSSGBaseTypeProperty]) -> None:
    """
    Writes Qt's data member 'QList<QSSGBaseTypeProperty>
    QSSGRenderSkyMaterial::propertyUniforms'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGBaseTypeProperty
    if isinstance(value, (list, tuple)):
      value = QList[QSSGBaseTypeProperty](value)
    if not isinstance(value, QList[QSSGBaseTypeProperty]):
      raise TypeException(
          'propertyUniforms', value, QList[QSSGBaseTypeProperty])
    #  writes the data member QList<QSSGBaseTypeProperty>
    #      QSSGRenderSkyMaterial::propertyUniforms
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial16propertyUniforms',
        self._valueOf(value),
    )

  @fragmentShaderSource.SET
  def _setFragmentShaderSource(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRenderSkyMaterial::fragmentShaderSource'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('fragmentShaderSource', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGRenderSkyMaterial::fragmentShaderSource
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial20fragmentShaderSource',
        self._valueOf(value),
    )

  @shaderPathKey.SET
  def _setShaderPathKey(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRenderSkyMaterial::shaderPathKey'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('shaderPathKey', value, QByteArray)
    #  writes the data member QByteArray QSSGRenderSkyMaterial::shaderPathKey
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial13shaderPathKey',
        self._valueOf(value),
    )

  @isDirty.SET
  def _setIsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderSkyMaterial::isDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isDirty', value, bool)
    #  writes the data member bool QSSGRenderSkyMaterial::isDirty
    self.uglySide.call('ritual_set_21QSSGRenderSkyMaterial7isDirty', value)

  @isFragmentShaderDirty.SET
  def _setIsFragmentShaderDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterial::isFragmentShaderDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isFragmentShaderDirty', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterial::isFragmentShaderDirty
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial21isFragmentShaderDirty', value,
    )

  @isBackgroundShaderDirty.SET
  def _setIsBackgroundShaderDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterial::isBackgroundShaderDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isBackgroundShaderDirty', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterial::isBackgroundShaderDirty
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial23isBackgroundShaderDirty', value,
    )

  @bindings.SET
  def _setBindings(self, value: QSSGRhiShaderResourceBindingList) -> None:
    """
    Writes Qt's data member 'QSSGRhiShaderResourceBindingList
    QSSGRenderSkyMaterial::bindings'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiShaderResourceBindingList
    if not isinstance(value, QSSGRhiShaderResourceBindingList):
      raise TypeException(
          'bindings', value, QSSGRhiShaderResourceBindingList)
    #  writes the data member QSSGRhiShaderResourceBindingList
    #      QSSGRenderSkyMaterial::bindings
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial8bindings', self._valueOf(value),
    )

  @backgroundBindings.SET
  def _setBackgroundBindings(
      self,
      value: QSSGRhiShaderResourceBindingList,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRhiShaderResourceBindingList
    QSSGRenderSkyMaterial::backgroundBindings'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRhiShaderResourceBindingList
    if not isinstance(value, QSSGRhiShaderResourceBindingList):
      raise TypeException(
          'backgroundBindings', value, QSSGRhiShaderResourceBindingList)
    #  writes the data member QSSGRhiShaderResourceBindingList
    #      QSSGRenderSkyMaterial::backgroundBindings
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial18backgroundBindings',
        self._valueOf(value),
    )

  @m_backgroundTonemapKey.SET
  def _setM_backgroundTonemapKey(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGRenderSkyMaterial::m_backgroundTonemapKey'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_backgroundTonemapKey', value, int)
    #  writes the data member quint32
    #      QSSGRenderSkyMaterial::m_backgroundTonemapKey
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial22m_backgroundTonemapKey', value,
    )

  @m_backgroundViewCount.SET
  def _setM_backgroundViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRenderSkyMaterial::m_backgroundViewCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_backgroundViewCount', value, int)
    #  writes the data member int
    #      QSSGRenderSkyMaterial::m_backgroundViewCount
    self.uglySide.call(
        'ritual_set_21QSSGRenderSkyMaterial21m_backgroundViewCount', value,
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
    'QSSGRenderSkyMaterial::QSSGRenderSkyMaterial()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterial.html#QSSGRenderSkyMaterial
    """
    #  QSSGRenderSkyMaterial::QSSGRenderSkyMaterial()
    self._noteCreation(QSSGRenderSkyMaterial, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN21QSSGRenderSkyMaterialC1Ev',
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

  @overload(QSSGRenderContextInterface)
  def ensurePipeline(
      self,
      sgContext: QSSGRenderContextInterface,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGRenderSkyMaterial::ensurePipeline(const QSSGRenderContextInterface
    &sgContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterial.html#ensurePipeline

    Parameters
    ----------

    sgContext : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr QSSGRenderSkyMaterial::ensurePipeline(const
    #      QSSGRenderContextInterface &sgContext)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRenderSkyMaterial14ensurePipelineERK26QSSGRenderCon'
        'textInterface',
        self._addressOf(sgContext),
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderSkyMaterial__ssp_QSSGRhiShaderPipeline')

  @overload(QSSGRenderContextInterface, QSSGShaderFeatures, int, int)
  def ensureBackgroundPipeline(
      self,
      sgContext: QSSGRenderContextInterface,
      tonemapFeatures: QSSGShaderFeatures,
      tonemapKey: int,
      viewCount: int,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGRenderSkyMaterial::ensureBackgroundPipeline(const
    QSSGRenderContextInterface &sgContext, const QSSGShaderFeatures
    &tonemapFeatures, quint32 tonemapKey, int viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterial.html

    Parameters
    ----------

    sgContext : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tonemapFeatures : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    tonemapKey : int
      Passed on as it is.

    viewCount : int
      Passed on as it is.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGRenderSkyMaterial::ensureBackgroundPipeline(const
    #      QSSGRenderContextInterface &sgContext, const QSSGShaderFeatures
    #      &tonemapFeatures, quint32 tonemapKey, int viewCount)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRenderSkyMaterial24ensureBackgroundPipelineERK26QSS'
        'GRenderContextInterfaceRK18QSSGShaderFeaturesji',
        self._addressOf(sgContext), self._valueOf(tonemapFeatures),
        tonemapKey, viewCount,
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderSkyMaterial__ssp_QSSGRhiShaderPipeline')

  @staticmethod
  def buildPipeline(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr QSSGRenderSkyMaterial::buildPipeline(const
    QSSGRenderContextInterface &sgContext, QByteArray vertexShader, const
    QSSGShaderCustomMaterialAdapter::StringPairList
    &vertexViewDependentUniforms, const
    QSSGShaderCustomMaterialAdapter::StringPairList &vertexUniforms, const
    QByteArray &fragmentMainSnippet, const
    QSSGShaderCustomMaterialAdapter::StringPairList &fragmentUniforms, const
    QSSGShaderFeatures &features, int viewCount, const QByteArray
    &cacheKeyTag)': names 'QSSGShaderCustomMaterialAdapter::StringPairList',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterial.buildPipeline' has no cute function yet. "
        "Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGRenderSkyMaterial::buildPipeline(const "
        "QSSGRenderContextInterface &sgContext, QByteArray vertexShader, "
        "const QSSGShaderCustomMaterialAdapter::StringPairList "
        "&vertexViewDependentUniforms, const "
        "QSSGShaderCustomMaterialAdapter::StringPairList &vertexUniforms, "
        "const QByteArray &fragmentMainSnippet, const "
        "QSSGShaderCustomMaterialAdapter::StringPairList &fragmentUniforms, "
        "const QSSGShaderFeatures &features, int viewCount, const "
        "QByteArray &cacheKeyTag)': names "
        "'QSSGShaderCustomMaterialAdapter::StringPairList', which has no "
        "cute class yet.")

  @staticmethod
  def updateBackgroundUniforms(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderSkyMaterial::updateBackgroundUniforms(const
    QSSGRenderContextInterface &sgContext, const QVarLengthArray<QMatrix4x4,
    2> &inverseProjections, const QVarLengthArray<QMatrix4x4, 2>
    &viewRotations, float adjustY, float exposure)': names
    'QVarLengthArray<QMatrix4x4, 2>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterial.updateBackgroundUniforms' has no cute "
        "function yet. Qt's 'void "
        "QSSGRenderSkyMaterial::updateBackgroundUniforms(const "
        "QSSGRenderContextInterface &sgContext, const "
        "QVarLengthArray<QMatrix4x4, 2> &inverseProjections, const "
        "QVarLengthArray<QMatrix4x4, 2> &viewRotations, float adjustY, "
        "float exposure)': names 'QVarLengthArray<QMatrix4x4, 2>', which "
        "has no cute class yet.")

  @staticmethod
  def updateUniforms(*__, **_) -> Never:
    """
    Qt's 'quint32 QSSGRenderSkyMaterial::updateUniforms(const
    QSSGRenderContextInterface &sgContext, const QMatrix4x4 &mvp, const
    QVarLengthArray<QMatrix4x4, 6> views)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterial.updateUniforms' has no cute function yet. "
        "Qt's 'quint32 QSSGRenderSkyMaterial::updateUniforms(const "
        "QSSGRenderContextInterface &sgContext, const QMatrix4x4 &mvp, "
        "const QVarLengthArray<QMatrix4x4, 6> views)': takes a type Python "
        "has no way to hand over yet.")
