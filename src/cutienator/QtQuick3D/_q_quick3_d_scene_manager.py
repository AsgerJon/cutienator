"""
QQuick3DSceneManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenemanager_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DSceneManager to be private: it declares the class in a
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

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QObject, QSet
from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQuick import QQuickWindow
  from ..QtQuick3DRuntimeRender import QSSGBufferManager
  from . import QQuick3DNode, QQuick3DObject, QQuick3DWindowAttachment
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DNode = WAIT['QQuick3DNode']
  QQuick3DObject = WAIT['QQuick3DObject']
  QQuickWindow = WAIT['QQuickWindow']
  QSSGBufferManager = WAIT['QSSGBufferManager']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DSceneManager(QObject):
  """
  The cute side of Qt's QQuick3DSceneManager: a plain Python object standing
  in front of one C++ QQuick3DSceneManager.

  It is built on the cute 'QObject', as Qt's QQuick3DSceneManager is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DSceneManager that has a ritual and that
  Python can call so far, 29 names in all: 'metaObject', 'tr', 'setWindow',
  'window', 'dirtyItem', 'requestUpdate', 'cleanup', 'polishItems',
  'forcePolish', 'sync', 'preSync', 'cleanupNodes',
  'updateDirtyResourceNodes', 'updateDirtySpatialNodes',
  'updateDiryExtensions', 'updateDirtyResourceSecondPass',
  'updateDirtyResource', 'updateDirtySpatialNode', 'updateBoundingBoxes',
  'lookUpNode', 'resourceListIndex', 'nodeListIndex', 'extensionListIndex',
  'getOrSetWindowAttachment', 'needsUpdate', 'windowChanged',
  'updateResources', 'updateNodes', 'updateExtensions'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DSceneManager that Python can read are attributes, 15 in all:
  'dirtySecondPassResources', 'dirtyBoundingBoxList', 'cleanupNodeList',
  'resourceCleanupQueue', 'parentlessItems', 'qsgDynamicTextures',
  'm_nodeMap', 'resourceLoaders', 'autoRegisteredExtensions',
  'userRenderPasses', 'm_window', 'wattached', 'inputHandlingEnabled',
  'sharedResourceRemoved', 'autoRegisteredExtensionsDirty'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DSceneManager::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DSceneManager::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DSceneManager::~QQuick3DSceneManager()': the destructor:
    Python never removes a C++ QQuick3DSceneManager.
  - Qt's 'writes the data member QPointer<QQuick3DWindowAttachment>
    QQuick3DSceneManager::wattached': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 35 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DSceneManager is created at the first use, not by
    'QQuick3DSceneManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DSceneManager.
  - Qt tells when it has removed the C++ QQuick3DSceneManager. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DSceneManager, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class ExtensionPriority(CuteNum, scoped=True):
    """
    The enum 'QQuick3DSceneManager::ExtensionPriority' of Qt, with the 2
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    RenderExtension = Kee[int](0)
    Count = Kee[int](1)

  class NodePriority(CuteNum, scoped=True):
    """
    The enum 'QQuick3DSceneManager::NodePriority' of Qt, with the 5 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Skeleton = Kee[int](0)
    Other = Kee[int](1)
    ModelWithInstanceRoot = Kee[int](2)
    Lights = Kee[int](3)
    Count = Kee[int](4)

  class ResourcePriority(CuteNum, scoped=True):
    """
    The enum 'QQuick3DSceneManager::ResourcePriority' of Qt, with the 4 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    TextureData = Kee[int](0)
    Texture = Kee[int](1)
    Other = Kee[int](2)
    Count = Kee[int](3)

  #  The classes Qt writes inside QQuick3DSceneManager, each a class in here
  #  as in C++.

  class LightmapSourceTracker(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DSceneManager::LightmapSourceTracker: a
    plain Python object standing in front of one C++
    QQuick3DSceneManager::LightmapSourceTracker.

    C++ hands a QQuick3DSceneManager::LightmapSourceTracker around as a copy,
    so every C++ QQuick3DSceneManager::LightmapSourceTracker behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DSceneManager::LightmapSourceTracker yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuick3DSceneManager::LightmapSourceTracker that Python can read are
    attributes, 2 in all: 'lightmapSource', 'isDirty'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQuick3DSceneManager::LightmapSourceTracker::~LightmapSourceTracker(
      )': the destructor: Python removes its C++
      QQuick3DSceneManager::LightmapSourceTracker by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuick3DSceneManager::LightmapSourceTracker is created at the
      first use, not by 'QQuick3DSceneManager::LightmapSourceTracker(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DSceneManager::LightmapSourceTracker back
      gives a copy the ritual made for Python, in a new cute
      QQuick3DSceneManager::LightmapSourceTracker.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DSceneManager::LightmapSourceTracker'

    #  Qt's '~QQuick3DSceneManager::LightmapSourceTracker()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuick3DSceneManager::LightmapSourceTracker behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN20QQuick3DSceneManager21LightmapSourceTrackerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DSceneManager::LightmapSourceTracker,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    lightmapSource = Field()
    isDirty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lightmapSource.GET
    def _getLightmapSource(self) -> str:
      """
      Reads Qt's data member 'QString
      QQuick3DSceneManager::LightmapSourceTracker::lightmapSource'.
      """
      #  reads the data member QString
      #      QQuick3DSceneManager::LightmapSourceTracker::lightmapSource
      return self.uglySide.call(
          'ritual_get_20QQuick3DSceneManager21LightmapSourceTracker14lightm'
          'apSource',
      )

    @isDirty.GET
    def _getIsDirty(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuick3DSceneManager::LightmapSourceTracker::isDirty'.
      """
      #  reads the data member bool
      #      QQuick3DSceneManager::LightmapSourceTracker::isDirty
      return self.uglySide.call(
          'ritual_get_20QQuick3DSceneManager21LightmapSourceTracker7isDirty',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lightmapSource.SET
    def _setLightmapSource(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQuick3DSceneManager::LightmapSourceTracker::lightmapSource'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('lightmapSource', value, str)
      #  writes the data member QString
      #      QQuick3DSceneManager::LightmapSourceTracker::lightmapSource
      self.uglySide.call(
          'ritual_set_20QQuick3DSceneManager21LightmapSourceTracker14lightm'
          'apSource',
          value,
      )

    @isDirty.SET
    def _setIsDirty(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuick3DSceneManager::LightmapSourceTracker::isDirty'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isDirty', value, bool)
      #  writes the data member bool
      #      QQuick3DSceneManager::LightmapSourceTracker::isDirty
      self.uglySide.call(
          'ritual_set_20QQuick3DSceneManager21LightmapSourceTracker7isDirty',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LightmapSourceTracker:
      """
      Gives a new QQuick3DSceneManager::LightmapSourceTracker made by Qt's
      copy constructor: a C++ QQuick3DSceneManager::LightmapSourceTracker of
      its own, which Python owns, holding what this one holds.
      """
      return QQuick3DSceneManager.LightmapSourceTracker(self)

    def __deepcopy__(self, memo: dict) -> LightmapSourceTracker:
      """As '__copy__': C++ copies a QQuick3DSceneManager::LightmapSourceTracker whole."""
      return QQuick3DSceneManager.LightmapSourceTracker(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DSceneManager::LightmapSourceTracker::LightmapSourceTracker()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dscenemanager-lightmapsourcetracker.html
      """
      #  QQuick3DSceneManager::LightmapSourceTracker::LightmapSourceTracker()
      self._noteCreation(
          QQuick3DSceneManager.LightmapSourceTracker,
          lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN20QQuick3DSceneManager21LightmapSourceTrackerC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DSceneManager.LightmapSourceTracker,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DSceneManager::LightmapSourceTracker::LightmapSourceTracker(
      const QQuick3DSceneManager::LightmapSourceTracker &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dscenemanager-lightmapsourcetracker.html

      Parameters
      ----------

      other : QQuick3DSceneManager.LightmapSourceTracker
        Passed on as a value: Qt reads the C++
        QQuick3DSceneManager::LightmapSourceTracker, which stays Python's
        own.
      """
      #  QQuick3DSceneManager::LightmapSourceTracker::
      #      LightmapSourceTracker(const
      #      QQuick3DSceneManager::LightmapSourceTracker &other)
      self._noteCreation(
          QQuick3DSceneManager.LightmapSourceTracker,
          lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN20QQuick3DSceneManager21LightmapSourceTrackerC1ERKS'
              '0_',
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
    Calls Qt's 'QString QQuick3DSceneManager::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dscenemanager.html#tr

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
    #  QString QQuick3DSceneManager::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN20QQuick3DSceneManager2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QSSGRenderGraphObject.Type)
  def resourceListIndex(type: QSSGRenderGraphObject.Type) -> int:
    """
    Calls Qt's 'size_t
    QQuick3DSceneManager::resourceListIndex(QSSGRenderGraphObject::Type
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#resourceListIndex

    Parameters
    ----------

    type : QSSGRenderGraphObject.Type
      Passed on as its number.
    """
    #  size_t QQuick3DSceneManager::resourceListIndex(QSSGRenderGraphObject::
    #      Type type)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN20QQuick3DSceneManager17resourceListIndexEN21QSSGRenderGr'
        'aphObject4TypeE',
        type.value,
    )

  @staticmethod
  @overload(QSSGRenderGraphObject.Type)
  def nodeListIndex(type: QSSGRenderGraphObject.Type) -> int:
    """
    Calls Qt's 'size_t
    QQuick3DSceneManager::nodeListIndex(QSSGRenderGraphObject::Type type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#nodeListIndex

    Parameters
    ----------

    type : QSSGRenderGraphObject.Type
      Passed on as its number.
    """
    #  size_t QQuick3DSceneManager::nodeListIndex(QSSGRenderGraphObject::Type
    #      type)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN20QQuick3DSceneManager13nodeListIndexEN21QSSGRenderGraphO'
        'bject4TypeE',
        type.value,
    )

  @staticmethod
  @overload(QSSGRenderGraphObject.Type)
  def extensionListIndex(type: QSSGRenderGraphObject.Type) -> int:
    """
    Calls Qt's 'size_t
    QQuick3DSceneManager::extensionListIndex(QSSGRenderGraphObject::Type
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#extensionListIndex

    Parameters
    ----------

    type : QSSGRenderGraphObject.Type
      Passed on as its number.
    """
    #  size_t
    #      QQuick3DSceneManager::extensionListIndex(QSSGRenderGraphObject::
    #      Type type)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN20QQuick3DSceneManager18extensionListIndexEN21QSSGRenderG'
        'raphObject4TypeE',
        type.value,
    )

  @staticmethod
  @overload(QQuickWindow)
  def getOrSetWindowAttachment(
      window: QQuickWindow,
  ) -> Optional[QQuick3DWindowAttachment]:
    """
    Calls Qt's 'QQuick3DWindowAttachment
    *QQuick3DSceneManager::getOrSetWindowAttachment(QQuickWindow &window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#getOrSetWindowAttachment

    Parameters
    ----------

    window : QQuickWindow
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QQuick3DWindowAttachment]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DWindowAttachment
    #      *QQuick3DSceneManager::getOrSetWindowAttachment(QQuickWindow
    #      &window)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN20QQuick3DSceneManager24getOrSetWindowAttachmentER12QQuic'
        'kWindow',
        CuteMixin._addressOf(window),
    )
    from . import QQuick3DWindowAttachment
    return QQuick3DWindowAttachment._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DSceneManager'
  #  The signals Qt declares in QQuick3DSceneManager, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('needsUpdate', 'windowChanged')

  #  A C++ QQuick3DSceneManager Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DSceneManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DSceneManager, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dirtySecondPassResources = Field()
  dirtyBoundingBoxList = Field()
  cleanupNodeList = Field()
  resourceCleanupQueue = Field()
  parentlessItems = Field()
  qsgDynamicTextures = Field()
  m_nodeMap = Field()
  resourceLoaders = Field()
  autoRegisteredExtensions = Field()
  userRenderPasses = Field()
  m_window = Field()
  wattached = Field()
  inputHandlingEnabled = Field()
  sharedResourceRemoved = Field()
  autoRegisteredExtensionsDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dirtySecondPassResources.GET
  def _getDirtySecondPassResources(self) -> QSet[QQuick3DObject]:
    """
    Reads Qt's data member 'QSet<QQuick3DObject *>
    QQuick3DSceneManager::dirtySecondPassResources' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QQuick3DObject *>
    #      QQuick3DSceneManager::dirtySecondPassResources
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager24dirtySecondPassResources',
    )
    from . import QQuick3DObject
    return QSet[QQuick3DObject]._cuteInside(address, self)

  @dirtyBoundingBoxList.GET
  def _getDirtyBoundingBoxList(self) -> QList[QQuick3DObject]:
    """
    Reads Qt's data member 'QList<QQuick3DObject *>
    QQuick3DSceneManager::dirtyBoundingBoxList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DObject *>
    #      QQuick3DSceneManager::dirtyBoundingBoxList
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager20dirtyBoundingBoxList',
    )
    from . import QQuick3DObject
    return QList[QQuick3DObject]._cuteInside(address, self)

  @cleanupNodeList.GET
  def _getCleanupNodeList(self) -> QSet[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QSet<QSSGRenderGraphObject *>
    QQuick3DSceneManager::cleanupNodeList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QSSGRenderGraphObject *>
    #      QQuick3DSceneManager::cleanupNodeList
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager15cleanupNodeList',
    )
    return QSet[QSSGRenderGraphObject]._cuteInside(address, self)

  @resourceCleanupQueue.GET
  def _getResourceCleanupQueue(self) -> QList[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QList<QSSGRenderGraphObject *>
    QQuick3DSceneManager::resourceCleanupQueue' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSSGRenderGraphObject *>
    #      QQuick3DSceneManager::resourceCleanupQueue
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager20resourceCleanupQueue',
    )
    return QList[QSSGRenderGraphObject]._cuteInside(address, self)

  @parentlessItems.GET
  def _getParentlessItems(self) -> QSet[QQuick3DObject]:
    """
    Reads Qt's data member 'QSet<QQuick3DObject *>
    QQuick3DSceneManager::parentlessItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QQuick3DObject *>
    #      QQuick3DSceneManager::parentlessItems
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager15parentlessItems',
    )
    from . import QQuick3DObject
    return QSet[QQuick3DObject]._cuteInside(address, self)

  @qsgDynamicTextures.GET
  def _getQsgDynamicTextures(self) -> QList[QSGDynamicTexture]:
    """
    Reads Qt's data member 'QVector<QSGDynamicTexture *>
    QQuick3DSceneManager::qsgDynamicTextures' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSGDynamicTexture *>
    #      QQuick3DSceneManager::qsgDynamicTextures
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager18qsgDynamicTextures',
    )
    from ..QtQuick import QSGDynamicTexture
    return QList[QSGDynamicTexture]._cuteInside(address, self)

  @m_nodeMap.GET
  def _getM_nodeMap(self) -> QHash[QSSGRenderGraphObject, QQuick3DObject]:
    """
    Reads Qt's data member 'QHash<QSSGRenderGraphObject *, QQuick3DObject *>
    QQuick3DSceneManager::m_nodeMap' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QSSGRenderGraphObject *, QQuick3DObject *>
    #      QQuick3DSceneManager::m_nodeMap
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager9m_nodeMap',
    )
    from . import QQuick3DObject
    return QHash[QSSGRenderGraphObject, QQuick3DObject]._cuteInside(address, self)

  @resourceLoaders.GET
  def _getResourceLoaders(self) -> QSet[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QSet<QSSGRenderGraphObject *>
    QQuick3DSceneManager::resourceLoaders' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QSSGRenderGraphObject *>
    #      QQuick3DSceneManager::resourceLoaders
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager15resourceLoaders',
    )
    return QSet[QSSGRenderGraphObject]._cuteInside(address, self)

  @autoRegisteredExtensions.GET
  def _getAutoRegisteredExtensions(self) -> QList[QSSGRenderExtension]:
    """
    Reads Qt's data member 'QList<QSSGRenderExtension *>
    QQuick3DSceneManager::autoRegisteredExtensions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSSGRenderExtension *>
    #      QQuick3DSceneManager::autoRegisteredExtensions
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager24autoRegisteredExtensions',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderExtension
    return QList[QSSGRenderExtension]._cuteInside(address, self)

  @userRenderPasses.GET
  def _getUserRenderPasses(self) -> QList[QSSGRenderUserPass]:
    """
    Reads Qt's data member 'QList<QSSGRenderUserPass *>
    QQuick3DSceneManager::userRenderPasses' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DSceneManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSSGRenderUserPass *>
    #      QQuick3DSceneManager::userRenderPasses
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager16userRenderPasses',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderUserPass
    return QList[QSSGRenderUserPass]._cuteInside(address, self)

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow * QQuick3DSceneManager::m_window'.
    """
    #  reads the data member QQuickWindow * QQuick3DSceneManager::m_window
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager8m_window',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @wattached.GET
  def _getWattached(self) -> Optional[QQuick3DWindowAttachment]:
    """
    Reads Qt's data member 'QPointer<QQuick3DWindowAttachment>
    QQuick3DSceneManager::wattached'.
    """
    #  reads the data member QPointer<QQuick3DWindowAttachment>
    #      QQuick3DSceneManager::wattached
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager9wattached',
    )
    from . import QQuick3DWindowAttachment
    return QQuick3DWindowAttachment._cuteAt(address)

  @inputHandlingEnabled.GET
  def _getInputHandlingEnabled(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DSceneManager::inputHandlingEnabled'.
    """
    #  reads the data member int QQuick3DSceneManager::inputHandlingEnabled
    return self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager20inputHandlingEnabled',
    )

  @sharedResourceRemoved.GET
  def _getSharedResourceRemoved(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DSceneManager::sharedResourceRemoved'.
    """
    #  reads the data member bool QQuick3DSceneManager::sharedResourceRemoved
    return self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager21sharedResourceRemoved',
    )

  @autoRegisteredExtensionsDirty.GET
  def _getAutoRegisteredExtensionsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DSceneManager::autoRegisteredExtensionsDirty'.
    """
    #  reads the data member bool
    #      QQuick3DSceneManager::autoRegisteredExtensionsDirty
    return self.uglySide.call(
        'ritual_get_20QQuick3DSceneManager29autoRegisteredExtensionsDirty',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DSceneManager::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DSceneManager::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuick3DSceneManager10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def lookUpNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QQuick3DObject]:
    """
    Calls Qt's 'QQuick3DObject *QQuick3DSceneManager::lookUpNode(const
    QSSGRenderGraphObject *node) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#lookUpNode

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuick3DObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DObject *QQuick3DSceneManager::lookUpNode(const
    #      QSSGRenderGraphObject *node) const
    address = self.uglySide.call(
        'ritual_ZNK20QQuick3DSceneManager10lookUpNodeEPK21QSSGRenderGraphOb'
        'ject',
        self._addressOf(node),
    )
    from . import QQuick3DObject
    return QQuick3DObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dirtySecondPassResources.SET
  def _setDirtySecondPassResources(
      self,
      value: QSet[QQuick3DObject],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QQuick3DObject *>
    QQuick3DSceneManager::dirtySecondPassResources'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuick3DObject
    if isinstance(value, (list, tuple)):
      value = QSet[QQuick3DObject](value)
    if not isinstance(value, QSet[QQuick3DObject]):
      raise TypeException(
          'dirtySecondPassResources', value, QSet[QQuick3DObject])
    #  writes the data member QSet<QQuick3DObject *>
    #      QQuick3DSceneManager::dirtySecondPassResources
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager24dirtySecondPassResources',
        self._valueOf(value),
    )

  @dirtyBoundingBoxList.SET
  def _setDirtyBoundingBoxList(self, value: QList[QQuick3DObject]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DObject *>
    QQuick3DSceneManager::dirtyBoundingBoxList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DObject
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DObject](value)
    if not isinstance(value, QList[QQuick3DObject]):
      raise TypeException(
          'dirtyBoundingBoxList', value, QList[QQuick3DObject])
    #  writes the data member QList<QQuick3DObject *>
    #      QQuick3DSceneManager::dirtyBoundingBoxList
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager20dirtyBoundingBoxList',
        self._valueOf(value),
    )

  @cleanupNodeList.SET
  def _setCleanupNodeList(self, value: QSet[QSSGRenderGraphObject]) -> None:
    """
    Writes Qt's data member 'QSet<QSSGRenderGraphObject *>
    QQuick3DSceneManager::cleanupNodeList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QSSGRenderGraphObject](value)
    if not isinstance(value, QSet[QSSGRenderGraphObject]):
      raise TypeException(
          'cleanupNodeList', value, QSet[QSSGRenderGraphObject])
    #  writes the data member QSet<QSSGRenderGraphObject *>
    #      QQuick3DSceneManager::cleanupNodeList
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager15cleanupNodeList',
        self._valueOf(value),
    )

  @resourceCleanupQueue.SET
  def _setResourceCleanupQueue(
      self,
      value: QList[QSSGRenderGraphObject],
  ) -> None:
    """
    Writes Qt's data member 'QList<QSSGRenderGraphObject *>
    QQuick3DSceneManager::resourceCleanupQueue'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderGraphObject](value)
    if not isinstance(value, QList[QSSGRenderGraphObject]):
      raise TypeException(
          'resourceCleanupQueue', value, QList[QSSGRenderGraphObject])
    #  writes the data member QList<QSSGRenderGraphObject *>
    #      QQuick3DSceneManager::resourceCleanupQueue
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager20resourceCleanupQueue',
        self._valueOf(value),
    )

  @parentlessItems.SET
  def _setParentlessItems(self, value: QSet[QQuick3DObject]) -> None:
    """
    Writes Qt's data member 'QSet<QQuick3DObject *>
    QQuick3DSceneManager::parentlessItems'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DObject
    if isinstance(value, (list, tuple)):
      value = QSet[QQuick3DObject](value)
    if not isinstance(value, QSet[QQuick3DObject]):
      raise TypeException('parentlessItems', value, QSet[QQuick3DObject])
    #  writes the data member QSet<QQuick3DObject *>
    #      QQuick3DSceneManager::parentlessItems
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager15parentlessItems',
        self._valueOf(value),
    )

  @qsgDynamicTextures.SET
  def _setQsgDynamicTextures(self, value: QList[QSGDynamicTexture]) -> None:
    """
    Writes Qt's data member 'QVector<QSGDynamicTexture *>
    QQuick3DSceneManager::qsgDynamicTextures'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGDynamicTexture
    if isinstance(value, (list, tuple)):
      value = QList[QSGDynamicTexture](value)
    if not isinstance(value, QList[QSGDynamicTexture]):
      raise TypeException(
          'qsgDynamicTextures', value, QList[QSGDynamicTexture])
    #  writes the data member QVector<QSGDynamicTexture *>
    #      QQuick3DSceneManager::qsgDynamicTextures
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager18qsgDynamicTextures',
        self._valueOf(value),
    )

  @m_nodeMap.SET
  def _setM_nodeMap(
      self,
      value: QHash[QSSGRenderGraphObject, QQuick3DObject],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QSSGRenderGraphObject *, QQuick3DObject *>
    QQuick3DSceneManager::m_nodeMap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DObject
    if isinstance(value, (list, tuple)):
      value = QHash[QSSGRenderGraphObject, QQuick3DObject](value)
    if not isinstance(value, QHash[QSSGRenderGraphObject, QQuick3DObject]):
      raise TypeException(
          'm_nodeMap', value, QHash[QSSGRenderGraphObject, QQuick3DObject])
    #  writes the data member QHash<QSSGRenderGraphObject *, QQuick3DObject
    #      *> QQuick3DSceneManager::m_nodeMap
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager9m_nodeMap', self._valueOf(value),
    )

  @resourceLoaders.SET
  def _setResourceLoaders(self, value: QSet[QSSGRenderGraphObject]) -> None:
    """
    Writes Qt's data member 'QSet<QSSGRenderGraphObject *>
    QQuick3DSceneManager::resourceLoaders'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QSSGRenderGraphObject](value)
    if not isinstance(value, QSet[QSSGRenderGraphObject]):
      raise TypeException(
          'resourceLoaders', value, QSet[QSSGRenderGraphObject])
    #  writes the data member QSet<QSSGRenderGraphObject *>
    #      QQuick3DSceneManager::resourceLoaders
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager15resourceLoaders',
        self._valueOf(value),
    )

  @autoRegisteredExtensions.SET
  def _setAutoRegisteredExtensions(
      self,
      value: QList[QSSGRenderExtension],
  ) -> None:
    """
    Writes Qt's data member 'QList<QSSGRenderExtension *>
    QQuick3DSceneManager::autoRegisteredExtensions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderExtension
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderExtension](value)
    if not isinstance(value, QList[QSSGRenderExtension]):
      raise TypeException(
          'autoRegisteredExtensions', value, QList[QSSGRenderExtension])
    #  writes the data member QList<QSSGRenderExtension *>
    #      QQuick3DSceneManager::autoRegisteredExtensions
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager24autoRegisteredExtensions',
        self._valueOf(value),
    )

  @userRenderPasses.SET
  def _setUserRenderPasses(self, value: QList[QSSGRenderUserPass]) -> None:
    """
    Writes Qt's data member 'QList<QSSGRenderUserPass *>
    QQuick3DSceneManager::userRenderPasses'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderUserPass
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderUserPass](value)
    if not isinstance(value, QList[QSSGRenderUserPass]):
      raise TypeException(
          'userRenderPasses', value, QList[QSSGRenderUserPass])
    #  writes the data member QList<QSSGRenderUserPass *>
    #      QQuick3DSceneManager::userRenderPasses
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager16userRenderPasses',
        self._valueOf(value),
    )

  @m_window.SET
  def _setM_window(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow * QQuick3DSceneManager::m_window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow * QQuick3DSceneManager::m_window
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager8m_window', self._addressOf(value),
    )

  @inputHandlingEnabled.SET
  def _setInputHandlingEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DSceneManager::inputHandlingEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inputHandlingEnabled', value, int)
    #  writes the data member int QQuick3DSceneManager::inputHandlingEnabled
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager20inputHandlingEnabled', value,
    )

  @sharedResourceRemoved.SET
  def _setSharedResourceRemoved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DSceneManager::sharedResourceRemoved'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sharedResourceRemoved', value, bool)
    #  writes the data member bool
    #      QQuick3DSceneManager::sharedResourceRemoved
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager21sharedResourceRemoved', value,
    )

  @autoRegisteredExtensionsDirty.SET
  def _setAutoRegisteredExtensionsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DSceneManager::autoRegisteredExtensionsDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoRegisteredExtensionsDirty', value, bool)
    #  writes the data member bool
    #      QQuick3DSceneManager::autoRegisteredExtensionsDirty
    self.uglySide.call(
        'ritual_set_20QQuick3DSceneManager29autoRegisteredExtensionsDirty',
        value,
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def setWindow(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::setWindow(QQuickWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#setWindow

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneManager::setWindow(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager9setWindowEP12QQuickWindow',
        self._addressOf(window),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DSceneManager::QQuick3DSceneManager(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#QQuick3DSceneManager

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DSceneManager::QQuick3DSceneManager(QObject *parent)
    self._noteCreation(QQuick3DSceneManager, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN20QQuick3DSceneManagerC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def window(self) -> Optional[QQuickWindow]:
    """
    Calls Qt's 'QQuickWindow *QQuick3DSceneManager::window()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dscenemanager.html#window

    Returns
    -------

    Optional[QQuickWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWindow *QQuick3DSceneManager::window()
    address = self.uglySide.call('ritual_ZN20QQuick3DSceneManager6windowEv')
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @overload(QQuick3DObject)
  @overload(NoneType)
  def dirtyItem(self, item: Optional[QQuick3DObject]) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::dirtyItem(QQuick3DObject *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#dirtyItem

    Parameters
    ----------

    item : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneManager::dirtyItem(QQuick3DObject *item)
    self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager9dirtyItemEP14QQuick3DObject',
        self._addressOf(item),
    )

  def requestUpdate(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::requestUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#requestUpdate
    """
    #  void QQuick3DSceneManager::requestUpdate()
    self.uglySide.call('ritual_ZN20QQuick3DSceneManager13requestUpdateEv')

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def cleanup(self, item: Optional[QSSGRenderGraphObject]) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::cleanup(QSSGRenderGraphObject
    *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dscenemanager.html#cleanup

    Parameters
    ----------

    item : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneManager::cleanup(QSSGRenderGraphObject *item)
    self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager7cleanupEP21QSSGRenderGraphObject',
        self._addressOf(item),
    )

  def polishItems(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::polishItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#polishItems
    """
    #  void QQuick3DSceneManager::polishItems()
    self.uglySide.call('ritual_ZN20QQuick3DSceneManager11polishItemsEv')

  def forcePolish(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::forcePolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#forcePolish
    """
    #  void QQuick3DSceneManager::forcePolish()
    self.uglySide.call('ritual_ZN20QQuick3DSceneManager11forcePolishEv')

  def sync(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::sync()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dscenemanager.html#sync
    """
    #  void QQuick3DSceneManager::sync()
    self.uglySide.call('ritual_ZN20QQuick3DSceneManager4syncEv')

  def preSync(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::preSync()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dscenemanager.html#preSync
    """
    #  void QQuick3DSceneManager::preSync()
    self.uglySide.call('ritual_ZN20QQuick3DSceneManager7preSyncEv')

  def cleanupNodes(self) -> int:
    """
    Calls Qt's 'SyncResult QQuick3DSceneManager::cleanupNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#cleanupNodes
    """
    #  SyncResult QQuick3DSceneManager::cleanupNodes()
    return self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager12cleanupNodesEv',
    )

  def updateDirtyResourceNodes(self) -> int:
    """
    Calls Qt's 'SyncResult QQuick3DSceneManager::updateDirtyResourceNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#updateDirtyResourceNodes
    """
    #  SyncResult QQuick3DSceneManager::updateDirtyResourceNodes()
    return self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager24updateDirtyResourceNodesEv',
    )

  def updateDirtySpatialNodes(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::updateDirtySpatialNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#updateDirtySpatialNodes
    """
    #  void QQuick3DSceneManager::updateDirtySpatialNodes()
    self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager23updateDirtySpatialNodesEv',
    )

  def updateDiryExtensions(self) -> int:
    """
    Calls Qt's 'SyncResult QQuick3DSceneManager::updateDiryExtensions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#updateDiryExtensions
    """
    #  SyncResult QQuick3DSceneManager::updateDiryExtensions()
    return self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager20updateDiryExtensionsEv',
    )

  def updateDirtyResourceSecondPass(self) -> int:
    """
    Calls Qt's 'SyncResult
    QQuick3DSceneManager::updateDirtyResourceSecondPass()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html
    """
    #  SyncResult QQuick3DSceneManager::updateDirtyResourceSecondPass()
    return self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager29updateDirtyResourceSecondPassEv',
    )

  @overload(QQuick3DObject)
  @overload(NoneType)
  def updateDirtyResource(
      self,
      resourceObject: Optional[QQuick3DObject],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::updateDirtyResource(QQuick3DObject
    *resourceObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#updateDirtyResource

    Parameters
    ----------

    resourceObject : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneManager::updateDirtyResource(QQuick3DObject
    #      *resourceObject)
    self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager19updateDirtyResourceEP14QQuick3DOb'
        'ject',
        self._addressOf(resourceObject),
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def updateDirtySpatialNode(
      self,
      spatialNode: Optional[QQuick3DNode],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneManager::updateDirtySpatialNode(QQuick3DNode *spatialNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#updateDirtySpatialNode

    Parameters
    ----------

    spatialNode : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneManager::updateDirtySpatialNode(QQuick3DNode
    #      *spatialNode)
    self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager22updateDirtySpatialNodeEP12QQuick3'
        'DNode',
        self._addressOf(spatialNode),
    )

  @overload(QSSGBufferManager)
  def updateBoundingBoxes(self, mgr: QSSGBufferManager) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneManager::updateBoundingBoxes(QSSGBufferManager &mgr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#updateBoundingBoxes

    Parameters
    ----------

    mgr : QSSGBufferManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuick3DSceneManager::updateBoundingBoxes(QSSGBufferManager &mgr)
    self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager19updateBoundingBoxesER17QSSGBuffer'
        'Manager',
        self._addressOf(mgr),
    )

  def needsUpdate(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::needsUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#needsUpdate
    """
    #  void QQuick3DSceneManager::needsUpdate()
    self.uglySide.call('ritual_ZN20QQuick3DSceneManager11needsUpdateEv')

  def windowChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::windowChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#windowChanged
    """
    #  void QQuick3DSceneManager::windowChanged()
    self.uglySide.call('ritual_ZN20QQuick3DSceneManager13windowChangedEv')

  @overload(object)
  def updateResources(self, listHead: object) -> int:
    """
    Calls Qt's 'SyncResult
    QQuick3DSceneManager::updateResources(QQuick3DObject **listHead)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#updateResources

    Parameters
    ----------

    listHead : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  SyncResult QQuick3DSceneManager::updateResources(QQuick3DObject
    #      **listHead)
    listHead = self._memoryOf(listHead, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager15updateResourcesEPP14QQuick3DObjec'
        't',
        listHead[0],
    )

  @overload(object)
  def updateNodes(self, listHead: object) -> None:
    """
    Calls Qt's 'void QQuick3DSceneManager::updateNodes(QQuick3DObject
    **listHead)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#updateNodes

    Parameters
    ----------

    listHead : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuick3DSceneManager::updateNodes(QQuick3DObject **listHead)
    listHead = self._memoryOf(listHead, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager11updateNodesEPP14QQuick3DObject',
        listHead[0],
    )

  @overload(object)
  def updateExtensions(self, listHead: object) -> int:
    """
    Calls Qt's 'SyncResult
    QQuick3DSceneManager::updateExtensions(QQuick3DObject **listHead)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenemanager.html#updateExtensions

    Parameters
    ----------

    listHead : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  SyncResult QQuick3DSceneManager::updateExtensions(QQuick3DObject
    #      **listHead)
    listHead = self._memoryOf(listHead, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN20QQuick3DSceneManager16updateExtensionsEPP14QQuick3DObje'
        'ct',
        listHead[0],
    )


#  Qt's 'QList<QQuick3DSceneManager *>': the list of QQuick3DSceneManager,
#  which 'QList[QQuick3DSceneManager]' gives. It is made here, so that there
#  is one as soon as there can be a QQuick3DSceneManager.
QList.createSpecialization(
    QQuick3DSceneManager, 'address',
    make='ritual_list_make_QQuick3DSceneManager_ptr',
    add='ritual_list_add_QQuick3DSceneManager_ptr',
    size='ritual_list_size_QQuick3DSceneManager_ptr',
    at='ritual_list_at_QQuick3DSceneManager_ptr',
    drop='ritual_list_drop_QQuick3DSceneManager_ptr',
)
