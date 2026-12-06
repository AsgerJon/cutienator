"""
QQuick3DWindowAttachment binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenemanager_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DWindowAttachment to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject
  from ..QtQuick import QQuickWindow
  from ..QtQuick3DRuntimeRender import QSSGRenderContextInterface
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject, QSSGRenderLayer
  from ..QtQuick3DRuntimeRender import QSSGRenderRoot
  from . import QQuick3DSceneManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DSceneManager = WAIT['QQuick3DSceneManager']
  QQuickWindow = WAIT['QQuickWindow']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DWindowAttachment(QObject):
  """
  The cute side of Qt's QQuick3DWindowAttachment: a plain Python object
  standing in front of one C++ QQuick3DWindowAttachment.

  It is built on the cute 'QObject', as Qt's QQuick3DWindowAttachment is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DWindowAttachment that has a ritual and that
  Python can call so far, 18 names in all: 'metaObject', 'tr', 'preSync',
  'cleanupResources', 'synchronize', 'requestUpdate', 'evaluateEol',
  'window', 'rootNode', 'rci', 'setRci', 'registerSceneManager',
  'unregisterSceneManager', 'queueForCleanup', 'releaseCachedResources',
  'renderContextInterfaceChanged', 'onReleaseCachedResources',
  'onInvalidated'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQuick3DWindowAttachment that Python can read are
  attributes, 8 in all: 'm_window', 'm_rootNode', 'm_rci', 'sceneManagers',
  'sceneManagerCleanupQueue', 'pendingResourceCleanupQueue',
  'resourceCleanupQueue', 'pendingLayerCleanupQueue'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DWindowAttachment::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DWindowAttachment::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DWindowAttachment::~QQuick3DWindowAttachment()': the
    destructor: Python never removes a C++ QQuick3DWindowAttachment.
  - Qt's 'writes the data member QPointer<QQuickWindow>
    QQuick3DWindowAttachment::m_window': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member std::shared_ptr<QSSGRenderContextInterface>
    QQuick3DWindowAttachment::m_rci': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 26 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DWindowAttachment is created at the first use, not by
    'QQuick3DWindowAttachment(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DWindowAttachment.
  - Qt tells when it has removed the C++ QQuick3DWindowAttachment. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DWindowAttachment, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class SyncResultFlag(CuteNum):
    """
    The enum 'QQuick3DWindowAttachment::SyncResultFlag' of Qt, with the 3
    names Qt gives in it.
    """

    NULL = Kee[int](0)
    SharedResourcesDirty = Kee[int](1)
    ExtensionsDiry = Kee[int](2)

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
    Calls Qt's 'QString QQuick3DWindowAttachment::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dwindowattachment.html#tr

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
    #  QString QQuick3DWindowAttachment::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN24QQuick3DWindowAttachment2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DWindowAttachment'
  #  The signals Qt declares in QQuick3DWindowAttachment, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'releaseCachedResources', 'renderContextInterfaceChanged',
  )

  #  A C++ QQuick3DWindowAttachment Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DWindowAttachment'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DWindowAttachment, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_window = Field()
  m_rootNode = Field()
  m_rci = Field()
  sceneManagers = Field()
  sceneManagerCleanupQueue = Field()
  pendingResourceCleanupQueue = Field()
  resourceCleanupQueue = Field()
  pendingLayerCleanupQueue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QPointer<QQuickWindow>
    QQuick3DWindowAttachment::m_window'.
    """
    #  reads the data member QPointer<QQuickWindow>
    #      QQuick3DWindowAttachment::m_window
    address = self.uglySide.call(
        'ritual_get_24QQuick3DWindowAttachment8m_window',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_rootNode.GET
  def _getM_rootNode(self) -> Optional[QSSGRenderRoot]:
    """
    Reads Qt's data member 'QSSGRenderRoot *
    QQuick3DWindowAttachment::m_rootNode'.
    """
    #  reads the data member QSSGRenderRoot *
    #      QQuick3DWindowAttachment::m_rootNode
    address = self.uglySide.call(
        'ritual_get_24QQuick3DWindowAttachment10m_rootNode',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderRoot
    return QSSGRenderRoot._cuteAt(address)

  @m_rci.GET
  def _getM_rci(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGRenderContextInterface>
    QQuick3DWindowAttachment::m_rci'.
    """
    #  reads the data member std::shared_ptr<QSSGRenderContextInterface>
    #      QQuick3DWindowAttachment::m_rci
    address = self.uglySide.call(
        'ritual_get_24QQuick3DWindowAttachment5m_rci',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteShared(
        address,
        'QtQuick3D',
        'QQuick3DWindowAttachment__ssp_QSSGRenderContextInterface')

  @sceneManagers.GET
  def _getSceneManagers(self) -> QList[QQuick3DSceneManager]:
    """
    Reads Qt's data member 'QList<QQuick3DSceneManager *>
    QQuick3DWindowAttachment::sceneManagers' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DWindowAttachment. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DSceneManager *>
    #      QQuick3DWindowAttachment::sceneManagers
    address = self.uglySide.call(
        'ritual_get_24QQuick3DWindowAttachment13sceneManagers',
    )
    from . import QQuick3DSceneManager
    return QList[QQuick3DSceneManager]._cuteInside(address, self)

  @sceneManagerCleanupQueue.GET
  def _getSceneManagerCleanupQueue(self) -> QList[QQuick3DSceneManager]:
    """
    Reads Qt's data member 'QList<QQuick3DSceneManager *>
    QQuick3DWindowAttachment::sceneManagerCleanupQueue' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DWindowAttachment. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QQuick3DSceneManager *>
    #      QQuick3DWindowAttachment::sceneManagerCleanupQueue
    address = self.uglySide.call(
        'ritual_get_24QQuick3DWindowAttachment24sceneManagerCleanupQueue',
    )
    from . import QQuick3DSceneManager
    return QList[QQuick3DSceneManager]._cuteInside(address, self)

  @pendingResourceCleanupQueue.GET
  def _getPendingResourceCleanupQueue(self) -> QList[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QList<QSSGRenderGraphObject *>
    QQuick3DWindowAttachment::pendingResourceCleanupQueue' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DWindowAttachment. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QSSGRenderGraphObject *>
    #      QQuick3DWindowAttachment::pendingResourceCleanupQueue
    address = self.uglySide.call(
        'ritual_get_24QQuick3DWindowAttachment27pendingResourceCleanupQueue',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QList[QSSGRenderGraphObject]._cuteInside(address, self)

  @resourceCleanupQueue.GET
  def _getResourceCleanupQueue(self) -> QSet[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QSet<QSSGRenderGraphObject *>
    QQuick3DWindowAttachment::resourceCleanupQueue' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DWindowAttachment. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QSSGRenderGraphObject *>
    #      QQuick3DWindowAttachment::resourceCleanupQueue
    address = self.uglySide.call(
        'ritual_get_24QQuick3DWindowAttachment20resourceCleanupQueue',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSet[QSSGRenderGraphObject]._cuteInside(address, self)

  @pendingLayerCleanupQueue.GET
  def _getPendingLayerCleanupQueue(self) -> QList[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QList<QSSGRenderLayer *>
    QQuick3DWindowAttachment::pendingLayerCleanupQueue' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DWindowAttachment. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QSSGRenderLayer *>
    #      QQuick3DWindowAttachment::pendingLayerCleanupQueue
    address = self.uglySide.call(
        'ritual_get_24QQuick3DWindowAttachment24pendingLayerCleanupQueue',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderLayer
    return QList[QSSGRenderLayer]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DWindowAttachment::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DWindowAttachment::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DWindowAttachment10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def window(self) -> Optional[QQuickWindow]:
    """
    Calls Qt's 'QQuickWindow *QQuick3DWindowAttachment::window() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#window

    Returns
    -------

    Optional[QQuickWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWindow *QQuick3DWindowAttachment::window() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DWindowAttachment6windowEv',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  def rootNode(self) -> Optional[QSSGRenderRoot]:
    """
    Calls Qt's 'QSSGRenderRoot *QQuick3DWindowAttachment::rootNode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#rootNode

    Returns
    -------

    Optional[QSSGRenderRoot]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderRoot *QQuick3DWindowAttachment::rootNode() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DWindowAttachment8rootNodeEv',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderRoot
    return QSSGRenderRoot._cuteAt(address)

  def rci(self) -> Optional[QSSGRenderContextInterface]:
    """
    Calls Qt's 'const std::shared_ptr<QSSGRenderContextInterface>
    &QQuick3DWindowAttachment::rci() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dwindowattachment.html#rci

    Returns
    -------

    Optional[QSSGRenderContextInterface]
      The cute object the std::shared_ptr<QSSGRenderContextInterface> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  const std::shared_ptr<QSSGRenderContextInterface>
    #      &QQuick3DWindowAttachment::rci() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DWindowAttachment3rciEv',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteShared(
        address,
        'QtQuick3D',
        'QQuick3DWindowAttachment__ssp_QSSGRenderContextInterface')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootNode.SET
  def _setM_rootNode(self, value: QSSGRenderRoot) -> None:
    """
    Writes Qt's data member 'QSSGRenderRoot *
    QQuick3DWindowAttachment::m_rootNode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderRoot
    if not isinstance(value, (QSSGRenderRoot, NoneType)):
      raise TypeException('m_rootNode', value, QSSGRenderRoot, NoneType)
    #  writes the data member QSSGRenderRoot *
    #      QQuick3DWindowAttachment::m_rootNode
    self.uglySide.call(
        'ritual_set_24QQuick3DWindowAttachment10m_rootNode',
        self._addressOf(value),
    )

  @sceneManagers.SET
  def _setSceneManagers(self, value: QList[QQuick3DSceneManager]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DSceneManager *>
    QQuick3DWindowAttachment::sceneManagers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DSceneManager
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DSceneManager](value)
    if not isinstance(value, QList[QQuick3DSceneManager]):
      raise TypeException(
          'sceneManagers', value, QList[QQuick3DSceneManager])
    #  writes the data member QList<QQuick3DSceneManager *>
    #      QQuick3DWindowAttachment::sceneManagers
    self.uglySide.call(
        'ritual_set_24QQuick3DWindowAttachment13sceneManagers',
        self._valueOf(value),
    )

  @sceneManagerCleanupQueue.SET
  def _setSceneManagerCleanupQueue(
      self,
      value: QList[QQuick3DSceneManager],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DSceneManager *>
    QQuick3DWindowAttachment::sceneManagerCleanupQueue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QQuick3DSceneManager
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DSceneManager](value)
    if not isinstance(value, QList[QQuick3DSceneManager]):
      raise TypeException(
          'sceneManagerCleanupQueue', value, QList[QQuick3DSceneManager])
    #  writes the data member QList<QQuick3DSceneManager *>
    #      QQuick3DWindowAttachment::sceneManagerCleanupQueue
    self.uglySide.call(
        'ritual_set_24QQuick3DWindowAttachment24sceneManagerCleanupQueue',
        self._valueOf(value),
    )

  @pendingResourceCleanupQueue.SET
  def _setPendingResourceCleanupQueue(
      self,
      value: QList[QSSGRenderGraphObject],
  ) -> None:
    """
    Writes Qt's data member 'QList<QSSGRenderGraphObject *>
    QQuick3DWindowAttachment::pendingResourceCleanupQueue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderGraphObject](value)
    if not isinstance(value, QList[QSSGRenderGraphObject]):
      raise TypeException(
          'pendingResourceCleanupQueue', value, QList[QSSGRenderGraphObject])
    #  writes the data member QList<QSSGRenderGraphObject *>
    #      QQuick3DWindowAttachment::pendingResourceCleanupQueue
    self.uglySide.call(
        'ritual_set_24QQuick3DWindowAttachment27pendingResourceCleanupQueue',
        self._valueOf(value),
    )

  @resourceCleanupQueue.SET
  def _setResourceCleanupQueue(
      self,
      value: QSet[QSSGRenderGraphObject],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QSSGRenderGraphObject *>
    QQuick3DWindowAttachment::resourceCleanupQueue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    if isinstance(value, (list, tuple)):
      value = QSet[QSSGRenderGraphObject](value)
    if not isinstance(value, QSet[QSSGRenderGraphObject]):
      raise TypeException(
          'resourceCleanupQueue', value, QSet[QSSGRenderGraphObject])
    #  writes the data member QSet<QSSGRenderGraphObject *>
    #      QQuick3DWindowAttachment::resourceCleanupQueue
    self.uglySide.call(
        'ritual_set_24QQuick3DWindowAttachment20resourceCleanupQueue',
        self._valueOf(value),
    )

  @pendingLayerCleanupQueue.SET
  def _setPendingLayerCleanupQueue(
      self,
      value: QList[QSSGRenderLayer],
  ) -> None:
    """
    Writes Qt's data member 'QList<QSSGRenderLayer *>
    QQuick3DWindowAttachment::pendingLayerCleanupQueue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderLayer
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderLayer](value)
    if not isinstance(value, QList[QSSGRenderLayer]):
      raise TypeException(
          'pendingLayerCleanupQueue', value, QList[QSSGRenderLayer])
    #  writes the data member QList<QSSGRenderLayer *>
    #      QQuick3DWindowAttachment::pendingLayerCleanupQueue
    self.uglySide.call(
        'ritual_set_24QQuick3DWindowAttachment24pendingLayerCleanupQueue',
        self._valueOf(value),
    )

  @overload(QSSGRenderContextInterface)
  @overload(NoneType)
  def setRci(self, rciptr: Optional[QSSGRenderContextInterface]) -> None:
    """
    Calls Qt's 'void QQuick3DWindowAttachment::setRci(const
    std::shared_ptr<QSSGRenderContextInterface> &rciptr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#setRci

    Parameters
    ----------

    rciptr : Optional[QSSGRenderContextInterface]
      Passed on as a std::shared_ptr<QSSGRenderContextInterface> Qt shares
      the object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.
    """
    #  void QQuick3DWindowAttachment::setRci(const
    #      std::shared_ptr<QSSGRenderContextInterface> &rciptr)
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment6setRciERKSt10shared_ptrI26QSSG'
        'RenderContextInterfaceE',
        self._sharedOf(rciptr, 'QtQuick3D',
        'QQuick3DWindowAttachment__ssp_QSSGRenderContextInterface'),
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

  @overload(QQuickWindow)
  @overload(NoneType)
  def __init__(self, window: Optional[QQuickWindow]) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DWindowAttachment::QQuick3DWindowAttachment(QQuickWindow
    *window)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuick3DWindowAttachment::QQuick3DWindowAttachment(QQuickWindow
    #      *window)
    self._noteCreation(QQuick3DWindowAttachment, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN24QQuick3DWindowAttachmentC1EP12QQuickWindow',
        self._addressOf(window),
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

  def preSync(self) -> None:
    """
    Calls Qt's 'void QQuick3DWindowAttachment::preSync()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#preSync
    """
    #  void QQuick3DWindowAttachment::preSync()
    self.uglySide.call('ritual_ZN24QQuick3DWindowAttachment7preSyncEv')

  def cleanupResources(self) -> None:
    """
    Calls Qt's 'void QQuick3DWindowAttachment::cleanupResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#cleanupResources
    """
    #  void QQuick3DWindowAttachment::cleanupResources()
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment16cleanupResourcesEv',
    )

  @overload(QSet[QSSGRenderGraphObject])
  def synchronize(
      self,
      resourceLoaders: QSet[QSSGRenderGraphObject],
  ) -> Tuple[int, QSet[QSSGRenderGraphObject]]:
    """
    Calls Qt's 'SyncResult
    QQuick3DWindowAttachment::synchronize(QSet<QSSGRenderGraphObject *>
    &resourceLoaders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#synchronize

    Parameters
    ----------

    resourceLoaders : QSet[QSSGRenderGraphObject]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    Tuple[int, QSet[QSSGRenderGraphObject]]
      What Qt gave back. Then what Qt left in 'resourceLoaders'.
    """
    #  SyncResult
    #      QQuick3DWindowAttachment::synchronize(QSet<QSSGRenderGraphObject
    #      *> &resourceLoaders)
    given = self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment11synchronizeER4QSetIP21QSSGRen'
        'derGraphObjectE',
        self._valueOf(resourceLoaders),
    )
    return given, resourceLoaders

  def requestUpdate(self) -> None:
    """
    Calls Qt's 'void QQuick3DWindowAttachment::requestUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#requestUpdate
    """
    #  void QQuick3DWindowAttachment::requestUpdate()
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment13requestUpdateEv',
    )

  def evaluateEol(self) -> None:
    """
    Calls Qt's 'void QQuick3DWindowAttachment::evaluateEol()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#evaluateEol
    """
    #  void QQuick3DWindowAttachment::evaluateEol()
    self.uglySide.call('ritual_ZN24QQuick3DWindowAttachment11evaluateEolEv')

  @overload(QQuick3DSceneManager)
  def registerSceneManager(self, manager: QQuick3DSceneManager) -> None:
    """
    Calls Qt's 'void
    QQuick3DWindowAttachment::registerSceneManager(QQuick3DSceneManager
    &manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#registerSceneManager

    Parameters
    ----------

    manager : QQuick3DSceneManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuick3DWindowAttachment::registerSceneManager(
    #      QQuick3DSceneManager &manager)
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment20registerSceneManagerER20QQuic'
        'k3DSceneManager',
        self._addressOf(manager),
    )

  @overload(QQuick3DSceneManager)
  def unregisterSceneManager(self, manager: QQuick3DSceneManager) -> None:
    """
    Calls Qt's 'void
    QQuick3DWindowAttachment::unregisterSceneManager(QQuick3DSceneManager
    &manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html

    Parameters
    ----------

    manager : QQuick3DSceneManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuick3DWindowAttachment::unregisterSceneManager(
    #      QQuick3DSceneManager &manager)
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment22unregisterSceneManagerER20QQu'
        'ick3DSceneManager',
        self._addressOf(manager),
    )

  @overload(QSSGRenderLayer)
  def queueForCleanup(self, layer: Optional[QSSGRenderLayer]) -> None:
    """
    Calls Qt's 'void
    QQuick3DWindowAttachment::queueForCleanup(QSSGRenderLayer *layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#queueForCleanup

    Parameters
    ----------

    layer : Optional[QSSGRenderLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DWindowAttachment::queueForCleanup(QSSGRenderLayer *layer)
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment15queueForCleanupEP15QSSGRender'
        'Layer',
        self._addressOf(layer),
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def queueForCleanup(self, obj: Optional[QSSGRenderGraphObject]) -> None:
    """
    Calls Qt's 'void
    QQuick3DWindowAttachment::queueForCleanup(QSSGRenderGraphObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#queueForCleanup

    Parameters
    ----------

    obj : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DWindowAttachment::queueForCleanup(QSSGRenderGraphObject
    #      *obj)
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment15queueForCleanupEP21QSSGRender'
        'GraphObject',
        self._addressOf(obj),
    )

  @overload(QQuick3DSceneManager)
  def queueForCleanup(self, manager: Optional[QQuick3DSceneManager]) -> None:
    """
    Calls Qt's 'void
    QQuick3DWindowAttachment::queueForCleanup(QQuick3DSceneManager
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#queueForCleanup

    Parameters
    ----------

    manager : Optional[QQuick3DSceneManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DWindowAttachment::queueForCleanup(QQuick3DSceneManager
    #      *manager)
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment15queueForCleanupEP20QQuick3DSc'
        'eneManager',
        self._addressOf(manager),
    )

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QQuick3DWindowAttachment::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html
    """
    #  void QQuick3DWindowAttachment::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment22releaseCachedResourcesEv',
    )

  def renderContextInterfaceChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DWindowAttachment::renderContextInterfaceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html
    """
    #  void QQuick3DWindowAttachment::renderContextInterfaceChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment29renderContextInterfaceChanged'
        'Ev',
    )

  def onReleaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QQuick3DWindowAttachment::onReleaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html
    """
    #  void QQuick3DWindowAttachment::onReleaseCachedResources()
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment24onReleaseCachedResourcesEv',
    )

  def onInvalidated(self) -> None:
    """
    Calls Qt's 'void QQuick3DWindowAttachment::onInvalidated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dwindowattachment.html#onInvalidated
    """
    #  void QQuick3DWindowAttachment::onInvalidated()
    self.uglySide.call(
        'ritual_ZN24QQuick3DWindowAttachment13onInvalidatedEv',
    )
