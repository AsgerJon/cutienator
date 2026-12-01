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

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import Qt3DRender
from ..Qt3DRender import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QSize
  from ..QtQuick import QQuickWindow
  from ..QtOpenGL import QOpenGLFramebufferObject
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
  Qt3DRender::Scene3DRenderer that Python can read are attributes, 15 in all:
  'm_aspectEngine', 'm_renderAspect', 'm_node', 'm_window', 'm_lastSize',
  'm_boundingRectSize', 'm_multisample', 'm_lastMultisample',
  'm_needsShutdown', 'm_shouldRender', 'm_dirtyViews', 'm_skipFrame',
  'm_compositingMode', 'm_resetRequested', 'm_quickRenderer'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::Scene3DRenderer::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int Qt3DRender::Scene3DRenderer::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::Scene3DRenderer::~Scene3DRenderer()': the destructor:
    Python never removes a C++ Qt3DRender::Scene3DRenderer.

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

  #  The classes Qt writes inside Qt3DRender::Scene3DRenderer, each a class
  #  in here as in C++.

  class GLRenderer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Scene3DRenderer::GLRenderer: a plain
    Python object standing in front of one C++
    Qt3DRender::Scene3DRenderer::GLRenderer.

    What exists
    -----------

    Every function of Qt's Qt3DRender::Scene3DRenderer::GLRenderer that has a
    ritual and that Python can call so far, 8 names in all:
    'createMultisampledFramebufferObject', 'createFramebufferObject',
    'initialize', 'beforeSynchronize', 'beforeRendering',
    'beforeRenderPassRecording', 'shutdown', 'isYUp'. None can be made from
    Python: one comes out of a function of another class that gives one back.
    The data members of Qt's Qt3DRender::Scene3DRenderer::GLRenderer that
    Python can read are attributes, 2 in all: 'm_multisample', 'm_textureId';
    see the section 'NAMESPACE'.

    What has no ritual
    ------------------

    1 of the 9 functions Qt declares: 1 leans on 'vtable for Qt3DRender.

    What to expect
    --------------

    - The C++ Qt3DRender::Scene3DRenderer::GLRenderer is created at the first
      use, not by 'Qt3DRender::Scene3DRenderer::GLRenderer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ Qt3DRender::Scene3DRenderer::GLRenderer.
    - Each name of Qt's Qt3DRender::Scene3DRenderer::GLRenderer that has no
      cute function yet, '__init__', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QSize = WAIT['QSize']
      Scene3DRenderer = WAIT['Qt3DRender.Scene3DRenderer']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Scene3DRenderer::GLRenderer'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::Scene3DRenderer::GLRenderer, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    m_multisample = Field()
    m_textureId = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_multisample.GET
    def _getM_multisample(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DRender::Scene3DRenderer::GLRenderer::m_multisample'.
      """
      #  reads the data member bool
      #      Qt3DRender::Scene3DRenderer::GLRenderer::m_multisample
      return self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer10GLRenderer13m_multisam'
          'ple',
      )

    @m_textureId.GET
    def _getM_textureId(self) -> int:
      """
      Reads Qt's data member 'quint32
      Qt3DRender::Scene3DRenderer::GLRenderer::m_textureId'.
      """
      #  reads the data member quint32
      #      Qt3DRender::Scene3DRenderer::GLRenderer::m_textureId
      return self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer10GLRenderer11m_textureI'
          'd',
      )

    def isYUp(self) -> bool:
      """
      Calls Qt's 'bool Qt3DRender::Scene3DRenderer::GLRenderer::isYUp()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-glrenderer.html#isYUp
      """
      #  bool Qt3DRender::Scene3DRenderer::GLRenderer::isYUp() const
      ritual = 'ritual_ZNK10Qt3DRender15Scene3DRenderer10GLRenderer5isYUpEv'
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZNK10Qt3DRender15Scene3DRenderer10GLRenderer5isYUpE'
            'v')
      return self.uglySide.call(ritual)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_multisample.SET
    def _setM_multisample(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DRender::Scene3DRenderer::GLRenderer::m_multisample'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_multisample', value, bool)
      #  writes the data member bool
      #      Qt3DRender::Scene3DRenderer::GLRenderer::m_multisample
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer10GLRenderer13m_multisam'
          'ple',
          value,
      )

    @m_textureId.SET
    def _setM_textureId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      Qt3DRender::Scene3DRenderer::GLRenderer::m_textureId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_textureId', value, int)
      #  writes the data member quint32
      #      Qt3DRender::Scene3DRenderer::GLRenderer::m_textureId
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer10GLRenderer11m_textureI'
          'd',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def __init__(*__, **_) -> Never:
      """
      Qt's 'Qt3DRender::Scene3DRenderer::GLRenderer::GLRenderer()': leans on
      'vtable for Qt3DRender::Scene3DSGMaterial', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
      """
      raise NotImplementedError(
          "'Qt3DRender.Scene3DRenderer.GLRenderer.__init__' has no cute "
          "function yet. Qt's "
          "'Qt3DRender::Scene3DRenderer::GLRenderer::GLRenderer()': leans "
          "on 'vtable for Qt3DRender::Scene3DSGMaterial', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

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

    @overload(QSize)
    def createMultisampledFramebufferObject(
        self,
        size: QSize,
    ) -> Optional[QOpenGLFramebufferObject]:
      """
      Calls Qt's 'QOpenGLFramebufferObject
      *Qt3DRender::Scene3DRenderer::GLRenderer::
      createMultisampledFramebufferObject(const QSize &size)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-glrenderer.html

      Parameters
      ----------

      size : QSize
        Passed on as a value: Qt reads the C++ QSize, which stays Python's
        own.

      Returns
      -------

      Optional[QOpenGLFramebufferObject]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QOpenGLFramebufferObject *Qt3DRender::Scene3DRenderer::GLRenderer::
      #      createMultisampledFramebufferObject(const QSize &size)
      address = self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer35createMultis'
          'ampledFramebufferObjectERK5QSize',
          self._valueOf(size),
      )
      from ..QtOpenGL import QOpenGLFramebufferObject
      return QOpenGLFramebufferObject._cuteAt(address)

    @overload(QSize)
    def createFramebufferObject(
        self,
        size: QSize,
    ) -> Optional[QOpenGLFramebufferObject]:
      """
      Calls Qt's 'QOpenGLFramebufferObject
      *Qt3DRender::Scene3DRenderer::GLRenderer::createFramebufferObject(const
      QSize &size)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-glrenderer.html

      Parameters
      ----------

      size : QSize
        Passed on as a value: Qt reads the C++ QSize, which stays Python's
        own.

      Returns
      -------

      Optional[QOpenGLFramebufferObject]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QOpenGLFramebufferObject *Qt3DRender::Scene3DRenderer::GLRenderer::
      #      createFramebufferObject(const QSize &size)
      address = self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer23createFrameb'
          'ufferObjectERK5QSize',
          self._valueOf(size),
      )
      from ..QtOpenGL import QOpenGLFramebufferObject
      return QOpenGLFramebufferObject._cuteAt(address)

    @overload(Scene3DRenderer, WAIT['Qt3DRender.Render.AbstractRenderer'])
    @overload(Scene3DRenderer, NoneType)
    @overload(NoneType, WAIT['Qt3DRender.Render.AbstractRenderer'])
    @overload(NoneType, NoneType)
    def initialize(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
        renderer: Optional[Qt3DRender.Render.AbstractRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::GLRenderer::initialize(Scene3DRenderer
      *scene3DRenderer, Qt3DRender::Render::AbstractRenderer *renderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-glrenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      renderer : Optional[Qt3DRender.Render.AbstractRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::GLRenderer::initialize(
      #      Scene3DRenderer *scene3DRenderer,
      #      Qt3DRender::Render::AbstractRenderer *renderer)
      ritual = (
          'ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer10initializeEP'
          'S0_PNS_6Render16AbstractRendererE')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN10Qt3DRender15Scene3DRenderer10GLRenderer10initia'
            'lizeEPS0_PNS_6Render16AbstractRendererE')
      self.uglySide.call(
          ritual,
          self._addressOf(scene3DRenderer), self._addressOf(renderer),
      )

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def beforeSynchronize(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::GLRenderer::beforeSynchronize(
      Scene3DRenderer *scene3DRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-glrenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::GLRenderer::beforeSynchronize(
      #      Scene3DRenderer *scene3DRenderer)
      self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer17beforeSynchr'
          'onizeEPS0_',
          self._addressOf(scene3DRenderer),
      )

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def beforeRendering(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::GLRenderer::beforeRendering(
      Scene3DRenderer *scene3DRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-glrenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::GLRenderer::beforeRendering(
      #      Scene3DRenderer *scene3DRenderer)
      ritual = (
          'ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer15beforeRender'
          'ingEPS0_')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN10Qt3DRender15Scene3DRenderer10GLRenderer15before'
            'RenderingEPS0_')
      self.uglySide.call(ritual, self._addressOf(scene3DRenderer))

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def beforeRenderPassRecording(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::GLRenderer::beforeRenderPassRecording(
      Scene3DRenderer *scene3DRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-glrenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::GLRenderer::
      #      beforeRenderPassRecording(Scene3DRenderer *scene3DRenderer)
      ritual = (
          'ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer25beforeRender'
          'PassRecordingEPS0_')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN10Qt3DRender15Scene3DRenderer10GLRenderer25before'
            'RenderPassRecordingEPS0_')
      self.uglySide.call(ritual, self._addressOf(scene3DRenderer))

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def shutdown(self, sceneRenderer: Optional[Scene3DRenderer]) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::GLRenderer::shutdown(Scene3DRenderer
      *sceneRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-glrenderer.html

      Parameters
      ----------

      sceneRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::GLRenderer::shutdown(
      #      Scene3DRenderer *sceneRenderer)
      ritual = (
          'ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer8shutdownEPS0_')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN10Qt3DRender15Scene3DRenderer10GLRenderer8shutdow'
            'nEPS0_')
      self.uglySide.call(ritual, self._addressOf(sceneRenderer))

  class QuickRenderer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Scene3DRenderer::QuickRenderer: a plain
    Python object standing in front of one C++
    Qt3DRender::Scene3DRenderer::QuickRenderer.

    What exists
    -----------

    Every function of Qt's Qt3DRender::Scene3DRenderer::QuickRenderer that
    has a ritual and that Python can call so far, 6 names in all:
    'initialize', 'beforeSynchronize', 'beforeRendering',
    'beforeRenderPassRecording', 'shutdown', 'isYUp'. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    Qt3DRender::Scene3DRenderer::QuickRenderer that Python can read are
    attributes, 3 in all: 'm_lastMultisample', 'm_lastSize', 'm_renderer';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::Scene3DRenderer::QuickRenderer::~QuickRenderer()':
      the destructor: Python never removes a C++
      Qt3DRender::Scene3DRenderer::QuickRenderer.

    What to expect
    --------------

    - The C++ Qt3DRender::Scene3DRenderer::QuickRenderer is created at the
      first use, not by 'Qt3DRender::Scene3DRenderer::QuickRenderer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++
      Qt3DRender::Scene3DRenderer::QuickRenderer.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      Scene3DRenderer = WAIT['Qt3DRender.Scene3DRenderer']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Scene3DRenderer::QuickRenderer'

    #  A C++ Qt3DRender::Scene3DRenderer::QuickRenderer Python makes is of a
    #  C++ class of ours, in which Python can take functions over. This
    #  ritual hands one over; see 'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_Qt3DRender_Scene3DRenderer_QuickRenderer'

    #  The functions Qt calls itself that
    #  Qt3DRender::Scene3DRenderer::QuickRenderer is the first to declare. A
    #  class of a program built on it can write one anew, and Qt then calls
    #  that. For each name: the key C++ knows the function by, what it gives,
    #  and what it takes.
    __virtual_functions__ = {
        'initialize': (
            ('_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer10initializeEP'
             'S0_PNS_6Render16AbstractRendererE',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'address',
                  'Qt3DQuickScene3D:Qt3DRender.Scene3DRenderer'),
                 ('address', 'address',
                  'Qt3DRender:Qt3DRender.Render.AbstractRenderer'),
             )),
        ),
        'beforeSynchronize': (
            ('_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer17beforeSynchr'
             'onizeEPS0_',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'address',
                  'Qt3DQuickScene3D:Qt3DRender.Scene3DRenderer'),
             )),
        ),
        'beforeRendering': (
            ('_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer15beforeRender'
             'ingEPS0_',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'address',
                  'Qt3DQuickScene3D:Qt3DRender.Scene3DRenderer'),
             )),
        ),
        'beforeRenderPassRecording': (
            ('_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer25beforeRender'
             'PassRecordingEPS0_',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'address',
                  'Qt3DQuickScene3D:Qt3DRender.Scene3DRenderer'),
             )),
        ),
        'shutdown': (
            ('_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer8shutdownEPS0_',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'address',
                  'Qt3DQuickScene3D:Qt3DRender.Scene3DRenderer'),
             )),
        ),
        'isYUp': (
            ('_ZNK10Qt3DRender15Scene3DRenderer13QuickRenderer5isYUpEv',
             ('bool', 'number', ''),
             ()),
        ),
    }

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::Scene3DRenderer::QuickRenderer,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    m_lastMultisample = Field()
    m_lastSize = Field()
    m_renderer = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_lastMultisample.GET
    def _getM_lastMultisample(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastMultisample'.
      """
      #  reads the data member bool
      #      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastMultisample
      return self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer13QuickRenderer17m_lastM'
          'ultisample',
      )

    @m_lastSize.GET
    def _getM_lastSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastSize' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Scene3DRenderer::QuickRenderer. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSize
      #      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastSize
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer13QuickRenderer10m_lastS'
          'ize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @m_renderer.GET
    def _getM_renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
      """
      Reads Qt's data member 'Qt3DRender::Render::AbstractRenderer *
      Qt3DRender::Scene3DRenderer::QuickRenderer::m_renderer'.
      """
      #  reads the data member Qt3DRender::Render::AbstractRenderer *
      #      Qt3DRender::Scene3DRenderer::QuickRenderer::m_renderer
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer13QuickRenderer10m_rende'
          'rer',
      )
      return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

    def isYUp(self) -> bool:
      """
      Calls Qt's 'bool Qt3DRender::Scene3DRenderer::QuickRenderer::isYUp()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-quickrenderer.html
      """
      #  bool Qt3DRender::Scene3DRenderer::QuickRenderer::isYUp() const
      return self.uglySide.call(
          'ritual_ZNK10Qt3DRender15Scene3DRenderer13QuickRenderer5isYUpEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_lastMultisample.SET
    def _setM_lastMultisample(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastMultisample'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_lastMultisample', value, bool)
      #  writes the data member bool
      #      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastMultisample
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer13QuickRenderer17m_lastM'
          'ultisample',
          value,
      )

    @m_lastSize.SET
    def _setM_lastSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastSize'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('m_lastSize', value, QSize)
      #  writes the data member QSize
      #      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastSize
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer13QuickRenderer10m_lastS'
          'ize',
          self._valueOf(value),
      )

    @m_renderer.SET
    def _setM_renderer(
        self,
        value: Qt3DRender.Render.AbstractRenderer,
    ) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::AbstractRenderer *
      Qt3DRender::Scene3DRenderer::QuickRenderer::m_renderer'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (Qt3DRender.Render.AbstractRenderer, NoneType)):
        raise TypeException(
            'm_renderer', value, Qt3DRender.Render.AbstractRenderer, NoneType)
      #  writes the data member Qt3DRender::Render::AbstractRenderer *
      #      Qt3DRender::Scene3DRenderer::QuickRenderer::m_renderer
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer13QuickRenderer10m_rende'
          'rer',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Scene3DRenderer::QuickRenderer::QuickRenderer()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-quickrenderer.html
      """
      #  Qt3DRender::Scene3DRenderer::QuickRenderer::QuickRenderer()
      self._noteCreation(Scene3DRenderer.QuickRenderer, lambda: Rituals.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRendererC1Ev',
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

    @overload(Scene3DRenderer, WAIT['Qt3DRender.Render.AbstractRenderer'])
    @overload(Scene3DRenderer, NoneType)
    @overload(NoneType, WAIT['Qt3DRender.Render.AbstractRenderer'])
    @overload(NoneType, NoneType)
    def initialize(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
        renderer: Optional[Qt3DRender.Render.AbstractRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::QuickRenderer::initialize(Scene3DRenderer
      *scene3DRenderer, Qt3DRender::Render::AbstractRenderer *renderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-quickrenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      renderer : Optional[Qt3DRender.Render.AbstractRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::QuickRenderer::initialize(
      #      Scene3DRenderer *scene3DRenderer,
      #      Qt3DRender::Render::AbstractRenderer *renderer)
      self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer10initializ'
          'eEPS0_PNS_6Render16AbstractRendererE',
          self._addressOf(scene3DRenderer), self._addressOf(renderer),
      )

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def beforeSynchronize(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::QuickRenderer::beforeSynchronize(
      Scene3DRenderer *scene3DRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-quickrenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::QuickRenderer::beforeSynchronize(
      #      Scene3DRenderer *scene3DRenderer)
      self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer17beforeSyn'
          'chronizeEPS0_',
          self._addressOf(scene3DRenderer),
      )

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def beforeRendering(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::QuickRenderer::beforeRendering(
      Scene3DRenderer *scene3DRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-quickrenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::QuickRenderer::beforeRendering(
      #      Scene3DRenderer *scene3DRenderer)
      self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer15beforeRen'
          'deringEPS0_',
          self._addressOf(scene3DRenderer),
      )

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def beforeRenderPassRecording(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::QuickRenderer::beforeRenderPassRecording(
      Scene3DRenderer *scene3DRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-quickrenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::QuickRenderer::
      #      beforeRenderPassRecording(Scene3DRenderer *scene3DRenderer)
      self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer25beforeRen'
          'derPassRecordingEPS0_',
          self._addressOf(scene3DRenderer),
      )

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def shutdown(self, sceneRenderer: Optional[Scene3DRenderer]) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::QuickRenderer::shutdown(Scene3DRenderer
      *sceneRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-quickrenderer.html

      Parameters
      ----------

      sceneRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::QuickRenderer::shutdown(
      #      Scene3DRenderer *sceneRenderer)
      self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer8shutdownEP'
          'S0_',
          self._addressOf(sceneRenderer),
      )

  class RHIRenderer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Scene3DRenderer::RHIRenderer: a plain
    Python object standing in front of one C++
    Qt3DRender::Scene3DRenderer::RHIRenderer.

    What exists
    -----------

    Every function of Qt's Qt3DRender::Scene3DRenderer::RHIRenderer that has
    a ritual and that Python can call so far, 7 names in all: 'initialize',
    'beforeSynchronize', 'beforeRendering', 'beforeRenderPassRecording',
    'shutdown', 'isYUp', 'releaseRHIResources'. None can be made from Python:
    one comes out of a function of another class that gives one back. The
    data members of Qt's Qt3DRender::Scene3DRenderer::RHIRenderer that Python
    can read are attributes, 7 in all: 'm_rhiTexture',
    'm_rhiColorRenderBuffer', 'm_rhiMSAARenderBuffer',
    'm_rhiDepthRenderBuffer', 'm_rhiRenderTarget',
    'm_rhiRenderTargetPassDescriptor', 'm_rhi'; see the section 'NAMESPACE'.

    What has no ritual
    ------------------

    1 of the 8 functions Qt declares: 1 leans on 'vtable for Qt3DRender.

    What to expect
    --------------

    - The C++ Qt3DRender::Scene3DRenderer::RHIRenderer is created at the
      first use, not by 'Qt3DRender::Scene3DRenderer::RHIRenderer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ Qt3DRender::Scene3DRenderer::RHIRenderer.
    - Each name of Qt's Qt3DRender::Scene3DRenderer::RHIRenderer that has no
      cute function yet, '__init__', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      Scene3DRenderer = WAIT['Qt3DRender.Scene3DRenderer']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Scene3DRenderer::RHIRenderer'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::Scene3DRenderer::RHIRenderer,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    m_rhiTexture = Field()
    m_rhiColorRenderBuffer = Field()
    m_rhiMSAARenderBuffer = Field()
    m_rhiDepthRenderBuffer = Field()
    m_rhiRenderTarget = Field()
    m_rhiRenderTargetPassDescriptor = Field()
    m_rhi = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_rhiTexture.GET
    def _getM_rhiTexture(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiTexture'.
      """
      #  reads the data member QRhiTexture *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiTexture
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer12m_rhiText'
          'ure',
      )
      from ..QtGui import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @m_rhiColorRenderBuffer.GET
    def _getM_rhiColorRenderBuffer(self) -> Optional[QRhiRenderBuffer]:
      """
      Reads Qt's data member 'QRhiRenderBuffer *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiColorRenderBuffer'.
      """
      #  reads the data member QRhiRenderBuffer *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiColorRenderBuffer
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer22m_rhiColo'
          'rRenderBuffer',
      )
      from ..QtGui import QRhiRenderBuffer
      return QRhiRenderBuffer._cuteAt(address)

    @m_rhiMSAARenderBuffer.GET
    def _getM_rhiMSAARenderBuffer(self) -> Optional[QRhiRenderBuffer]:
      """
      Reads Qt's data member 'QRhiRenderBuffer *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiMSAARenderBuffer'.
      """
      #  reads the data member QRhiRenderBuffer *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiMSAARenderBuffer
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer21m_rhiMSAA'
          'RenderBuffer',
      )
      from ..QtGui import QRhiRenderBuffer
      return QRhiRenderBuffer._cuteAt(address)

    @m_rhiDepthRenderBuffer.GET
    def _getM_rhiDepthRenderBuffer(self) -> Optional[QRhiRenderBuffer]:
      """
      Reads Qt's data member 'QRhiRenderBuffer *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiDepthRenderBuffer'.
      """
      #  reads the data member QRhiRenderBuffer *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiDepthRenderBuffer
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer22m_rhiDept'
          'hRenderBuffer',
      )
      from ..QtGui import QRhiRenderBuffer
      return QRhiRenderBuffer._cuteAt(address)

    @m_rhiRenderTarget.GET
    def _getM_rhiRenderTarget(self) -> Optional[QRhiTextureRenderTarget]:
      """
      Reads Qt's data member 'QRhiTextureRenderTarget *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTarget'.
      """
      #  reads the data member QRhiTextureRenderTarget *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTarget
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer17m_rhiRend'
          'erTarget',
      )
      from ..QtGui import QRhiTextureRenderTarget
      return QRhiTextureRenderTarget._cuteAt(address)

    @m_rhiRenderTargetPassDescriptor.GET
    def _getM_rhiRenderTargetPassDescriptor(
        self,
    ) -> Optional[QRhiRenderPassDescriptor]:
      """
      Reads Qt's data member 'QRhiRenderPassDescriptor *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTargetPassDescriptor'.
      """
      #  reads the data member QRhiRenderPassDescriptor *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::
      #      m_rhiRenderTargetPassDescriptor
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer31m_rhiRend'
          'erTargetPassDescriptor',
      )
      from ..QtGui import QRhiRenderPassDescriptor
      return QRhiRenderPassDescriptor._cuteAt(address)

    @m_rhi.GET
    def _getM_rhi(self) -> Optional[QRhi]:
      """
      Reads Qt's data member 'QRhi *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhi'.
      """
      #  reads the data member QRhi *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhi
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer5m_rhi',
      )
      from ..QtGui import QRhi
      return QRhi._cuteAt(address)

    def isYUp(self) -> bool:
      """
      Calls Qt's 'bool Qt3DRender::Scene3DRenderer::RHIRenderer::isYUp()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-rhirenderer.html
      """
      #  bool Qt3DRender::Scene3DRenderer::RHIRenderer::isYUp() const
      ritual = 'ritual_ZNK10Qt3DRender15Scene3DRenderer11RHIRenderer5isYUpEv'
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZNK10Qt3DRender15Scene3DRenderer11RHIRenderer5isYUp'
            'Ev')
      return self.uglySide.call(ritual)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_rhiTexture.SET
    def _setM_rhiTexture(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiTexture'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('m_rhiTexture', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiTexture
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer12m_rhiText'
          'ure',
          self._addressOf(value),
      )

    @m_rhiColorRenderBuffer.SET
    def _setM_rhiColorRenderBuffer(self, value: QRhiRenderBuffer) -> None:
      """
      Writes Qt's data member 'QRhiRenderBuffer *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiColorRenderBuffer'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiRenderBuffer
      if not isinstance(value, (QRhiRenderBuffer, NoneType)):
        raise TypeException(
            'm_rhiColorRenderBuffer', value, QRhiRenderBuffer, NoneType)
      #  writes the data member QRhiRenderBuffer *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiColorRenderBuffer
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer22m_rhiColo'
          'rRenderBuffer',
          self._addressOf(value),
      )

    @m_rhiMSAARenderBuffer.SET
    def _setM_rhiMSAARenderBuffer(self, value: QRhiRenderBuffer) -> None:
      """
      Writes Qt's data member 'QRhiRenderBuffer *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiMSAARenderBuffer'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiRenderBuffer
      if not isinstance(value, (QRhiRenderBuffer, NoneType)):
        raise TypeException(
            'm_rhiMSAARenderBuffer', value, QRhiRenderBuffer, NoneType)
      #  writes the data member QRhiRenderBuffer *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiMSAARenderBuffer
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer21m_rhiMSAA'
          'RenderBuffer',
          self._addressOf(value),
      )

    @m_rhiDepthRenderBuffer.SET
    def _setM_rhiDepthRenderBuffer(self, value: QRhiRenderBuffer) -> None:
      """
      Writes Qt's data member 'QRhiRenderBuffer *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiDepthRenderBuffer'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiRenderBuffer
      if not isinstance(value, (QRhiRenderBuffer, NoneType)):
        raise TypeException(
            'm_rhiDepthRenderBuffer', value, QRhiRenderBuffer, NoneType)
      #  writes the data member QRhiRenderBuffer *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiDepthRenderBuffer
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer22m_rhiDept'
          'hRenderBuffer',
          self._addressOf(value),
      )

    @m_rhiRenderTarget.SET
    def _setM_rhiRenderTarget(self, value: QRhiTextureRenderTarget) -> None:
      """
      Writes Qt's data member 'QRhiTextureRenderTarget *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTarget'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTextureRenderTarget
      if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
        raise TypeException(
            'm_rhiRenderTarget', value, QRhiTextureRenderTarget, NoneType)
      #  writes the data member QRhiTextureRenderTarget *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTarget
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer17m_rhiRend'
          'erTarget',
          self._addressOf(value),
      )

    @m_rhiRenderTargetPassDescriptor.SET
    def _setM_rhiRenderTargetPassDescriptor(
        self,
        value: QRhiRenderPassDescriptor,
    ) -> None:
      """
      Writes Qt's data member 'QRhiRenderPassDescriptor *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTargetPassDescriptor'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiRenderPassDescriptor
      if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
        raise TypeException(
            'm_rhiRenderTargetPassDescriptor', value, QRhiRenderPassDescriptor, NoneType)
      #  writes the data member QRhiRenderPassDescriptor *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::
      #      m_rhiRenderTargetPassDescriptor
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer31m_rhiRend'
          'erTargetPassDescriptor',
          self._addressOf(value),
      )

    @m_rhi.SET
    def _setM_rhi(self, value: QRhi) -> None:
      """
      Writes Qt's data member 'QRhi *
      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhi'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhi
      if not isinstance(value, (QRhi, NoneType)):
        raise TypeException('m_rhi', value, QRhi, NoneType)
      #  writes the data member QRhi *
      #      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhi
      self.uglySide.call(
          'ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer5m_rhi',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def __init__(*__, **_) -> Never:
      """
      Qt's 'Qt3DRender::Scene3DRenderer::RHIRenderer::RHIRenderer()': leans
      on 'vtable for Qt3DRender::Scene3DSGMaterial', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
      """
      raise NotImplementedError(
          "'Qt3DRender.Scene3DRenderer.RHIRenderer.__init__' has no cute "
          "function yet. Qt's "
          "'Qt3DRender::Scene3DRenderer::RHIRenderer::RHIRenderer()': leans "
          "on 'vtable for Qt3DRender::Scene3DSGMaterial', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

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

    @overload(Scene3DRenderer, WAIT['Qt3DRender.Render.AbstractRenderer'])
    @overload(Scene3DRenderer, NoneType)
    @overload(NoneType, WAIT['Qt3DRender.Render.AbstractRenderer'])
    @overload(NoneType, NoneType)
    def initialize(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
        renderer: Optional[Qt3DRender.Render.AbstractRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::RHIRenderer::initialize(Scene3DRenderer
      *scene3DRenderer, Qt3DRender::Render::AbstractRenderer *renderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-rhirenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      renderer : Optional[Qt3DRender.Render.AbstractRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::RHIRenderer::initialize(
      #      Scene3DRenderer *scene3DRenderer,
      #      Qt3DRender::Render::AbstractRenderer *renderer)
      ritual = (
          'ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer10initializeE'
          'PS0_PNS_6Render16AbstractRendererE')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer10initi'
            'alizeEPS0_PNS_6Render16AbstractRendererE')
      self.uglySide.call(
          ritual,
          self._addressOf(scene3DRenderer), self._addressOf(renderer),
      )

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def beforeSynchronize(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::RHIRenderer::beforeSynchronize(
      Scene3DRenderer *scene3DRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-rhirenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::RHIRenderer::beforeSynchronize(
      #      Scene3DRenderer *scene3DRenderer)
      self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer17beforeSynch'
          'ronizeEPS0_',
          self._addressOf(scene3DRenderer),
      )

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def beforeRendering(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::RHIRenderer::beforeRendering(
      Scene3DRenderer *scene3DRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-rhirenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::RHIRenderer::beforeRendering(
      #      Scene3DRenderer *scene3DRenderer)
      ritual = (
          'ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer15beforeRende'
          'ringEPS0_')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer15befor'
            'eRenderingEPS0_')
      self.uglySide.call(ritual, self._addressOf(scene3DRenderer))

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def beforeRenderPassRecording(
        self,
        scene3DRenderer: Optional[Scene3DRenderer],
    ) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::RHIRenderer::beforeRenderPassRecording(
      Scene3DRenderer *scene3DRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-rhirenderer.html

      Parameters
      ----------

      scene3DRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::RHIRenderer::
      #      beforeRenderPassRecording(Scene3DRenderer *scene3DRenderer)
      ritual = (
          'ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer25beforeRende'
          'rPassRecordingEPS0_')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer25befor'
            'eRenderPassRecordingEPS0_')
      self.uglySide.call(ritual, self._addressOf(scene3DRenderer))

    @overload(Scene3DRenderer)
    @overload(NoneType)
    def shutdown(self, sceneRenderer: Optional[Scene3DRenderer]) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::RHIRenderer::shutdown(Scene3DRenderer
      *sceneRenderer)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-rhirenderer.html

      Parameters
      ----------

      sceneRenderer : Optional[Scene3DRenderer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void Qt3DRender::Scene3DRenderer::RHIRenderer::shutdown(
      #      Scene3DRenderer *sceneRenderer)
      ritual = (
          'ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer8shutdownEPS0'
          '_')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer8shutdo'
            'wnEPS0_')
      self.uglySide.call(ritual, self._addressOf(sceneRenderer))

    def releaseRHIResources(self) -> None:
      """
      Calls Qt's 'void
      Qt3DRender::Scene3DRenderer::RHIRenderer::releaseRHIResources()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-scene3drenderer-rhirenderer.html
      """
      #  void Qt3DRender::Scene3DRenderer::RHIRenderer::releaseRHIResources()
      self.uglySide.call(
          'ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer19releaseRHIR'
          'esourcesEv',
      )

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
  m_quickRenderer = Field()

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

  @m_quickRenderer.GET
  def _getM_quickRenderer(self) -> Optional[QuickRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::Scene3DRenderer::QuickRenderer *
    Qt3DRender::Scene3DRenderer::m_quickRenderer'.
    """
    #  reads the data member QuickRenderer *
    #      Qt3DRender::Scene3DRenderer::m_quickRenderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender15Scene3DRenderer15m_quickRenderer',
    )
    return Qt3DRender.Scene3DRenderer.QuickRenderer._cuteAt(address)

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

  @m_quickRenderer.SET
  def _setM_quickRenderer(self, value: QuickRenderer) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Scene3DRenderer::QuickRenderer *
    Qt3DRender::Scene3DRenderer::m_quickRenderer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Scene3DRenderer.QuickRenderer, NoneType)):
      raise TypeException(
          'm_quickRenderer', value, Qt3DRender.Scene3DRenderer.QuickRenderer, NoneType)
    #  writes the data member QuickRenderer *
    #      Qt3DRender::Scene3DRenderer::m_quickRenderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender15Scene3DRenderer15m_quickRenderer',
        self._addressOf(value),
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
      Qt3DRender::Scene3DSGMaterial', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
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
        "Qt3DRender::Scene3DSGMaterial', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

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
