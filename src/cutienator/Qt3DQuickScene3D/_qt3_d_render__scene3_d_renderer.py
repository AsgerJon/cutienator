"""
Qt3DRender::Scene3DRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3drenderer_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Scene3DRenderer to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from . import Qt3DRender
from ..Qt3DRender import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QSize
  from ..QtQuick import QQuickWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickWindow = WAIT['QQuickWindow']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scene3DRenderer(QObject):
  """
  The cute side of Qt's Qt3DRender::Scene3DRenderer: a plain Python object
  standing in front of one C++ Qt3DRender::Scene3DRenderer.

  It is built on the cute 'QObject', as Qt's Qt3DRender::Scene3DRenderer is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Scene3DRenderer that has a ritual and
  that Python can call so far, 15 names in all: 'metaObject', 'sgNode',
  'allowRender', 'setCompositingMode', 'setSkipFrame', 'setMultisample',
  'setBoundingSize', 'multisample', 'boundingSize', 'isYUp',
  'beforeSynchronize', 'setWindow', 'hasShutdown', 'renderAspect',
  'shutdown'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  Qt3DRender::Scene3DRenderer that Python can read are attributes, 14 in all:
  'm_aspectEngine', 'm_renderAspect', 'm_node', 'm_window', 'm_lastSize',
  'm_boundingRectSize', 'm_multisample', 'm_lastMultisample',
  'm_needsShutdown', 'm_shouldRender', 'm_dirtyViews', 'm_skipFrame',
  'm_compositingMode', 'm_resetRequested'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::Scene3DRenderer::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int Qt3DRender::Scene3DRenderer::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::Scene3DRenderer::~Scene3DRenderer()': the destructor:
    Python never removes a C++ Qt3DRender::Scene3DRenderer.
  - Qt's 'reads the data member QuickRenderer *
    Qt3DRender::Scene3DRenderer::m_quickRenderer': gives
    'Qt3DRender::Scene3DRenderer::QuickRenderer', which has no cute class
    yet.

  What has no ritual
  ------------------

  7 of the 25 functions Qt declares: 2 not a gap; 2 cannot be called and
  cannot be called through the meta-object and cannot be copied; 2 leans on
  'Qt3DRender; 1 leans on 'vtable for Qt3DRender.

  What to expect
  --------------

  - The C++ Qt3DRender::Scene3DRenderer is created at the first use, not by
    'Qt3DRender::Scene3DRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Scene3DRenderer.
  - Qt tells when it has removed the C++ Qt3DRender::Scene3DRenderer. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's Qt3DRender::Scene3DRenderer that has no cute function
    yet, '__init__', 'init', 'setCleanerHelper', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Scene3DRenderer'

  #  A C++ Qt3DRender::Scene3DRenderer Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Scene3DRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Scene3DRenderer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_aspectEngine = Field()
  m_renderAspect = Field()
  m_node = Field()
  m_window = Field()
  m_lastSize = Field()
  m_boundingRectSize = Field()
  m_multisample = Field()
  m_lastMultisample = Field()
  m_needsShutdown = Field()
  m_shouldRender = Field()
  m_dirtyViews = Field()
  m_skipFrame = Field()
  m_compositingMode = Field()
  m_resetRequested = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspectEngine.GET
  def _getM_aspectEngine(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::Scene3DRenderer::m_aspectEngine'.
    """
    #  reads the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::Scene3DRenderer::m_aspectEngine
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer14m_aspectEngine',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  @m_renderAspect.GET
  def _getM_renderAspect(self) -> Optional[Qt3DRender.QRenderAspect]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderAspect *
    Qt3DRender::Scene3DRenderer::m_renderAspect'.
    """
    #  reads the data member QRenderAspect *
    #      Qt3DRender::Scene3DRenderer::m_renderAspect
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer14m_renderAspect',
    )
    return Qt3DRender.QRenderAspect._cuteAt(address)

  @m_node.GET
  def _getM_node(self) -> Optional[Qt3DRender.Scene3DSGNode]:
    """
    Reads Qt's data member 'Qt3DRender::Scene3DSGNode *
    Qt3DRender::Scene3DRenderer::m_node'.
    """
    #  reads the data member Scene3DSGNode *
    #      Qt3DRender::Scene3DRenderer::m_node
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer6m_node',
    )
    return Qt3DRender.Scene3DSGNode._cuteAt(address)

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow *
    Qt3DRender::Scene3DRenderer::m_window'.
    """
    #  reads the data member QQuickWindow *
    #      Qt3DRender::Scene3DRenderer::m_window
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer8m_window',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_lastSize.GET
  def _getM_lastSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize Qt3DRender::Scene3DRenderer::m_lastSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Scene3DRenderer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize Qt3DRender::Scene3DRenderer::m_lastSize
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer10m_lastSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_boundingRectSize.GET
  def _getM_boundingRectSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    Qt3DRender::Scene3DRenderer::m_boundingRectSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Scene3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QSize
    #      Qt3DRender::Scene3DRenderer::m_boundingRectSize
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer18m_boundingRectSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_multisample.GET
  def _getM_multisample(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Scene3DRenderer::m_multisample'.
    """
    #  reads the data member bool Qt3DRender::Scene3DRenderer::m_multisample
    return self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer13m_multisample',
    )

  @m_lastMultisample.GET
  def _getM_lastMultisample(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Scene3DRenderer::m_lastMultisample'.
    """
    #  reads the data member bool
    #      Qt3DRender::Scene3DRenderer::m_lastMultisample
    return self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer17m_lastMultisample',
    )

  @m_needsShutdown.GET
  def _getM_needsShutdown(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Scene3DRenderer::m_needsShutdown'.
    """
    #  reads the data member bool
    #      Qt3DRender::Scene3DRenderer::m_needsShutdown
    return self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer15m_needsShutdown',
    )

  @m_shouldRender.GET
  def _getM_shouldRender(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Scene3DRenderer::m_shouldRender'.
    """
    #  reads the data member bool Qt3DRender::Scene3DRenderer::m_shouldRender
    return self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer14m_shouldRender',
    )

  @m_dirtyViews.GET
  def _getM_dirtyViews(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Scene3DRenderer::m_dirtyViews'.
    """
    #  reads the data member bool Qt3DRender::Scene3DRenderer::m_dirtyViews
    return self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer12m_dirtyViews',
    )

  @m_skipFrame.GET
  def _getM_skipFrame(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Scene3DRenderer::m_skipFrame'.
    """
    #  reads the data member bool Qt3DRender::Scene3DRenderer::m_skipFrame
    return self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer11m_skipFrame',
    )

  @m_compositingMode.GET
  def _getM_compositingMode(self) -> Qt3DRender.Scene3DItem.CompositingMode:
    """
    Reads Qt's data member 'Qt3DRender::Scene3DItem::CompositingMode
    Qt3DRender::Scene3DRenderer::m_compositingMode'.
    """
    #  reads the data member Scene3DItem::CompositingMode
    #      Qt3DRender::Scene3DRenderer::m_compositingMode
    return Qt3DRender.Scene3DItem.CompositingMode(self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer17m_compositingMode',
    ))

  @m_resetRequested.GET
  def _getM_resetRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Scene3DRenderer::m_resetRequested'.
    """
    #  reads the data member bool
    #      Qt3DRender::Scene3DRenderer::m_resetRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer16m_resetRequested',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DRender::Scene3DRenderer::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DRender::Scene3DRenderer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender15Scene3DRenderer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sgNode(self) -> Optional[Qt3DRender.Scene3DSGNode]:
    """
    Calls Qt's 'Scene3DSGNode *Qt3DRender::Scene3DRenderer::sgNode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#sgNode

    Returns
    -------

    Optional[Qt3DRender.Scene3DSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Scene3DSGNode *Qt3DRender::Scene3DRenderer::sgNode() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender15Scene3DRenderer6sgNodeEv',
    )
    return Qt3DRender.Scene3DSGNode._cuteAt(address)

  def multisample(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Scene3DRenderer::multisample() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#multisample
    """
    #  bool Qt3DRender::Scene3DRenderer::multisample() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender15Scene3DRenderer11multisampleEv',
    )

  def boundingSize(self) -> QSize:
    """
    Calls Qt's 'QSize Qt3DRender::Scene3DRenderer::boundingSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#boundingSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize Qt3DRender::Scene3DRenderer::boundingSize() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender15Scene3DRenderer12boundingSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def isYUp(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Scene3DRenderer::isYUp() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#isYUp
    """
    #  bool Qt3DRender::Scene3DRenderer::isYUp() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender15Scene3DRenderer5isYUpEv',
    )

  def hasShutdown(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Scene3DRenderer::hasShutdown() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#hasShutdown
    """
    #  bool Qt3DRender::Scene3DRenderer::hasShutdown() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender15Scene3DRenderer11hasShutdownEv',
    )

  def renderAspect(self) -> Optional[Qt3DRender.QRenderAspect]:
    """
    Calls Qt's 'QRenderAspect *Qt3DRender::Scene3DRenderer::renderAspect()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#renderAspect

    Returns
    -------

    Optional[Qt3DRender.QRenderAspect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderAspect *Qt3DRender::Scene3DRenderer::renderAspect() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender15Scene3DRenderer12renderAspectEv',
    )
    return Qt3DRender.QRenderAspect._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspectEngine.SET
  def _setM_aspectEngine(self, value: Qt3DCore.QAspectEngine) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::Scene3DRenderer::m_aspectEngine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectEngine, NoneType)):
      raise TypeException(
          'm_aspectEngine', value, Qt3DCore.QAspectEngine, NoneType)
    #  writes the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::Scene3DRenderer::m_aspectEngine
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer14m_aspectEngine',
        self._addressOf(value),
    )

  @m_renderAspect.SET
  def _setM_renderAspect(self, value: Qt3DRender.QRenderAspect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderAspect *
    Qt3DRender::Scene3DRenderer::m_renderAspect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderAspect, NoneType)):
      raise TypeException(
          'm_renderAspect', value, Qt3DRender.QRenderAspect, NoneType)
    #  writes the data member QRenderAspect *
    #      Qt3DRender::Scene3DRenderer::m_renderAspect
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer14m_renderAspect',
        self._addressOf(value),
    )

  @m_node.SET
  def _setM_node(self, value: Qt3DRender.Scene3DSGNode) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Scene3DSGNode *
    Qt3DRender::Scene3DRenderer::m_node'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Scene3DSGNode, NoneType)):
      raise TypeException(
          'm_node', value, Qt3DRender.Scene3DSGNode, NoneType)
    #  writes the data member Scene3DSGNode *
    #      Qt3DRender::Scene3DRenderer::m_node
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer6m_node',
        self._addressOf(value),
    )

  @m_window.SET
  def _setM_window(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow *
    Qt3DRender::Scene3DRenderer::m_window'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow *
    #      Qt3DRender::Scene3DRenderer::m_window
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer8m_window',
        self._addressOf(value),
    )

  @m_lastSize.SET
  def _setM_lastSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize Qt3DRender::Scene3DRenderer::m_lastSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_lastSize', value, QSize)
    #  writes the data member QSize Qt3DRender::Scene3DRenderer::m_lastSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer10m_lastSize',
        self._valueOf(value),
    )

  @m_boundingRectSize.SET
  def _setM_boundingRectSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    Qt3DRender::Scene3DRenderer::m_boundingRectSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_boundingRectSize', value, QSize)
    #  writes the data member QSize
    #      Qt3DRender::Scene3DRenderer::m_boundingRectSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer18m_boundingRectSize',
        self._valueOf(value),
    )

  @m_multisample.SET
  def _setM_multisample(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Scene3DRenderer::m_multisample'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_multisample', value, bool)
    #  writes the data member bool Qt3DRender::Scene3DRenderer::m_multisample
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer13m_multisample', value,
    )

  @m_lastMultisample.SET
  def _setM_lastMultisample(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Scene3DRenderer::m_lastMultisample'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_lastMultisample', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Scene3DRenderer::m_lastMultisample
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer17m_lastMultisample', value,
    )

  @m_needsShutdown.SET
  def _setM_needsShutdown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Scene3DRenderer::m_needsShutdown'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_needsShutdown', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Scene3DRenderer::m_needsShutdown
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer15m_needsShutdown', value,
    )

  @m_shouldRender.SET
  def _setM_shouldRender(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Scene3DRenderer::m_shouldRender'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shouldRender', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Scene3DRenderer::m_shouldRender
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer14m_shouldRender', value,
    )

  @m_dirtyViews.SET
  def _setM_dirtyViews(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::Scene3DRenderer::m_dirtyViews'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyViews', value, bool)
    #  writes the data member bool Qt3DRender::Scene3DRenderer::m_dirtyViews
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer12m_dirtyViews', value,
    )

  @m_skipFrame.SET
  def _setM_skipFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::Scene3DRenderer::m_skipFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_skipFrame', value, bool)
    #  writes the data member bool Qt3DRender::Scene3DRenderer::m_skipFrame
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer11m_skipFrame', value,
    )

  @m_compositingMode.SET
  def _setM_compositingMode(
      self,
      value: Qt3DRender.Scene3DItem.CompositingMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Scene3DItem::CompositingMode
    Qt3DRender::Scene3DRenderer::m_compositingMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Scene3DItem.CompositingMode):
      raise TypeException(
          'm_compositingMode', value, Qt3DRender.Scene3DItem.CompositingMode)
    #  writes the data member Scene3DItem::CompositingMode
    #      Qt3DRender::Scene3DRenderer::m_compositingMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer17m_compositingMode',
        value.value,
    )

  @m_resetRequested.SET
  def _setM_resetRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Scene3DRenderer::m_resetRequested'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_resetRequested', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Scene3DRenderer::m_resetRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer16m_resetRequested', value,
    )

  @overload(Qt3DRender.Scene3DItem.CompositingMode)
  def setCompositingMode(
      self,
      mode: Qt3DRender.Scene3DItem.CompositingMode,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Scene3DRenderer::setCompositingMode(Scene3DItem::
    CompositingMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#setCompositingMode

    Parameters
    ----------

    mode : Qt3DRender.Scene3DItem.CompositingMode
      Passed on as its number.
    """
    #  void Qt3DRender::Scene3DRenderer::setCompositingMode(Scene3DItem::
    #      CompositingMode mode)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender15Scene3DRenderer18setCompositingModeENS_11Sc'
        'ene3DItem15CompositingModeE',
        mode.value,
    )

  @overload(bool)
  def setSkipFrame(self, skip: bool) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DRenderer::setSkipFrame(bool skip)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#setSkipFrame

    Parameters
    ----------

    skip : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Scene3DRenderer::setSkipFrame(bool skip)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender15Scene3DRenderer12setSkipFrameEb', skip,
    )

  @overload(bool)
  def setMultisample(self, multisample: bool) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DRenderer::setMultisample(bool
    multisample)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#setMultisample

    Parameters
    ----------

    multisample : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Scene3DRenderer::setMultisample(bool multisample)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender15Scene3DRenderer14setMultisampleEb',
        multisample,
    )

  @overload(QSize)
  def setBoundingSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DRenderer::setBoundingSize(const QSize
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#setBoundingSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void Qt3DRender::Scene3DRenderer::setBoundingSize(const QSize &size)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender15Scene3DRenderer15setBoundingSizeERK5QSize',
        self._valueOf(size),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def setWindow(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DRenderer::setWindow(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#setWindow

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Scene3DRenderer::setWindow(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender15Scene3DRenderer9setWindowEP12QQuickWindow',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Scene3DRenderer::Scene3DRenderer()': leans on
    'Qt3DRender::Scene3DRenderer::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.Scene3DRenderer.__init__' has no cute function yet. "
        "Qt's 'Qt3DRender::Scene3DRenderer::Scene3DRenderer()': leans on "
        "'Qt3DRender::Scene3DRenderer::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def allowRender(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DRenderer::allowRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#allowRender
    """
    #  void Qt3DRender::Scene3DRenderer::allowRender()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender15Scene3DRenderer11allowRenderEv',
    )

  def beforeSynchronize(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DRenderer::beforeSynchronize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#beforeSynchronize
    """
    #  void Qt3DRender::Scene3DRenderer::beforeSynchronize()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender15Scene3DRenderer17beforeSynchronizeEv',
    )

  def shutdown(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DRenderer::shutdown()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3drenderer.html#shutdown
    """
    #  void Qt3DRender::Scene3DRenderer::shutdown()
    self.uglySide.call('ritual_ZN10Qt3DRender15Scene3DRenderer8shutdownEv')

  @staticmethod
  def init(*__, **_) -> Never:
    """
    - Qt's 'void Qt3DRender::Scene3DRenderer::init(Scene3DItem *item,
      Qt3DCore::QAspectEngine *aspectEngine, QRenderAspect *renderAspect)':
      cannot be called and cannot be called through the meta-object and
      cannot be copied: no header file has its code, Qt's source does not
      mark it or its class for use from outside Qt or writes it 'inline' or
      nowhere, and it is no signal, slot or invokable function giving back
      nothing, of a class built on QObject, and Qt's source has no code for
      it that could be told from the rest.
    - Qt's 'void Qt3DRender::Scene3DRenderer::init(Qt3DCore::QAspectEngine
      *aspectEngine, QRenderAspect *renderAspect)': leans on 'vtable for
      Qt3DRender::Scene3DRenderer::GLRenderer', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.Scene3DRenderer.init' has no cute function yet. Qt's "
        "'void Qt3DRender::Scene3DRenderer::init(Scene3DItem *item, "
        "Qt3DCore::QAspectEngine *aspectEngine, QRenderAspect "
        "*renderAspect)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest. Qt's 'void "
        "Qt3DRender::Scene3DRenderer::init(Qt3DCore::QAspectEngine "
        "*aspectEngine, QRenderAspect *renderAspect)': leans on 'vtable for "
        "Qt3DRender::Scene3DRenderer::GLRenderer', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setCleanerHelper(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::Scene3DRenderer::setCleanerHelper(Scene3DCleaner
    *cleaner)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'Qt3DRender.Scene3DRenderer.setCleanerHelper' has no cute function "
        "yet. Qt's 'void "
        "Qt3DRender::Scene3DRenderer::setCleanerHelper(Scene3DCleaner "
        "*cleaner)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
