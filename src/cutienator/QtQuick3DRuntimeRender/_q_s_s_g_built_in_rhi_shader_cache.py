"""
QSSGBuiltInRhiShaderCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendererimplshaders_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGBuiltInRhiShaderCache to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QSSGRenderLayer, QSSGRhiShaderPipeline

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGShaderCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGShaderCache = WAIT['QSSGShaderCache']


class QSSGBuiltInRhiShaderCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGBuiltInRhiShaderCache: a plain Python object
  standing in front of one C++ QSSGBuiltInRhiShaderCache.

  C++ hands a QSSGBuiltInRhiShaderCache around as a copy, so every C++
  QSSGBuiltInRhiShaderCache behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGBuiltInRhiShaderCache that has a ritual and that
  Python can call so far, 1 name in all: 'releaseCachedResources'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGBuiltInRhiShaderCache that Python can read are attributes, 1 in all:
  'm_shaderCache'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiGridShader(int viewCount)': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSsaoShader(int viewCount)': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyBoxCubeShader(QSSGRenderLayer::
    TonemapMode tonemapMode, bool isLinear, int viewCount)': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyBoxShader(QSSGRenderLayer::
    TonemapMode tonemapMode, bool isRGBE, int viewCount)': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSupersampleResolveShader(int
    viewCount)': gives a type Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiProgressiveAAShader()': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiMotionVectorShader(bool skin, bool
    instance, bool morph)': gives a type Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiTemporalAAShader()': gives a type Python
    has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSimpleQuadShader(int viewCount,
    QSSGRenderLayer::TonemapMode tonemapMode)': gives a type Python has no
    way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiLightmapUVRasterizationShader(
    LightmapUVRasterizationShaderMode mode)': gives a type Python has no way
    to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiLightmapDilateShader()': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiDebugObjectShader(int viewCount)': gives
    a type Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiReflectionprobePreFilterShader()': gives
    a type Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterShader()': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterNormalizeShader()': gives
    a type Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhienvironmentmapPreFilterShader(bool
    isRGBE)': gives a type Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiEnvironmentmapShader()': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearMRTShader()': gives a type Python
    has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiOitCompositeShader(QSSGRenderLayer::
    OITMethod method, bool multisample, bool use_buffers)': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiCubeMapToAtlasShader()': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearShadowMapShader()': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearImageShader()': gives a type Python
    has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearBufferShader()': gives a type
    Python has no way to take yet.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getBuiltinRhiShader(const QByteArray &name,
    BuiltinShader &storage, int viewCount, QSSGRhiShaderPipeline::StageFlags
    vertexStageFlags)': gives a type Python has no way to take yet.
  - Qt's 'QSSGBuiltInRhiShaderCache::~QSSGBuiltInRhiShaderCache()': the
    destructor: Python removes its C++ QSSGBuiltInRhiShaderCache by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGBuiltInRhiShaderCache is created at the first use, not by
    'QSSGBuiltInRhiShaderCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGBuiltInRhiShaderCache back gives a copy the
    ritual made for Python, in a new cute QSSGBuiltInRhiShaderCache.
  - Each name of Qt's QSSGBuiltInRhiShaderCache that has no cute function
    yet, 'getBuiltinRhiShader', 'getRhiClearBufferShader',
    'getRhiClearImageShader', 'getRhiClearMRTShader',
    'getRhiClearShadowMapShader', 'getRhiCubeMapToAtlasShader',
    'getRhiDebugObjectShader', 'getRhiEnvironmentmapShader',
    'getRhiGridShader', 'getRhiLightmapDilateShader',
    'getRhiLightmapUVRasterizationShader', 'getRhiMotionVectorShader',
    'getRhiOitCompositeShader', 'getRhiProgressiveAAShader',
    'getRhiReflectionprobePreFilterShader', 'getRhiSimpleQuadShader',
    'getRhiSkyBoxCubeShader', 'getRhiSkyBoxShader',
    'getRhiSkyIblPreFilterNormalizeShader', 'getRhiSkyIblPreFilterShader',
    'getRhiSsaoShader', 'getRhiSupersampleResolveShader',
    'getRhiTemporalAAShader', 'getRhienvironmentmapPreFilterShader', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGBuiltInRhiShaderCache, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class LightmapUVRasterizationShaderMode(CuteNum, scoped=True):
    """
    The enum 'QSSGBuiltInRhiShaderCache::LightmapUVRasterizationShaderMode'
    of Qt, with the 3 names Qt gives in it. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    Default = Kee[int](0)
    Uv = Kee[int](1)
    UvTangent = Kee[int](2)

  #  The classes Qt writes inside QSSGBuiltInRhiShaderCache, each a class in
  #  here as in C++.

  class BuiltinShader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGBuiltInRhiShaderCache::BuiltinShader: a plain
    Python object standing in front of one C++
    QSSGBuiltInRhiShaderCache::BuiltinShader.

    C++ hands a QSSGBuiltInRhiShaderCache::BuiltinShader around as a copy, so
    every C++ QSSGBuiltInRhiShaderCache::BuiltinShader behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGBuiltInRhiShaderCache::BuiltinShader yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGBuiltInRhiShaderCache::BuiltinShader that Python can read are
    attributes, 1 in all: 'viewCount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGBuiltInRhiShaderCache::BuiltinShader::~BuiltinShader()': the
      destructor: Python removes its C++
      QSSGBuiltInRhiShaderCache::BuiltinShader by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGBuiltInRhiShaderCache::BuiltinShader is created at the
      first use, not by 'QSSGBuiltInRhiShaderCache::BuiltinShader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGBuiltInRhiShaderCache::BuiltinShader back gives
      a copy the ritual made for Python, in a new cute
      QSSGBuiltInRhiShaderCache::BuiltinShader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGBuiltInRhiShaderCache::BuiltinShader'

    #  Qt's '~QSSGBuiltInRhiShaderCache::BuiltinShader()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGBuiltInRhiShaderCache::BuiltinShader behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QSSGBuiltInRhiShaderCache13BuiltinShaderD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGBuiltInRhiShaderCache::BuiltinShader,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    viewCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @viewCount.GET
    def _getViewCount(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGBuiltInRhiShaderCache::BuiltinShader::viewCount'.
      """
      #  reads the data member int
      #      QSSGBuiltInRhiShaderCache::BuiltinShader::viewCount
      return self.uglySide.call(
          'ritual_get_25QSSGBuiltInRhiShaderCache13BuiltinShader9viewCount',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @viewCount.SET
    def _setViewCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGBuiltInRhiShaderCache::BuiltinShader::viewCount'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('viewCount', value, int)
      #  writes the data member int
      #      QSSGBuiltInRhiShaderCache::BuiltinShader::viewCount
      self.uglySide.call(
          'ritual_set_25QSSGBuiltInRhiShaderCache13BuiltinShader9viewCount',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BuiltinShader:
      """
      Gives a new QSSGBuiltInRhiShaderCache::BuiltinShader made by Qt's copy
      constructor: a C++ QSSGBuiltInRhiShaderCache::BuiltinShader of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGBuiltInRhiShaderCache.BuiltinShader(self)

    def __deepcopy__(self, memo: dict) -> BuiltinShader:
      """As '__copy__': C++ copies a QSSGBuiltInRhiShaderCache::BuiltinShader whole."""
      return QSSGBuiltInRhiShaderCache.BuiltinShader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBuiltInRhiShaderCache::BuiltinShader::BuiltinShader()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuiltinrhishadercache-builtinshader.html
      """
      #  QSSGBuiltInRhiShaderCache::BuiltinShader::BuiltinShader()
      self._noteCreation(
          QSSGBuiltInRhiShaderCache.BuiltinShader, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN25QSSGBuiltInRhiShaderCache13BuiltinShaderC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGBuiltInRhiShaderCache.BuiltinShader,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBuiltInRhiShaderCache::BuiltinShader::BuiltinShader(const
      QSSGBuiltInRhiShaderCache::BuiltinShader &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuiltinrhishadercache-builtinshader.html

      Parameters
      ----------

      other : QSSGBuiltInRhiShaderCache.BuiltinShader
        Passed on as a value: Qt reads the C++
        QSSGBuiltInRhiShaderCache::BuiltinShader, which stays Python's own.
      """
      #  QSSGBuiltInRhiShaderCache::BuiltinShader::BuiltinShader(const
      #      QSSGBuiltInRhiShaderCache::BuiltinShader &other)
      self._noteCreation(
          QSSGBuiltInRhiShaderCache.BuiltinShader, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN25QSSGBuiltInRhiShaderCache13BuiltinShaderC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGBuiltInRhiShaderCache'

  #  Qt's '~QSSGBuiltInRhiShaderCache()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGBuiltInRhiShaderCache behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QSSGBuiltInRhiShaderCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGBuiltInRhiShaderCache, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_shaderCache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderCache.GET
  def _getM_shaderCache(self) -> Optional[QSSGShaderCache]:
    """
    Reads Qt's data member 'QSSGShaderCache &
    QSSGBuiltInRhiShaderCache::m_shaderCache'.
    """
    #  reads the data member QSSGShaderCache &
    #      QSSGBuiltInRhiShaderCache::m_shaderCache
    address = self.uglySide.call(
        'ritual_get_25QSSGBuiltInRhiShaderCache13m_shaderCache',
    )
    from . import QSSGShaderCache
    return QSSGShaderCache._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGBuiltInRhiShaderCache:
    """
    Gives a new QSSGBuiltInRhiShaderCache made by Qt's copy constructor: a
    C++ QSSGBuiltInRhiShaderCache of its own, which Python owns, holding what
    this one holds.
    """
    return QSSGBuiltInRhiShaderCache(self)

  def __deepcopy__(self, memo: dict) -> QSSGBuiltInRhiShaderCache:
    """As '__copy__': C++ copies a QSSGBuiltInRhiShaderCache whole."""
    return QSSGBuiltInRhiShaderCache(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGShaderCache)
  def __init__(self, shaderCache: QSSGShaderCache) -> None:
    """
    Notes what was given, for Qt's
    'QSSGBuiltInRhiShaderCache::QSSGBuiltInRhiShaderCache(QSSGShaderCache
    &shaderCache)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

    shaderCache : QSSGShaderCache
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGBuiltInRhiShaderCache::QSSGBuiltInRhiShaderCache(QSSGShaderCache
    #      &shaderCache)
    self._noteCreation(QSSGBuiltInRhiShaderCache, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGBuiltInRhiShaderCacheC1ER15QSSGShaderCache',
        self._addressOf(shaderCache),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGBuiltInRhiShaderCache) -> None:
    """
    Notes what was given, for Qt's
    'QSSGBuiltInRhiShaderCache::QSSGBuiltInRhiShaderCache(const
    QSSGBuiltInRhiShaderCache &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

    other : QSSGBuiltInRhiShaderCache
      Passed on as a value: Qt reads the C++ QSSGBuiltInRhiShaderCache, which
      stays Python's own.
    """
    #  QSSGBuiltInRhiShaderCache::QSSGBuiltInRhiShaderCache(const
    #      QSSGBuiltInRhiShaderCache &other)
    self._noteCreation(QSSGBuiltInRhiShaderCache, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGBuiltInRhiShaderCacheC1ERKS_',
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

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGBuiltInRhiShaderCache::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html
    """
    #  void QSSGBuiltInRhiShaderCache::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache22releaseCachedResourcesEv',
    )

  @staticmethod
  def getBuiltinRhiShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getBuiltinRhiShader(const QByteArray &name,
    BuiltinShader &storage, int viewCount, QSSGRhiShaderPipeline::StageFlags
    vertexStageFlags)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getBuiltinRhiShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getBuiltinRhiShader(const QByteArray "
        "&name, BuiltinShader &storage, int viewCount, "
        "QSSGRhiShaderPipeline::StageFlags vertexStageFlags)': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def getRhiClearBufferShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearBufferShader()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiClearBufferShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiClearBufferShader()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def getRhiClearImageShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearImageShader()': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiClearImageShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiClearImageShader()': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def getRhiClearMRTShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearMRTShader()': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiClearMRTShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiClearMRTShader()': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def getRhiClearShadowMapShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearShadowMapShader()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiClearShadowMapShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiClearShadowMapShader()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def getRhiCubeMapToAtlasShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiCubeMapToAtlasShader()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiCubeMapToAtlasShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiCubeMapToAtlasShader()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def getRhiDebugObjectShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiDebugObjectShader(int viewCount)': gives
    a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiDebugObjectShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiDebugObjectShader(int "
        "viewCount)': gives a type Python has no way to take yet.")

  @staticmethod
  def getRhiEnvironmentmapShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiEnvironmentmapShader()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiEnvironmentmapShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiEnvironmentmapShader()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def getRhiGridShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiGridShader(int viewCount)': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiGridShader' has no cute function "
        "yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiGridShader(int viewCount)': gives "
        "a type Python has no way to take yet.")

  @staticmethod
  def getRhiLightmapDilateShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiLightmapDilateShader()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiLightmapDilateShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiLightmapDilateShader()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def getRhiLightmapUVRasterizationShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiLightmapUVRasterizationShader(
    LightmapUVRasterizationShaderMode mode)': gives a type Python has no way
    to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiLightmapUVRasterizationShader' "
        "has no cute function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiLightmapUVRasterizationShader(Ligh"
        "tmapUVRasterizationShaderMode mode)': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def getRhiMotionVectorShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiMotionVectorShader(bool skin, bool
    instance, bool morph)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiMotionVectorShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiMotionVectorShader(bool skin, "
        "bool instance, bool morph)': gives a type Python has no way to "
        "take yet.")

  @staticmethod
  def getRhiOitCompositeShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiOitCompositeShader(QSSGRenderLayer::
    OITMethod method, bool multisample, bool use_buffers)': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiOitCompositeShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiOitCompositeShader(QSSGRenderLayer"
        "::OITMethod method, bool multisample, bool use_buffers)': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def getRhiProgressiveAAShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiProgressiveAAShader()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiProgressiveAAShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiProgressiveAAShader()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def getRhiReflectionprobePreFilterShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiReflectionprobePreFilterShader()': gives
    a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiReflectionprobePreFilterShader' "
        "has no cute function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiReflectionprobePreFilterShader()':"
        " gives a type Python has no way to take yet.")

  @staticmethod
  def getRhiSimpleQuadShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSimpleQuadShader(int viewCount,
    QSSGRenderLayer::TonemapMode tonemapMode)': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiSimpleQuadShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiSimpleQuadShader(int viewCount, "
        "QSSGRenderLayer::TonemapMode tonemapMode)': gives a type Python "
        "has no way to take yet.")

  @staticmethod
  def getRhiSkyBoxCubeShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyBoxCubeShader(QSSGRenderLayer::
    TonemapMode tonemapMode, bool isLinear, int viewCount)': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiSkyBoxCubeShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiSkyBoxCubeShader(QSSGRenderLayer::"
        "TonemapMode tonemapMode, bool isLinear, int viewCount)': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def getRhiSkyBoxShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyBoxShader(QSSGRenderLayer::
    TonemapMode tonemapMode, bool isRGBE, int viewCount)': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiSkyBoxShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiSkyBoxShader(QSSGRenderLayer::Tone"
        "mapMode tonemapMode, bool isRGBE, int viewCount)': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def getRhiSkyIblPreFilterNormalizeShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterNormalizeShader()': gives
    a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiSkyIblPreFilterNormalizeShader' "
        "has no cute function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterNormalizeShader()':"
        " gives a type Python has no way to take yet.")

  @staticmethod
  def getRhiSkyIblPreFilterShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterShader()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiSkyIblPreFilterShader' has no "
        "cute function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterShader()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def getRhiSsaoShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSsaoShader(int viewCount)': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiSsaoShader' has no cute function "
        "yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiSsaoShader(int viewCount)': gives "
        "a type Python has no way to take yet.")

  @staticmethod
  def getRhiSupersampleResolveShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSupersampleResolveShader(int
    viewCount)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiSupersampleResolveShader' has no "
        "cute function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiSupersampleResolveShader(int "
        "viewCount)': gives a type Python has no way to take yet.")

  @staticmethod
  def getRhiTemporalAAShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiTemporalAAShader()': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhiTemporalAAShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhiTemporalAAShader()': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def getRhienvironmentmapPreFilterShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhienvironmentmapPreFilterShader(bool
    isRGBE)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGBuiltInRhiShaderCache.getRhienvironmentmapPreFilterShader' "
        "has no cute function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGBuiltInRhiShaderCache::getRhienvironmentmapPreFilterShader(bool"
        " isRGBE)': gives a type Python has no way to take yet.")
