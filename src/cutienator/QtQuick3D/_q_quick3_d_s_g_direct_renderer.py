"""
QQuick3DSGDirectRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenerenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DSGDirectRenderer to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QRectF
  from . import QQuick3DSceneRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DSGDirectRenderer(QObject):
  """
  The cute side of Qt's QQuick3DSGDirectRenderer: a plain Python object
  standing in front of one C++ QQuick3DSGDirectRenderer.

  It is built on the cute 'QObject', as Qt's QQuick3DSGDirectRenderer is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DSGDirectRenderer that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'renderer',
  'setViewport', 'requestRender', 'setVisibility', 'preSynchronize',
  'prepare', 'render'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuick3DSGDirectRenderer that Python can read are attributes, 6 in all:
  'm_renderer', 'm_window', 'm_viewport', 'm_isVisible', 'm_rhiTexture',
  'renderPending'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DSGDirectRenderer::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DSGDirectRenderer::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DSGDirectRenderer::~QQuick3DSGDirectRenderer()': the
    destructor: Python never removes a C++ QQuick3DSGDirectRenderer.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 2 not a gap; 2 leans on
  'QQuick3DSGDirectRenderer.

  What to expect
  --------------

  - The C++ QQuick3DSGDirectRenderer is created at the first use, not by
    'QQuick3DSGDirectRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DSGDirectRenderer.
  - Qt tells when it has removed the C++ QQuick3DSGDirectRenderer. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DSGDirectRenderer that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QQuick3DSGDirectRenderer, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QQuick3DSGDirectRendererMode(CuteNum):
    """
    The enum 'QQuick3DSGDirectRenderer::QQuick3DSGDirectRendererMode' of Qt,
    with the 2 names Qt gives in it.
    """

    Underlay = Kee[int](0)
    Overlay = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DSGDirectRenderer'

  #  A C++ QQuick3DSGDirectRenderer Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DSGDirectRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DSGDirectRenderer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_renderer = Field()
  m_window = Field()
  m_viewport = Field()
  m_isVisible = Field()
  m_rhiTexture = Field()
  renderPending = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[QQuick3DSceneRenderer]:
    """
    Reads Qt's data member 'QQuick3DSceneRenderer *
    QQuick3DSGDirectRenderer::m_renderer'.
    """
    #  reads the data member QQuick3DSceneRenderer *
    #      QQuick3DSGDirectRenderer::m_renderer
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSGDirectRenderer10m_renderer',
    )
    from . import QQuick3DSceneRenderer
    return QQuick3DSceneRenderer._cuteAt(address)

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow *
    QQuick3DSGDirectRenderer::m_window'.
    """
    #  reads the data member QQuickWindow *
    #      QQuick3DSGDirectRenderer::m_window
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSGDirectRenderer8m_window',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_viewport.GET
  def _getM_viewport(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QQuick3DSGDirectRenderer::m_viewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DSGDirectRenderer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QQuick3DSGDirectRenderer::m_viewport
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSGDirectRenderer10m_viewport',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_isVisible.GET
  def _getM_isVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSGDirectRenderer::m_isVisible'.
    """
    #  reads the data member bool QQuick3DSGDirectRenderer::m_isVisible
    return self.uglySide.call(
        'ritual_get_24QQuick3DSGDirectRenderer11m_isVisible',
    )

  @m_rhiTexture.GET
  def _getM_rhiTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuick3DSGDirectRenderer::m_rhiTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QQuick3DSGDirectRenderer::m_rhiTexture
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSGDirectRenderer12m_rhiTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @renderPending.GET
  def _getRenderPending(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSGDirectRenderer::renderPending'.
    """
    #  reads the data member bool QQuick3DSGDirectRenderer::renderPending
    return self.uglySide.call(
        'ritual_get_24QQuick3DSGDirectRenderer13renderPending',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DSGDirectRenderer::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgdirectrenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DSGDirectRenderer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSGDirectRenderer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.SET
  def _setM_renderer(self, value: QQuick3DSceneRenderer) -> None:
    """
    Writes Qt's data member 'QQuick3DSceneRenderer *
    QQuick3DSGDirectRenderer::m_renderer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DSceneRenderer
    if not isinstance(value, (QQuick3DSceneRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, QQuick3DSceneRenderer, NoneType)
    #  writes the data member QQuick3DSceneRenderer *
    #      QQuick3DSGDirectRenderer::m_renderer
    self.uglySide.call(
        'ritual_set_24QQuick3DSGDirectRenderer10m_renderer',
        self._addressOf(value),
    )

  @m_window.SET
  def _setM_window(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow *
    QQuick3DSGDirectRenderer::m_window'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow *
    #      QQuick3DSGDirectRenderer::m_window
    self.uglySide.call(
        'ritual_set_24QQuick3DSGDirectRenderer8m_window',
        self._addressOf(value),
    )

  @m_viewport.SET
  def _setM_viewport(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QQuick3DSGDirectRenderer::m_viewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_viewport', value, QRectF)
    #  writes the data member QRectF QQuick3DSGDirectRenderer::m_viewport
    self.uglySide.call(
        'ritual_set_24QQuick3DSGDirectRenderer10m_viewport',
        self._valueOf(value),
    )

  @m_isVisible.SET
  def _setM_isVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSGDirectRenderer::m_isVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isVisible', value, bool)
    #  writes the data member bool QQuick3DSGDirectRenderer::m_isVisible
    self.uglySide.call(
        'ritual_set_24QQuick3DSGDirectRenderer11m_isVisible', value,
    )

  @m_rhiTexture.SET
  def _setM_rhiTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuick3DSGDirectRenderer::m_rhiTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_rhiTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuick3DSGDirectRenderer::m_rhiTexture
    self.uglySide.call(
        'ritual_set_24QQuick3DSGDirectRenderer12m_rhiTexture',
        self._addressOf(value),
    )

  @renderPending.SET
  def _setRenderPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSGDirectRenderer::renderPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('renderPending', value, bool)
    #  writes the data member bool QQuick3DSGDirectRenderer::renderPending
    self.uglySide.call(
        'ritual_set_24QQuick3DSGDirectRenderer13renderPending', value,
    )

  @overload(QRectF)
  def setViewport(self, viewport: QRectF) -> None:
    """
    Calls Qt's 'void QQuick3DSGDirectRenderer::setViewport(const QRectF
    &viewport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgdirectrenderer.html#setViewport

    Parameters
    ----------

    viewport : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuick3DSGDirectRenderer::setViewport(const QRectF &viewport)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSGDirectRenderer11setViewportERK6QRectF',
        self._valueOf(viewport),
    )

  @overload(bool)
  def setVisibility(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuick3DSGDirectRenderer::setVisibility(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgdirectrenderer.html#setVisibility

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuick3DSGDirectRenderer::setVisibility(bool visible)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSGDirectRenderer13setVisibilityEb', visible,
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
    Qt's
    'QQuick3DSGDirectRenderer::QQuick3DSGDirectRenderer(QQuick3DSceneRenderer
    *renderer, QQuickWindow *window, QQuick3DSGDirectRendererMode mode)':
    leans on 'QQuick3DSGDirectRenderer::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DSGDirectRenderer.__init__' has no cute function yet. Qt's "
        "'QQuick3DSGDirectRenderer::QQuick3DSGDirectRenderer(QQuick3DSceneRe"
        "nderer *renderer, QQuickWindow *window, "
        "QQuick3DSGDirectRendererMode mode)': leans on "
        "'QQuick3DSGDirectRenderer::qt_metacall(QMetaObject::Call, int, "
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

  def renderer(self) -> Optional[QQuick3DSceneRenderer]:
    """
    Calls Qt's 'QQuick3DSceneRenderer *QQuick3DSGDirectRenderer::renderer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgdirectrenderer.html#renderer

    Returns
    -------

    Optional[QQuick3DSceneRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DSceneRenderer *QQuick3DSGDirectRenderer::renderer()
    address = self.uglySide.call(
        'ritual_ZN24QQuick3DSGDirectRenderer8rendererEv',
    )
    from . import QQuick3DSceneRenderer
    return QQuick3DSceneRenderer._cuteAt(address)

  def requestRender(self) -> None:
    """
    Calls Qt's 'void QQuick3DSGDirectRenderer::requestRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgdirectrenderer.html#requestRender
    """
    #  void QQuick3DSGDirectRenderer::requestRender()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSGDirectRenderer13requestRenderEv',
    )

  def preSynchronize(self) -> None:
    """
    Calls Qt's 'void QQuick3DSGDirectRenderer::preSynchronize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgdirectrenderer.html#preSynchronize
    """
    #  void QQuick3DSGDirectRenderer::preSynchronize()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSGDirectRenderer14preSynchronizeEv',
    )

  def prepare(self) -> None:
    """
    Calls Qt's 'void QQuick3DSGDirectRenderer::prepare()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgdirectrenderer.html#prepare
    """
    #  void QQuick3DSGDirectRenderer::prepare()
    self.uglySide.call('ritual_ZN24QQuick3DSGDirectRenderer7prepareEv')

  def render(self) -> None:
    """
    Calls Qt's 'void QQuick3DSGDirectRenderer::render()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgdirectrenderer.html#render
    """
    #  void QQuick3DSGDirectRenderer::render()
    self.uglySide.call('ritual_ZN24QQuick3DSGDirectRenderer6renderEv')
