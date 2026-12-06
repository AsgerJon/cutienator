"""
QQuick3DViewport binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dviewport_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DViewport to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
from ..QtCore import QList
from ..QtQuick import QQuickItem, QQuickShaderEffectSource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject, QPointF, QRectF, QSize
  from ..QtGui import QPointerEvent, QSinglePointEvent, QVector3D
  from ..QtQml import QJSValue
  from ..QtQuick import QSGNode, QSGTextureProvider
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject, QSSGRenderLayer
  from ..QtQuick3DRuntimeRender import QSSGRenderPickResult
  from . import QQuick3DCamera, QQuick3DLightmapBaker, QQuick3DMaterial
  from . import QQuick3DModel, QQuick3DNode, QQuick3DObject
  from . import QQuick3DPickResult, QQuick3DRenderStats
  from . import QQuick3DSceneEnvironment, QQuick3DSceneManager
  from . import QQuick3DSceneRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QJSValue = WAIT['QJSValue']
  QPointF = WAIT['QPointF']
  QPointerEvent = WAIT['QPointerEvent']
  QQuick3DCamera = WAIT['QQuick3DCamera']
  QQuick3DMaterial = WAIT['QQuick3DMaterial']
  QQuick3DModel = WAIT['QQuick3DModel']
  QQuick3DNode = WAIT['QQuick3DNode']
  QQuick3DObject = WAIT['QQuick3DObject']
  QQuick3DSceneEnvironment = WAIT['QQuick3DSceneEnvironment']
  QQuick3DSceneManager = WAIT['QQuick3DSceneManager']
  QRectF = WAIT['QRectF']
  QSGNode = WAIT['QSGNode']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']
  QSSGRenderPickResult = WAIT['QSSGRenderPickResult']
  QSinglePointEvent = WAIT['QSinglePointEvent']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DViewport(QQuickItem):
  """
  The cute side of Qt's QQuick3DViewport: a plain Python object standing in
  front of one C++ QQuick3DViewport.

  It is built on the cute 'QQuickItem', as Qt's QQuick3DViewport is built on
  Qt's QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DViewport that has a ritual and that Python
  can call so far, 80 names in all: 'metaObject', 'tr', 'camera',
  'environment', 'scene', 'importScene', 'renderMode', 'renderFormat',
  'renderStats', 'createRenderer', 'isTextureProvider', 'textureProvider',
  'releaseResources', 'mapFrom3DScene', 'mapTo3DScene', 'pick', 'pickSubset',
  'pickAll', 'rayPick', 'rayPickAll', 'closestPointPick', 'pickInRect',
  'processPointerEventFromRay', 'singlePointPick', 'setTouchpoint',
  'maybeLightmapBaker', 'lightmapBaker', 'bakeLightmap', 'denoiseLightmap',
  'explicitTextureWidth', 'explicitTextureHeight', 'effectiveTextureSize',
  'extensionListDirty', 'extensionList', 'clearExtensionListDirty',
  'rebuildExtensionList', 'isXrViewInstance', 'updateCameraForLayer',
  'renderOverrides', 'setRenderOverrides', 'geometryChange',
  'updatePaintNode', 'itemChange', 'event', 'componentComplete', 'setCamera',
  'setEnvironment', 'setImportScene', 'setRenderMode', 'setRenderFormat',
  'setExplicitTextureWidth', 'setExplicitTextureHeight',
  'cleanupDirectRenderer', 'setGlobalPickingEnabled', 'invalidateSceneGraph',
  'updateInputProcessing', 'onReleaseCachedResources', 'cameraChanged',
  'environmentChanged', 'sceneChanged', 'importSceneChanged',
  'renderModeChanged', 'renderFormatChanged', 'explicitTextureWidthChanged',
  'explicitTextureHeightChanged', 'effectiveTextureSizeChanged',
  'renderOverridesChanged', 'setMultiViewCameras', 'getRenderer',
  'updateDynamicTextures', 'setupOffscreenRenderer', 'setupInlineRenderer',
  'setupDirectRenderer', 'checkIsVisible', 'internalPick',
  'getSubSceneRootItem', 'processPickResult', 'findFrontendNode',
  'findChildSceneManager', 'updateSceneManagerForImportScene'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuick3DViewport that Python can read are attributes, 28 in all:
  'm_camera', 'm_environment', 'm_builtInEnvironment', 'm_sceneRoot',
  'm_importScene', 'm_node', 'm_renderNode', 'm_directRenderer',
  'm_renderModeDirty', 'm_renderMode', 'm_renderFormat',
  'm_explicitTextureWidth', 'm_explicitTextureHeight',
  'm_effectiveTextureSize', 'm_widthMultiplier', 'm_heightMultiplier',
  'm_renderStats', 'm_enableInputProcessing', 'm_lightmapBaker',
  'm_extensions', 'm_extensionListDirty', 'm_isXrViewInstance',
  'm_visibilityChanged', 'm_syntheticTouchDevice', 'm_prevMouseItem',
  'm_prevMousePos', 'm_renderOverrides', 'profilingId'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DViewport::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuick3DViewport::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DViewport::~QQuick3DViewport()': the destructor: Python
    never removes a C++ QQuick3DViewport.
  - Qt's 'QQmlListProperty<QObject> QQuick3DViewport::data()': gives a type
    Python has no way to take yet.
  - Qt's 'QQmlListProperty<QQuick3DObject> QQuick3DViewport::extensions()':
    gives a type Python has no way to take yet.
  - Qt's 'QPair<QQuickItem *, QPointF>
    QQuick3DViewport::getItemAndPosition(const QSSGRenderPickResult
    &pickResult) const': gives a type Python has no way to take yet.
  - Qt's 'QVarLengthArray<QSSGRenderPickResult, 20>
    QQuick3DViewport::getPickResults(QQuick3DSceneRenderer *renderer, const
    QVector3D &origin, const QVector3D &direction) const': gives a type
    Python has no way to take yet.
  - Qt's 'QVarLengthArray<QSSGRenderPickResult, 20>
    QQuick3DViewport::getPickResults(QQuick3DSceneRenderer *renderer, const
    QEventPoint &eventPoint) const': gives a type Python has no way to take
    yet.
  - Qt's 'bool QQuick3DViewport::forwardEventToSubscenes(QPointerEvent
    *event, bool useRayPicking, QQuick3DSceneRenderer *renderer, const
    QFlatMap<QQuickItem *, SubsceneInfo> &visitedSubscenes) const': names
    'QFlatMap<QQuickItem *, QQuick3DViewport::SubsceneInfo>', which has no
    cute class yet.
  - Qt's 'void QQuick3DViewport::processPickedObject(const
    QSSGRenderPickResult &pickResult, int pointIndex, QPointerEvent *event,
    QFlatMap<QQuickItem *, SubsceneInfo> &vistedSubscenes) const': names
    'QFlatMap<QQuickItem *, QQuick3DViewport::SubsceneInfo>', which has no
    cute class yet.
  - Qt's 'QQuick3DPickResult QQuick3DViewport::getNearestPickResult(const
    QVarLengthArray<QSSGRenderPickResult, 20> &pickResults) const': names
    'QVarLengthArray<QSSGRenderPickResult, 20>', which has no cute class yet.
  - Qt's 'writes the data member QPointer<QQuick3DSceneEnvironment>
    QQuick3DViewport::m_builtInEnvironment': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuick3DViewport::m_prevMouseItem': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  5 of the 100 functions Qt declares: 2 not a gap; 2 forbidden; 1 a template.

  What to expect
  --------------

  - The C++ QQuick3DViewport is created at the first use, not by
    'QQuick3DViewport(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DViewport.
  - Qt tells when it has removed the C++ QQuick3DViewport. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DViewport that has no cute function yet, 'data',
    'extensions', 'forwardEventToSubscenes', 'getItemAndPosition',
    'getNearestPickResult', 'getPickResults', 'processPickedObject', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuick3DViewport, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class PrivateInstanceType(CuteNum, scoped=True):
    """
    The enum 'QQuick3DViewport::PrivateInstanceType' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    XrViewInstance = Kee[int](1)

  class RenderMode(CuteNum):
    """
    The enum 'QQuick3DViewport::RenderMode' of Qt, with the 4 names Qt gives
    in it.
    """

    Offscreen = Kee[int](0)
    Underlay = Kee[int](1)
    Overlay = Kee[int](2)
    Inline = Kee[int](3)

  class RenderOverride(CuteFlags, scoped=True):
    """
    The flags enum 'QQuick3DViewport::RenderOverride' of Qt, with the 2 names
    Qt gives in it. Qt names the type of its combinations
    'QQuick3DViewport::RenderOverrides'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    NULL = 0x0
    DisableInternalPasses = 0x1

  RenderOverrides = RenderOverride

  #  The classes Qt writes inside QQuick3DViewport, each a class in here as
  #  in C++.

  class SubsceneInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DViewport::SubsceneInfo: a plain Python
    object standing in front of one C++ QQuick3DViewport::SubsceneInfo.

    C++ hands a QQuick3DViewport::SubsceneInfo around as a copy, so every C++
    QQuick3DViewport::SubsceneInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuick3DViewport::SubsceneInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DViewport::SubsceneInfo that Python can read are attributes, 1 in
    all: 'obj'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DViewport::SubsceneInfo::~SubsceneInfo()': the destructor:
      Python removes its C++ QQuick3DViewport::SubsceneInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuick3DViewport::SubsceneInfo is created at the first use, not
      by 'QQuick3DViewport::SubsceneInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DViewport::SubsceneInfo back gives a copy
      the ritual made for Python, in a new cute
      QQuick3DViewport::SubsceneInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DViewport::SubsceneInfo'

    #  Qt's '~QQuick3DViewport::SubsceneInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QQuick3DViewport::SubsceneInfo behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QQuick3DViewport12SubsceneInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DViewport::SubsceneInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    obj = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @obj.GET
    def _getObj(self) -> Optional[QQuick3DObject]:
      """
      Reads Qt's data member 'QQuick3DObject *
      QQuick3DViewport::SubsceneInfo::obj'.
      """
      #  reads the data member QQuick3DObject *
      #      QQuick3DViewport::SubsceneInfo::obj
      address = self.uglySide.call(
          'ritual_get_16QQuick3DViewport12SubsceneInfo3obj',
      )
      from . import QQuick3DObject
      return QQuick3DObject._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @obj.SET
    def _setObj(self, value: QQuick3DObject) -> None:
      """
      Writes Qt's data member 'QQuick3DObject *
      QQuick3DViewport::SubsceneInfo::obj'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQuick3DObject
      if not isinstance(value, (QQuick3DObject, NoneType)):
        raise TypeException('obj', value, QQuick3DObject, NoneType)
      #  writes the data member QQuick3DObject *
      #      QQuick3DViewport::SubsceneInfo::obj
      self.uglySide.call(
          'ritual_set_16QQuick3DViewport12SubsceneInfo3obj',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SubsceneInfo:
      """
      Gives a new QQuick3DViewport::SubsceneInfo made by Qt's copy
      constructor: a C++ QQuick3DViewport::SubsceneInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QQuick3DViewport.SubsceneInfo(self)

    def __deepcopy__(self, memo: dict) -> SubsceneInfo:
      """As '__copy__': C++ copies a QQuick3DViewport::SubsceneInfo whole."""
      return QQuick3DViewport.SubsceneInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DViewport::SubsceneInfo::SubsceneInfo()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dviewport-subsceneinfo.html#SubsceneInfo
      """
      #  QQuick3DViewport::SubsceneInfo::SubsceneInfo()
      self._noteCreation(
          QQuick3DViewport.SubsceneInfo, lambda: Rituals.callFrom(
              'QtQuick3D', 'ritual_ZN16QQuick3DViewport12SubsceneInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DViewport.SubsceneInfo) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DViewport::SubsceneInfo::SubsceneInfo(const
      QQuick3DViewport::SubsceneInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dviewport-subsceneinfo.html#SubsceneInfo

      Parameters
      ----------

      other : QQuick3DViewport.SubsceneInfo
        Passed on as a value: Qt reads the C++
        QQuick3DViewport::SubsceneInfo, which stays Python's own.
      """
      #  QQuick3DViewport::SubsceneInfo::SubsceneInfo(const
      #      QQuick3DViewport::SubsceneInfo &other)
      self._noteCreation(
          QQuick3DViewport.SubsceneInfo, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN16QQuick3DViewport12SubsceneInfoC1ERKS0_',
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

  class TouchState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DViewport::TouchState: a plain Python object
    standing in front of one C++ QQuick3DViewport::TouchState.

    C++ hands a QQuick3DViewport::TouchState around as a copy, so every C++
    QQuick3DViewport::TouchState behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuick3DViewport::TouchState yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DViewport::TouchState that Python can read are attributes, 3 in
    all: 'target', 'position', 'isPressed'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DViewport::TouchState::~TouchState()': the destructor:
      Python removes its C++ QQuick3DViewport::TouchState by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuick3DViewport::TouchState is created at the first use, not
      by 'QQuick3DViewport::TouchState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DViewport::TouchState back gives a copy the
      ritual made for Python, in a new cute QQuick3DViewport::TouchState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DViewport::TouchState'

    #  Qt's '~QQuick3DViewport::TouchState()'. Naming it makes this a value
    #  class: Python owns every C++ QQuick3DViewport::TouchState behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QQuick3DViewport10TouchStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DViewport::TouchState, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    target = Field()
    position = Field()
    isPressed = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @target.GET
    def _getTarget(self) -> Optional[QQuickItem]:
      """
      Reads Qt's data member 'QQuickItem *
      QQuick3DViewport::TouchState::target'.
      """
      #  reads the data member QQuickItem *
      #      QQuick3DViewport::TouchState::target
      address = self.uglySide.call(
          'ritual_get_16QQuick3DViewport10TouchState6target',
      )
      from ..QtQuick import QQuickItem
      return QQuickItem._cuteAt(address)

    @position.GET
    def _getPosition(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF QQuick3DViewport::TouchState::position'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQuick3DViewport::TouchState. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF QQuick3DViewport::TouchState::position
      address = self.uglySide.call(
          'ritual_get_16QQuick3DViewport10TouchState8position',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @isPressed.GET
    def _getIsPressed(self) -> bool:
      """
      Reads Qt's data member 'bool QQuick3DViewport::TouchState::isPressed'.
      """
      #  reads the data member bool QQuick3DViewport::TouchState::isPressed
      return self.uglySide.call(
          'ritual_get_16QQuick3DViewport10TouchState9isPressed',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @target.SET
    def _setTarget(self, value: QQuickItem) -> None:
      """
      Writes Qt's data member 'QQuickItem *
      QQuick3DViewport::TouchState::target'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick import QQuickItem
      if not isinstance(value, (QQuickItem, NoneType)):
        raise TypeException('target', value, QQuickItem, NoneType)
      #  writes the data member QQuickItem *
      #      QQuick3DViewport::TouchState::target
      self.uglySide.call(
          'ritual_set_16QQuick3DViewport10TouchState6target',
          self._addressOf(value),
      )

    @position.SET
    def _setPosition(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QQuick3DViewport::TouchState::position'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('position', value, QPointF)
      #  writes the data member QPointF
      #      QQuick3DViewport::TouchState::position
      self.uglySide.call(
          'ritual_set_16QQuick3DViewport10TouchState8position',
          self._valueOf(value, 'QPointF'),
      )

    @isPressed.SET
    def _setIsPressed(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQuick3DViewport::TouchState::isPressed'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isPressed', value, bool)
      #  writes the data member bool QQuick3DViewport::TouchState::isPressed
      self.uglySide.call(
          'ritual_set_16QQuick3DViewport10TouchState9isPressed', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TouchState:
      """
      Gives a new QQuick3DViewport::TouchState made by Qt's copy constructor:
      a C++ QQuick3DViewport::TouchState of its own, which Python owns,
      holding what this one holds.
      """
      return QQuick3DViewport.TouchState(self)

    def __deepcopy__(self, memo: dict) -> TouchState:
      """As '__copy__': C++ copies a QQuick3DViewport::TouchState whole."""
      return QQuick3DViewport.TouchState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DViewport::TouchState::TouchState()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dviewport-touchstate.html#TouchState
      """
      #  QQuick3DViewport::TouchState::TouchState()
      self._noteCreation(
          QQuick3DViewport.TouchState, lambda: Rituals.callFrom(
              'QtQuick3D', 'ritual_ZN16QQuick3DViewport10TouchStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DViewport.TouchState) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DViewport::TouchState::TouchState(const
      QQuick3DViewport::TouchState &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dviewport-touchstate.html#TouchState

      Parameters
      ----------

      other : QQuick3DViewport.TouchState
        Passed on as a value: Qt reads the C++ QQuick3DViewport::TouchState,
        which stays Python's own.
      """
      #  QQuick3DViewport::TouchState::TouchState(const
      #      QQuick3DViewport::TouchState &other)
      self._noteCreation(
          QQuick3DViewport.TouchState, lambda: Rituals.callFrom(
              'QtQuick3D', 'ritual_ZN16QQuick3DViewport10TouchStateC1ERKS0_',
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
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DViewport::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DViewport::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN16QQuick3DViewport2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(THIS, QSSGRenderLayer)
  def updateCameraForLayer(
      view3D: QQuick3DViewport,
      layerNode: QSSGRenderLayer,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::updateCameraForLayer(const
    QQuick3DViewport &view3D, QSSGRenderLayer &layerNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#updateCameraForLayer

    Parameters
    ----------

    view3D : QQuick3DViewport
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    layerNode : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuick3DViewport::updateCameraForLayer(const QQuick3DViewport
    #      &view3D, QSSGRenderLayer &layerNode)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN16QQuick3DViewport20updateCameraForLayerERKS_R15QSSGRende'
        'rLayer',
        CuteMixin._addressOf(view3D), CuteMixin._addressOf(layerNode),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DViewport'
  #  The signals Qt declares in QQuick3DViewport, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'cameraChanged', 'environmentChanged', 'sceneChanged',
      'importSceneChanged', 'renderModeChanged', 'renderFormatChanged',
      'explicitTextureWidthChanged', 'explicitTextureHeightChanged',
      'effectiveTextureSizeChanged', 'renderOverridesChanged',
  )

  #  A C++ QQuick3DViewport Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DViewport'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DViewport, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_camera = Field()
  m_environment = Field()
  m_builtInEnvironment = Field()
  m_sceneRoot = Field()
  m_importScene = Field()
  m_node = Field()
  m_renderNode = Field()
  m_directRenderer = Field()
  m_renderModeDirty = Field()
  m_renderMode = Field()
  m_renderFormat = Field()
  m_explicitTextureWidth = Field()
  m_explicitTextureHeight = Field()
  m_effectiveTextureSize = Field()
  m_widthMultiplier = Field()
  m_heightMultiplier = Field()
  m_renderStats = Field()
  m_enableInputProcessing = Field()
  m_lightmapBaker = Field()
  m_extensions = Field()
  m_extensionListDirty = Field()
  m_isXrViewInstance = Field()
  m_visibilityChanged = Field()
  m_syntheticTouchDevice = Field()
  m_prevMouseItem = Field()
  m_prevMousePos = Field()
  m_renderOverrides = Field()
  profilingId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_camera.GET
  def _getM_camera(self) -> Optional[QQuick3DCamera]:
    """
    Reads Qt's data member 'QQuick3DCamera * QQuick3DViewport::m_camera'.
    """
    #  reads the data member QQuick3DCamera * QQuick3DViewport::m_camera
    address = self.uglySide.call('ritual_get_16QQuick3DViewport8m_camera')
    from . import QQuick3DCamera
    return QQuick3DCamera._cuteAt(address)

  @m_environment.GET
  def _getM_environment(self) -> Optional[QQuick3DSceneEnvironment]:
    """
    Reads Qt's data member 'QQuick3DSceneEnvironment *
    QQuick3DViewport::m_environment'.
    """
    #  reads the data member QQuick3DSceneEnvironment *
    #      QQuick3DViewport::m_environment
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport13m_environment',
    )
    from . import QQuick3DSceneEnvironment
    return QQuick3DSceneEnvironment._cuteAt(address)

  @m_builtInEnvironment.GET
  def _getM_builtInEnvironment(self) -> Optional[QQuick3DSceneEnvironment]:
    """
    Reads Qt's data member 'QPointer<QQuick3DSceneEnvironment>
    QQuick3DViewport::m_builtInEnvironment'.
    """
    #  reads the data member QPointer<QQuick3DSceneEnvironment>
    #      QQuick3DViewport::m_builtInEnvironment
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport20m_builtInEnvironment',
    )
    from . import QQuick3DSceneEnvironment
    return QQuick3DSceneEnvironment._cuteAt(address)

  @m_sceneRoot.GET
  def _getM_sceneRoot(self) -> Optional[QQuick3DSceneRootNode]:
    """
    Reads Qt's data member 'QQuick3DSceneRootNode *
    QQuick3DViewport::m_sceneRoot'.
    """
    #  reads the data member QQuick3DSceneRootNode *
    #      QQuick3DViewport::m_sceneRoot
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport11m_sceneRoot',
    )
    from . import QQuick3DSceneRootNode
    return QQuick3DSceneRootNode._cuteAt(address)

  @m_importScene.GET
  def _getM_importScene(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QQuick3DViewport::m_importScene'.
    """
    #  reads the data member QQuick3DNode * QQuick3DViewport::m_importScene
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport13m_importScene',
    )
    from . import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_node.GET
  def _getM_node(self) -> Optional[SGFramebufferObjectNode]:
    """
    Reads Qt's data member 'SGFramebufferObjectNode *
    QQuick3DViewport::m_node'.
    """
    #  reads the data member SGFramebufferObjectNode *
    #      QQuick3DViewport::m_node
    address = self.uglySide.call('ritual_get_16QQuick3DViewport6m_node')
    from . import SGFramebufferObjectNode
    return SGFramebufferObjectNode._cuteAt(address)

  @m_renderNode.GET
  def _getM_renderNode(self) -> Optional[QQuick3DSGRenderNode]:
    """
    Reads Qt's data member 'QQuick3DSGRenderNode *
    QQuick3DViewport::m_renderNode'.
    """
    #  reads the data member QQuick3DSGRenderNode *
    #      QQuick3DViewport::m_renderNode
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport12m_renderNode',
    )
    from . import QQuick3DSGRenderNode
    return QQuick3DSGRenderNode._cuteAt(address)

  @m_directRenderer.GET
  def _getM_directRenderer(self) -> Optional[QQuick3DSGDirectRenderer]:
    """
    Reads Qt's data member 'QQuick3DSGDirectRenderer *
    QQuick3DViewport::m_directRenderer'.
    """
    #  reads the data member QQuick3DSGDirectRenderer *
    #      QQuick3DViewport::m_directRenderer
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport16m_directRenderer',
    )
    from . import QQuick3DSGDirectRenderer
    return QQuick3DSGDirectRenderer._cuteAt(address)

  @m_renderModeDirty.GET
  def _getM_renderModeDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DViewport::m_renderModeDirty'.
    """
    #  reads the data member bool QQuick3DViewport::m_renderModeDirty
    return self.uglySide.call(
        'ritual_get_16QQuick3DViewport17m_renderModeDirty',
    )

  @m_renderMode.GET
  def _getM_renderMode(self) -> RenderMode:
    """
    Reads Qt's data member 'QQuick3DViewport::RenderMode
    QQuick3DViewport::m_renderMode'.
    """
    #  reads the data member RenderMode QQuick3DViewport::m_renderMode
    return QQuick3DViewport.RenderMode(self.uglySide.call(
        'ritual_get_16QQuick3DViewport12m_renderMode',
    ))

  @m_renderFormat.GET
  def _getM_renderFormat(self) -> QQuickShaderEffectSource.Format:
    """
    Reads Qt's data member 'QQuickShaderEffectSource::Format
    QQuick3DViewport::m_renderFormat'.
    """
    #  reads the data member QQuickShaderEffectSource::Format
    #      QQuick3DViewport::m_renderFormat
    return QQuickShaderEffectSource.Format(self.uglySide.call(
        'ritual_get_16QQuick3DViewport14m_renderFormat',
    ))

  @m_explicitTextureWidth.GET
  def _getM_explicitTextureWidth(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DViewport::m_explicitTextureWidth'.
    """
    #  reads the data member int QQuick3DViewport::m_explicitTextureWidth
    return self.uglySide.call(
        'ritual_get_16QQuick3DViewport22m_explicitTextureWidth',
    )

  @m_explicitTextureHeight.GET
  def _getM_explicitTextureHeight(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DViewport::m_explicitTextureHeight'.
    """
    #  reads the data member int QQuick3DViewport::m_explicitTextureHeight
    return self.uglySide.call(
        'ritual_get_16QQuick3DViewport23m_explicitTextureHeight',
    )

  @m_effectiveTextureSize.GET
  def _getM_effectiveTextureSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuick3DViewport::m_effectiveTextureSize'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DViewport. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QQuick3DViewport::m_effectiveTextureSize
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport22m_effectiveTextureSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_widthMultiplier.GET
  def _getM_widthMultiplier(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DViewport::m_widthMultiplier'.
    """
    #  reads the data member float QQuick3DViewport::m_widthMultiplier
    return self.uglySide.call(
        'ritual_get_16QQuick3DViewport17m_widthMultiplier',
    )

  @m_heightMultiplier.GET
  def _getM_heightMultiplier(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DViewport::m_heightMultiplier'.
    """
    #  reads the data member float QQuick3DViewport::m_heightMultiplier
    return self.uglySide.call(
        'ritual_get_16QQuick3DViewport18m_heightMultiplier',
    )

  @m_renderStats.GET
  def _getM_renderStats(self) -> Optional[QQuick3DRenderStats]:
    """
    Reads Qt's data member 'QQuick3DRenderStats *
    QQuick3DViewport::m_renderStats'.
    """
    #  reads the data member QQuick3DRenderStats *
    #      QQuick3DViewport::m_renderStats
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport13m_renderStats',
    )
    from . import QQuick3DRenderStats
    return QQuick3DRenderStats._cuteAt(address)

  @m_enableInputProcessing.GET
  def _getM_enableInputProcessing(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DViewport::m_enableInputProcessing'.
    """
    #  reads the data member bool QQuick3DViewport::m_enableInputProcessing
    return self.uglySide.call(
        'ritual_get_16QQuick3DViewport23m_enableInputProcessing',
    )

  @m_lightmapBaker.GET
  def _getM_lightmapBaker(self) -> Optional[QQuick3DLightmapBaker]:
    """
    Reads Qt's data member 'QQuick3DLightmapBaker *
    QQuick3DViewport::m_lightmapBaker'.
    """
    #  reads the data member QQuick3DLightmapBaker *
    #      QQuick3DViewport::m_lightmapBaker
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport15m_lightmapBaker',
    )
    from . import QQuick3DLightmapBaker
    return QQuick3DLightmapBaker._cuteAt(address)

  @m_extensions.GET
  def _getM_extensions(self) -> QList[QQuick3DObject]:
    """
    Reads Qt's data member 'QList<QQuick3DObject *>
    QQuick3DViewport::m_extensions' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuick3DViewport. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DObject *>
    #      QQuick3DViewport::m_extensions
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport12m_extensions',
    )
    from . import QQuick3DObject
    return QList[QQuick3DObject]._cuteInside(address, self)

  @m_extensionListDirty.GET
  def _getM_extensionListDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DViewport::m_extensionListDirty'.
    """
    #  reads the data member bool QQuick3DViewport::m_extensionListDirty
    return self.uglySide.call(
        'ritual_get_16QQuick3DViewport20m_extensionListDirty',
    )

  @m_isXrViewInstance.GET
  def _getM_isXrViewInstance(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DViewport::m_isXrViewInstance'.
    """
    #  reads the data member bool QQuick3DViewport::m_isXrViewInstance
    return self.uglySide.call(
        'ritual_get_16QQuick3DViewport18m_isXrViewInstance',
    )

  @m_visibilityChanged.GET
  def _getM_visibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DViewport::m_visibilityChanged'.
    """
    #  reads the data member bool QQuick3DViewport::m_visibilityChanged
    return self.uglySide.call(
        'ritual_get_16QQuick3DViewport19m_visibilityChanged',
    )

  @m_syntheticTouchDevice.GET
  def _getM_syntheticTouchDevice(self) -> Optional[QPointingDevice]:
    """
    Reads Qt's data member 'QPointingDevice *
    QQuick3DViewport::m_syntheticTouchDevice'.
    """
    #  reads the data member QPointingDevice *
    #      QQuick3DViewport::m_syntheticTouchDevice
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport22m_syntheticTouchDevice',
    )
    from ..QtGui import QPointingDevice
    return QPointingDevice._cuteAt(address)

  @m_prevMouseItem.GET
  def _getM_prevMouseItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuick3DViewport::m_prevMouseItem'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuick3DViewport::m_prevMouseItem
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport15m_prevMouseItem',
    )
    return QQuickItem._cuteAt(address)

  @m_prevMousePos.GET
  def _getM_prevMousePos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuick3DViewport::m_prevMousePos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DViewport. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuick3DViewport::m_prevMousePos
    address = self.uglySide.call(
        'ritual_get_16QQuick3DViewport14m_prevMousePos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_renderOverrides.GET
  def _getM_renderOverrides(self) -> RenderOverrides:
    """
    Reads Qt's data member 'QQuick3DViewport::RenderOverrides
    QQuick3DViewport::m_renderOverrides'.
    """
    #  reads the data member RenderOverrides
    #      QQuick3DViewport::m_renderOverrides
    return QQuick3DViewport.RenderOverrides(self.uglySide.call(
        'ritual_get_16QQuick3DViewport17m_renderOverrides',
    ))

  @profilingId.GET
  def _getProfilingId(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DViewport::profilingId'.
    """
    #  reads the data member int QQuick3DViewport::profilingId
    return self.uglySide.call('ritual_get_16QQuick3DViewport11profilingId')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DViewport::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DViewport::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def camera(self) -> Optional[QQuick3DCamera]:
    """
    Calls Qt's 'QQuick3DCamera *QQuick3DViewport::camera() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#camera

    Returns
    -------

    Optional[QQuick3DCamera]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DCamera *QQuick3DViewport::camera() const
    address = self.uglySide.call('ritual_ZNK16QQuick3DViewport6cameraEv')
    from . import QQuick3DCamera
    return QQuick3DCamera._cuteAt(address)

  def environment(self) -> Optional[QQuick3DSceneEnvironment]:
    """
    Calls Qt's 'QQuick3DSceneEnvironment *QQuick3DViewport::environment()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#environment

    Returns
    -------

    Optional[QQuick3DSceneEnvironment]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DSceneEnvironment *QQuick3DViewport::environment() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport11environmentEv',
    )
    from . import QQuick3DSceneEnvironment
    return QQuick3DSceneEnvironment._cuteAt(address)

  def scene(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuick3DViewport::scene() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#scene

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuick3DViewport::scene() const
    address = self.uglySide.call('ritual_ZNK16QQuick3DViewport5sceneEv')
    from . import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def importScene(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuick3DViewport::importScene() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#importScene

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuick3DViewport::importScene() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport11importSceneEv',
    )
    from . import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def renderMode(self) -> RenderMode:
    """
    Calls Qt's 'RenderMode QQuick3DViewport::renderMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#renderMode

    Returns
    -------

    RenderMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RenderMode(number)'
      gives.
    """
    #  RenderMode QQuick3DViewport::renderMode() const
    return QQuick3DViewport.RenderMode(self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport10renderModeEv',
    ))

  def renderFormat(self) -> QQuickShaderEffectSource.Format:
    """
    Calls Qt's 'QQuickShaderEffectSource::Format
    QQuick3DViewport::renderFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#renderFormat

    Returns
    -------

    QQuickShaderEffectSource.Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickShaderEffectSource.Format(number)' gives.
    """
    #  QQuickShaderEffectSource::Format QQuick3DViewport::renderFormat()
    #      const
    return QQuickShaderEffectSource.Format(self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport12renderFormatEv',
    ))

  def renderStats(self) -> Optional[QQuick3DRenderStats]:
    """
    Calls Qt's 'QQuick3DRenderStats *QQuick3DViewport::renderStats() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#renderStats

    Returns
    -------

    Optional[QQuick3DRenderStats]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DRenderStats *QQuick3DViewport::renderStats() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport11renderStatsEv',
    )
    from . import QQuick3DRenderStats
    return QQuick3DRenderStats._cuteAt(address)

  def createRenderer(self) -> Optional[QQuick3DSceneRenderer]:
    """
    Calls Qt's 'QQuick3DSceneRenderer *QQuick3DViewport::createRenderer()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#createRenderer

    Returns
    -------

    Optional[QQuick3DSceneRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DSceneRenderer *QQuick3DViewport::createRenderer() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport14createRendererEv',
    )
    from . import QQuick3DSceneRenderer
    return QQuick3DSceneRenderer._cuteAt(address)

  def isTextureProvider(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DViewport::isTextureProvider() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#isTextureProvider
    """
    #  bool QQuick3DViewport::isTextureProvider() const
    ritual = 'ritual_ZNK16QQuick3DViewport17isTextureProviderEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuick3DViewport17isTextureProviderEv'
    return self.uglySide.call(ritual)

  def textureProvider(self) -> Optional[QSGTextureProvider]:
    """
    Calls Qt's 'QSGTextureProvider *QQuick3DViewport::textureProvider()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#textureProvider

    Returns
    -------

    Optional[QSGTextureProvider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTextureProvider *QQuick3DViewport::textureProvider() const
    ritual = 'ritual_ZNK16QQuick3DViewport15textureProviderEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuick3DViewport15textureProviderEv'
    address = self.uglySide.call(ritual)
    from ..QtQuick import QSGTextureProvider
    return QSGTextureProvider._cuteAt(address)

  @overload(QVector3D)
  def mapFrom3DScene(self, scenePos: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DViewport::mapFrom3DScene(const QVector3D
    &scenePos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#mapFrom3DScene

    Parameters
    ----------

    scenePos : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DViewport::mapFrom3DScene(const QVector3D &scenePos)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport14mapFrom3DSceneERK9QVector3D',
        self._valueOf(scenePos),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QVector3D)
  def mapTo3DScene(self, viewPos: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DViewport::mapTo3DScene(const QVector3D
    &viewPos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#mapTo3DScene

    Parameters
    ----------

    viewPos : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DViewport::mapTo3DScene(const QVector3D &viewPos)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport12mapTo3DSceneERK9QVector3D',
        self._valueOf(viewPos),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(float, float)
  def pick(self, x: float, y: float) -> QQuick3DPickResult:
    """
    Calls Qt's 'QQuick3DPickResult QQuick3DViewport::pick(float x, float y)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#pick

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    Returns
    -------

    QQuick3DPickResult
      A new cute QQuick3DPickResult around the copy Qt gave back. Python owns
      it.
    """
    #  QQuick3DPickResult QQuick3DViewport::pick(float x, float y) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport4pickEff', x, y,
    )
    from . import QQuick3DPickResult
    return QQuick3DPickResult._cuteOwning(address)

  @overload(float, float, QQuick3DModel)
  @overload(float, float, NoneType)
  def pick(
      self,
      x: float,
      y: float,
      model: Optional[QQuick3DModel],
  ) -> QQuick3DPickResult:
    """
    Calls Qt's 'QQuick3DPickResult QQuick3DViewport::pick(float x, float y,
    QQuick3DModel *model) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#pick

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    model : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuick3DPickResult
      A new cute QQuick3DPickResult around the copy Qt gave back. Python owns
      it.
    """
    #  QQuick3DPickResult QQuick3DViewport::pick(float x, float y,
    #      QQuick3DModel *model) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport4pickEffP13QQuick3DModel',
        x, y, self._addressOf(model),
    )
    from . import QQuick3DPickResult
    return QQuick3DPickResult._cuteOwning(address)

  @overload(float, float, QJSValue)
  def pickSubset(
      self,
      x: float,
      y: float,
      models: QJSValue,
  ) -> QList[QQuick3DPickResult]:
    """
    Calls Qt's 'QList<QQuick3DPickResult> QQuick3DViewport::pickSubset(float
    x, float y, const QJSValue &models) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#pickSubset

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    models : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.

    Returns
    -------

    QList[QQuick3DPickResult]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuick3DPickResult> QQuick3DViewport::pickSubset(float x, float
    #      y, const QJSValue &models) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport10pickSubsetEffRK8QJSValue',
        x, y, self._valueOf(models),
    )
    from . import QQuick3DPickResult
    return QList[QQuick3DPickResult]._cuteOwning(address)

  @overload(float, float)
  def pickAll(self, x: float, y: float) -> QList[QQuick3DPickResult]:
    """
    Calls Qt's 'QList<QQuick3DPickResult> QQuick3DViewport::pickAll(float x,
    float y) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#pickAll

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    Returns
    -------

    QList[QQuick3DPickResult]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuick3DPickResult> QQuick3DViewport::pickAll(float x, float y)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport7pickAllEff', x, y,
    )
    from . import QQuick3DPickResult
    return QList[QQuick3DPickResult]._cuteOwning(address)

  @overload(QVector3D, QVector3D)
  def rayPick(
      self,
      origin: QVector3D,
      direction: QVector3D,
  ) -> QQuick3DPickResult:
    """
    Calls Qt's 'QQuick3DPickResult QQuick3DViewport::rayPick(const QVector3D
    &origin, const QVector3D &direction) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#rayPick

    Parameters
    ----------

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QQuick3DPickResult
      A new cute QQuick3DPickResult around the copy Qt gave back. Python owns
      it.
    """
    #  QQuick3DPickResult QQuick3DViewport::rayPick(const QVector3D &origin,
    #      const QVector3D &direction) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport7rayPickERK9QVector3DS2_',
        self._valueOf(origin), self._valueOf(direction),
    )
    from . import QQuick3DPickResult
    return QQuick3DPickResult._cuteOwning(address)

  @overload(QVector3D, QVector3D, QQuick3DModel)
  @overload(QVector3D, QVector3D, NoneType)
  def rayPick(
      self,
      origin: QVector3D,
      direction: QVector3D,
      model: Optional[QQuick3DModel],
  ) -> QQuick3DPickResult:
    """
    Calls Qt's 'QQuick3DPickResult QQuick3DViewport::rayPick(const QVector3D
    &origin, const QVector3D &direction, QQuick3DModel *model) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#rayPick

    Parameters
    ----------

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    model : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuick3DPickResult
      A new cute QQuick3DPickResult around the copy Qt gave back. Python owns
      it.
    """
    #  QQuick3DPickResult QQuick3DViewport::rayPick(const QVector3D &origin,
    #      const QVector3D &direction, QQuick3DModel *model) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport7rayPickERK9QVector3DS2_P13QQuick3DMod'
        'el',
        self._valueOf(origin), self._valueOf(direction),
        self._addressOf(model),
    )
    from . import QQuick3DPickResult
    return QQuick3DPickResult._cuteOwning(address)

  @overload(QVector3D, QVector3D)
  def rayPickAll(
      self,
      origin: QVector3D,
      direction: QVector3D,
  ) -> QList[QQuick3DPickResult]:
    """
    Calls Qt's 'QList<QQuick3DPickResult> QQuick3DViewport::rayPickAll(const
    QVector3D &origin, const QVector3D &direction) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#rayPickAll

    Parameters
    ----------

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QList[QQuick3DPickResult]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuick3DPickResult> QQuick3DViewport::rayPickAll(const QVector3D
    #      &origin, const QVector3D &direction) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport10rayPickAllERK9QVector3DS2_',
        self._valueOf(origin), self._valueOf(direction),
    )
    from . import QQuick3DPickResult
    return QList[QQuick3DPickResult]._cuteOwning(address)

  @overload(QVector3D, float)
  @overload(QVector3D, float, QQuick3DModel)
  @overload(QVector3D, float, NoneType)
  def closestPointPick(
      self,
      origin: QVector3D,
      radius: float,
      model: Optional[QQuick3DModel] = None,
  ) -> QQuick3DPickResult:
    """
    Calls Qt's 'QQuick3DPickResult QQuick3DViewport::closestPointPick(const
    QVector3D &origin, float radius, QQuick3DModel *model) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#closestPointPick

    Parameters
    ----------

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    radius : float
      Passed on as it is.

    model : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QQuick3DPickResult
      A new cute QQuick3DPickResult around the copy Qt gave back. Python owns
      it.
    """
    #  QQuick3DPickResult QQuick3DViewport::closestPointPick(const QVector3D
    #      &origin, float radius, QQuick3DModel *model) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport16closestPointPickERK9QVector3DfP13QQu'
        'ick3DModel',
        self._valueOf(origin), radius, self._addressOf(model),
    )
    from . import QQuick3DPickResult
    return QQuick3DPickResult._cuteOwning(address)

  @overload(QPointF, QPointF)
  def pickInRect(
      self,
      start: QPointF,
      end: QPointF,
  ) -> QList[QQuick3DObject]:
    """
    Calls Qt's 'QList<QQuick3DObject *> QQuick3DViewport::pickInRect(const
    QPointF &start, const QPointF &end) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#pickInRect

    Parameters
    ----------

    start : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    end : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QList[QQuick3DObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuick3DObject *> QQuick3DViewport::pickInRect(const QPointF
    #      &start, const QPointF &end) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport10pickInRectERK7QPointFS2_',
        self._valueOf(start, 'QPointF'), self._valueOf(end, 'QPointF'),
    )
    from . import QQuick3DObject
    return QList[QQuick3DObject]._cuteOwning(address)

  def explicitTextureWidth(self) -> int:
    """
    Calls Qt's 'int QQuick3DViewport::explicitTextureWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#explicitTextureWidth
    """
    #  int QQuick3DViewport::explicitTextureWidth() const
    return self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport20explicitTextureWidthEv',
    )

  def explicitTextureHeight(self) -> int:
    """
    Calls Qt's 'int QQuick3DViewport::explicitTextureHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#explicitTextureHeight
    """
    #  int QQuick3DViewport::explicitTextureHeight() const
    return self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport21explicitTextureHeightEv',
    )

  def effectiveTextureSize(self) -> QSize:
    """
    Calls Qt's 'QSize QQuick3DViewport::effectiveTextureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#effectiveTextureSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQuick3DViewport::effectiveTextureSize() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport20effectiveTextureSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def extensionListDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DViewport::extensionListDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#extensionListDirty
    """
    #  bool QQuick3DViewport::extensionListDirty() const
    return self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport18extensionListDirtyEv',
    )

  def extensionList(self) -> QList[QQuick3DObject]:
    """
    Calls Qt's 'const QList<QQuick3DObject *>
    &QQuick3DViewport::extensionList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#extensionList

    Returns
    -------

    QList[QQuick3DObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QQuick3DObject *> &QQuick3DViewport::extensionList() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport13extensionListEv',
    )
    from . import QQuick3DObject
    return QList[QQuick3DObject]._cuteOwning(address)

  def isXrViewInstance(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DViewport::isXrViewInstance() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#isXrViewInstance
    """
    #  bool QQuick3DViewport::isXrViewInstance() const
    return self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport16isXrViewInstanceEv',
    )

  def renderOverrides(self) -> RenderOverrides:
    """
    Calls Qt's 'RenderOverrides QQuick3DViewport::renderOverrides() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#renderOverrides

    Returns
    -------

    RenderOverrides
      The value standing for the combination Qt gave back.
    """
    #  RenderOverrides QQuick3DViewport::renderOverrides() const
    return QQuick3DViewport.RenderOverrides(self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport15renderOverridesEv',
    ))

  def getRenderer(self) -> Optional[QQuick3DSceneRenderer]:
    """
    Calls Qt's 'QQuick3DSceneRenderer *QQuick3DViewport::getRenderer()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#getRenderer

    Returns
    -------

    Optional[QQuick3DSceneRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DSceneRenderer *QQuick3DViewport::getRenderer() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport11getRendererEv',
    )
    from . import QQuick3DSceneRenderer
    return QQuick3DSceneRenderer._cuteAt(address)

  def checkIsVisible(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DViewport::checkIsVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#checkIsVisible
    """
    #  bool QQuick3DViewport::checkIsVisible() const
    return self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport14checkIsVisibleEv',
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  @overload(QPointerEvent, QVector3D)
  @overload(NoneType, QVector3D)
  @overload(QPointerEvent, QVector3D, QVector3D)
  @overload(NoneType, QVector3D, QVector3D)
  def internalPick(
      self,
      event: Optional[QPointerEvent],
      origin: Optional[QVector3D] = None,
      direction: Optional[QVector3D] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QQuick3DViewport::internalPick(QPointerEvent *event,
    const QVector3D &origin, const QVector3D &direction) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#internalPick

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    origin : Optional[QVector3D]
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own. May be left out, as in Qt: a new 'QVector3D()' is then passed on.

    direction : Optional[QVector3D]
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own. May be left out, as in Qt: a new 'QVector3D()' is then passed on.
    """
    #  bool QQuick3DViewport::internalPick(QPointerEvent *event, const
    #      QVector3D &origin, const QVector3D &direction) const
    if origin is None:
      from ..QtGui import QVector3D
      origin = QVector3D()
    if direction is None:
      from ..QtGui import QVector3D
      direction = QVector3D()
    return self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport12internalPickEP13QPointerEventRK9QVec'
        'tor3DS4_',
        self._addressOf(event), self._valueOf(origin),
        self._valueOf(direction),
    )

  @overload(QQuick3DMaterial)
  @overload(NoneType)
  def getSubSceneRootItem(
      self,
      material: Optional[QQuick3DMaterial],
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuick3DViewport::getSubSceneRootItem(QQuick3DMaterial *material)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#getSubSceneRootItem

    Parameters
    ----------

    material : Optional[QQuick3DMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuick3DViewport::getSubSceneRootItem(QQuick3DMaterial
    #      *material) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport19getSubSceneRootItemEP16QQuick3DMater'
        'ial',
        self._addressOf(material),
    )
    return QQuickItem._cuteAt(address)

  @overload(QSSGRenderPickResult)
  def processPickResult(
      self,
      pickResult: QSSGRenderPickResult,
  ) -> QQuick3DPickResult:
    """
    Calls Qt's 'QQuick3DPickResult QQuick3DViewport::processPickResult(const
    QSSGRenderPickResult &pickResult) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#processPickResult

    Parameters
    ----------

    pickResult : QSSGRenderPickResult
      Passed on as a value: Qt reads the C++ QSSGRenderPickResult, which
      stays Python's own.

    Returns
    -------

    QQuick3DPickResult
      A new cute QQuick3DPickResult around the copy Qt gave back. Python owns
      it.
    """
    #  QQuick3DPickResult QQuick3DViewport::processPickResult(const
    #      QSSGRenderPickResult &pickResult) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport17processPickResultERK20QSSGRenderPick'
        'Result',
        self._valueOf(pickResult),
    )
    from . import QQuick3DPickResult
    return QQuick3DPickResult._cuteOwning(address)

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def findFrontendNode(
      self,
      backendObject: Optional[QSSGRenderGraphObject],
  ) -> Optional[QQuick3DObject]:
    """
    Calls Qt's 'QQuick3DObject *QQuick3DViewport::findFrontendNode(const
    QSSGRenderGraphObject *backendObject) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#findFrontendNode

    Parameters
    ----------

    backendObject : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuick3DObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DObject *QQuick3DViewport::findFrontendNode(const
    #      QSSGRenderGraphObject *backendObject) const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport16findFrontendNodeEPK21QSSGRenderGraph'
        'Object',
        self._addressOf(backendObject),
    )
    from . import QQuick3DObject
    return QQuick3DObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_camera.SET
  def _setM_camera(self, value: QQuick3DCamera) -> None:
    """
    Writes Qt's data member 'QQuick3DCamera * QQuick3DViewport::m_camera'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuick3DCamera
    if not isinstance(value, (QQuick3DCamera, NoneType)):
      raise TypeException('m_camera', value, QQuick3DCamera, NoneType)
    #  writes the data member QQuick3DCamera * QQuick3DViewport::m_camera
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport8m_camera', self._addressOf(value),
    )

  @m_environment.SET
  def _setM_environment(self, value: QQuick3DSceneEnvironment) -> None:
    """
    Writes Qt's data member 'QQuick3DSceneEnvironment *
    QQuick3DViewport::m_environment'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DSceneEnvironment
    if not isinstance(value, (QQuick3DSceneEnvironment, NoneType)):
      raise TypeException(
          'm_environment', value, QQuick3DSceneEnvironment, NoneType)
    #  writes the data member QQuick3DSceneEnvironment *
    #      QQuick3DViewport::m_environment
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport13m_environment',
        self._addressOf(value),
    )

  @m_sceneRoot.SET
  def _setM_sceneRoot(self, value: QQuick3DSceneRootNode) -> None:
    """
    Writes Qt's data member 'QQuick3DSceneRootNode *
    QQuick3DViewport::m_sceneRoot'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DSceneRootNode
    if not isinstance(value, (QQuick3DSceneRootNode, NoneType)):
      raise TypeException(
          'm_sceneRoot', value, QQuick3DSceneRootNode, NoneType)
    #  writes the data member QQuick3DSceneRootNode *
    #      QQuick3DViewport::m_sceneRoot
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport11m_sceneRoot', self._addressOf(value),
    )

  @m_importScene.SET
  def _setM_importScene(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QQuick3DViewport::m_importScene'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_importScene', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QQuick3DViewport::m_importScene
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport13m_importScene',
        self._addressOf(value),
    )

  @m_node.SET
  def _setM_node(self, value: SGFramebufferObjectNode) -> None:
    """
    Writes Qt's data member 'SGFramebufferObjectNode *
    QQuick3DViewport::m_node'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import SGFramebufferObjectNode
    if not isinstance(value, (SGFramebufferObjectNode, NoneType)):
      raise TypeException('m_node', value, SGFramebufferObjectNode, NoneType)
    #  writes the data member SGFramebufferObjectNode *
    #      QQuick3DViewport::m_node
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport6m_node', self._addressOf(value),
    )

  @m_renderNode.SET
  def _setM_renderNode(self, value: QQuick3DSGRenderNode) -> None:
    """
    Writes Qt's data member 'QQuick3DSGRenderNode *
    QQuick3DViewport::m_renderNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DSGRenderNode
    if not isinstance(value, (QQuick3DSGRenderNode, NoneType)):
      raise TypeException(
          'm_renderNode', value, QQuick3DSGRenderNode, NoneType)
    #  writes the data member QQuick3DSGRenderNode *
    #      QQuick3DViewport::m_renderNode
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport12m_renderNode',
        self._addressOf(value),
    )

  @m_directRenderer.SET
  def _setM_directRenderer(self, value: QQuick3DSGDirectRenderer) -> None:
    """
    Writes Qt's data member 'QQuick3DSGDirectRenderer *
    QQuick3DViewport::m_directRenderer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DSGDirectRenderer
    if not isinstance(value, (QQuick3DSGDirectRenderer, NoneType)):
      raise TypeException(
          'm_directRenderer', value, QQuick3DSGDirectRenderer, NoneType)
    #  writes the data member QQuick3DSGDirectRenderer *
    #      QQuick3DViewport::m_directRenderer
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport16m_directRenderer',
        self._addressOf(value),
    )

  @m_renderModeDirty.SET
  def _setM_renderModeDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DViewport::m_renderModeDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_renderModeDirty', value, bool)
    #  writes the data member bool QQuick3DViewport::m_renderModeDirty
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport17m_renderModeDirty', value,
    )

  @m_renderMode.SET
  def _setM_renderMode(self, value: RenderMode) -> None:
    """
    Writes Qt's data member 'QQuick3DViewport::RenderMode
    QQuick3DViewport::m_renderMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DViewport.RenderMode):
      raise TypeException('m_renderMode', value, QQuick3DViewport.RenderMode)
    #  writes the data member RenderMode QQuick3DViewport::m_renderMode
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport12m_renderMode', value.value,
    )

  @m_renderFormat.SET
  def _setM_renderFormat(
      self,
      value: QQuickShaderEffectSource.Format,
  ) -> None:
    """
    Writes Qt's data member 'QQuickShaderEffectSource::Format
    QQuick3DViewport::m_renderFormat'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShaderEffectSource.Format):
      raise TypeException(
          'm_renderFormat', value, QQuickShaderEffectSource.Format)
    #  writes the data member QQuickShaderEffectSource::Format
    #      QQuick3DViewport::m_renderFormat
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport14m_renderFormat', value.value,
    )

  @m_explicitTextureWidth.SET
  def _setM_explicitTextureWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DViewport::m_explicitTextureWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_explicitTextureWidth', value, int)
    #  writes the data member int QQuick3DViewport::m_explicitTextureWidth
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport22m_explicitTextureWidth', value,
    )

  @m_explicitTextureHeight.SET
  def _setM_explicitTextureHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DViewport::m_explicitTextureHeight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_explicitTextureHeight', value, int)
    #  writes the data member int QQuick3DViewport::m_explicitTextureHeight
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport23m_explicitTextureHeight', value,
    )

  @m_effectiveTextureSize.SET
  def _setM_effectiveTextureSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuick3DViewport::m_effectiveTextureSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_effectiveTextureSize', value, QSize)
    #  writes the data member QSize QQuick3DViewport::m_effectiveTextureSize
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport22m_effectiveTextureSize',
        self._valueOf(value),
    )

  @m_widthMultiplier.SET
  def _setM_widthMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DViewport::m_widthMultiplier'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_widthMultiplier', value, int, float)
    #  writes the data member float QQuick3DViewport::m_widthMultiplier
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport17m_widthMultiplier', value,
    )

  @m_heightMultiplier.SET
  def _setM_heightMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DViewport::m_heightMultiplier'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_heightMultiplier', value, int, float)
    #  writes the data member float QQuick3DViewport::m_heightMultiplier
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport18m_heightMultiplier', value,
    )

  @m_renderStats.SET
  def _setM_renderStats(self, value: QQuick3DRenderStats) -> None:
    """
    Writes Qt's data member 'QQuick3DRenderStats *
    QQuick3DViewport::m_renderStats'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DRenderStats
    if not isinstance(value, (QQuick3DRenderStats, NoneType)):
      raise TypeException(
          'm_renderStats', value, QQuick3DRenderStats, NoneType)
    #  writes the data member QQuick3DRenderStats *
    #      QQuick3DViewport::m_renderStats
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport13m_renderStats',
        self._addressOf(value),
    )

  @m_enableInputProcessing.SET
  def _setM_enableInputProcessing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DViewport::m_enableInputProcessing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enableInputProcessing', value, bool)
    #  writes the data member bool QQuick3DViewport::m_enableInputProcessing
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport23m_enableInputProcessing', value,
    )

  @m_lightmapBaker.SET
  def _setM_lightmapBaker(self, value: QQuick3DLightmapBaker) -> None:
    """
    Writes Qt's data member 'QQuick3DLightmapBaker *
    QQuick3DViewport::m_lightmapBaker'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DLightmapBaker
    if not isinstance(value, (QQuick3DLightmapBaker, NoneType)):
      raise TypeException(
          'm_lightmapBaker', value, QQuick3DLightmapBaker, NoneType)
    #  writes the data member QQuick3DLightmapBaker *
    #      QQuick3DViewport::m_lightmapBaker
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport15m_lightmapBaker',
        self._addressOf(value),
    )

  @m_extensions.SET
  def _setM_extensions(self, value: QList[QQuick3DObject]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DObject *>
    QQuick3DViewport::m_extensions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DObject
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DObject](value)
    if not isinstance(value, QList[QQuick3DObject]):
      raise TypeException('m_extensions', value, QList[QQuick3DObject])
    #  writes the data member QList<QQuick3DObject *>
    #      QQuick3DViewport::m_extensions
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport12m_extensions', self._valueOf(value),
    )

  @m_extensionListDirty.SET
  def _setM_extensionListDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DViewport::m_extensionListDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_extensionListDirty', value, bool)
    #  writes the data member bool QQuick3DViewport::m_extensionListDirty
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport20m_extensionListDirty', value,
    )

  @m_isXrViewInstance.SET
  def _setM_isXrViewInstance(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DViewport::m_isXrViewInstance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isXrViewInstance', value, bool)
    #  writes the data member bool QQuick3DViewport::m_isXrViewInstance
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport18m_isXrViewInstance', value,
    )

  @m_visibilityChanged.SET
  def _setM_visibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DViewport::m_visibilityChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visibilityChanged', value, bool)
    #  writes the data member bool QQuick3DViewport::m_visibilityChanged
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport19m_visibilityChanged', value,
    )

  @m_syntheticTouchDevice.SET
  def _setM_syntheticTouchDevice(self, value: QPointingDevice) -> None:
    """
    Writes Qt's data member 'QPointingDevice *
    QQuick3DViewport::m_syntheticTouchDevice'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QPointingDevice
    if not isinstance(value, (QPointingDevice, NoneType)):
      raise TypeException(
          'm_syntheticTouchDevice', value, QPointingDevice, NoneType)
    #  writes the data member QPointingDevice *
    #      QQuick3DViewport::m_syntheticTouchDevice
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport22m_syntheticTouchDevice',
        self._addressOf(value),
    )

  @m_prevMousePos.SET
  def _setM_prevMousePos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuick3DViewport::m_prevMousePos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_prevMousePos', value, QPointF)
    #  writes the data member QPointF QQuick3DViewport::m_prevMousePos
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport14m_prevMousePos',
        self._valueOf(value, 'QPointF'),
    )

  @m_renderOverrides.SET
  def _setM_renderOverrides(self, value: RenderOverrides) -> None:
    """
    Writes Qt's data member 'QQuick3DViewport::RenderOverrides
    QQuick3DViewport::m_renderOverrides'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DViewport.RenderOverrides):
      raise TypeException(
          'm_renderOverrides', value, QQuick3DViewport.RenderOverrides)
    #  writes the data member RenderOverrides
    #      QQuick3DViewport::m_renderOverrides
    self.uglySide.call(
        'ritual_set_16QQuick3DViewport17m_renderOverrides', value.value,
    )

  @profilingId.SET
  def _setProfilingId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DViewport::profilingId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('profilingId', value, int)
    #  writes the data member int QQuick3DViewport::profilingId
    self.uglySide.call('ritual_set_16QQuick3DViewport11profilingId', value)

  @overload(QQuickItem, QPointF, int, bool)
  @overload(NoneType, QPointF, int, bool)
  def setTouchpoint(
      self,
      target: Optional[QQuickItem],
      position: QPointF,
      pointId: int,
      active: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::setTouchpoint(QQuickItem *target,
    const QPointF &position, int pointId, bool active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setTouchpoint

    Parameters
    ----------

    target : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pointId : int
      Passed on as it is.

    active : bool
      Passed on as it is.
    """
    #  void QQuick3DViewport::setTouchpoint(QQuickItem *target, const QPointF
    #      &position, int pointId, bool active)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport13setTouchpointEP10QQuickItemRK7QPointF'
        'ib',
        self._addressOf(target), self._valueOf(position, 'QPointF'), pointId,
        active,
    )

  @overload(RenderOverrides)
  def setRenderOverrides(self, newRenderOverrides: RenderOverrides) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::setRenderOverrides(RenderOverrides
    newRenderOverrides)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setRenderOverrides

    Parameters
    ----------

    newRenderOverrides : RenderOverrides
      Passed on as its number.
    """
    #  void QQuick3DViewport::setRenderOverrides(RenderOverrides
    #      newRenderOverrides)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport18setRenderOverridesE6QFlagsINS_14Rende'
        'rOverrideEE',
        newRenderOverrides.value,
    )

  @overload(QQuick3DCamera)
  @overload(NoneType)
  def setCamera(self, camera: Optional[QQuick3DCamera]) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::setCamera(QQuick3DCamera *camera)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#setCamera

    Parameters
    ----------

    camera : Optional[QQuick3DCamera]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DViewport::setCamera(QQuick3DCamera *camera)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport9setCameraEP14QQuick3DCamera',
        self._addressOf(camera),
    )

  @overload(QQuick3DSceneEnvironment)
  @overload(NoneType)
  def setEnvironment(
      self,
      environment: Optional[QQuick3DSceneEnvironment],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DViewport::setEnvironment(QQuick3DSceneEnvironment *environment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setEnvironment

    Parameters
    ----------

    environment : Optional[QQuick3DSceneEnvironment]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DViewport::setEnvironment(QQuick3DSceneEnvironment
    #      *environment)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport14setEnvironmentEP24QQuick3DSceneEnviro'
        'nment',
        self._addressOf(environment),
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setImportScene(self, inScene: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::setImportScene(QQuick3DNode
    *inScene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setImportScene

    Parameters
    ----------

    inScene : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DViewport::setImportScene(QQuick3DNode *inScene)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport14setImportSceneEP12QQuick3DNode',
        self._addressOf(inScene),
    )

  @overload(RenderMode)
  def setRenderMode(self, renderMode: RenderMode) -> None:
    """
    Calls Qt's 'void
    QQuick3DViewport::setRenderMode(QQuick3DViewport::RenderMode
    renderMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setRenderMode

    Parameters
    ----------

    renderMode : RenderMode
      Passed on as its number.
    """
    #  void QQuick3DViewport::setRenderMode(QQuick3DViewport::RenderMode
    #      renderMode)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport13setRenderModeENS_10RenderModeE',
        renderMode.value,
    )

  @overload(QQuickShaderEffectSource.Format)
  def setRenderFormat(self, format: QQuickShaderEffectSource.Format) -> None:
    """
    Calls Qt's 'void
    QQuick3DViewport::setRenderFormat(QQuickShaderEffectSource::Format
    format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setRenderFormat

    Parameters
    ----------

    format : QQuickShaderEffectSource.Format
      Passed on as its number.
    """
    #  void
    #      QQuick3DViewport::setRenderFormat(QQuickShaderEffectSource::Format
    #      format)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport15setRenderFormatEN24QQuickShaderEffect'
        'Source6FormatE',
        format.value,
    )

  @overload(int)
  def setExplicitTextureWidth(self, width: int) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::setExplicitTextureWidth(int width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setExplicitTextureWidth

    Parameters
    ----------

    width : int
      Passed on as it is.
    """
    #  void QQuick3DViewport::setExplicitTextureWidth(int width)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport23setExplicitTextureWidthEi', width,
    )

  @overload(int)
  def setExplicitTextureHeight(self, height: int) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::setExplicitTextureHeight(int height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setExplicitTextureHeight

    Parameters
    ----------

    height : int
      Passed on as it is.
    """
    #  void QQuick3DViewport::setExplicitTextureHeight(int height)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport24setExplicitTextureHeightEi', height,
    )

  @overload(bool)
  def setGlobalPickingEnabled(self, isEnabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::setGlobalPickingEnabled(bool
    isEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setGlobalPickingEnabled

    Parameters
    ----------

    isEnabled : bool
      Passed on as it is.
    """
    #  void QQuick3DViewport::setGlobalPickingEnabled(bool isEnabled)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport23setGlobalPickingEnabledEb', isEnabled,
    )

  @overload(object, int)
  def setMultiViewCameras(self, firstCamera: object, count: int) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::setMultiViewCameras(QQuick3DCamera
    **firstCamera, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setMultiViewCameras

    Parameters
    ----------

    firstCamera : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    count : int
      Passed on as it is.
    """
    #  void QQuick3DViewport::setMultiViewCameras(QQuick3DCamera
    #      **firstCamera, int count)
    firstCamera = self._memoryOf(firstCamera, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport19setMultiViewCamerasEPP14QQuick3DCamer'
        'ai',
        firstCamera[0], count,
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DViewport::QQuick3DViewport(QQuickItem *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#QQuick3DViewport

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DViewport::QQuick3DViewport(QQuickItem *parent)
    self._noteCreation(QQuick3DViewport, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN16QQuick3DViewportC1EP10QQuickItem',
        self._addressOf(parent),
    ))

  @overload(PrivateInstanceType)
  @overload(PrivateInstanceType, QQuickItem)
  @overload(PrivateInstanceType, NoneType)
  def __init__(
      self,
      type: PrivateInstanceType,
      parent: Optional[QQuickItem] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DViewport::QQuick3DViewport(PrivateInstanceType type, QQuickItem
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#QQuick3DViewport

    Parameters
    ----------

    type : PrivateInstanceType
      Passed on as its number.

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DViewport::QQuick3DViewport(PrivateInstanceType type,
    #      QQuickItem *parent)
    self._noteCreation(QQuick3DViewport, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN16QQuick3DViewportC1ENS_19PrivateInstanceTypeEP10QQuickIt'
        'em',
        type.value, self._addressOf(parent),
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

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::releaseResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#releaseResources
    """
    #  void QQuick3DViewport::releaseResources()
    ritual = 'ritual_ZN16QQuick3DViewport16releaseResourcesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuick3DViewport16releaseResourcesEv'
    self.uglySide.call(ritual)

  @overload(QVector3D, QVector3D, QPointerEvent)
  @overload(QVector3D, QVector3D, NoneType)
  def processPointerEventFromRay(
      self,
      origin: QVector3D,
      direction: QVector3D,
      event: Optional[QPointerEvent],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::processPointerEventFromRay(const
    QVector3D &origin, const QVector3D &direction, QPointerEvent *event)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#processPointerEventFromRay

    Parameters
    ----------

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DViewport::processPointerEventFromRay(const QVector3D
    #      &origin, const QVector3D &direction, QPointerEvent *event) const
    self.uglySide.call(
        'ritual_ZNK16QQuick3DViewport26processPointerEventFromRayERK9QVecto'
        'r3DS2_P13QPointerEvent',
        self._valueOf(origin), self._valueOf(direction),
        self._addressOf(event),
    )

  @overload(QSinglePointEvent, QVector3D, QVector3D)
  @overload(NoneType, QVector3D, QVector3D)
  def singlePointPick(
      self,
      event: Optional[QSinglePointEvent],
      origin: QVector3D,
      direction: QVector3D,
  ) -> bool:
    """
    Calls Qt's 'bool QQuick3DViewport::singlePointPick(QSinglePointEvent
    *event, const QVector3D &origin, const QVector3D &direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#singlePointPick

    Parameters
    ----------

    event : Optional[QSinglePointEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  bool QQuick3DViewport::singlePointPick(QSinglePointEvent *event, const
    #      QVector3D &origin, const QVector3D &direction)
    return self.uglySide.call(
        'ritual_ZN16QQuick3DViewport15singlePointPickEP17QSinglePointEventR'
        'K9QVector3DS4_',
        self._addressOf(event), self._valueOf(origin),
        self._valueOf(direction),
    )

  def maybeLightmapBaker(self) -> Optional[QQuick3DLightmapBaker]:
    """
    Calls Qt's 'QQuick3DLightmapBaker
    *QQuick3DViewport::maybeLightmapBaker()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#maybeLightmapBaker

    Returns
    -------

    Optional[QQuick3DLightmapBaker]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DLightmapBaker *QQuick3DViewport::maybeLightmapBaker()
    address = self.uglySide.call(
        'ritual_ZN16QQuick3DViewport18maybeLightmapBakerEv',
    )
    from . import QQuick3DLightmapBaker
    return QQuick3DLightmapBaker._cuteAt(address)

  def lightmapBaker(self) -> Optional[QQuick3DLightmapBaker]:
    """
    Calls Qt's 'QQuick3DLightmapBaker *QQuick3DViewport::lightmapBaker()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#lightmapBaker

    Returns
    -------

    Optional[QQuick3DLightmapBaker]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DLightmapBaker *QQuick3DViewport::lightmapBaker()
    address = self.uglySide.call(
        'ritual_ZN16QQuick3DViewport13lightmapBakerEv',
    )
    from . import QQuick3DLightmapBaker
    return QQuick3DLightmapBaker._cuteAt(address)

  def bakeLightmap(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::bakeLightmap()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#bakeLightmap
    """
    #  void QQuick3DViewport::bakeLightmap()
    self.uglySide.call('ritual_ZN16QQuick3DViewport12bakeLightmapEv')

  def denoiseLightmap(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::denoiseLightmap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#denoiseLightmap
    """
    #  void QQuick3DViewport::denoiseLightmap()
    self.uglySide.call('ritual_ZN16QQuick3DViewport15denoiseLightmapEv')

  def clearExtensionListDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::clearExtensionListDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#clearExtensionListDirty
    """
    #  void QQuick3DViewport::clearExtensionListDirty()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport23clearExtensionListDirtyEv',
    )

  def rebuildExtensionList(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::rebuildExtensionList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#rebuildExtensionList
    """
    #  void QQuick3DViewport::rebuildExtensionList()
    self.uglySide.call('ritual_ZN16QQuick3DViewport20rebuildExtensionListEv')

  @overload(QRectF, QRectF)
  def geometryChange(self, newGeometry: QRectF, oldGeometry: QRectF) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::geometryChange(const QRectF
    &newGeometry, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#geometryChange

    Parameters
    ----------

    newGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuick3DViewport::geometryChange(const QRectF &newGeometry, const
    #      QRectF &oldGeometry)
    ritual = 'ritual_ZN16QQuick3DViewport14geometryChangeERK6QRectFS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuick3DViewport14geometryChangeERK6QRectFS2_'
    self.uglySide.call(
        ritual, self._valueOf(newGeometry), self._valueOf(oldGeometry),
    )

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  def updatePaintNode(
      self,
      node: Optional[QSGNode],
      a1: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuick3DViewport::updatePaintNode(QSGNode *a0,
    UpdatePaintNodeData *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#updatePaintNode

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QQuickItem.UpdatePaintNodeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuick3DViewport::updatePaintNode(QSGNode *a0,
    #      UpdatePaintNodeData *a1)
    ritual = (
        'ritual_ZN16QQuick3DViewport15updatePaintNodeEP7QSGNodePN10QQuickIt'
        'em19UpdatePaintNodeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuick3DViewport15updatePaintNodeEP7QSGNodePN10QQ'
          'uickItem19UpdatePaintNodeDataE')
    address = self.uglySide.call(
        ritual, self._addressOf(node, 'QSGNode'), self._addressOf(a1),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def itemChange(
      self,
      change: QQuickItem.ItemChange,
      value: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::itemChange(QQuickItem::ItemChange
    change, const QQuickItem::ItemChangeData &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#itemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    value : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuick3DViewport::itemChange(QQuickItem::ItemChange change, const
    #      QQuickItem::ItemChangeData &value)
    ritual = (
        'ritual_ZN16QQuick3DViewport10itemChangeEN10QQuickItem10ItemChangeE'
        'RKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuick3DViewport10itemChangeEN10QQuickItem10ItemC'
          'hangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QQuick3DViewport::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuick3DViewport::event(QEvent *a0)
    ritual = 'ritual_ZN16QQuick3DViewport5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuick3DViewport5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#componentComplete
    """
    #  void QQuick3DViewport::componentComplete()
    ritual = 'ritual_ZN16QQuick3DViewport17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuick3DViewport17componentCompleteEv'
    self.uglySide.call(ritual)

  def cleanupDirectRenderer(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::cleanupDirectRenderer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#cleanupDirectRenderer
    """
    #  void QQuick3DViewport::cleanupDirectRenderer()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport21cleanupDirectRendererEv',
    )

  def invalidateSceneGraph(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::invalidateSceneGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#invalidateSceneGraph
    """
    #  void QQuick3DViewport::invalidateSceneGraph()
    self.uglySide.call('ritual_ZN16QQuick3DViewport20invalidateSceneGraphEv')

  def updateInputProcessing(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::updateInputProcessing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#updateInputProcessing
    """
    #  void QQuick3DViewport::updateInputProcessing()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport21updateInputProcessingEv',
    )

  def onReleaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::onReleaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#onReleaseCachedResources
    """
    #  void QQuick3DViewport::onReleaseCachedResources()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport24onReleaseCachedResourcesEv',
    )

  def cameraChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::cameraChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#cameraChanged
    """
    #  void QQuick3DViewport::cameraChanged()
    self.uglySide.call('ritual_ZN16QQuick3DViewport13cameraChangedEv')

  def environmentChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::environmentChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#environmentChanged
    """
    #  void QQuick3DViewport::environmentChanged()
    self.uglySide.call('ritual_ZN16QQuick3DViewport18environmentChangedEv')

  def sceneChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::sceneChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dviewport.html#sceneChanged
    """
    #  void QQuick3DViewport::sceneChanged()
    self.uglySide.call('ritual_ZN16QQuick3DViewport12sceneChangedEv')

  def importSceneChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::importSceneChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#importSceneChanged
    """
    #  void QQuick3DViewport::importSceneChanged()
    self.uglySide.call('ritual_ZN16QQuick3DViewport18importSceneChangedEv')

  def renderModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::renderModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#renderModeChanged
    """
    #  void QQuick3DViewport::renderModeChanged()
    self.uglySide.call('ritual_ZN16QQuick3DViewport17renderModeChangedEv')

  def renderFormatChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::renderFormatChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#renderFormatChanged
    """
    #  void QQuick3DViewport::renderFormatChanged()
    self.uglySide.call('ritual_ZN16QQuick3DViewport19renderFormatChangedEv')

  def explicitTextureWidthChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::explicitTextureWidthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#explicitTextureWidthChanged
    """
    #  void QQuick3DViewport::explicitTextureWidthChanged()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport27explicitTextureWidthChangedEv',
    )

  def explicitTextureHeightChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::explicitTextureHeightChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#explicitTextureHeightChanged
    """
    #  void QQuick3DViewport::explicitTextureHeightChanged()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport28explicitTextureHeightChangedEv',
    )

  def effectiveTextureSizeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::effectiveTextureSizeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#effectiveTextureSizeChanged
    """
    #  void QQuick3DViewport::effectiveTextureSizeChanged()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport27effectiveTextureSizeChangedEv',
    )

  def renderOverridesChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::renderOverridesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#renderOverridesChanged
    """
    #  void QQuick3DViewport::renderOverridesChanged()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport22renderOverridesChangedEv',
    )

  def updateDynamicTextures(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::updateDynamicTextures()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#updateDynamicTextures
    """
    #  void QQuick3DViewport::updateDynamicTextures()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport21updateDynamicTexturesEv',
    )

  @overload(QSGNode)
  @overload(NoneType)
  def setupOffscreenRenderer(
      self,
      node: Optional[QSGNode],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuick3DViewport::setupOffscreenRenderer(QSGNode
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setupOffscreenRenderer

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuick3DViewport::setupOffscreenRenderer(QSGNode *node)
    address = self.uglySide.call(
        'ritual_ZN16QQuick3DViewport22setupOffscreenRendererEP7QSGNode',
        self._addressOf(node, 'QSGNode'),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  @overload(QSGNode)
  @overload(NoneType)
  def setupInlineRenderer(
      self,
      node: Optional[QSGNode],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuick3DViewport::setupInlineRenderer(QSGNode
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setupInlineRenderer

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuick3DViewport::setupInlineRenderer(QSGNode *node)
    address = self.uglySide.call(
        'ritual_ZN16QQuick3DViewport19setupInlineRendererEP7QSGNode',
        self._addressOf(node, 'QSGNode'),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  @overload(RenderMode)
  def setupDirectRenderer(self, mode: RenderMode) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::setupDirectRenderer(RenderMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#setupDirectRenderer

    Parameters
    ----------

    mode : RenderMode
      Passed on as its number.
    """
    #  void QQuick3DViewport::setupDirectRenderer(RenderMode mode)
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport19setupDirectRendererENS_10RenderModeE',
        mode.value,
    )

  @overload(QQuick3DObject)
  @overload(NoneType)
  @overload(QQuick3DObject, QQuick3DSceneManager)
  @overload(QQuick3DObject, NoneType)
  @overload(NoneType, QQuick3DSceneManager)
  @overload(NoneType, NoneType)
  def findChildSceneManager(
      self,
      inObject: Optional[QQuick3DObject],
      manager: Optional[QQuick3DSceneManager] = None,
  ) -> Optional[QQuick3DSceneManager]:
    """
    Calls Qt's 'QQuick3DSceneManager
    *QQuick3DViewport::findChildSceneManager(QQuick3DObject *inObject,
    QQuick3DSceneManager *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html#findChildSceneManager

    Parameters
    ----------

    inObject : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    manager : Optional[QQuick3DSceneManager]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QQuick3DSceneManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DSceneManager
    #      *QQuick3DViewport::findChildSceneManager(QQuick3DObject *inObject,
    #      QQuick3DSceneManager *manager)
    address = self.uglySide.call(
        'ritual_ZN16QQuick3DViewport21findChildSceneManagerEP14QQuick3DObje'
        'ctP20QQuick3DSceneManager',
        self._addressOf(inObject), self._addressOf(manager),
    )
    from . import QQuick3DSceneManager
    return QQuick3DSceneManager._cuteAt(address)

  def updateSceneManagerForImportScene(self) -> None:
    """
    Calls Qt's 'void QQuick3DViewport::updateSceneManagerForImportScene()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dviewport.html
    """
    #  void QQuick3DViewport::updateSceneManagerForImportScene()
    self.uglySide.call(
        'ritual_ZN16QQuick3DViewport32updateSceneManagerForImportSceneEv',
    )

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuick3DViewport::data()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DViewport.data' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuick3DViewport::data()': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def extensions(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DObject> QQuick3DViewport::extensions()':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DViewport.extensions' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuick3DObject> QQuick3DViewport::extensions()': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def forwardEventToSubscenes(*__, **_) -> Never:
    """
    Qt's 'bool QQuick3DViewport::forwardEventToSubscenes(QPointerEvent
    *event, bool useRayPicking, QQuick3DSceneRenderer *renderer, const
    QFlatMap<QQuickItem *, SubsceneInfo> &visitedSubscenes) const': names
    'QFlatMap<QQuickItem *, QQuick3DViewport::SubsceneInfo>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQuick3DViewport.forwardEventToSubscenes' has no cute function "
        "yet. Qt's 'bool "
        "QQuick3DViewport::forwardEventToSubscenes(QPointerEvent *event, "
        "bool useRayPicking, QQuick3DSceneRenderer *renderer, const "
        "QFlatMap<QQuickItem *, SubsceneInfo> &visitedSubscenes) const': "
        "names 'QFlatMap<QQuickItem *, QQuick3DViewport::SubsceneInfo>', "
        "which has no cute class yet.")

  @staticmethod
  def getItemAndPosition(*__, **_) -> Never:
    """
    Qt's 'QPair<QQuickItem *, QPointF>
    QQuick3DViewport::getItemAndPosition(const QSSGRenderPickResult
    &pickResult) const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DViewport.getItemAndPosition' has no cute function yet. "
        "Qt's 'QPair<QQuickItem *, QPointF> "
        "QQuick3DViewport::getItemAndPosition(const QSSGRenderPickResult "
        "&pickResult) const': gives a type Python has no way to take yet.")

  @staticmethod
  def getNearestPickResult(*__, **_) -> Never:
    """
    Qt's 'QQuick3DPickResult QQuick3DViewport::getNearestPickResult(const
    QVarLengthArray<QSSGRenderPickResult, 20> &pickResults) const': names
    'QVarLengthArray<QSSGRenderPickResult, 20>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuick3DViewport.getNearestPickResult' has no cute function yet. "
        "Qt's 'QQuick3DPickResult "
        "QQuick3DViewport::getNearestPickResult(const "
        "QVarLengthArray<QSSGRenderPickResult, 20> &pickResults) const': "
        "names 'QVarLengthArray<QSSGRenderPickResult, 20>', which has no "
        "cute class yet.")

  @staticmethod
  def getPickResults(*__, **_) -> Never:
    """
    - Qt's 'QVarLengthArray<QSSGRenderPickResult, 20>
      QQuick3DViewport::getPickResults(QQuick3DSceneRenderer *renderer, const
      QVector3D &origin, const QVector3D &direction) const': gives a type
      Python has no way to take yet.
    - Qt's 'QVarLengthArray<QSSGRenderPickResult, 20>
      QQuick3DViewport::getPickResults(QQuick3DSceneRenderer *renderer, const
      QEventPoint &eventPoint) const': gives a type Python has no way to take
      yet.
    """
    raise NotImplementedError(
        "'QQuick3DViewport.getPickResults' has no cute function yet. Qt's "
        "'QVarLengthArray<QSSGRenderPickResult, 20> "
        "QQuick3DViewport::getPickResults(QQuick3DSceneRenderer *renderer, "
        "const QVector3D &origin, const QVector3D &direction) const': gives "
        "a type Python has no way to take yet. Qt's "
        "'QVarLengthArray<QSSGRenderPickResult, 20> "
        "QQuick3DViewport::getPickResults(QQuick3DSceneRenderer *renderer, "
        "const QEventPoint &eventPoint) const': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def processPickedObject(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DViewport::processPickedObject(const
    QSSGRenderPickResult &pickResult, int pointIndex, QPointerEvent *event,
    QFlatMap<QQuickItem *, SubsceneInfo> &vistedSubscenes) const': names
    'QFlatMap<QQuickItem *, QQuick3DViewport::SubsceneInfo>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQuick3DViewport.processPickedObject' has no cute function yet. "
        "Qt's 'void QQuick3DViewport::processPickedObject(const "
        "QSSGRenderPickResult &pickResult, int pointIndex, QPointerEvent "
        "*event, QFlatMap<QQuickItem *, SubsceneInfo> &vistedSubscenes) "
        "const': names 'QFlatMap<QQuickItem *, "
        "QQuick3DViewport::SubsceneInfo>', which has no cute class yet.")
