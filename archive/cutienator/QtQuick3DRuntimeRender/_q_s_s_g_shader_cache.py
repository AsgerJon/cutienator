"""
QSSGShaderCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderCache to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QQsbCollection
from . import QSSGRhiShaderPipeline

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from ..QtGui import QRhi
  from ..QtQuick3DUtils import QQsbInMemoryCollection
  from ..QtShaderTools import QShaderBaker
  from . import QSSGBuiltInRhiShaderCache, QSSGRenderGraphObject
  from . import QSSGRhiContext, QSSGShaderFeatures
  from . import QSSGUserShaderAugmentation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QRhi = WAIT['QRhi']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QSSGShaderFeatures = WAIT['QSSGShaderFeatures']
  QSSGUserShaderAugmentation = WAIT['QSSGUserShaderAugmentation']
  QShaderBaker = WAIT['QShaderBaker']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGShaderCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderCache: a plain Python object standing in
  front of one C++ QSSGShaderCache.

  What exists
  -----------

  Every function of Qt's QSSGShaderCache that has a ritual and that Python
  can call so far, 14 names in all: 'loadBuiltinUncached',
  'addShaderPreprocessor', 'rhiContext', 'releaseCachedResources',
  'persistentShaderBakingCache', 'tryGetRhiShaderPipeline',
  'tryNewPipelineFromPersistentCache', 'newPipelineFromPregenerated',
  'compileForRhi', 'getBuiltInRhiShaders', 'resourceFolder',
  'shaderCollectionFile', 'particleShaderCollectionFile',
  'initBakerForPersistentUse'. None can be made from Python: one comes out of
  a function of another class that gives one back. The data members of Qt's
  QSSGShaderCache that Python can read are attributes, 6 in all:
  'm_rhiContext', 'm_insertStr', 'm_cacheKeyStr', 'm_initBaker',
  'm_persistentShaderStorageFileName', 'm_builtInShaders'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderCache::~QSSGShaderCache()': the destructor: Python never
    removes a C++ QSSGShaderCache.
  - Qt's 'writes the data member InitBakerFunc QSSGShaderCache::m_initBaker':
    a data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 18 functions Qt declares: 2 forbidden; 1 takes or gives a type
  that cannot be passed yet.

  What to expect
  --------------

  - The C++ QSSGShaderCache is created at the first use, not by
    'QSSGShaderCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGShaderCache.
  - Each name of Qt's QSSGShaderCache that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QSSGShaderCache, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ShaderType(CuteNum, scoped=True):
    """
    The enum 'QSSGShaderCache::ShaderType' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Vertex = Kee[int](0)
    Fragment = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def resourceFolder() -> QByteArray:
    """
    Calls Qt's 'QByteArray QSSGShaderCache::resourceFolder()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#resourceFolder

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGShaderCache::resourceFolder()
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN15QSSGShaderCache14resourceFolderEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def shaderCollectionFile() -> QByteArray:
    """
    Calls Qt's 'QByteArray QSSGShaderCache::shaderCollectionFile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#shaderCollectionFile

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGShaderCache::shaderCollectionFile()
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN15QSSGShaderCache20shaderCollectionFileEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def particleShaderCollectionFile() -> QByteArray:
    """
    Calls Qt's 'QByteArray QSSGShaderCache::particleShaderCollectionFile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#particleShaderCollectionFile

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGShaderCache::particleShaderCollectionFile()
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN15QSSGShaderCache28particleShaderCollectionFileEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QShaderBaker, QRhi)
  @overload(QShaderBaker, NoneType)
  @overload(NoneType, QRhi)
  @overload(NoneType, NoneType)
  def initBakerForPersistentUse(
      baker: Optional[QShaderBaker],
      rhi: Optional[QRhi],
  ) -> None:
    """
    Calls Qt's 'void QSSGShaderCache::initBakerForPersistentUse(QShaderBaker
    *baker, QRhi *rhi)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#initBakerForPersistentUse

    Parameters
    ----------

    baker : Optional[QShaderBaker]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGShaderCache::initBakerForPersistentUse(QShaderBaker *baker,
    #      QRhi *rhi)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN15QSSGShaderCache25initBakerForPersistentUseEP12QShaderBa'
        'kerP4QRhi',
        CuteMixin._addressOf(baker), CuteMixin._addressOf(rhi),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderCache, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rhiContext = Field()
  m_insertStr = Field()
  m_cacheKeyStr = Field()
  m_initBaker = Field()
  m_persistentShaderStorageFileName = Field()
  m_builtInShaders = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhiContext.GET
  def _getM_rhiContext(self) -> Optional[QSSGRhiContext]:
    """
    Reads Qt's data member 'QSSGRhiContext & QSSGShaderCache::m_rhiContext'.
    """
    #  reads the data member QSSGRhiContext & QSSGShaderCache::m_rhiContext
    address = self.uglySide.call(
        'ritual_get_15QSSGShaderCache12m_rhiContext',
    )
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteAt(address)

  @m_insertStr.GET
  def _getM_insertStr(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGShaderCache::m_insertStr' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderCache. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray QSSGShaderCache::m_insertStr
    address = self.uglySide.call('ritual_get_15QSSGShaderCache11m_insertStr')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_cacheKeyStr.GET
  def _getM_cacheKeyStr(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGShaderCache::m_cacheKeyStr' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderCache. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray QSSGShaderCache::m_cacheKeyStr
    address = self.uglySide.call(
        'ritual_get_15QSSGShaderCache13m_cacheKeyStr',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_initBaker.GET
  def _getM_initBaker(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSSGShaderCache::InitBakerFunc
    QSSGShaderCache::m_initBaker'.
    """
    #  reads the data member InitBakerFunc QSSGShaderCache::m_initBaker
    return self.uglySide.call('ritual_get_15QSSGShaderCache11m_initBaker')

  @m_persistentShaderStorageFileName.GET
  def _getM_persistentShaderStorageFileName(self) -> str:
    """
    Reads Qt's data member 'QString
    QSSGShaderCache::m_persistentShaderStorageFileName'.
    """
    #  reads the data member QString
    #      QSSGShaderCache::m_persistentShaderStorageFileName
    return self.uglySide.call(
        'ritual_get_15QSSGShaderCache33m_persistentShaderStorageFileName',
    )

  @m_builtInShaders.GET
  def _getM_builtInShaders(self) -> QSSGBuiltInRhiShaderCache:
    """
    Reads Qt's data member 'QSSGBuiltInRhiShaderCache
    QSSGShaderCache::m_builtInShaders' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGShaderCache.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSSGBuiltInRhiShaderCache
    #      QSSGShaderCache::m_builtInShaders
    address = self.uglySide.call(
        'ritual_get_15QSSGShaderCache16m_builtInShaders',
    )
    from . import QSSGBuiltInRhiShaderCache
    return QSSGBuiltInRhiShaderCache._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_insertStr.SET
  def _setM_insertStr(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGShaderCache::m_insertStr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_insertStr', value, QByteArray)
    #  writes the data member QByteArray QSSGShaderCache::m_insertStr
    self.uglySide.call(
        'ritual_set_15QSSGShaderCache11m_insertStr', self._valueOf(value),
    )

  @m_cacheKeyStr.SET
  def _setM_cacheKeyStr(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGShaderCache::m_cacheKeyStr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_cacheKeyStr', value, QByteArray)
    #  writes the data member QByteArray QSSGShaderCache::m_cacheKeyStr
    self.uglySide.call(
        'ritual_set_15QSSGShaderCache13m_cacheKeyStr', self._valueOf(value),
    )

  @m_persistentShaderStorageFileName.SET
  def _setM_persistentShaderStorageFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSSGShaderCache::m_persistentShaderStorageFileName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_persistentShaderStorageFileName', value, str)
    #  writes the data member QString
    #      QSSGShaderCache::m_persistentShaderStorageFileName
    self.uglySide.call(
        'ritual_set_15QSSGShaderCache33m_persistentShaderStorageFileName',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSSGShaderCache::QSSGShaderCache(QSSGRhiContext &ctx, const
    InitBakerFunc initBakeFn)': takes or gives a type that cannot be passed
    yet: void (*const)(QShaderBaker *, QRhi *).
    """
    raise NotImplementedError(
        "'QSSGShaderCache.__init__' has no cute function yet. Qt's "
        "'QSSGShaderCache::QSSGShaderCache(QSSGRhiContext &ctx, const "
        "InitBakerFunc initBakeFn)': takes or gives a type that cannot be "
        "passed yet: void (*const)(QShaderBaker *, QRhi *).")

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

  @overload(QByteArray, int, QSSGRhiShaderPipeline.StageFlags)
  def loadBuiltinUncached(
      self,
      inKey: QByteArray,
      viewCount: int,
      vertexStageFlags: QSSGRhiShaderPipeline.StageFlags,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGShaderCache::loadBuiltinUncached(const QByteArray &inKey, int
    viewCount, QSSGRhiShaderPipeline::StageFlags vertexStageFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#loadBuiltinUncached

    Parameters
    ----------

    inKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    viewCount : int
      Passed on as it is.

    vertexStageFlags : QSSGRhiShaderPipeline.StageFlags
      Passed on as its number.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr QSSGShaderCache::loadBuiltinUncached(const
    #      QByteArray &inKey, int viewCount,
    #      QSSGRhiShaderPipeline::StageFlags vertexStageFlags)
    address = self.uglySide.call(
        'ritual_ZN15QSSGShaderCache19loadBuiltinUncachedERK10QByteArrayi6QF'
        'lagsIN21QSSGRhiShaderPipeline9StageFlagEE',
        self._valueOf(inKey), viewCount, vertexStageFlags.value,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(
      QByteArray, QByteArray, ShaderType, QSSGShaderFeatures,
      QSSGUserShaderAugmentation, int,
  )
  def addShaderPreprocessor(
      self,
      str: QByteArray,
      inKey: QByteArray,
      shaderType: ShaderType,
      inFeatures: QSSGShaderFeatures,
      shaderAugmentation: QSSGUserShaderAugmentation,
      viewCount: int,
  ) -> None:
    """
    Calls Qt's 'void QSSGShaderCache::addShaderPreprocessor(QByteArray &str,
    const QByteArray &inKey, ShaderType shaderType, const QSSGShaderFeatures
    &inFeatures, const QSSGUserShaderAugmentation &shaderAugmentation, int
    viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#addShaderPreprocessor

    Parameters
    ----------

    str : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    shaderType : ShaderType
      Passed on as its number.

    inFeatures : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    shaderAugmentation : QSSGUserShaderAugmentation
      Passed on as a value: Qt reads the C++ QSSGUserShaderAugmentation,
      which stays Python's own.

    viewCount : int
      Passed on as it is.
    """
    #  void QSSGShaderCache::addShaderPreprocessor(QByteArray &str, const
    #      QByteArray &inKey, ShaderType shaderType, const QSSGShaderFeatures
    #      &inFeatures, const QSSGUserShaderAugmentation &shaderAugmentation,
    #      int viewCount)
    self.uglySide.call(
        'ritual_ZN15QSSGShaderCache21addShaderPreprocessorER10QByteArrayRKS'
        '0_NS_10ShaderTypeERK18QSSGShaderFeaturesRK26QSSGUserShaderAugmenta'
        'tioni',
        self._addressOf(str), self._valueOf(inKey), shaderType.value,
        self._valueOf(inFeatures), self._valueOf(shaderAugmentation),
        viewCount,
    )

  def rhiContext(self) -> Optional[QSSGRhiContext]:
    """
    Calls Qt's 'QSSGRhiContext &QSSGShaderCache::rhiContext()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgshadercache.html#rhiContext

    Returns
    -------

    Optional[QSSGRhiContext]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGRhiContext &QSSGShaderCache::rhiContext()
    address = self.uglySide.call('ritual_ZN15QSSGShaderCache10rhiContextEv')
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteAt(address)

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGShaderCache::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#releaseCachedResources
    """
    #  void QSSGShaderCache::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN15QSSGShaderCache22releaseCachedResourcesEv',
    )

  def persistentShaderBakingCache(self) -> Optional[QQsbInMemoryCollection]:
    """
    Calls Qt's 'QQsbInMemoryCollection
    &QSSGShaderCache::persistentShaderBakingCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#persistentShaderBakingCache

    Returns
    -------

    Optional[QQsbInMemoryCollection]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQsbInMemoryCollection &QSSGShaderCache::persistentShaderBakingCache()
    address = self.uglySide.call(
        'ritual_ZN15QSSGShaderCache27persistentShaderBakingCacheEv',
    )
    from ..QtQuick3DUtils import QQsbInMemoryCollection
    return QQsbInMemoryCollection._cuteAt(address)

  @overload(QByteArray, QSSGShaderFeatures)
  def tryGetRhiShaderPipeline(
      self,
      inKey: QByteArray,
      inFeatures: QSSGShaderFeatures,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGShaderCache::tryGetRhiShaderPipeline(const QByteArray &inKey, const
    QSSGShaderFeatures &inFeatures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#tryGetRhiShaderPipeline

    Parameters
    ----------

    inKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inFeatures : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGShaderCache::tryGetRhiShaderPipeline(const QByteArray &inKey,
    #      const QSSGShaderFeatures &inFeatures)
    address = self.uglySide.call(
        'ritual_ZN15QSSGShaderCache23tryGetRhiShaderPipelineERK10QByteArray'
        'RK18QSSGShaderFeatures',
        self._valueOf(inKey), self._valueOf(inFeatures),
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(QByteArray, QByteArray, QSSGShaderFeatures)
  @overload(
      QByteArray, QByteArray, QSSGShaderFeatures,
      QSSGRhiShaderPipeline.StageFlags,
  )
  def tryNewPipelineFromPersistentCache(
      self,
      qsbcKey: QByteArray,
      inKey: QByteArray,
      inFeatures: QSSGShaderFeatures,
      stageFlags: QSSGRhiShaderPipeline.StageFlags = (
          QSSGRhiShaderPipeline.StageFlags()),
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGShaderCache::tryNewPipelineFromPersistentCache(const QByteArray
    &qsbcKey, const QByteArray &inKey, const QSSGShaderFeatures &inFeatures,
    QSSGRhiShaderPipeline::StageFlags stageFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html

    Parameters
    ----------

    qsbcKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inFeatures : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    stageFlags : QSSGRhiShaderPipeline.StageFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRhiShaderPipeline.StageFlags().

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGShaderCache::tryNewPipelineFromPersistentCache(const
    #      QByteArray &qsbcKey, const QByteArray &inKey, const
    #      QSSGShaderFeatures &inFeatures, QSSGRhiShaderPipeline::StageFlags
    #      stageFlags)
    address = self.uglySide.call(
        'ritual_ZN15QSSGShaderCache33tryNewPipelineFromPersistentCacheERK10'
        'QByteArrayS2_RK18QSSGShaderFeatures6QFlagsIN21QSSGRhiShaderPipelin'
        'e9StageFlagEE',
        self._valueOf(qsbcKey), self._valueOf(inKey),
        self._valueOf(inFeatures), stageFlags.value,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(
      QByteArray, QSSGShaderFeatures, QQsbCollection.Entry,
      QSSGRenderGraphObject,
  )
  @overload(
      QByteArray, QSSGShaderFeatures, QQsbCollection.Entry,
      QSSGRenderGraphObject, QSSGRhiShaderPipeline.StageFlags,
  )
  def newPipelineFromPregenerated(
      self,
      inKey: QByteArray,
      inFeatures: QSSGShaderFeatures,
      entry: QQsbCollection.Entry,
      obj: QSSGRenderGraphObject,
      stageFlags: QSSGRhiShaderPipeline.StageFlags = (
          QSSGRhiShaderPipeline.StageFlags()),
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGShaderCache::newPipelineFromPregenerated(const QByteArray &inKey,
    const QSSGShaderFeatures &inFeatures, QQsbCollection::Entry entry, const
    QSSGRenderGraphObject &obj, QSSGRhiShaderPipeline::StageFlags
    stageFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#newPipelineFromPregenerated

    Parameters
    ----------

    inKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inFeatures : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    entry : QQsbCollection.Entry
      Passed on as a value: Qt reads the C++ QQsbCollection::Entry, which
      stays Python's own.

    obj : QSSGRenderGraphObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    stageFlags : QSSGRhiShaderPipeline.StageFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRhiShaderPipeline.StageFlags().

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGShaderCache::newPipelineFromPregenerated(const QByteArray
    #      &inKey, const QSSGShaderFeatures &inFeatures,
    #      QQsbCollection::Entry entry, const QSSGRenderGraphObject &obj,
    #      QSSGRhiShaderPipeline::StageFlags stageFlags)
    address = self.uglySide.call(
        'ritual_ZN15QSSGShaderCache27newPipelineFromPregeneratedERK10QByteA'
        'rrayRK18QSSGShaderFeaturesN14QQsbCollection5EntryERK21QSSGRenderGr'
        'aphObject6QFlagsIN21QSSGRhiShaderPipeline9StageFlagEE',
        self._valueOf(inKey), self._valueOf(inFeatures),
        self._valueOf(entry), self._addressOf(obj), stageFlags.value,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGShaderCache__ssp_QSSGRhiShaderPipeline')

  @overload(
      QByteArray, QByteArray, QByteArray, QSSGShaderFeatures,
      QSSGRhiShaderPipeline.StageFlags, QSSGUserShaderAugmentation, int,
      bool,
  )
  def compileForRhi(
      self,
      inKey: QByteArray,
      inVert: QByteArray,
      inFrag: QByteArray,
      inFeatures: QSSGShaderFeatures,
      stageFlags: QSSGRhiShaderPipeline.StageFlags,
      shaderAugmentation: QSSGUserShaderAugmentation,
      viewCount: int,
      perTargetCompilation: bool,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr QSSGShaderCache::compileForRhi(const
    QByteArray &inKey, const QByteArray &inVert, const QByteArray &inFrag,
    const QSSGShaderFeatures &inFeatures, QSSGRhiShaderPipeline::StageFlags
    stageFlags, const QSSGUserShaderAugmentation &shaderAugmentation, int
    viewCount, bool perTargetCompilation)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgshadercache.html#compileForRhi

    Parameters
    ----------

    inKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inVert : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inFrag : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inFeatures : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    stageFlags : QSSGRhiShaderPipeline.StageFlags
      Passed on as its number.

    shaderAugmentation : QSSGUserShaderAugmentation
      Passed on as a value: Qt reads the C++ QSSGUserShaderAugmentation,
      which stays Python's own.

    viewCount : int
      Passed on as it is.

    perTargetCompilation : bool
      Passed on as it is.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr QSSGShaderCache::compileForRhi(const
    #      QByteArray &inKey, const QByteArray &inVert, const QByteArray
    #      &inFrag, const QSSGShaderFeatures &inFeatures,
    #      QSSGRhiShaderPipeline::StageFlags stageFlags, const
    #      QSSGUserShaderAugmentation &shaderAugmentation, int viewCount,
    #      bool perTargetCompilation)
    address = self.uglySide.call(
        'ritual_ZN15QSSGShaderCache13compileForRhiERK10QByteArrayS2_S2_RK18'
        'QSSGShaderFeatures6QFlagsIN21QSSGRhiShaderPipeline9StageFlagEERK26'
        'QSSGUserShaderAugmentationib',
        self._valueOf(inKey), self._valueOf(inVert), self._valueOf(inFrag),
        self._valueOf(inFeatures), stageFlags.value,
        self._valueOf(shaderAugmentation), viewCount, perTargetCompilation,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGShaderCache__ssp_QSSGRhiShaderPipeline')

  def getBuiltInRhiShaders(self) -> Optional[QSSGBuiltInRhiShaderCache]:
    """
    Calls Qt's 'QSSGBuiltInRhiShaderCache
    &QSSGShaderCache::getBuiltInRhiShaders()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadercache.html#getBuiltInRhiShaders

    Returns
    -------

    Optional[QSSGBuiltInRhiShaderCache]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGBuiltInRhiShaderCache &QSSGShaderCache::getBuiltInRhiShaders()
    address = self.uglySide.call(
        'ritual_ZN15QSSGShaderCache20getBuiltInRhiShadersEv',
    )
    from . import QSSGBuiltInRhiShaderCache
    return QSSGBuiltInRhiShaderCache._cuteAt(address)
