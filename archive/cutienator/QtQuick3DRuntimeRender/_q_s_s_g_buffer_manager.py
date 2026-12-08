"""
QSSGBufferManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGBufferManager to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from ..QtGui import QRhiTexture
from ..QtQuick3DUtils import QSSGMesh

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QMutex
  from ..QtGui import QRhiResourceUpdateBatch
  from ..QtQuick3DUtils import QSSGBounds3, QSSGMeshBVH
  from ..QtQuick3DUtils import QSSGRenderTextureFormat
  from . import QSSGLoadedTexture, QSSGMeshProcessingOptions
  from . import QSSGRenderContextInterface, QSSGRenderExtension
  from . import QSSGRenderGeometry, QSSGRenderImage, QSSGRenderImageTexture
  from . import QSSGRenderLayer, QSSGRenderMesh, QSSGRenderModel
  from . import QSSGRenderPath, QSSGRenderResourceLoader
  from . import QSSGRenderTextureData, QSSGRenderUserPass
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGLoadedTexture = WAIT['QSSGLoadedTexture']
  QSSGMeshProcessingOptions = WAIT['QSSGMeshProcessingOptions']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderExtension = WAIT['QSSGRenderExtension']
  QSSGRenderGeometry = WAIT['QSSGRenderGeometry']
  QSSGRenderImage = WAIT['QSSGRenderImage']
  QSSGRenderImageTexture = WAIT['QSSGRenderImageTexture']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']
  QSSGRenderMesh = WAIT['QSSGRenderMesh']
  QSSGRenderModel = WAIT['QSSGRenderModel']
  QSSGRenderPath = WAIT['QSSGRenderPath']
  QSSGRenderResourceLoader = WAIT['QSSGRenderResourceLoader']
  QSSGRenderTextureData = WAIT['QSSGRenderTextureData']
  QSSGRenderTextureFormat = WAIT['QSSGRenderTextureFormat']
  QSSGRenderUserPass = WAIT['QSSGRenderUserPass']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGBufferManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGBufferManager: a plain Python object standing in
  front of one C++ QSSGBufferManager.

  What exists
  -----------

  Every function of Qt's QSSGBufferManager that has a ritual and that Python
  can call so far, 42 names in all: 'setRenderContextInterface',
  'releaseCachedResources', 'releaseResourcesForLayer', 'loadRenderImage',
  'loadTextureData', 'loadLightmap', 'loadSkinmap', 'getMeshForPicking',
  'getModelBounds', 'loadMesh', 'loadLightmapMesh',
  'cleanupUnreferencedBuffers', 'resetUsageCounters', 'releaseGeometry',
  'releaseTextureData', 'releaseExtensionResult', 'releaseUserRenderPass',
  'commitBufferResourceUpdates', 'processResourceLoader', 'loadMeshBVH',
  'loadMeshData', 'registerExtensionResult', 'toRhiFormat',
  'registerMeshData', 'unregisterMeshData', 'runtimeMeshSourceName',
  'primitivePath', 'meshUpdateMutex', 'increaseMemoryStat',
  'decreaseMemoryStat', 'setLightmapSource', 'setCurrentlyLightmapBaking',
  'clear', 'meshBufferUpdateBatch', 'loadPrimitive', 'setRhiTexture',
  'loadRenderMesh', 'createRenderMesh', 'createEnvironmentMap',
  'releaseMesh', 'releaseImage', 'validateLightmap'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGBufferManager that Python can read are attributes, 10 in all:
  'm_contextInterface', 'meshBufferUpdates', 'frameCleanupIndex',
  'frameResetIndex', 'currentLayer', 'stats', 'lightmapSource',
  'lightmapFileValid', 'lightmapSourceDirty', 'currentlyLightmapBaking'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGBufferManager::~QSSGBufferManager()': the destructor: Python
    never removes a C++ QSSGBufferManager.
  - Qt's 'const QHash<ImageCacheKey, ImageData>
    &QSSGBufferManager::getImageMap() const': gives
    'QHash<QSSGBufferManager::ImageCacheKey, QSSGBufferManager::ImageData>',
    which has no cute class yet.
  - Qt's 'const QHash<CustomImageCacheKey, ImageData>
    &QSSGBufferManager::getCustomTextureMap() const': gives
    'QHash<QSSGBufferManager::CustomImageCacheKey,
    QSSGBufferManager::ImageData>', which has no cute class yet.
  - Qt's 'const QHash<QSGTexture *, ImageData>
    &QSSGBufferManager::getSGImageMap() const': gives 'QHash<QSGTexture *,
    QSSGBufferManager::ImageData>', which has no cute class yet.
  - Qt's 'const QHash<std::pair<QSSGRenderPath, QString>, MeshData>
    &QSSGBufferManager::getMeshMap() const': gives
    'QHash<std::pair<QSSGRenderPath, QString>, QSSGBufferManager::MeshData>',
    which has no cute class yet.
  - Qt's 'const QHash<std::pair<QSSGRenderGeometry *, QString>, MeshData>
    &QSSGBufferManager::getCustomMeshMap() const': gives
    'QHash<std::pair<QSSGRenderGeometry *, QString>,
    QSSGBufferManager::MeshData>', which has no cute class yet.
  - Qt's 'void QSSGBufferManager::registerUserRenderPassManager(const
    QSSGUserRenderPassManagerPtr &userPassManager)': names
    'QSSGUserRenderPassManagerPtr', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 59 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGBufferManager is created at the first use, not by
    'QSSGBufferManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGBufferManager.
  - Each name of Qt's QSSGBufferManager that has no cute function yet,
    'getCustomMeshMap', 'getCustomTextureMap', 'getImageMap', 'getMeshMap',
    'getSGImageMap', 'registerUserRenderPassManager', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  - Qt's QSSGBufferManager has static functions beside functions of the
    object at 'loadMeshData'. Through an object, as in C++, a call only a
    static function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QSSGBufferManager, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class CreateRhiTextureFlag(CuteFlags):
    """
    The flags enum 'QSSGBufferManager::CreateRhiTextureFlag' of Qt, with the
    3 names Qt gives in it. Qt names the type of its combinations
    'QSSGBufferManager::CreateRhiTextureFlags'.
    """

    ScanForTransparency = 0x1
    CubeMap = 0x2
    Texture3D = 0x4

  CreateRhiTextureFlags = CreateRhiTextureFlag

  class LoadRenderImageFlag(CuteFlags):
    """
    The flags enum 'QSSGBufferManager::LoadRenderImageFlag' of Qt, with the 1
    names Qt gives in it. Qt names the type of its combinations
    'QSSGBufferManager::LoadRenderImageFlags'.
    """

    LoadWithFlippedY = 0x1

  LoadRenderImageFlags = LoadRenderImageFlag

  class MipMode(CuteNum):
    """
    The enum 'QSSGBufferManager::MipMode' of Qt, with the 4 names Qt gives in
    it.
    """

    MipModeFollowRenderImage = Kee[int](0)
    MipModeEnable = Kee[int](1)
    MipModeDisable = Kee[int](2)
    MipModeBsdf = Kee[int](3)

  #  The classes Qt writes inside QSSGBufferManager, each a class in here as
  #  in C++.

  class CustomImageCacheKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGBufferManager::CustomImageCacheKey: a plain
    Python object standing in front of one C++
    QSSGBufferManager::CustomImageCacheKey.

    C++ hands a QSSGBufferManager::CustomImageCacheKey around as a copy, so
    every C++ QSSGBufferManager::CustomImageCacheKey behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGBufferManager::CustomImageCacheKey yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGBufferManager::CustomImageCacheKey that Python can read are
    attributes, 2 in all: 'data', 'pixelSize'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGBufferManager::CustomImageCacheKey::~CustomImageCacheKey()':
      the destructor: Python removes its C++
      QSSGBufferManager::CustomImageCacheKey by it, and has no other use for
      it.
    - Qt's 'reads the data member MipMode
      QSSGBufferManager::CustomImageCacheKey::mipMode': gives the enum
      'QSSGBufferManager::MipMode', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QSSGBufferManager::CustomImageCacheKey is created at the first
      use, not by 'QSSGBufferManager::CustomImageCacheKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGBufferManager::CustomImageCacheKey back gives a
      copy the ritual made for Python, in a new cute
      QSSGBufferManager::CustomImageCacheKey.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGBufferManager::CustomImageCacheKey'

    #  Qt's '~QSSGBufferManager::CustomImageCacheKey()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSSGBufferManager::CustomImageCacheKey behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QSSGBufferManager19CustomImageCacheKeyD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGBufferManager::CustomImageCacheKey, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    data = Field()
    pixelSize = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @data.GET
    def _getData(self) -> Optional[QSSGRenderTextureData]:
      """
      Reads Qt's data member 'QSSGRenderTextureData *
      QSSGBufferManager::CustomImageCacheKey::data'.
      """
      #  reads the data member QSSGRenderTextureData *
      #      QSSGBufferManager::CustomImageCacheKey::data
      address = self.uglySide.call(
          'ritual_get_17QSSGBufferManager19CustomImageCacheKey4data',
      )
      from . import QSSGRenderTextureData
      return QSSGRenderTextureData._cuteAt(address)

    @pixelSize.GET
    def _getPixelSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSSGBufferManager::CustomImageCacheKey::pixelSize' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGBufferManager::CustomImageCacheKey. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSize
      #      QSSGBufferManager::CustomImageCacheKey::pixelSize
      address = self.uglySide.call(
          'ritual_get_17QSSGBufferManager19CustomImageCacheKey9pixelSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @data.SET
    def _setData(self, value: QSSGRenderTextureData) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureData *
      QSSGBufferManager::CustomImageCacheKey::data'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderTextureData
      if not isinstance(value, (QSSGRenderTextureData, NoneType)):
        raise TypeException('data', value, QSSGRenderTextureData, NoneType)
      #  writes the data member QSSGRenderTextureData *
      #      QSSGBufferManager::CustomImageCacheKey::data
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager19CustomImageCacheKey4data',
          self._addressOf(value),
      )

    @pixelSize.SET
    def _setPixelSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSSGBufferManager::CustomImageCacheKey::pixelSize'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('pixelSize', value, QSize)
      #  writes the data member QSize
      #      QSSGBufferManager::CustomImageCacheKey::pixelSize
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager19CustomImageCacheKey9pixelSize',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CustomImageCacheKey:
      """
      Gives a new QSSGBufferManager::CustomImageCacheKey made by Qt's copy
      constructor: a C++ QSSGBufferManager::CustomImageCacheKey of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGBufferManager.CustomImageCacheKey(self)

    def __deepcopy__(self, memo: dict) -> CustomImageCacheKey:
      """As '__copy__': C++ copies a QSSGBufferManager::CustomImageCacheKey whole."""
      return QSSGBufferManager.CustomImageCacheKey(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::CustomImageCacheKey::CustomImageCacheKey()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-customimagecachekey.html
      """
      #  QSSGBufferManager::CustomImageCacheKey::CustomImageCacheKey()
      self._noteCreation(
          QSSGBufferManager.CustomImageCacheKey, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager19CustomImageCacheKeyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGBufferManager.CustomImageCacheKey) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::CustomImageCacheKey::CustomImageCacheKey(const
      QSSGBufferManager::CustomImageCacheKey &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-customimagecachekey.html

      Parameters
      ----------

      other : QSSGBufferManager.CustomImageCacheKey
        Passed on as a value: Qt reads the C++
        QSSGBufferManager::CustomImageCacheKey, which stays Python's own.
      """
      #  QSSGBufferManager::CustomImageCacheKey::CustomImageCacheKey(const
      #      QSSGBufferManager::CustomImageCacheKey &other)
      self._noteCreation(
          QSSGBufferManager.CustomImageCacheKey, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager19CustomImageCacheKeyC1ERKS0_',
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

  class ImageCacheKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGBufferManager::ImageCacheKey: a plain Python
    object standing in front of one C++ QSSGBufferManager::ImageCacheKey.

    C++ hands a QSSGBufferManager::ImageCacheKey around as a copy, so every
    C++ QSSGBufferManager::ImageCacheKey behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGBufferManager::ImageCacheKey yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGBufferManager::ImageCacheKey that Python can read are attributes, 4
    in all: 'path', 'mipMode', 'type', 'key'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGBufferManager::ImageCacheKey::~ImageCacheKey()': the
      destructor: Python removes its C++ QSSGBufferManager::ImageCacheKey by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGBufferManager::ImageCacheKey is created at the first use,
      not by 'QSSGBufferManager::ImageCacheKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGBufferManager::ImageCacheKey back gives a copy
      the ritual made for Python, in a new cute
      QSSGBufferManager::ImageCacheKey.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGBufferManager::ImageCacheKey'

    #  Qt's '~QSSGBufferManager::ImageCacheKey()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGBufferManager::ImageCacheKey
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QSSGBufferManager13ImageCacheKeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGBufferManager::ImageCacheKey, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    path = Field()
    mipMode = Field()
    type = Field()
    key = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.GET
    def _getPath(self) -> QSSGRenderPath:
      """
      Reads Qt's data member 'QSSGRenderPath
      QSSGBufferManager::ImageCacheKey::path' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSSGBufferManager::ImageCacheKey. It keeps this object alive while it
      is held.
      """
      #  reads the data member QSSGRenderPath
      #      QSSGBufferManager::ImageCacheKey::path
      address = self.uglySide.call(
          'ritual_get_17QSSGBufferManager13ImageCacheKey4path',
      )
      from . import QSSGRenderPath
      return QSSGRenderPath._cuteInside(address, self)

    @mipMode.GET
    def _getMipMode(self) -> int:
      """
      Reads Qt's data member 'int QSSGBufferManager::ImageCacheKey::mipMode'.
      """
      #  reads the data member int QSSGBufferManager::ImageCacheKey::mipMode
      return self.uglySide.call(
          'ritual_get_17QSSGBufferManager13ImageCacheKey7mipMode',
      )

    @type.GET
    def _getType(self) -> int:
      """
      Reads Qt's data member 'int QSSGBufferManager::ImageCacheKey::type'.
      """
      #  reads the data member int QSSGBufferManager::ImageCacheKey::type
      return self.uglySide.call(
          'ritual_get_17QSSGBufferManager13ImageCacheKey4type',
      )

    @key.GET
    def _getKey(self) -> str:
      """
      Reads Qt's data member 'QString QSSGBufferManager::ImageCacheKey::key'.
      """
      #  reads the data member QString QSSGBufferManager::ImageCacheKey::key
      return self.uglySide.call(
          'ritual_get_17QSSGBufferManager13ImageCacheKey3key',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.SET
    def _setPath(self, value: QSSGRenderPath) -> None:
      """
      Writes Qt's data member 'QSSGRenderPath
      QSSGBufferManager::ImageCacheKey::path'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSSGRenderPath
      if not isinstance(value, QSSGRenderPath):
        raise TypeException('path', value, QSSGRenderPath)
      #  writes the data member QSSGRenderPath
      #      QSSGBufferManager::ImageCacheKey::path
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager13ImageCacheKey4path',
          self._valueOf(value),
      )

    @mipMode.SET
    def _setMipMode(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGBufferManager::ImageCacheKey::mipMode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('mipMode', value, int)
      #  writes the data member int QSSGBufferManager::ImageCacheKey::mipMode
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager13ImageCacheKey7mipMode', value,
      )

    @type.SET
    def _setType(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSSGBufferManager::ImageCacheKey::type'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('type', value, int)
      #  writes the data member int QSSGBufferManager::ImageCacheKey::type
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager13ImageCacheKey4type', value,
      )

    @key.SET
    def _setKey(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QSSGBufferManager::ImageCacheKey::key'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('key', value, str)
      #  writes the data member QString QSSGBufferManager::ImageCacheKey::key
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager13ImageCacheKey3key', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ImageCacheKey:
      """
      Gives a new QSSGBufferManager::ImageCacheKey made by Qt's copy
      constructor: a C++ QSSGBufferManager::ImageCacheKey of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGBufferManager.ImageCacheKey(self)

    def __deepcopy__(self, memo: dict) -> ImageCacheKey:
      """As '__copy__': C++ copies a QSSGBufferManager::ImageCacheKey whole."""
      return QSSGBufferManager.ImageCacheKey(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::ImageCacheKey::ImageCacheKey()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-imagecachekey.html
      """
      #  QSSGBufferManager::ImageCacheKey::ImageCacheKey()
      self._noteCreation(
          QSSGBufferManager.ImageCacheKey, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager13ImageCacheKeyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGBufferManager.ImageCacheKey) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::ImageCacheKey::ImageCacheKey(const
      QSSGBufferManager::ImageCacheKey &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-imagecachekey.html

      Parameters
      ----------

      other : QSSGBufferManager.ImageCacheKey
        Passed on as a value: Qt reads the C++
        QSSGBufferManager::ImageCacheKey, which stays Python's own.
      """
      #  QSSGBufferManager::ImageCacheKey::ImageCacheKey(const
      #      QSSGBufferManager::ImageCacheKey &other)
      self._noteCreation(
          QSSGBufferManager.ImageCacheKey, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager13ImageCacheKeyC1ERKS0_',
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

  class ImageData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGBufferManager::ImageData: a plain Python object
    standing in front of one C++ QSSGBufferManager::ImageData.

    C++ hands a QSSGBufferManager::ImageData around as a copy, so every C++
    QSSGBufferManager::ImageData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGBufferManager::ImageData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGBufferManager::ImageData that Python can read are attributes, 3 in
    all: 'renderImageTexture', 'usageCounts', 'version'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGBufferManager::ImageData::~ImageData()': the destructor:
      Python removes its C++ QSSGBufferManager::ImageData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGBufferManager::ImageData is created at the first use, not
      by 'QSSGBufferManager::ImageData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGBufferManager::ImageData back gives a copy the
      ritual made for Python, in a new cute QSSGBufferManager::ImageData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGBufferManager::ImageData'

    #  Qt's '~QSSGBufferManager::ImageData()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGBufferManager::ImageData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QSSGBufferManager9ImageDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGBufferManager::ImageData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    renderImageTexture = Field()
    usageCounts = Field()
    version = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @renderImageTexture.GET
    def _getRenderImageTexture(self) -> QSSGRenderImageTexture:
      """
      Reads Qt's data member 'QSSGRenderImageTexture
      QSSGBufferManager::ImageData::renderImageTexture' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGBufferManager::ImageData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QSSGRenderImageTexture
      #      QSSGBufferManager::ImageData::renderImageTexture
      address = self.uglySide.call(
          'ritual_get_17QSSGBufferManager9ImageData18renderImageTexture',
      )
      from . import QSSGRenderImageTexture
      return QSSGRenderImageTexture._cuteInside(address, self)

    @usageCounts.GET
    def _getUsageCounts(self) -> QHash[QSSGRenderLayer, 'quint32']:
      """
      Reads Qt's data member 'QHash<QSSGRenderLayer *, uint32_t>
      QSSGBufferManager::ImageData::usageCounts' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGBufferManager::ImageData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QHash<QSSGRenderLayer *, uint32_t>
      #      QSSGBufferManager::ImageData::usageCounts
      address = self.uglySide.call(
          'ritual_get_17QSSGBufferManager9ImageData11usageCounts',
      )
      from . import QSSGRenderLayer
      return QHash[QSSGRenderLayer, 'quint32']._cuteInside(address, self)

    @version.GET
    def _getVersion(self) -> int:
      """
      Reads Qt's data member 'uint32_t
      QSSGBufferManager::ImageData::version'.
      """
      #  reads the data member uint32_t QSSGBufferManager::ImageData::version
      return self.uglySide.call(
          'ritual_get_17QSSGBufferManager9ImageData7version',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @renderImageTexture.SET
    def _setRenderImageTexture(self, value: QSSGRenderImageTexture) -> None:
      """
      Writes Qt's data member 'QSSGRenderImageTexture
      QSSGBufferManager::ImageData::renderImageTexture'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderImageTexture
      if not isinstance(value, QSSGRenderImageTexture):
        raise TypeException(
            'renderImageTexture', value, QSSGRenderImageTexture)
      #  writes the data member QSSGRenderImageTexture
      #      QSSGBufferManager::ImageData::renderImageTexture
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager9ImageData18renderImageTexture',
          self._valueOf(value),
      )

    @usageCounts.SET
    def _setUsageCounts(
        self,
        value: QHash[QSSGRenderLayer, 'quint32'],
    ) -> None:
      """
      Writes Qt's data member 'QHash<QSSGRenderLayer *, uint32_t>
      QSSGBufferManager::ImageData::usageCounts'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderLayer
      if isinstance(value, (list, tuple)):
        value = QHash[QSSGRenderLayer, 'quint32'](value)
      if not isinstance(value, QHash[QSSGRenderLayer, 'quint32']):
        raise TypeException(
            'usageCounts', value, QHash[QSSGRenderLayer, 'quint32'])
      #  writes the data member QHash<QSSGRenderLayer *, uint32_t>
      #      QSSGBufferManager::ImageData::usageCounts
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager9ImageData11usageCounts',
          self._valueOf(value),
      )

    @version.SET
    def _setVersion(self, value: int) -> None:
      """
      Writes Qt's data member 'uint32_t
      QSSGBufferManager::ImageData::version'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('version', value, int)
      #  writes the data member uint32_t
      #      QSSGBufferManager::ImageData::version
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager9ImageData7version', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ImageData:
      """
      Gives a new QSSGBufferManager::ImageData made by Qt's copy constructor:
      a C++ QSSGBufferManager::ImageData of its own, which Python owns,
      holding what this one holds.
      """
      return QSSGBufferManager.ImageData(self)

    def __deepcopy__(self, memo: dict) -> ImageData:
      """As '__copy__': C++ copies a QSSGBufferManager::ImageData whole."""
      return QSSGBufferManager.ImageData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::ImageData::ImageData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-imagedata.html#ImageData
      """
      #  QSSGBufferManager::ImageData::ImageData()
      self._noteCreation(
          QSSGBufferManager.ImageData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager9ImageDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGBufferManager.ImageData) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::ImageData::ImageData(const
      QSSGBufferManager::ImageData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-imagedata.html#ImageData

      Parameters
      ----------

      other : QSSGBufferManager.ImageData
        Passed on as a value: Qt reads the C++ QSSGBufferManager::ImageData,
        which stays Python's own.
      """
      #  QSSGBufferManager::ImageData::ImageData(const
      #      QSSGBufferManager::ImageData &other)
      self._noteCreation(
          QSSGBufferManager.ImageData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager9ImageDataC1ERKS0_',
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

  class MemoryStats(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGBufferManager::MemoryStats: a plain Python
    object standing in front of one C++ QSSGBufferManager::MemoryStats.

    C++ hands a QSSGBufferManager::MemoryStats around as a copy, so every C++
    QSSGBufferManager::MemoryStats behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGBufferManager::MemoryStats yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGBufferManager::MemoryStats that Python can read are attributes, 2 in
    all: 'meshDataSize', 'imageDataSize'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGBufferManager::MemoryStats::~MemoryStats()': the destructor:
      Python removes its C++ QSSGBufferManager::MemoryStats by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGBufferManager::MemoryStats is created at the first use, not
      by 'QSSGBufferManager::MemoryStats(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGBufferManager::MemoryStats back gives a copy
      the ritual made for Python, in a new cute
      QSSGBufferManager::MemoryStats.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGBufferManager::MemoryStats'

    #  Qt's '~QSSGBufferManager::MemoryStats()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGBufferManager::MemoryStats behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QSSGBufferManager11MemoryStatsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGBufferManager::MemoryStats, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    meshDataSize = Field()
    imageDataSize = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @meshDataSize.GET
    def _getMeshDataSize(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSSGBufferManager::MemoryStats::meshDataSize'.
      """
      #  reads the data member quint64
      #      QSSGBufferManager::MemoryStats::meshDataSize
      return self.uglySide.call(
          'ritual_get_17QSSGBufferManager11MemoryStats12meshDataSize',
      )

    @imageDataSize.GET
    def _getImageDataSize(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSSGBufferManager::MemoryStats::imageDataSize'.
      """
      #  reads the data member quint64
      #      QSSGBufferManager::MemoryStats::imageDataSize
      return self.uglySide.call(
          'ritual_get_17QSSGBufferManager11MemoryStats13imageDataSize',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @meshDataSize.SET
    def _setMeshDataSize(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSSGBufferManager::MemoryStats::meshDataSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('meshDataSize', value, int)
      #  writes the data member quint64
      #      QSSGBufferManager::MemoryStats::meshDataSize
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager11MemoryStats12meshDataSize', value,
      )

    @imageDataSize.SET
    def _setImageDataSize(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSSGBufferManager::MemoryStats::imageDataSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('imageDataSize', value, int)
      #  writes the data member quint64
      #      QSSGBufferManager::MemoryStats::imageDataSize
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager11MemoryStats13imageDataSize',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MemoryStats:
      """
      Gives a new QSSGBufferManager::MemoryStats made by Qt's copy
      constructor: a C++ QSSGBufferManager::MemoryStats of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGBufferManager.MemoryStats(self)

    def __deepcopy__(self, memo: dict) -> MemoryStats:
      """As '__copy__': C++ copies a QSSGBufferManager::MemoryStats whole."""
      return QSSGBufferManager.MemoryStats(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::MemoryStats::MemoryStats()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-memorystats.html#MemoryStats
      """
      #  QSSGBufferManager::MemoryStats::MemoryStats()
      self._noteCreation(
          QSSGBufferManager.MemoryStats, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager11MemoryStatsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGBufferManager.MemoryStats) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::MemoryStats::MemoryStats(const
      QSSGBufferManager::MemoryStats &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-memorystats.html#MemoryStats

      Parameters
      ----------

      other : QSSGBufferManager.MemoryStats
        Passed on as a value: Qt reads the C++
        QSSGBufferManager::MemoryStats, which stays Python's own.
      """
      #  QSSGBufferManager::MemoryStats::MemoryStats(const
      #      QSSGBufferManager::MemoryStats &other)
      self._noteCreation(
          QSSGBufferManager.MemoryStats, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager11MemoryStatsC1ERKS0_',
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

  class MeshData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGBufferManager::MeshData: a plain Python object
    standing in front of one C++ QSSGBufferManager::MeshData.

    C++ hands a QSSGBufferManager::MeshData around as a copy, so every C++
    QSSGBufferManager::MeshData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGBufferManager::MeshData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGBufferManager::MeshData that Python can read are attributes, 4 in
    all: 'mesh', 'usageCounts', 'generationId', 'options'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGBufferManager::MeshData::~MeshData()': the destructor: Python
      removes its C++ QSSGBufferManager::MeshData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGBufferManager::MeshData is created at the first use, not by
      'QSSGBufferManager::MeshData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGBufferManager::MeshData back gives a copy the
      ritual made for Python, in a new cute QSSGBufferManager::MeshData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGBufferManager::MeshData'

    #  Qt's '~QSSGBufferManager::MeshData()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGBufferManager::MeshData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QSSGBufferManager8MeshDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGBufferManager::MeshData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    mesh = Field()
    usageCounts = Field()
    generationId = Field()
    options = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mesh.GET
    def _getMesh(self) -> Optional[QSSGRenderMesh]:
      """
      Reads Qt's data member 'QSSGRenderMesh *
      QSSGBufferManager::MeshData::mesh'.
      """
      #  reads the data member QSSGRenderMesh *
      #      QSSGBufferManager::MeshData::mesh
      address = self.uglySide.call(
          'ritual_get_17QSSGBufferManager8MeshData4mesh',
      )
      from . import QSSGRenderMesh
      return QSSGRenderMesh._cuteAt(address)

    @usageCounts.GET
    def _getUsageCounts(self) -> QHash[QSSGRenderLayer, 'quint32']:
      """
      Reads Qt's data member 'QHash<QSSGRenderLayer *, uint32_t>
      QSSGBufferManager::MeshData::usageCounts' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGBufferManager::MeshData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QHash<QSSGRenderLayer *, uint32_t>
      #      QSSGBufferManager::MeshData::usageCounts
      address = self.uglySide.call(
          'ritual_get_17QSSGBufferManager8MeshData11usageCounts',
      )
      from . import QSSGRenderLayer
      return QHash[QSSGRenderLayer, 'quint32']._cuteInside(address, self)

    @generationId.GET
    def _getGenerationId(self) -> int:
      """
      Reads Qt's data member 'uint32_t
      QSSGBufferManager::MeshData::generationId'.
      """
      #  reads the data member uint32_t
      #      QSSGBufferManager::MeshData::generationId
      return self.uglySide.call(
          'ritual_get_17QSSGBufferManager8MeshData12generationId',
      )

    @options.GET
    def _getOptions(self) -> QSSGMeshProcessingOptions:
      """
      Reads Qt's data member 'QSSGMeshProcessingOptions
      QSSGBufferManager::MeshData::options' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSSGBufferManager::MeshData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QSSGMeshProcessingOptions
      #      QSSGBufferManager::MeshData::options
      address = self.uglySide.call(
          'ritual_get_17QSSGBufferManager8MeshData7options',
      )
      from . import QSSGMeshProcessingOptions
      return QSSGMeshProcessingOptions._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mesh.SET
    def _setMesh(self, value: QSSGRenderMesh) -> None:
      """
      Writes Qt's data member 'QSSGRenderMesh *
      QSSGBufferManager::MeshData::mesh'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QSSGRenderMesh
      if not isinstance(value, (QSSGRenderMesh, NoneType)):
        raise TypeException('mesh', value, QSSGRenderMesh, NoneType)
      #  writes the data member QSSGRenderMesh *
      #      QSSGBufferManager::MeshData::mesh
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager8MeshData4mesh',
          self._addressOf(value),
      )

    @usageCounts.SET
    def _setUsageCounts(
        self,
        value: QHash[QSSGRenderLayer, 'quint32'],
    ) -> None:
      """
      Writes Qt's data member 'QHash<QSSGRenderLayer *, uint32_t>
      QSSGBufferManager::MeshData::usageCounts'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSSGRenderLayer
      if isinstance(value, (list, tuple)):
        value = QHash[QSSGRenderLayer, 'quint32'](value)
      if not isinstance(value, QHash[QSSGRenderLayer, 'quint32']):
        raise TypeException(
            'usageCounts', value, QHash[QSSGRenderLayer, 'quint32'])
      #  writes the data member QHash<QSSGRenderLayer *, uint32_t>
      #      QSSGBufferManager::MeshData::usageCounts
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager8MeshData11usageCounts',
          self._valueOf(value),
      )

    @generationId.SET
    def _setGenerationId(self, value: int) -> None:
      """
      Writes Qt's data member 'uint32_t
      QSSGBufferManager::MeshData::generationId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('generationId', value, int)
      #  writes the data member uint32_t
      #      QSSGBufferManager::MeshData::generationId
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager8MeshData12generationId', value,
      )

    @options.SET
    def _setOptions(self, value: QSSGMeshProcessingOptions) -> None:
      """
      Writes Qt's data member 'QSSGMeshProcessingOptions
      QSSGBufferManager::MeshData::options'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSSGMeshProcessingOptions
      if not isinstance(value, QSSGMeshProcessingOptions):
        raise TypeException('options', value, QSSGMeshProcessingOptions)
      #  writes the data member QSSGMeshProcessingOptions
      #      QSSGBufferManager::MeshData::options
      self.uglySide.call(
          'ritual_set_17QSSGBufferManager8MeshData7options',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MeshData:
      """
      Gives a new QSSGBufferManager::MeshData made by Qt's copy constructor:
      a C++ QSSGBufferManager::MeshData of its own, which Python owns,
      holding what this one holds.
      """
      return QSSGBufferManager.MeshData(self)

    def __deepcopy__(self, memo: dict) -> MeshData:
      """As '__copy__': C++ copies a QSSGBufferManager::MeshData whole."""
      return QSSGBufferManager.MeshData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::MeshData::MeshData()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-meshdata.html#MeshData
      """
      #  QSSGBufferManager::MeshData::MeshData()
      self._noteCreation(
          QSSGBufferManager.MeshData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager8MeshDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGBufferManager.MeshData) -> None:
      """
      Notes what was given, for Qt's
      'QSSGBufferManager::MeshData::MeshData(const
      QSSGBufferManager::MeshData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgbuffermanager-meshdata.html#MeshData

      Parameters
      ----------

      other : QSSGBufferManager.MeshData
        Passed on as a value: Qt reads the C++ QSSGBufferManager::MeshData,
        which stays Python's own.
      """
      #  QSSGBufferManager::MeshData::MeshData(const
      #      QSSGBufferManager::MeshData &other)
      self._noteCreation(
          QSSGBufferManager.MeshData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN17QSSGBufferManager8MeshDataC1ERKS0_',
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

  @staticmethod
  @overload(QSSGRenderPath)
  def loadMeshBVH(inSourcePath: QSSGRenderPath) -> Optional[QSSGMeshBVH]:
    """
    Calls Qt's 'std::unique_ptr<QSSGMeshBVH>
    QSSGBufferManager::loadMeshBVH(const QSSGRenderPath &inSourcePath)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbuffermanager.html#loadMeshBVH

    Parameters
    ----------

    inSourcePath : QSSGRenderPath
      Passed on as a value: Qt reads the C++ QSSGRenderPath, which stays
      Python's own.

    Returns
    -------

    Optional[QSSGMeshBVH]
      The object Qt gave out of its std::unique_ptr<QSSGMeshBVH>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QSSGMeshBVH> QSSGBufferManager::loadMeshBVH(const
    #      QSSGRenderPath &inSourcePath)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager11loadMeshBVHERK14QSSGRenderPath',
        CuteMixin._valueOf(inSourcePath),
    )
    from ..QtQuick3DUtils import QSSGMeshBVH
    return QSSGMeshBVH._cuteTaken(address)

  @staticmethod
  @overload(QSSGRenderGeometry)
  @overload(NoneType)
  def loadMeshBVH(
      geometry: Optional[QSSGRenderGeometry],
  ) -> Optional[QSSGMeshBVH]:
    """
    Calls Qt's 'std::unique_ptr<QSSGMeshBVH>
    QSSGBufferManager::loadMeshBVH(QSSGRenderGeometry *geometry)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbuffermanager.html#loadMeshBVH

    Parameters
    ----------

    geometry : Optional[QSSGRenderGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGMeshBVH]
      The object Qt gave out of its std::unique_ptr<QSSGMeshBVH>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QSSGMeshBVH>
    #      QSSGBufferManager::loadMeshBVH(QSSGRenderGeometry *geometry)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager11loadMeshBVHEP18QSSGRenderGeometry',
        CuteMixin._addressOf(geometry),
    )
    from ..QtQuick3DUtils import QSSGMeshBVH
    return QSSGMeshBVH._cuteTaken(address)

  @staticmethod
  @overload(WAIT['QSSGMesh.Mesh'])
  def loadMeshBVH(mesh: QSSGMesh.Mesh) -> Optional[QSSGMeshBVH]:
    """
    Calls Qt's 'std::unique_ptr<QSSGMeshBVH>
    QSSGBufferManager::loadMeshBVH(const QSSGMesh::Mesh &mesh)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbuffermanager.html#loadMeshBVH

    Parameters
    ----------

    mesh : QSSGMesh.Mesh
      Passed on as a value: Qt reads the C++ QSSGMesh::Mesh, which stays
      Python's own.

    Returns
    -------

    Optional[QSSGMeshBVH]
      The object Qt gave out of its std::unique_ptr<QSSGMeshBVH>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QSSGMeshBVH> QSSGBufferManager::loadMeshBVH(const
    #      QSSGMesh::Mesh &mesh)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager11loadMeshBVHERKN8QSSGMesh4MeshE',
        CuteMixin._valueOf(mesh),
    )
    from ..QtQuick3DUtils import QSSGMeshBVH
    return QSSGMeshBVH._cuteTaken(address)

  @staticmethod
  @overload(QSSGRenderPath)
  def loadMeshData(inSourcePath: QSSGRenderPath) -> QSSGMesh.Mesh:
    """
    Calls Qt's 'QSSGMesh::Mesh QSSGBufferManager::loadMeshData(const
    QSSGRenderPath &inSourcePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#loadMeshData

    Parameters
    ----------

    inSourcePath : QSSGRenderPath
      Passed on as a value: Qt reads the C++ QSSGRenderPath, which stays
      Python's own.

    Returns
    -------

    QSSGMesh.Mesh
      A new cute QSSGMesh::Mesh around the copy Qt gave back. Python owns it.
    """
    #  QSSGMesh::Mesh QSSGBufferManager::loadMeshData(const QSSGRenderPath
    #      &inSourcePath)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager12loadMeshDataERK14QSSGRenderPath',
        CuteMixin._valueOf(inSourcePath),
    )
    return QSSGMesh.Mesh._cuteOwning(address)

  @overload(QSSGRenderGeometry)
  @overload(NoneType)
  def loadMeshData(
      self,
      geometry: Optional[QSSGRenderGeometry],
  ) -> QSSGMesh.Mesh:
    """
    Calls Qt's 'QSSGMesh::Mesh QSSGBufferManager::loadMeshData(const
    QSSGRenderGeometry *geometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#loadMeshData

    Parameters
    ----------

    geometry : Optional[QSSGRenderGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGMesh.Mesh
      A new cute QSSGMesh::Mesh around the copy Qt gave back. Python owns it.
    """
    #  QSSGMesh::Mesh QSSGBufferManager::loadMeshData(const
    #      QSSGRenderGeometry *geometry)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager12loadMeshDataEPK18QSSGRenderGeometry',
        self._addressOf(geometry),
    )
    return QSSGMesh.Mesh._cuteOwning(address)

  @overload(QSSGRenderPath)
  def loadMeshData(self, *args: object, **kwargs: object) -> QSSGMesh.Mesh:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QSSGBufferManager.loadMeshData(...)', which calls Qt's 'static
    QSSGMesh::Mesh QSSGBufferManager::loadMeshData(const QSSGRenderPath
    &inSourcePath)'.
    """
    return QSSGBufferManager.loadMeshData(*args, **kwargs)

  @staticmethod
  @overload(QSSGRenderTextureFormat)
  def toRhiFormat(format: QSSGRenderTextureFormat) -> QRhiTexture.Format:
    """
    Calls Qt's 'QRhiTexture::Format QSSGBufferManager::toRhiFormat(const
    QSSGRenderTextureFormat format)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbuffermanager.html#toRhiFormat

    Parameters
    ----------

    format : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.

    Returns
    -------

    QRhiTexture.Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiTexture.Format(number)' gives.
    """
    #  QRhiTexture::Format QSSGBufferManager::toRhiFormat(const
    #      QSSGRenderTextureFormat format)
    return QRhiTexture.Format(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager11toRhiFormatE23QSSGRenderTextureForma'
        't',
        CuteMixin._valueOf(format),
    ))

  @staticmethod
  @overload(str, QList[WAIT['QSSGMesh.Mesh']])
  def registerMeshData(assetId: str, meshData: QList[QSSGMesh.Mesh]) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::registerMeshData(const QString
    &assetId, const QVector<QSSGMesh::Mesh> &meshData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#registerMeshData

    Parameters
    ----------

    assetId : str
      Passed on as it is: a QString is made of it for the call.

    meshData : QList[QSSGMesh.Mesh]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSSGBufferManager::registerMeshData(const QString &assetId, const
    #      QVector<QSSGMesh::Mesh> &meshData)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager16registerMeshDataERK7QStringRK5QListI'
        'N8QSSGMesh4MeshEE',
        assetId, CuteMixin._valueOf(meshData),
    )

  @staticmethod
  @overload(str)
  def unregisterMeshData(assetId: str) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::unregisterMeshData(const QString
    &assetId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#unregisterMeshData

    Parameters
    ----------

    assetId : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSSGBufferManager::unregisterMeshData(const QString &assetId)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager18unregisterMeshDataERK7QString',
        assetId,
    )

  @staticmethod
  @overload(str, int)
  def runtimeMeshSourceName(assetId: str, meshId: int) -> str:
    """
    Calls Qt's 'QString QSSGBufferManager::runtimeMeshSourceName(const
    QString &assetId, qsizetype meshId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#runtimeMeshSourceName

    Parameters
    ----------

    assetId : str
      Passed on as it is: a QString is made of it for the call.

    meshId : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSSGBufferManager::runtimeMeshSourceName(const QString
    #      &assetId, qsizetype meshId)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager21runtimeMeshSourceNameERK7QStringx',
        assetId, meshId,
    )

  @staticmethod
  @overload(str)
  def primitivePath(primitive: str) -> str:
    """
    Calls Qt's 'QString QSSGBufferManager::primitivePath(const QString
    &primitive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#primitivePath

    Parameters
    ----------

    primitive : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSSGBufferManager::primitivePath(const QString &primitive)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager13primitivePathERK7QString',
        primitive,
    )

  @staticmethod
  @overload(str)
  def loadPrimitive(inRelativePath: str) -> QSSGMesh.Mesh:
    """
    Calls Qt's 'QSSGMesh::Mesh QSSGBufferManager::loadPrimitive(const QString
    &inRelativePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#loadPrimitive

    Parameters
    ----------

    inRelativePath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QSSGMesh.Mesh
      A new cute QSSGMesh::Mesh around the copy Qt gave back. Python owns it.
    """
    #  QSSGMesh::Mesh QSSGBufferManager::loadPrimitive(const QString
    #      &inRelativePath)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGBufferManager13loadPrimitiveERK7QString',
        inRelativePath,
    )
    return QSSGMesh.Mesh._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGBufferManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGBufferManager, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_contextInterface = Field()
  meshBufferUpdates = Field()
  frameCleanupIndex = Field()
  frameResetIndex = Field()
  currentLayer = Field()
  stats = Field()
  lightmapSource = Field()
  lightmapFileValid = Field()
  lightmapSourceDirty = Field()
  currentlyLightmapBaking = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_contextInterface.GET
  def _getM_contextInterface(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'QSSGRenderContextInterface *
    QSSGBufferManager::m_contextInterface'.
    """
    #  reads the data member QSSGRenderContextInterface *
    #      QSSGBufferManager::m_contextInterface
    address = self.uglySide.call(
        'ritual_get_17QSSGBufferManager18m_contextInterface',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  @meshBufferUpdates.GET
  def _getMeshBufferUpdates(self) -> Optional[QRhiResourceUpdateBatch]:
    """
    Reads Qt's data member 'QRhiResourceUpdateBatch *
    QSSGBufferManager::meshBufferUpdates'.
    """
    #  reads the data member QRhiResourceUpdateBatch *
    #      QSSGBufferManager::meshBufferUpdates
    address = self.uglySide.call(
        'ritual_get_17QSSGBufferManager17meshBufferUpdates',
    )
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  @frameCleanupIndex.GET
  def _getFrameCleanupIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGBufferManager::frameCleanupIndex'.
    """
    #  reads the data member quint32 QSSGBufferManager::frameCleanupIndex
    return self.uglySide.call(
        'ritual_get_17QSSGBufferManager17frameCleanupIndex',
    )

  @frameResetIndex.GET
  def _getFrameResetIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGBufferManager::frameResetIndex'.
    """
    #  reads the data member quint32 QSSGBufferManager::frameResetIndex
    return self.uglySide.call(
        'ritual_get_17QSSGBufferManager15frameResetIndex',
    )

  @currentLayer.GET
  def _getCurrentLayer(self) -> Optional[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QSSGRenderLayer *
    QSSGBufferManager::currentLayer'.
    """
    #  reads the data member QSSGRenderLayer *
    #      QSSGBufferManager::currentLayer
    address = self.uglySide.call(
        'ritual_get_17QSSGBufferManager12currentLayer',
    )
    from . import QSSGRenderLayer
    return QSSGRenderLayer._cuteAt(address)

  @stats.GET
  def _getStats(self) -> MemoryStats:
    """
    Reads Qt's data member 'QSSGBufferManager::MemoryStats
    QSSGBufferManager::stats' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGBufferManager. It
    keeps this object alive while it is held.
    """
    #  reads the data member MemoryStats QSSGBufferManager::stats
    address = self.uglySide.call('ritual_get_17QSSGBufferManager5stats')
    return QSSGBufferManager.MemoryStats._cuteInside(address, self)

  @lightmapSource.GET
  def _getLightmapSource(self) -> str:
    """
    Reads Qt's data member 'QString QSSGBufferManager::lightmapSource'.
    """
    #  reads the data member QString QSSGBufferManager::lightmapSource
    return self.uglySide.call(
        'ritual_get_17QSSGBufferManager14lightmapSource',
    )

  @lightmapFileValid.GET
  def _getLightmapFileValid(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGBufferManager::lightmapFileValid'.
    """
    #  reads the data member bool QSSGBufferManager::lightmapFileValid
    return self.uglySide.call(
        'ritual_get_17QSSGBufferManager17lightmapFileValid',
    )

  @lightmapSourceDirty.GET
  def _getLightmapSourceDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGBufferManager::lightmapSourceDirty'.
    """
    #  reads the data member bool QSSGBufferManager::lightmapSourceDirty
    return self.uglySide.call(
        'ritual_get_17QSSGBufferManager19lightmapSourceDirty',
    )

  @currentlyLightmapBaking.GET
  def _getCurrentlyLightmapBaking(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGBufferManager::currentlyLightmapBaking'.
    """
    #  reads the data member bool QSSGBufferManager::currentlyLightmapBaking
    return self.uglySide.call(
        'ritual_get_17QSSGBufferManager23currentlyLightmapBaking',
    )

  @overload(QSSGRenderModel, str)
  def getMeshForPicking(
      self,
      model: QSSGRenderModel,
      lightmap: str,
  ) -> Optional[QSSGRenderMesh]:
    """
    Calls Qt's 'QSSGRenderMesh *QSSGBufferManager::getMeshForPicking(const
    QSSGRenderModel &model, const QString &lightmap) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#getMeshForPicking

    Parameters
    ----------

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    lightmap : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSSGRenderMesh]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderMesh *QSSGBufferManager::getMeshForPicking(const
    #      QSSGRenderModel &model, const QString &lightmap) const
    address = self.uglySide.call(
        'ritual_ZNK17QSSGBufferManager17getMeshForPickingERK15QSSGRenderMod'
        'elRK7QString',
        self._addressOf(model), lightmap,
    )
    from . import QSSGRenderMesh
    return QSSGRenderMesh._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_contextInterface.SET
  def _setM_contextInterface(
      self,
      value: QSSGRenderContextInterface,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderContextInterface *
    QSSGBufferManager::m_contextInterface'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderContextInterface
    if not isinstance(value, (QSSGRenderContextInterface, NoneType)):
      raise TypeException(
          'm_contextInterface', value, QSSGRenderContextInterface, NoneType)
    #  writes the data member QSSGRenderContextInterface *
    #      QSSGBufferManager::m_contextInterface
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager18m_contextInterface',
        self._addressOf(value),
    )

  @meshBufferUpdates.SET
  def _setMeshBufferUpdates(self, value: QRhiResourceUpdateBatch) -> None:
    """
    Writes Qt's data member 'QRhiResourceUpdateBatch *
    QSSGBufferManager::meshBufferUpdates'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiResourceUpdateBatch
    if not isinstance(value, (QRhiResourceUpdateBatch, NoneType)):
      raise TypeException(
          'meshBufferUpdates', value, QRhiResourceUpdateBatch, NoneType)
    #  writes the data member QRhiResourceUpdateBatch *
    #      QSSGBufferManager::meshBufferUpdates
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager17meshBufferUpdates',
        self._addressOf(value),
    )

  @frameCleanupIndex.SET
  def _setFrameCleanupIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGBufferManager::frameCleanupIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameCleanupIndex', value, int)
    #  writes the data member quint32 QSSGBufferManager::frameCleanupIndex
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager17frameCleanupIndex', value,
    )

  @frameResetIndex.SET
  def _setFrameResetIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGBufferManager::frameResetIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameResetIndex', value, int)
    #  writes the data member quint32 QSSGBufferManager::frameResetIndex
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager15frameResetIndex', value,
    )

  @currentLayer.SET
  def _setCurrentLayer(self, value: QSSGRenderLayer) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer *
    QSSGBufferManager::currentLayer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderLayer
    if not isinstance(value, (QSSGRenderLayer, NoneType)):
      raise TypeException('currentLayer', value, QSSGRenderLayer, NoneType)
    #  writes the data member QSSGRenderLayer *
    #      QSSGBufferManager::currentLayer
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager12currentLayer',
        self._addressOf(value),
    )

  @stats.SET
  def _setStats(self, value: MemoryStats) -> None:
    """
    Writes Qt's data member 'QSSGBufferManager::MemoryStats
    QSSGBufferManager::stats'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSSGBufferManager.MemoryStats):
      raise TypeException('stats', value, QSSGBufferManager.MemoryStats)
    #  writes the data member MemoryStats QSSGBufferManager::stats
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager5stats', self._valueOf(value),
    )

  @lightmapSource.SET
  def _setLightmapSource(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGBufferManager::lightmapSource'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('lightmapSource', value, str)
    #  writes the data member QString QSSGBufferManager::lightmapSource
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager14lightmapSource', value,
    )

  @lightmapFileValid.SET
  def _setLightmapFileValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGBufferManager::lightmapFileValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lightmapFileValid', value, bool)
    #  writes the data member bool QSSGBufferManager::lightmapFileValid
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager17lightmapFileValid', value,
    )

  @lightmapSourceDirty.SET
  def _setLightmapSourceDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGBufferManager::lightmapSourceDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lightmapSourceDirty', value, bool)
    #  writes the data member bool QSSGBufferManager::lightmapSourceDirty
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager19lightmapSourceDirty', value,
    )

  @currentlyLightmapBaking.SET
  def _setCurrentlyLightmapBaking(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGBufferManager::currentlyLightmapBaking'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('currentlyLightmapBaking', value, bool)
    #  writes the data member bool QSSGBufferManager::currentlyLightmapBaking
    self.uglySide.call(
        'ritual_set_17QSSGBufferManager23currentlyLightmapBaking', value,
    )

  @overload(QSSGRenderContextInterface)
  @overload(NoneType)
  def setRenderContextInterface(
      self,
      ctx: Optional[QSSGRenderContextInterface],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGBufferManager::setRenderContextInterface(QSSGRenderContextInterface
    *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#setRenderContextInterface

    Parameters
    ----------

    ctx : Optional[QSSGRenderContextInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::setRenderContextInterface(
    #      QSSGRenderContextInterface *ctx)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager25setRenderContextInterfaceEP26QSSGRen'
        'derContextInterface',
        self._addressOf(ctx),
    )

  @overload(str)
  def setLightmapSource(self, source: str) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::setLightmapSource(const QString
    &source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#setLightmapSource

    Parameters
    ----------

    source : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSSGBufferManager::setLightmapSource(const QString &source)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager17setLightmapSourceERK7QString', source,
    )

  @overload(bool)
  def setCurrentlyLightmapBaking(self, value: bool) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::setCurrentlyLightmapBaking(bool
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#setCurrentlyLightmapBaking

    Parameters
    ----------

    value : bool
      Passed on as it is.
    """
    #  void QSSGBufferManager::setCurrentlyLightmapBaking(bool value)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager26setCurrentlyLightmapBakingEb', value,
    )

  @overload(
      QSSGRenderImageTexture, QSSGLoadedTexture, MipMode,
      CreateRhiTextureFlags, str,
  )
  @overload(
      QSSGRenderImageTexture, NoneType, MipMode, CreateRhiTextureFlags, str,
  )
  def setRhiTexture(
      self,
      texture: QSSGRenderImageTexture,
      inTexture: Optional[QSSGLoadedTexture],
      inMipMode: MipMode,
      inFlags: CreateRhiTextureFlags,
      debugObjectName: str,
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QSSGBufferManager::setRhiTexture(QSSGRenderImageTexture
    &texture, const QSSGLoadedTexture *inTexture, MipMode inMipMode,
    CreateRhiTextureFlags inFlags, const QString &debugObjectName, bool
    *wasTextureCreated)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#setRhiTexture

    Parameters
    ----------

    texture : QSSGRenderImageTexture
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inTexture : Optional[QSSGLoadedTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inMipMode : MipMode
      Passed on as its number.

    inFlags : CreateRhiTextureFlags
      Passed on as its number.

    debugObjectName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'wasTextureCreated'.
    """
    #  bool QSSGBufferManager::setRhiTexture(QSSGRenderImageTexture &texture,
    #      const QSSGLoadedTexture *inTexture, MipMode inMipMode,
    #      CreateRhiTextureFlags inFlags, const QString &debugObjectName,
    #      bool *wasTextureCreated)
    wasTextureCreated = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager13setRhiTextureER22QSSGRenderImageText'
        'urePK17QSSGLoadedTextureNS_7MipModeE6QFlagsINS_20CreateRhiTextureF'
        'lagEERK7QStringPb',
        self._addressOf(texture), self._addressOf(inTexture),
        inMipMode.value, inFlags.value, debugObjectName,
        ctypes.addressof(wasTextureCreated),
    )
    return given, wasTextureCreated.value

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
    Notes what was given, for Qt's 'QSSGBufferManager::QSSGBufferManager()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#QSSGBufferManager
    """
    #  QSSGBufferManager::QSSGBufferManager()
    self._noteCreation(QSSGBufferManager, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17QSSGBufferManagerC1Ev',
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
    Calls Qt's 'void QSSGBufferManager::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#releaseCachedResources
    """
    #  void QSSGBufferManager::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager22releaseCachedResourcesEv',
    )

  @overload(QSSGRenderLayer)
  @overload(NoneType)
  def releaseResourcesForLayer(
      self,
      layer: Optional[QSSGRenderLayer],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGBufferManager::releaseResourcesForLayer(QSSGRenderLayer *layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#releaseResourcesForLayer

    Parameters
    ----------

    layer : Optional[QSSGRenderLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::releaseResourcesForLayer(QSSGRenderLayer
    #      *layer)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager24releaseResourcesForLayerEP15QSSGRend'
        'erLayer',
        self._addressOf(layer),
    )

  @overload(QSSGRenderImage)
  @overload(NoneType)
  @overload(QSSGRenderImage, MipMode)
  @overload(NoneType, MipMode)
  @overload(QSSGRenderImage, MipMode, LoadRenderImageFlags)
  @overload(NoneType, MipMode, LoadRenderImageFlags)
  def loadRenderImage(
      self,
      image: Optional[QSSGRenderImage],
      inMipMode: MipMode = MipMode.MipModeFollowRenderImage,
      flags: LoadRenderImageFlags = LoadRenderImageFlags.LoadWithFlippedY,
  ) -> QSSGRenderImageTexture:
    """
    Calls Qt's 'QSSGRenderImageTexture
    QSSGBufferManager::loadRenderImage(const QSSGRenderImage *image, MipMode
    inMipMode, LoadRenderImageFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#loadRenderImage

    Parameters
    ----------

    image : Optional[QSSGRenderImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inMipMode : MipMode
      Passed on as its number. May be left out, as in Qt: it is then
      MipMode.MipModeFollowRenderImage.

    flags : LoadRenderImageFlags
      Passed on as its number. May be left out, as in Qt: it is then
      LoadRenderImageFlags.LoadWithFlippedY.

    Returns
    -------

    QSSGRenderImageTexture
      A new cute QSSGRenderImageTexture around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderImageTexture QSSGBufferManager::loadRenderImage(const
    #      QSSGRenderImage *image, MipMode inMipMode, LoadRenderImageFlags
    #      flags)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager15loadRenderImageEPK15QSSGRenderImageN'
        'S_7MipModeE6QFlagsINS_19LoadRenderImageFlagEE',
        self._addressOf(image), inMipMode.value, flags.value,
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteOwning(address)

  @overload(QSSGRenderTextureData, MipMode)
  @overload(NoneType, MipMode)
  def loadTextureData(
      self,
      data: Optional[QSSGRenderTextureData],
      inMipMode: MipMode,
  ) -> QSSGRenderImageTexture:
    """
    Calls Qt's 'QSSGRenderImageTexture
    QSSGBufferManager::loadTextureData(QSSGRenderTextureData *data, MipMode
    inMipMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#loadTextureData

    Parameters
    ----------

    data : Optional[QSSGRenderTextureData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inMipMode : MipMode
      Passed on as its number.

    Returns
    -------

    QSSGRenderImageTexture
      A new cute QSSGRenderImageTexture around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderImageTexture
    #      QSSGBufferManager::loadTextureData(QSSGRenderTextureData *data,
    #      MipMode inMipMode)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager15loadTextureDataEP21QSSGRenderTexture'
        'DataNS_7MipModeE',
        self._addressOf(data), inMipMode.value,
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteOwning(address)

  @overload(QSSGRenderModel)
  def loadLightmap(self, model: QSSGRenderModel) -> QSSGRenderImageTexture:
    """
    Calls Qt's 'QSSGRenderImageTexture QSSGBufferManager::loadLightmap(const
    QSSGRenderModel &model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#loadLightmap

    Parameters
    ----------

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGRenderImageTexture
      A new cute QSSGRenderImageTexture around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderImageTexture QSSGBufferManager::loadLightmap(const
    #      QSSGRenderModel &model)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager12loadLightmapERK15QSSGRenderModel',
        self._addressOf(model),
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteOwning(address)

  @overload(QSSGRenderTextureData)
  @overload(NoneType)
  def loadSkinmap(
      self,
      skin: Optional[QSSGRenderTextureData],
  ) -> QSSGRenderImageTexture:
    """
    Calls Qt's 'QSSGRenderImageTexture
    QSSGBufferManager::loadSkinmap(QSSGRenderTextureData *skin)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbuffermanager.html#loadSkinmap

    Parameters
    ----------

    skin : Optional[QSSGRenderTextureData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGRenderImageTexture
      A new cute QSSGRenderImageTexture around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderImageTexture
    #      QSSGBufferManager::loadSkinmap(QSSGRenderTextureData *skin)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager11loadSkinmapEP21QSSGRenderTextureData',
        self._addressOf(skin),
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteOwning(address)

  @overload(QSSGRenderModel)
  @overload(NoneType)
  def getModelBounds(self, model: Optional[QSSGRenderModel]) -> QSSGBounds3:
    """
    Calls Qt's 'QSSGBounds3 QSSGBufferManager::getModelBounds(const
    QSSGRenderModel *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#getModelBounds

    Parameters
    ----------

    model : Optional[QSSGRenderModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGBounds3
      A new cute QSSGBounds3 around the copy Qt gave back. Python owns it.
    """
    #  QSSGBounds3 QSSGBufferManager::getModelBounds(const QSSGRenderModel
    #      *model)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager14getModelBoundsEPK15QSSGRenderModel',
        self._addressOf(model),
    )
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteOwning(address)

  @overload(QSSGRenderModel)
  def loadMesh(self, model: QSSGRenderModel) -> Optional[QSSGRenderMesh]:
    """
    Calls Qt's 'QSSGRenderMesh *QSSGBufferManager::loadMesh(const
    QSSGRenderModel &model)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbuffermanager.html#loadMesh

    Parameters
    ----------

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGRenderMesh]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderMesh *QSSGBufferManager::loadMesh(const QSSGRenderModel
    #      &model)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager8loadMeshERK15QSSGRenderModel',
        self._addressOf(model),
    )
    from . import QSSGRenderMesh
    return QSSGRenderMesh._cuteAt(address)

  @overload(QSSGRenderModel)
  def loadLightmapMesh(self, model: QSSGRenderModel) -> QSSGMesh.Mesh:
    """
    Calls Qt's 'QSSGMesh::Mesh QSSGBufferManager::loadLightmapMesh(const
    QSSGRenderModel &model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#loadLightmapMesh

    Parameters
    ----------

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGMesh.Mesh
      A new cute QSSGMesh::Mesh around the copy Qt gave back. Python owns it.
    """
    #  QSSGMesh::Mesh QSSGBufferManager::loadLightmapMesh(const
    #      QSSGRenderModel &model)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager16loadLightmapMeshERK15QSSGRenderModel',
        self._addressOf(model),
    )
    return QSSGMesh.Mesh._cuteOwning(address)

  @overload(int, QSSGRenderLayer)
  @overload(int, NoneType)
  def cleanupUnreferencedBuffers(
      self,
      frameId: int,
      layer: Optional[QSSGRenderLayer],
  ) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::cleanupUnreferencedBuffers(quint32
    frameId, QSSGRenderLayer *layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#cleanupUnreferencedBuffers

    Parameters
    ----------

    frameId : int
      Passed on as it is.

    layer : Optional[QSSGRenderLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::cleanupUnreferencedBuffers(quint32 frameId,
    #      QSSGRenderLayer *layer)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager26cleanupUnreferencedBuffersEjP15QSSGR'
        'enderLayer',
        frameId, self._addressOf(layer),
    )

  @overload(int, QSSGRenderLayer)
  @overload(int, NoneType)
  def resetUsageCounters(
      self,
      frameId: int,
      layer: Optional[QSSGRenderLayer],
  ) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::resetUsageCounters(quint32 frameId,
    QSSGRenderLayer *layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#resetUsageCounters

    Parameters
    ----------

    frameId : int
      Passed on as it is.

    layer : Optional[QSSGRenderLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::resetUsageCounters(quint32 frameId,
    #      QSSGRenderLayer *layer)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager18resetUsageCountersEjP15QSSGRenderLay'
        'er',
        frameId, self._addressOf(layer),
    )

  @overload(QSSGRenderGeometry)
  @overload(NoneType)
  @overload(QSSGRenderGeometry, str)
  @overload(NoneType, str)
  def releaseGeometry(
      self,
      geometry: Optional[QSSGRenderGeometry],
      lightmapSource: str = '',
  ) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::releaseGeometry(QSSGRenderGeometry
    *geometry, const QString &lightmapSource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#releaseGeometry

    Parameters
    ----------

    geometry : Optional[QSSGRenderGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    lightmapSource : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QSSGBufferManager::releaseGeometry(QSSGRenderGeometry *geometry,
    #      const QString &lightmapSource)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager15releaseGeometryEP18QSSGRenderGeometr'
        'yRK7QString',
        self._addressOf(geometry), lightmapSource,
    )

  @overload(QSSGRenderTextureData)
  @overload(NoneType)
  def releaseTextureData(
      self,
      data: Optional[QSSGRenderTextureData],
  ) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::releaseTextureData(const
    QSSGRenderTextureData *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#releaseTextureData

    Parameters
    ----------

    data : Optional[QSSGRenderTextureData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::releaseTextureData(const QSSGRenderTextureData
    #      *data)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager18releaseTextureDataEPK21QSSGRenderTex'
        'tureData',
        self._addressOf(data),
    )

  @overload(CustomImageCacheKey)
  def releaseTextureData(self, key: CustomImageCacheKey) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::releaseTextureData(const
    CustomImageCacheKey &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#releaseTextureData

    Parameters
    ----------

    key : CustomImageCacheKey
      Passed on as a value: Qt reads the C++
      QSSGBufferManager::CustomImageCacheKey, which stays Python's own.
    """
    #  void QSSGBufferManager::releaseTextureData(const CustomImageCacheKey
    #      &key)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager18releaseTextureDataERKNS_19CustomImag'
        'eCacheKeyE',
        self._valueOf(key),
    )

  @overload(QSSGRenderExtension)
  def releaseExtensionResult(self, rext: QSSGRenderExtension) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::releaseExtensionResult(const
    QSSGRenderExtension &rext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#releaseExtensionResult

    Parameters
    ----------

    rext : QSSGRenderExtension
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGBufferManager::releaseExtensionResult(const
    #      QSSGRenderExtension &rext)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager22releaseExtensionResultERK19QSSGRende'
        'rExtension',
        self._addressOf(rext),
    )

  @overload(QSSGRenderUserPass)
  def releaseUserRenderPass(self, upass: QSSGRenderUserPass) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::releaseUserRenderPass(const
    QSSGRenderUserPass &upass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#releaseUserRenderPass

    Parameters
    ----------

    upass : QSSGRenderUserPass
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGBufferManager::releaseUserRenderPass(const QSSGRenderUserPass
    #      &upass)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager21releaseUserRenderPassERK18QSSGRender'
        'UserPass',
        self._addressOf(upass),
    )

  def commitBufferResourceUpdates(self) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::commitBufferResourceUpdates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#commitBufferResourceUpdates
    """
    #  void QSSGBufferManager::commitBufferResourceUpdates()
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager27commitBufferResourceUpdatesEv',
    )

  @overload(QSSGRenderResourceLoader)
  @overload(NoneType)
  def processResourceLoader(
      self,
      loader: Optional[QSSGRenderResourceLoader],
  ) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::processResourceLoader(const
    QSSGRenderResourceLoader *loader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#processResourceLoader

    Parameters
    ----------

    loader : Optional[QSSGRenderResourceLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::processResourceLoader(const
    #      QSSGRenderResourceLoader *loader)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager21processResourceLoaderEPK24QSSGRender'
        'ResourceLoader',
        self._addressOf(loader),
    )

  @overload(QSSGRenderExtension, QRhiTexture)
  @overload(QSSGRenderExtension, NoneType)
  def registerExtensionResult(
      self,
      extensions: QSSGRenderExtension,
      texture: Optional[QRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::registerExtensionResult(const
    QSSGRenderExtension &extensions, QRhiTexture *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#registerExtensionResult

    Parameters
    ----------

    extensions : QSSGRenderExtension
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::registerExtensionResult(const
    #      QSSGRenderExtension &extensions, QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager23registerExtensionResultERK19QSSGRend'
        'erExtensionP11QRhiTexture',
        self._addressOf(extensions), self._addressOf(texture),
    )

  def meshUpdateMutex(self) -> Optional[QMutex]:
    """
    Calls Qt's 'QMutex *QSSGBufferManager::meshUpdateMutex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#meshUpdateMutex

    Returns
    -------

    Optional[QMutex]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMutex *QSSGBufferManager::meshUpdateMutex()
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager15meshUpdateMutexEv',
    )
    from ..QtCore import QMutex
    return QMutex._cuteAt(address)

  @overload(QRhiTexture)
  @overload(NoneType)
  def increaseMemoryStat(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::increaseMemoryStat(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#increaseMemoryStat

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::increaseMemoryStat(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager18increaseMemoryStatEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QSSGRenderMesh)
  def increaseMemoryStat(self, mesh: Optional[QSSGRenderMesh]) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::increaseMemoryStat(QSSGRenderMesh
    *mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#increaseMemoryStat

    Parameters
    ----------

    mesh : Optional[QSSGRenderMesh]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::increaseMemoryStat(QSSGRenderMesh *mesh)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager18increaseMemoryStatEP14QSSGRenderMesh',
        self._addressOf(mesh),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def decreaseMemoryStat(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::decreaseMemoryStat(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#decreaseMemoryStat

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::decreaseMemoryStat(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager18decreaseMemoryStatEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QSSGRenderMesh)
  def decreaseMemoryStat(self, mesh: Optional[QSSGRenderMesh]) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::decreaseMemoryStat(QSSGRenderMesh
    *mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#decreaseMemoryStat

    Parameters
    ----------

    mesh : Optional[QSSGRenderMesh]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGBufferManager::decreaseMemoryStat(QSSGRenderMesh *mesh)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager18decreaseMemoryStatEP14QSSGRenderMesh',
        self._addressOf(mesh),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbuffermanager.html#clear
    """
    #  void QSSGBufferManager::clear()
    self.uglySide.call('ritual_ZN17QSSGBufferManager5clearEv')

  def meshBufferUpdateBatch(self) -> Optional[QRhiResourceUpdateBatch]:
    """
    Calls Qt's 'QRhiResourceUpdateBatch
    *QSSGBufferManager::meshBufferUpdateBatch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#meshBufferUpdateBatch

    Returns
    -------

    Optional[QRhiResourceUpdateBatch]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiResourceUpdateBatch *QSSGBufferManager::meshBufferUpdateBatch()
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager21meshBufferUpdateBatchEv',
    )
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  @overload(QSSGRenderPath, QSSGMeshProcessingOptions)
  def loadRenderMesh(
      self,
      inSourcePath: QSSGRenderPath,
      options: QSSGMeshProcessingOptions,
  ) -> Optional[QSSGRenderMesh]:
    """
    Calls Qt's 'QSSGRenderMesh *QSSGBufferManager::loadRenderMesh(const
    QSSGRenderPath &inSourcePath, QSSGMeshProcessingOptions options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#loadRenderMesh

    Parameters
    ----------

    inSourcePath : QSSGRenderPath
      Passed on as a value: Qt reads the C++ QSSGRenderPath, which stays
      Python's own.

    options : QSSGMeshProcessingOptions
      Passed on as a value: Qt reads the C++ QSSGMeshProcessingOptions, which
      stays Python's own.

    Returns
    -------

    Optional[QSSGRenderMesh]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderMesh *QSSGBufferManager::loadRenderMesh(const QSSGRenderPath
    #      &inSourcePath, QSSGMeshProcessingOptions options)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager14loadRenderMeshERK14QSSGRenderPath25Q'
        'SSGMeshProcessingOptions',
        self._valueOf(inSourcePath), self._valueOf(options),
    )
    from . import QSSGRenderMesh
    return QSSGRenderMesh._cuteAt(address)

  @overload(QSSGRenderGeometry, QSSGMeshProcessingOptions)
  @overload(NoneType, QSSGMeshProcessingOptions)
  def loadRenderMesh(
      self,
      geometry: Optional[QSSGRenderGeometry],
      options: QSSGMeshProcessingOptions,
  ) -> Optional[QSSGRenderMesh]:
    """
    Calls Qt's 'QSSGRenderMesh
    *QSSGBufferManager::loadRenderMesh(QSSGRenderGeometry *geometry,
    QSSGMeshProcessingOptions options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#loadRenderMesh

    Parameters
    ----------

    geometry : Optional[QSSGRenderGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    options : QSSGMeshProcessingOptions
      Passed on as a value: Qt reads the C++ QSSGMeshProcessingOptions, which
      stays Python's own.

    Returns
    -------

    Optional[QSSGRenderMesh]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderMesh *QSSGBufferManager::loadRenderMesh(QSSGRenderGeometry
    #      *geometry, QSSGMeshProcessingOptions options)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager14loadRenderMeshEP18QSSGRenderGeometry'
        '25QSSGMeshProcessingOptions',
        self._addressOf(geometry), self._valueOf(options),
    )
    from . import QSSGRenderMesh
    return QSSGRenderMesh._cuteAt(address)

  @overload(WAIT['QSSGMesh.Mesh'])
  @overload(WAIT['QSSGMesh.Mesh'], str)
  def createRenderMesh(
      self,
      mesh: QSSGMesh.Mesh,
      debugObjectName: str = '',
  ) -> Optional[QSSGRenderMesh]:
    """
    Calls Qt's 'QSSGRenderMesh *QSSGBufferManager::createRenderMesh(const
    QSSGMesh::Mesh &mesh, const QString &debugObjectName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#createRenderMesh

    Parameters
    ----------

    mesh : QSSGMesh.Mesh
      Passed on as a value: Qt reads the C++ QSSGMesh::Mesh, which stays
      Python's own.

    debugObjectName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    Optional[QSSGRenderMesh]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderMesh *QSSGBufferManager::createRenderMesh(const
    #      QSSGMesh::Mesh &mesh, const QString &debugObjectName)
    address = self.uglySide.call(
        'ritual_ZN17QSSGBufferManager16createRenderMeshERKN8QSSGMesh4MeshER'
        'K7QString',
        self._valueOf(mesh), debugObjectName,
    )
    from . import QSSGRenderMesh
    return QSSGRenderMesh._cuteAt(address)

  @overload(QSSGLoadedTexture, QSSGRenderImageTexture, str)
  @overload(QSSGLoadedTexture, NoneType, str)
  @overload(NoneType, QSSGRenderImageTexture, str)
  @overload(NoneType, NoneType, str)
  def createEnvironmentMap(
      self,
      inImage: Optional[QSSGLoadedTexture],
      outTexture: Optional[QSSGRenderImageTexture],
      debugObjectName: str,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGBufferManager::createEnvironmentMap(const
    QSSGLoadedTexture *inImage, QSSGRenderImageTexture *outTexture, const
    QString &debugObjectName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#createEnvironmentMap

    Parameters
    ----------

    inImage : Optional[QSSGLoadedTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    outTexture : Optional[QSSGRenderImageTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    debugObjectName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QSSGBufferManager::createEnvironmentMap(const QSSGLoadedTexture
    #      *inImage, QSSGRenderImageTexture *outTexture, const QString
    #      &debugObjectName)
    return self.uglySide.call(
        'ritual_ZN17QSSGBufferManager20createEnvironmentMapEPK17QSSGLoadedT'
        'extureP22QSSGRenderImageTextureRK7QString',
        self._addressOf(inImage), self._addressOf(outTexture),
        debugObjectName,
    )

  @overload(QSSGRenderPath)
  def releaseMesh(self, inSourcePath: QSSGRenderPath) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::releaseMesh(const QSSGRenderPath
    &inSourcePath)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbuffermanager.html#releaseMesh

    Parameters
    ----------

    inSourcePath : QSSGRenderPath
      Passed on as a value: Qt reads the C++ QSSGRenderPath, which stays
      Python's own.
    """
    #  void QSSGBufferManager::releaseMesh(const QSSGRenderPath
    #      &inSourcePath)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager11releaseMeshERK14QSSGRenderPath',
        self._valueOf(inSourcePath),
    )

  @overload(ImageCacheKey)
  def releaseImage(self, key: ImageCacheKey) -> None:
    """
    Calls Qt's 'void QSSGBufferManager::releaseImage(const ImageCacheKey
    &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#releaseImage

    Parameters
    ----------

    key : ImageCacheKey
      Passed on as a value: Qt reads the C++
      QSSGBufferManager::ImageCacheKey, which stays Python's own.
    """
    #  void QSSGBufferManager::releaseImage(const ImageCacheKey &key)
    self.uglySide.call(
        'ritual_ZN17QSSGBufferManager12releaseImageERKNS_13ImageCacheKeyE',
        self._valueOf(key),
    )

  def validateLightmap(self) -> bool:
    """
    Calls Qt's 'bool QSSGBufferManager::validateLightmap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbuffermanager.html#validateLightmap
    """
    #  bool QSSGBufferManager::validateLightmap()
    return self.uglySide.call(
        'ritual_ZN17QSSGBufferManager16validateLightmapEv',
    )

  @staticmethod
  def getCustomMeshMap(*__, **_) -> Never:
    """
    Qt's 'const QHash<std::pair<QSSGRenderGeometry *, QString>, MeshData>
    &QSSGBufferManager::getCustomMeshMap() const': gives
    'QHash<std::pair<QSSGRenderGeometry *, QString>,
    QSSGBufferManager::MeshData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGBufferManager.getCustomMeshMap' has no cute function yet. "
        "Qt's 'const QHash<std::pair<QSSGRenderGeometry *, QString>, "
        "MeshData> &QSSGBufferManager::getCustomMeshMap() const': gives "
        "'QHash<std::pair<QSSGRenderGeometry *, QString>, "
        "QSSGBufferManager::MeshData>', which has no cute class yet.")

  @staticmethod
  def getCustomTextureMap(*__, **_) -> Never:
    """
    Qt's 'const QHash<CustomImageCacheKey, ImageData>
    &QSSGBufferManager::getCustomTextureMap() const': gives
    'QHash<QSSGBufferManager::CustomImageCacheKey,
    QSSGBufferManager::ImageData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGBufferManager.getCustomTextureMap' has no cute function yet. "
        "Qt's 'const QHash<CustomImageCacheKey, ImageData> "
        "&QSSGBufferManager::getCustomTextureMap() const': gives "
        "'QHash<QSSGBufferManager::CustomImageCacheKey, "
        "QSSGBufferManager::ImageData>', which has no cute class yet.")

  @staticmethod
  def getImageMap(*__, **_) -> Never:
    """
    Qt's 'const QHash<ImageCacheKey, ImageData>
    &QSSGBufferManager::getImageMap() const': gives
    'QHash<QSSGBufferManager::ImageCacheKey, QSSGBufferManager::ImageData>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGBufferManager.getImageMap' has no cute function yet. Qt's "
        "'const QHash<ImageCacheKey, ImageData> "
        "&QSSGBufferManager::getImageMap() const': gives "
        "'QHash<QSSGBufferManager::ImageCacheKey, "
        "QSSGBufferManager::ImageData>', which has no cute class yet.")

  @staticmethod
  def getMeshMap(*__, **_) -> Never:
    """
    Qt's 'const QHash<std::pair<QSSGRenderPath, QString>, MeshData>
    &QSSGBufferManager::getMeshMap() const': gives
    'QHash<std::pair<QSSGRenderPath, QString>, QSSGBufferManager::MeshData>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGBufferManager.getMeshMap' has no cute function yet. Qt's "
        "'const QHash<std::pair<QSSGRenderPath, QString>, MeshData> "
        "&QSSGBufferManager::getMeshMap() const': gives "
        "'QHash<std::pair<QSSGRenderPath, QString>, "
        "QSSGBufferManager::MeshData>', which has no cute class yet.")

  @staticmethod
  def getSGImageMap(*__, **_) -> Never:
    """
    Qt's 'const QHash<QSGTexture *, ImageData>
    &QSSGBufferManager::getSGImageMap() const': gives 'QHash<QSGTexture *,
    QSSGBufferManager::ImageData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGBufferManager.getSGImageMap' has no cute function yet. Qt's "
        "'const QHash<QSGTexture *, ImageData> "
        "&QSSGBufferManager::getSGImageMap() const': gives "
        "'QHash<QSGTexture *, QSSGBufferManager::ImageData>', which has no "
        "cute class yet.")

  @staticmethod
  def registerUserRenderPassManager(*__, **_) -> Never:
    """
    Qt's 'void QSSGBufferManager::registerUserRenderPassManager(const
    QSSGUserRenderPassManagerPtr &userPassManager)': names
    'QSSGUserRenderPassManagerPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGBufferManager.registerUserRenderPassManager' has no cute "
        "function yet. Qt's 'void "
        "QSSGBufferManager::registerUserRenderPassManager(const "
        "QSSGUserRenderPassManagerPtr &userPassManager)': names "
        "'QSSGUserRenderPassManagerPtr', which has no cute class yet.")
