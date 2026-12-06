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
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QSSGShaderCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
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
  Python can call so far, 25 names in all: 'releaseCachedResources',
  'getRhiGridShader', 'getRhiSsaoShader', 'getRhiSkyBoxCubeShader',
  'getRhiSkyBoxShader', 'getRhiSupersampleResolveShader',
  'getRhiProgressiveAAShader', 'getRhiMotionVectorShader',
  'getRhiTemporalAAShader', 'getRhiSimpleQuadShader',
  'getRhiLightmapUVRasterizationShader', 'getRhiLightmapDilateShader',
  'getRhiDebugObjectShader', 'getRhiReflectionprobePreFilterShader',
  'getRhiSkyIblPreFilterShader', 'getRhiSkyIblPreFilterNormalizeShader',
  'getRhienvironmentmapPreFilterShader', 'getRhiEnvironmentmapShader',
  'getRhiClearMRTShader', 'getRhiOitCompositeShader',
  'getRhiCubeMapToAtlasShader', 'getRhiClearShadowMapShader',
  'getRhiClearImageShader', 'getRhiClearBufferShader', 'getBuiltinRhiShader'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QSSGBuiltInRhiShaderCache that Python can read are attributes, 1 in
  all: 'm_shaderCache'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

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
    attributes, 2 in all: 'shaderPipeline', 'viewCount'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGBuiltInRhiShaderCache::BuiltinShader::~BuiltinShader()': the
      destructor: Python removes its C++
      QSSGBuiltInRhiShaderCache::BuiltinShader by it, and has no other use
      for it.
    - Qt's 'writes the data member QSSGRhiShaderPipelinePtr
      QSSGBuiltInRhiShaderCache::BuiltinShader::shaderPipeline': a data
      member of a type Python has no way to hand over yet.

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
    shaderPipeline = Field()
    viewCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @shaderPipeline.GET
    def _getShaderPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
      """
      Reads Qt's data member 'QSSGRhiShaderPipelinePtr
      QSSGBuiltInRhiShaderCache::BuiltinShader::shaderPipeline'.
      """
      #  reads the data member QSSGRhiShaderPipelinePtr
      #      QSSGBuiltInRhiShaderCache::BuiltinShader::shaderPipeline
      address = self.uglySide.call(
          'ritual_get_25QSSGBuiltInRhiShaderCache13BuiltinShader14shaderPip'
          'eline',
      )
      from . import QSSGRhiShaderPipeline
      return QSSGRhiShaderPipeline._cuteShared(
          address,
          'QtQuick3DRuntimeRender',
          (
              'QSSGBuiltInRhiShaderCache_BuiltinShader__ssp_QSSGRhiShaderP'
              'ipeline'))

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

  @overload(int)
  def getRhiGridShader(
      self,
      viewCount: int,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiGridShader(int viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html#getRhiGridShader

    Parameters
    ----------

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
    #      QSSGBuiltInRhiShaderCache::getRhiGridShader(int viewCount)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache16getRhiGridShaderEi',
        viewCount,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(int)
  def getRhiSsaoShader(
      self,
      viewCount: int,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSsaoShader(int viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html#getRhiSsaoShader

    Parameters
    ----------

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
    #      QSSGBuiltInRhiShaderCache::getRhiSsaoShader(int viewCount)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache16getRhiSsaoShaderEi',
        viewCount,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(QSSGRenderLayer.TonemapMode, bool, int)
  def getRhiSkyBoxCubeShader(
      self,
      tonemapMode: QSSGRenderLayer.TonemapMode,
      isLinear: bool,
      viewCount: int,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyBoxCubeShader(QSSGRenderLayer::
    TonemapMode tonemapMode, bool isLinear, int viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

    tonemapMode : QSSGRenderLayer.TonemapMode
      Passed on as its number.

    isLinear : bool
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
    #      QSSGBuiltInRhiShaderCache::getRhiSkyBoxCubeShader(
    #      QSSGRenderLayer::TonemapMode tonemapMode, bool isLinear, int
    #      viewCount)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache22getRhiSkyBoxCubeShaderEN15QS'
        'SGRenderLayer11TonemapModeEbi',
        tonemapMode.value, isLinear, viewCount,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(QSSGRenderLayer.TonemapMode, bool, int)
  def getRhiSkyBoxShader(
      self,
      tonemapMode: QSSGRenderLayer.TonemapMode,
      isRGBE: bool,
      viewCount: int,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyBoxShader(QSSGRenderLayer::
    TonemapMode tonemapMode, bool isRGBE, int viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html#getRhiSkyBoxShader

    Parameters
    ----------

    tonemapMode : QSSGRenderLayer.TonemapMode
      Passed on as its number.

    isRGBE : bool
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
    #      QSSGBuiltInRhiShaderCache::getRhiSkyBoxShader(QSSGRenderLayer::
    #      TonemapMode tonemapMode, bool isRGBE, int viewCount)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache18getRhiSkyBoxShaderEN15QSSGRe'
        'nderLayer11TonemapModeEbi',
        tonemapMode.value, isRGBE, viewCount,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(int)
  def getRhiSupersampleResolveShader(
      self,
      viewCount: int,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSupersampleResolveShader(int
    viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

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
    #      QSSGBuiltInRhiShaderCache::getRhiSupersampleResolveShader(int
    #      viewCount)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache30getRhiSupersampleResolveShad'
        'erEi',
        viewCount,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiProgressiveAAShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiProgressiveAAShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiProgressiveAAShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache25getRhiProgressiveAAShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(bool, bool, bool)
  def getRhiMotionVectorShader(
      self,
      skin: bool,
      instance: bool,
      morph: bool,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiMotionVectorShader(bool skin, bool
    instance, bool morph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

    skin : bool
      Passed on as it is.

    instance : bool
      Passed on as it is.

    morph : bool
      Passed on as it is.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiMotionVectorShader(bool skin,
    #      bool instance, bool morph)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache24getRhiMotionVectorShaderEbbb',
        skin, instance, morph,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiTemporalAAShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiTemporalAAShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiTemporalAAShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache22getRhiTemporalAAShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(int)
  @overload(int, QSSGRenderLayer.TonemapMode)
  def getRhiSimpleQuadShader(
      self,
      viewCount: int,
      tonemapMode: QSSGRenderLayer.TonemapMode = (
          QSSGRenderLayer.TonemapMode.NULL),
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSimpleQuadShader(int viewCount,
    QSSGRenderLayer::TonemapMode tonemapMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

    viewCount : int
      Passed on as it is.

    tonemapMode : QSSGRenderLayer.TonemapMode
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderLayer.TonemapMode.NULL.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiSimpleQuadShader(int viewCount,
    #      QSSGRenderLayer::TonemapMode tonemapMode)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache22getRhiSimpleQuadShaderEiN15Q'
        'SSGRenderLayer11TonemapModeE',
        viewCount, tonemapMode.value,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(LightmapUVRasterizationShaderMode)
  def getRhiLightmapUVRasterizationShader(
      self,
      mode: LightmapUVRasterizationShaderMode,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiLightmapUVRasterizationShader(
    LightmapUVRasterizationShaderMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

    mode : LightmapUVRasterizationShaderMode
      Passed on as its number.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiLightmapUVRasterizationShader(
    #      LightmapUVRasterizationShaderMode mode)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache35getRhiLightmapUVRasterizatio'
        'nShaderENS_33LightmapUVRasterizationShaderModeE',
        mode.value,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiLightmapDilateShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiLightmapDilateShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiLightmapDilateShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache26getRhiLightmapDilateShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(int)
  def getRhiDebugObjectShader(
      self,
      viewCount: int,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiDebugObjectShader(int viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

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
    #      QSSGBuiltInRhiShaderCache::getRhiDebugObjectShader(int viewCount)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache23getRhiDebugObjectShaderEi',
        viewCount,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiReflectionprobePreFilterShader(
      self,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiReflectionprobePreFilterShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiReflectionprobePreFilterShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache36getRhiReflectionprobePreFilt'
        'erShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiSkyIblPreFilterShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache27getRhiSkyIblPreFilterShaderE'
        'v',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiSkyIblPreFilterNormalizeShader(
      self,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterNormalizeShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiSkyIblPreFilterNormalizeShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache36getRhiSkyIblPreFilterNormali'
        'zeShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(bool)
  def getRhienvironmentmapPreFilterShader(
      self,
      isRGBE: bool,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhienvironmentmapPreFilterShader(bool
    isRGBE)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

    isRGBE : bool
      Passed on as it is.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhienvironmentmapPreFilterShader(
    #      bool isRGBE)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache35getRhienvironmentmapPreFilte'
        'rShaderEb',
        isRGBE,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiEnvironmentmapShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiEnvironmentmapShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiEnvironmentmapShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache26getRhiEnvironmentmapShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiClearMRTShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearMRTShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiClearMRTShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache20getRhiClearMRTShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(QSSGRenderLayer.OITMethod, bool)
  @overload(QSSGRenderLayer.OITMethod, bool, bool)
  def getRhiOitCompositeShader(
      self,
      method: QSSGRenderLayer.OITMethod,
      multisample: bool,
      use_buffers: bool = False,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiOitCompositeShader(QSSGRenderLayer::
    OITMethod method, bool multisample, bool use_buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Parameters
    ----------

    method : QSSGRenderLayer.OITMethod
      Passed on as its number.

    multisample : bool
      Passed on as it is.

    use_buffers : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiOitCompositeShader(
    #      QSSGRenderLayer::OITMethod method, bool multisample, bool
    #      use_buffers)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache24getRhiOitCompositeShaderEN15'
        'QSSGRenderLayer9OITMethodEbb',
        method.value, multisample, use_buffers,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiCubeMapToAtlasShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiCubeMapToAtlasShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiCubeMapToAtlasShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache26getRhiCubeMapToAtlasShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiClearShadowMapShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearShadowMapShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiClearShadowMapShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache26getRhiClearShadowMapShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiClearImageShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearImageShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiClearImageShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache22getRhiClearImageShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  def getRhiClearBufferShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getRhiClearBufferShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getRhiClearBufferShader()
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache23getRhiClearBufferShaderEv',
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(QByteArray, BuiltinShader)
  @overload(QByteArray, BuiltinShader, int)
  @overload(QByteArray, BuiltinShader, int, QSSGRhiShaderPipeline.StageFlags)
  def getBuiltinRhiShader(
      self,
      name: QByteArray,
      storage: BuiltinShader,
      viewCount: int = 1,
      vertexStageFlags: QSSGRhiShaderPipeline.StageFlags = (
          QSSGRhiShaderPipeline.StageFlags.UsedWithoutIa),
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGBuiltInRhiShaderCache::getBuiltinRhiShader(const QByteArray &name,
    BuiltinShader &storage, int viewCount, QSSGRhiShaderPipeline::StageFlags
    vertexStageFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuiltinrhishadercache.html#getBuiltinRhiShader

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    storage : BuiltinShader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    viewCount : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    vertexStageFlags : QSSGRhiShaderPipeline.StageFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRhiShaderPipeline.StageFlags.UsedWithoutIa.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGBuiltInRhiShaderCache::getBuiltinRhiShader(const QByteArray
    #      &name, BuiltinShader &storage, int viewCount,
    #      QSSGRhiShaderPipeline::StageFlags vertexStageFlags)
    address = self.uglySide.call(
        'ritual_ZN25QSSGBuiltInRhiShaderCache19getBuiltinRhiShaderERK10QByt'
        'eArrayRNS_13BuiltinShaderEi6QFlagsIN21QSSGRhiShaderPipeline9StageF'
        'lagEE',
        self._valueOf(name), self._addressOf(storage), viewCount,
        vertexStageFlags.value,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGBuiltInRhiShaderCache__ssp_QSSGRhiShaderPipeline')
