"""
Qt3DRender::Render::AbstractRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/abstractrenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::AbstractRenderer to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..QtCore import QHash, QStringList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QObject, QVariant
  from ..QtGui import QKeyEvent, QMouseEvent, QOpenGLContext, QRhi
  from ..QtGui import QRhiCommandBuffer, QRhiRenderTarget, QScreen
  from ..QtGui import QSurfaceFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QKeyEvent = WAIT['QKeyEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QObject = WAIT['QObject']
  QOpenGLContext = WAIT['QOpenGLContext']
  QRhi = WAIT['QRhi']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QRhiRenderTarget = WAIT['QRhiRenderTarget']
  QScreen = WAIT['QScreen']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AbstractRenderer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::AbstractRenderer: a plain Python
  object standing in front of one C++ Qt3DRender::Render::AbstractRenderer.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::AbstractRenderer that has a
  ritual and that Python can call so far, 50 names in all: 'dumpInfo', 'api',
  'setRenderDriver', 'renderDriver', 'time', 'setTime', 'setJobsInLastFrame',
  'setAspect', 'setNodeManagers', 'setServices', 'setSurfaceExposed',
  'aspect', 'nodeManagers', 'services', 'initialize', 'shutdown',
  'releaseGraphicsResources', 'render', 'cleanGraphicsResources',
  'isRunning', 'markDirty', 'dirtyBits', 'shouldRender', 'skipNextFrame',
  'jobsDone', 'processMouseEvent', 'processKeyEvent', 'setSceneRoot',
  'sceneRoot', 'frameGraphRoot', 'frameAdvanceService', 'setSettings',
  'settings', 'executeCommand', 'setOpenGLContext', 'setRHIContext',
  'setDefaultRHIRenderTarget', 'setRHICommandBuffer', 'setScreen', 'screen',
  'accessOpenGLTexture', 'resourceAccessor', 'setOffscreenSurfaceHelper',
  'format', 'shareContext', 'contextInfo', 'containsGeneratedShaderGraph',
  'cachedGeneratedShaderGraph', 'insertGeneratedShaderGraph',
  'removeGeneratedShaderGraph'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's Qt3DRender::Render::AbstractRenderer that Python can read are
  attributes, 1 in all: 'm_cachedGeneratedShaderGraphes'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::AbstractRenderer::~AbstractRenderer()': the
    destructor: Python never removes a C++
    Qt3DRender::Render::AbstractRenderer.
  - Qt's 'std::vector<Qt3DCore::QAspectJobPtr>
    Qt3DRender::Render::AbstractRenderer::preRenderingJobs()': gives a type
    Python has no way to take yet.
  - Qt's 'std::vector<Qt3DCore::QAspectJobPtr>
    Qt3DRender::Render::AbstractRenderer::renderBinJobs()': gives a type
    Python has no way to take yet.

  What has no ritual
  ------------------

  1 of the 54 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::AbstractRenderer is created at the first use,
    not by 'Qt3DRender::Render::AbstractRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::AbstractRenderer.
  - Each name of Qt's Qt3DRender::Render::AbstractRenderer that has no cute
    function yet, '__init__', 'preRenderingJobs', 'renderBinJobs', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside Qt3DRender::Render::AbstractRenderer, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class BackendNodeDirtyFlag(CuteFlags):
    """
    The flags enum
    'Qt3DRender::Render::AbstractRenderer::BackendNodeDirtyFlag' of Qt, with
    the 16 names Qt gives in it. Qt names the type of its combinations
    'Qt3DRender::Render::AbstractRenderer::BackendNodeDirtySet'.
    """

    TransformDirty = 0x1
    MaterialDirty = 0x2
    GeometryDirty = 0x4
    ComputeDirty = 0x8
    ParameterDirty = 0x10
    FrameGraphDirty = 0x20
    EntityEnabledDirty = 0x40
    BuffersDirty = 0x80
    TexturesDirty = 0x100
    ShadersDirty = 0x200
    SkeletonDataDirty = 0x400
    JointDirty = 0x800
    LayersDirty = 0x1000
    TechniquesDirty = 0x2000
    LightsDirty = 0x8000
    AllDirty = 0xffffff

  BackendNodeDirtySet = BackendNodeDirtyFlag

  class RenderDriver(CuteNum):
    """
    The enum 'Qt3DRender::Render::AbstractRenderer::RenderDriver' of Qt, with
    the 2 names Qt gives in it.
    """

    Qt3D = Kee[int](0)
    Scene3D = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::AbstractRenderer'

  #  A C++ Qt3DRender::Render::AbstractRenderer Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_AbstractRenderer'

  #  The functions Qt calls itself that Qt3DRender::Render::AbstractRenderer
  #  is the first to declare and that cannot be handed to Python yet, each as
  #  Qt declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'preRenderingJobs': (
          'std::vector<Qt3DCore::QAspectJobPtr> '
          'Qt3DRender::Render::AbstractRenderer::preRenderingJobs()',
      ),
      'renderBinJobs': (
          'std::vector<Qt3DCore::QAspectJobPtr> '
          'Qt3DRender::Render::AbstractRenderer::renderBinJobs()',
      ),
      'accessOpenGLTexture': (
          'bool '
          'Qt3DRender::Render::AbstractRenderer::accessOpenGLTexture(Qt3DCo'
          're::QNodeId, QOpenGLTexture **, QMutex **, bool)',
      ),
      'resourceAccessor': (
          'QSharedPointer<RenderBackendResourceAccessor> '
          'Qt3DRender::Render::AbstractRenderer::resourceAccessor() const',
      ),
  }

  #  The functions Qt calls itself that Qt3DRender::Render::AbstractRenderer
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'dumpInfo': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer8dumpInfoEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'api': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer3apiEv',
           ('int', 'enum', 'Qt3DRender:Qt3DRender.API'),
           ()),
      ),
      'setRenderDriver': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer15setRenderDriverENS1_1'
           '2RenderDriverE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'Qt3DRender:Qt3DRender.Render.AbstractRenderer.RenderDriver'),
           )),
      ),
      'renderDriver': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer12renderDriverEv',
           ('int', 'enum',
            'Qt3DRender:Qt3DRender.Render.AbstractRenderer.RenderDriver'),
           ()),
      ),
      'time': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer4timeEv',
           ('long long', 'number', ''),
           ()),
      ),
      'setTime': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer7setTimeEx',
           ('nothing', 'nothing', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'setJobsInLastFrame': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer18setJobsInLastFrameEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setAspect': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer9setAspectEPNS_13QRende'
           'rAspectE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'Qt3DRender:Qt3DRender.QRenderAspect'),
           )),
      ),
      'setNodeManagers': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer15setNodeManagersEPNS0_'
           '12NodeManagersE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'Qt3DRender:Qt3DRender.Render.NodeManagers'),
           )),
      ),
      'setServices': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer11setServicesEPN8Qt3DCo'
           're15QServiceLocatorE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'Qt3DCore:Qt3DCore.QServiceLocator'),
           )),
      ),
      'setSurfaceExposed': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer17setSurfaceExposedEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'aspect': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer6aspectEv',
           ('address', 'address', 'Qt3DRender:Qt3DRender.QRenderAspect'),
           ()),
      ),
      'nodeManagers': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer12nodeManagersEv',
           ('address', 'address',
            'Qt3DRender:Qt3DRender.Render.NodeManagers'),
           ()),
      ),
      'services': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer8servicesEv',
           ('address', 'address', 'Qt3DCore:Qt3DCore.QServiceLocator'),
           ()),
      ),
      'initialize': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer10initializeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'shutdown': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer8shutdownEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'releaseGraphicsResources': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer24releaseGraphicsResour'
           'cesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'render': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer6renderEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'cleanGraphicsResources': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer22cleanGraphicsResource'
           'sEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'isRunning': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer9isRunningEv',
           ('bool', 'number', ''),
           ()),
      ),
      'markDirty': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer9markDirtyE6QFlagsINS1_'
           '20BackendNodeDirtyFlagEEPNS0_11BackendNodeE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags',
                'Qt3DRender:Qt3DRender.Render.AbstractRenderer.BackendNodeDirtyFlag'),
               ('address', 'address',
                'Qt3DRender:Qt3DRender.Render.BackendNode'),
           )),
      ),
      'dirtyBits': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer9dirtyBitsEv',
           ('int', 'flags',
            'Qt3DRender:Qt3DRender.Render.AbstractRenderer.BackendNodeDirtyFlag'),
           ()),
      ),
      'shouldRender': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer12shouldRenderEv',
           ('bool', 'number', ''),
           ()),
      ),
      'skipNextFrame': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer13skipNextFrameEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'jobsDone': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer8jobsDoneEPN8Qt3DCore14'
           'QAspectManagerE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'Qt3DCore:Qt3DCore.QAspectManager'),
           )),
      ),
      'processMouseEvent': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer17processMouseEventEP7Q'
           'ObjectP11QMouseEvent',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'address', 'QtGui:QMouseEvent'),
           )),
      ),
      'processKeyEvent': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer15processKeyEventEP7QOb'
           'jectP9QKeyEvent',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'address', 'QtGui:QKeyEvent'),
           )),
      ),
      'setSceneRoot': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer12setSceneRootEPNS0_6En'
           'tityE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'Qt3DRender:Qt3DRender.Render.Entity'),
           )),
      ),
      'sceneRoot': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer9sceneRootEv',
           ('address', 'address', 'Qt3DRender:Qt3DRender.Render.Entity'),
           ()),
      ),
      'frameGraphRoot': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer14frameGraphRootEv',
           ('address', 'address',
            'Qt3DRender:Qt3DRender.Render.FrameGraphNode'),
           ()),
      ),
      'frameAdvanceService': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer19frameAdvanceServiceE'
           'v',
           ('address', 'address',
            'Qt3DCore:Qt3DCore.QAbstractFrameAdvanceService'),
           ()),
      ),
      'setSettings': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer11setSettingsEPNS0_14Re'
           'nderSettingsE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'Qt3DRender:Qt3DRender.Render.RenderSettings'),
           )),
      ),
      'settings': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer8settingsEv',
           ('address', 'address',
            'Qt3DRender:Qt3DRender.Render.RenderSettings'),
           ()),
      ),
      'executeCommand': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer14executeCommandERK5QLi'
           'stI7QStringE',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'list', 'QList|text'),
           )),
      ),
      'setOpenGLContext': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer16setOpenGLContextEP14Q'
           'OpenGLContext',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QOpenGLContext'),
           )),
      ),
      'setRHIContext': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer13setRHIContextEP4QRhi',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhi'),
           )),
      ),
      'setDefaultRHIRenderTarget': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer25setDefaultRHIRenderTa'
           'rgetEP16QRhiRenderTarget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiRenderTarget'),
           )),
      ),
      'setRHICommandBuffer': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer19setRHICommandBufferEP'
           '17QRhiCommandBuffer',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
           )),
      ),
      'setScreen': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer9setScreenEP7QScreen',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QScreen'),
           )),
      ),
      'screen': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer6screenEv',
           ('address', 'address', 'QtGui:QScreen'),
           ()),
      ),
      'setOffscreenSurfaceHelper': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer25setOffscreenSurfaceHe'
           'lperEPNS0_22OffscreenSurfaceHelperE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'Qt3DRender:Qt3DRender.Render.OffscreenSurfaceHelper'),
           )),
      ),
      'format': (
          ('_ZN10Qt3DRender6Render16AbstractRenderer6formatEv',
           ('address', 'value', 'QtGui:QSurfaceFormat'),
           ()),
      ),
      'shareContext': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer12shareContextEv',
           ('address', 'address', 'QtGui:QOpenGLContext'),
           ()),
      ),
      'contextInfo': (
          ('_ZNK10Qt3DRender6Render16AbstractRenderer11contextInfoEv',
           ('address', 'address',
            'Qt3DRender:Qt3DRender.GraphicsApiFilterData'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::AbstractRenderer, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_cachedGeneratedShaderGraphes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cachedGeneratedShaderGraphes.GET
  def _getM_cachedGeneratedShaderGraphes(
      self,
  ) -> QHash[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QHash<QByteArray, QByteArray>
    Qt3DRender::Render::AbstractRenderer::m_cachedGeneratedShaderGraphes' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::AbstractRenderer. It keeps
    this object alive while it is held.
    """
    #  reads the data member QHash<QByteArray, QByteArray>
    #      Qt3DRender::Render::AbstractRenderer::
    #      m_cachedGeneratedShaderGraphes
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16AbstractRenderer30m_cachedGenerate'
        'dShaderGraphes',
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, QByteArray]._cuteInside(address, self)

  @abstract
  def api(self) -> Qt3DRender.API:
    """
    Qt's 'API Qt3DRender::Render::AbstractRenderer::api() const', an abstract
    method: a class built on AbstractRenderer writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#api

    Returns
    -------

    Qt3DRender.API
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt3DRender.API(number)'
      gives.
    """

  @abstract
  def renderDriver(self) -> RenderDriver:
    """
    Qt's 'RenderDriver Qt3DRender::Render::AbstractRenderer::renderDriver()
    const', an abstract method: a class built on AbstractRenderer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Returns
    -------

    RenderDriver
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RenderDriver(number)'
      gives.
    """

  @abstract
  def time(self) -> int:
    """
    Qt's 'qint64 Qt3DRender::Render::AbstractRenderer::time() const', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#time
    """

  @abstract
  def aspect(self) -> Optional[Qt3DRender.QRenderAspect]:
    """
    Qt's 'QRenderAspect *Qt3DRender::Render::AbstractRenderer::aspect()
    const', an abstract method: a class built on AbstractRenderer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#aspect

    Returns
    -------

    Optional[Qt3DRender.QRenderAspect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def nodeManagers(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Qt's 'NodeManagers *Qt3DRender::Render::AbstractRenderer::nodeManagers()
    const', an abstract method: a class built on AbstractRenderer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Returns
    -------

    Optional[Qt3DRender.Render.NodeManagers]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def services(self) -> Optional[Qt3DCore.QServiceLocator]:
    """
    Qt's 'Qt3DCore::QServiceLocator
    *Qt3DRender::Render::AbstractRenderer::services() const', an abstract
    method: a class built on AbstractRenderer writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#services

    Returns
    -------

    Optional[Qt3DCore.QServiceLocator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def isRunning(self) -> bool:
    """
    Qt's 'bool Qt3DRender::Render::AbstractRenderer::isRunning() const', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#isRunning
    """

  @abstract
  def shouldRender(self) -> bool:
    """
    Qt's 'bool Qt3DRender::Render::AbstractRenderer::shouldRender() const',
    an abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html
    """

  @abstract
  def sceneRoot(self) -> Optional[Qt3DRender.Render.Entity]:
    """
    Qt's 'Entity *Qt3DRender::Render::AbstractRenderer::sceneRoot() const',
    an abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#sceneRoot

    Returns
    -------

    Optional[Qt3DRender.Render.Entity]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def frameGraphRoot(self) -> Optional[Qt3DRender.Render.FrameGraphNode]:
    """
    Qt's 'FrameGraphNode
    *Qt3DRender::Render::AbstractRenderer::frameGraphRoot() const', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Returns
    -------

    Optional[Qt3DRender.Render.FrameGraphNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def frameAdvanceService(
      self,
  ) -> Optional[Qt3DCore.QAbstractFrameAdvanceService]:
    """
    Qt's 'Qt3DCore::QAbstractFrameAdvanceService
    *Qt3DRender::Render::AbstractRenderer::frameAdvanceService() const', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Returns
    -------

    Optional[Qt3DCore.QAbstractFrameAdvanceService]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def settings(self) -> Optional[Qt3DRender.Render.RenderSettings]:
    """
    Qt's 'RenderSettings *Qt3DRender::Render::AbstractRenderer::settings()
    const', an abstract method: a class built on AbstractRenderer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#settings

    Returns
    -------

    Optional[Qt3DRender.Render.RenderSettings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  def screen(self) -> Optional[QScreen]:
    """
    Calls Qt's 'QScreen *Qt3DRender::Render::AbstractRenderer::screen()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#screen

    Returns
    -------

    Optional[QScreen]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScreen *Qt3DRender::Render::AbstractRenderer::screen() const
    ritual = 'ritual_ZNK10Qt3DRender6Render16AbstractRenderer6screenEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10Qt3DRender6Render16AbstractRenderer6screenEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QScreen
    return QScreen._cuteAt(address)

  def resourceAccessor(
      self,
  ) -> Optional[Qt3DRender.Render.RenderBackendResourceAccessor]:
    """
    Calls Qt's 'QSharedPointer<RenderBackendResourceAccessor>
    Qt3DRender::Render::AbstractRenderer::resourceAccessor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Returns
    -------

    Optional[Qt3DRender.Render.RenderBackendResourceAccessor]
      The cute object the
      QSharedPointer<Qt3DRender::Render::RenderBackendResourceAccessor> Qt
      gave back points at, which holds a copy of it, so the object lives as
      long as Python holds it; None when it points at none.
    """
    #  QSharedPointer<RenderBackendResourceAccessor>
    #      Qt3DRender::Render::AbstractRenderer::resourceAccessor() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16AbstractRenderer16resourceAccessorE'
        'v',
    )
    return Qt3DRender.Render.RenderBackendResourceAccessor._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_Render_AbstractRenderer__qsp_Qt3DRender_Render_Ren'
            'derBackendResourceAccessor'))

  @abstract
  def shareContext(self) -> Optional[QOpenGLContext]:
    """
    Qt's 'QOpenGLContext
    *Qt3DRender::Render::AbstractRenderer::shareContext() const', an abstract
    method: a class built on AbstractRenderer writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def contextInfo(self) -> Optional[Qt3DRender.GraphicsApiFilterData]:
    """
    Qt's 'const GraphicsApiFilterData
    *Qt3DRender::Render::AbstractRenderer::contextInfo() const', an abstract
    method: a class built on AbstractRenderer writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Returns
    -------

    Optional[Qt3DRender.GraphicsApiFilterData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QByteArray)
  def containsGeneratedShaderGraph(self, key: QByteArray) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::AbstractRenderer::containsGeneratedShaderGraph(const
    QByteArray &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    key : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool Qt3DRender::Render::AbstractRenderer::
    #      containsGeneratedShaderGraph(const QByteArray &key) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16AbstractRenderer28containsGenerated'
        'ShaderGraphERK10QByteArray',
        self._valueOf(key),
    )

  @overload(QByteArray)
  def cachedGeneratedShaderGraph(self, key: QByteArray) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DRender::Render::AbstractRenderer::cachedGeneratedShaderGraph(const
    QByteArray &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    key : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray
    #      Qt3DRender::Render::AbstractRenderer::cachedGeneratedShaderGraph(
    #      const QByteArray &key) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16AbstractRenderer26cachedGeneratedSh'
        'aderGraphERK10QByteArray',
        self._valueOf(key),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cachedGeneratedShaderGraphes.SET
  def _setM_cachedGeneratedShaderGraphes(
      self,
      value: QHash[QByteArray, QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QByteArray, QByteArray>
    Qt3DRender::Render::AbstractRenderer::m_cachedGeneratedShaderGraphes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, QByteArray](value)
    if not isinstance(value, QHash[QByteArray, QByteArray]):
      raise TypeException(
          'm_cachedGeneratedShaderGraphes', value, QHash[QByteArray, QByteArray])
    #  writes the data member QHash<QByteArray, QByteArray>
    #      Qt3DRender::Render::AbstractRenderer::
    #      m_cachedGeneratedShaderGraphes
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16AbstractRenderer30m_cachedGenerate'
        'dShaderGraphes',
        self._valueOf(value),
    )

  @overload(RenderDriver)
  @abstract
  def setRenderDriver(self, driver: RenderDriver) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::setRenderDriver(RenderDriver
    driver)', an abstract method: a class built on AbstractRenderer writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    driver : RenderDriver
      Passed on as its number.
    """

  @overload(int)
  @abstract
  def setTime(self, time: int) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::setTime(qint64 time)',
    an abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#setTime

    Parameters
    ----------

    time : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def setJobsInLastFrame(self, jobsInLastFrame: int) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::setJobsInLastFrame(int
    jobsInLastFrame)', an abstract method: a class built on AbstractRenderer
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    jobsInLastFrame : int
      Passed on as it is.
    """

  @overload(WAIT['Qt3DRender.QRenderAspect'])
  @overload(NoneType)
  @abstract
  def setAspect(self, aspect: Optional[Qt3DRender.QRenderAspect]) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::setAspect(QRenderAspect
    *aspect)', an abstract method: a class built on AbstractRenderer writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#setAspect

    Parameters
    ----------

    aspect : Optional[Qt3DRender.QRenderAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  @abstract
  def setNodeManagers(
      self,
      managers: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::setNodeManagers(NodeManagers
    *managers)', an abstract method: a class built on AbstractRenderer writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    managers : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['Qt3DCore.QServiceLocator'])
  @overload(NoneType)
  @abstract
  def setServices(
      self,
      services: Optional[Qt3DCore.QServiceLocator],
  ) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::setServices(Qt3DCore::
    QServiceLocator *services)', an abstract method: a class built on
    AbstractRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    services : Optional[Qt3DCore.QServiceLocator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(bool)
  @abstract
  def setSurfaceExposed(self, exposed: bool) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::setSurfaceExposed(bool
    exposed)', an abstract method: a class built on AbstractRenderer writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    exposed : bool
      Passed on as it is.
    """

  @overload(WAIT['Qt3DRender.Render.Entity'])
  @overload(NoneType)
  @abstract
  def setSceneRoot(self, root: Optional[Qt3DRender.Render.Entity]) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::setSceneRoot(Entity
    *root)', an abstract method: a class built on AbstractRenderer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    root : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['Qt3DRender.Render.RenderSettings'])
  @overload(NoneType)
  @abstract
  def setSettings(
      self,
      settings: Optional[Qt3DRender.Render.RenderSettings],
  ) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::setSettings(RenderSettings
    *settings)', an abstract method: a class built on AbstractRenderer writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    settings : Optional[Qt3DRender.Render.RenderSettings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QOpenGLContext)
  @overload(NoneType)
  @abstract
  def setOpenGLContext(self, ctx: Optional[QOpenGLContext]) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::setOpenGLContext(QOpenGLContext
    *ctx)', an abstract method: a class built on AbstractRenderer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhi)
  @overload(NoneType)
  @abstract
  def setRHIContext(self, ctx: Optional[QRhi]) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::setRHIContext(QRhi
    *ctx)', an abstract method: a class built on AbstractRenderer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    ctx : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhiRenderTarget)
  @overload(NoneType)
  @abstract
  def setDefaultRHIRenderTarget(
      self,
      defaultTarget: Optional[QRhiRenderTarget],
  ) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::setDefaultRHIRenderTarget(
    QRhiRenderTarget *defaultTarget)', an abstract method: a class built on
    AbstractRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    defaultTarget : Optional[QRhiRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  @abstract
  def setRHICommandBuffer(
      self,
      commandBuffer: Optional[QRhiCommandBuffer],
  ) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::setRHICommandBuffer(
    QRhiCommandBuffer *commandBuffer)', an abstract method: a class built on
    AbstractRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    commandBuffer : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QScreen)
  @overload(NoneType)
  def setScreen(self, a0: Optional[QScreen]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::AbstractRenderer::setScreen(QScreen
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#setScreen

    Parameters
    ----------

    a0 : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::AbstractRenderer::setScreen(QScreen *a0)
    ritual = (
        'ritual_ZN10Qt3DRender6Render16AbstractRenderer9setScreenEP7QScreen')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render16AbstractRenderer9setScreenEP7Q'
          'Screen')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['Qt3DRender.Render.OffscreenSurfaceHelper'])
  @overload(NoneType)
  @abstract
  def setOffscreenSurfaceHelper(
      self,
      helper: Optional[Qt3DRender.Render.OffscreenSurfaceHelper],
  ) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::setOffscreenSurfaceHelper(
    OffscreenSurfaceHelper *helper)', an abstract method: a class built on
    AbstractRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    helper : Optional[Qt3DRender.Render.OffscreenSurfaceHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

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
    Qt's 'Qt3DRender::Render::AbstractRenderer::AbstractRenderer()': the
    class is abstract, so C++ cannot make one, and the Cute++ class does not
    fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.AbstractRenderer.__init__' has no cute function "
        "yet. Qt's "
        "'Qt3DRender::Render::AbstractRenderer::AbstractRenderer()': the "
        "class is abstract, so C++ cannot make one, and the Cute++ class "
        "does not fill in every function it leaves open.")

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

  @abstract
  def dumpInfo(self) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::dumpInfo() const', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#dumpInfo
    """

  @abstract
  def initialize(self) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::initialize()', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#initialize
    """

  @abstract
  def shutdown(self) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::shutdown()', an abstract
    method: a class built on AbstractRenderer writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#shutdown
    """

  @abstract
  def releaseGraphicsResources(self) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::releaseGraphicsResources()', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html
    """

  @overload(bool)
  @abstract
  def render(self, swapBuffers: bool) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::render(bool
    swapBuffers)', an abstract method: a class built on AbstractRenderer
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#render

    Parameters
    ----------

    swapBuffers : bool
      Passed on as it is.
    """

  @abstract
  def cleanGraphicsResources(self) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::cleanGraphicsResources()', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html
    """

  @overload(BackendNodeDirtySet, WAIT['Qt3DRender.Render.BackendNode'])
  @overload(BackendNodeDirtySet, NoneType)
  @abstract
  def markDirty(
      self,
      changes: BackendNodeDirtySet,
      node: Optional[Qt3DRender.Render.BackendNode],
  ) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::markDirty(BackendNodeDirtySet
    changes, BackendNode *node)', an abstract method: a class built on
    AbstractRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#markDirty

    Parameters
    ----------

    changes : BackendNodeDirtySet
      Passed on as its number.

    node : Optional[Qt3DRender.Render.BackendNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @abstract
  def dirtyBits(self) -> BackendNodeDirtySet:
    """
    Qt's 'BackendNodeDirtySet
    Qt3DRender::Render::AbstractRenderer::dirtyBits()', an abstract method: a
    class built on AbstractRenderer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#dirtyBits

    Returns
    -------

    BackendNodeDirtySet
      The value standing for the combination Qt gave back.
    """

  @abstract
  def skipNextFrame(self) -> None:
    """
    Qt's 'void Qt3DRender::Render::AbstractRenderer::skipNextFrame()', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html
    """

  @overload(WAIT['Qt3DCore.QAspectManager'])
  @overload(NoneType)
  @abstract
  def jobsDone(self, manager: Optional[Qt3DCore.QAspectManager]) -> None:
    """
    Qt's 'void
    Qt3DRender::Render::AbstractRenderer::jobsDone(Qt3DCore::QAspectManager
    *manager)', an abstract method: a class built on AbstractRenderer writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#jobsDone

    Parameters
    ----------

    manager : Optional[Qt3DCore.QAspectManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QObject, QMouseEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QMouseEvent)
  @overload(NoneType, NoneType)
  @abstract
  def processMouseEvent(
      self,
      object: Optional[QObject],
      event: Optional[QMouseEvent],
  ) -> bool:
    """
    Qt's 'bool
    Qt3DRender::Render::AbstractRenderer::processMouseEvent(QObject *object,
    QMouseEvent *event)', an abstract method: a class built on
    AbstractRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QObject, QKeyEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QKeyEvent)
  @overload(NoneType, NoneType)
  @abstract
  def processKeyEvent(
      self,
      object: Optional[QObject],
      event: Optional[QKeyEvent],
  ) -> bool:
    """
    Qt's 'bool Qt3DRender::Render::AbstractRenderer::processKeyEvent(QObject
    *object, QKeyEvent *event)', an abstract method: a class built on
    AbstractRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QStringList)
  @abstract
  def executeCommand(self, args: QStringList) -> QVariant:
    """
    Qt's 'QVariant Qt3DRender::Render::AbstractRenderer::executeCommand(const
    QStringList &args)', an abstract method: a class built on
    AbstractRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    args : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """

  @overload(WAIT['Qt3DCore.QNodeId'], object, object, bool)
  def accessOpenGLTexture(
      self,
      nodeId: Qt3DCore.QNodeId,
      texture: object,
      lock: object,
      readonly: bool,
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::AbstractRenderer::accessOpenGLTexture(Qt3DCore::
    QNodeId nodeId, QOpenGLTexture **texture, QMutex **lock, bool readonly)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    nodeId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    texture : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    lock : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    readonly : bool
      Passed on as it is.
    """
    #  bool Qt3DRender::Render::AbstractRenderer::accessOpenGLTexture(
    #      Qt3DCore::QNodeId nodeId, QOpenGLTexture **texture, QMutex **lock,
    #      bool readonly)
    texture = self._memoryOf(texture, ctypes.c_void_p, True)
    lock = self._memoryOf(lock, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16AbstractRenderer19accessOpenGLTextur'
        'eEN8Qt3DCore7QNodeIdEPP14QOpenGLTexturePP6QMutexb',
        self._valueOf(nodeId), texture[0], lock[0], readonly,
    )

  @abstract
  def format(self) -> QSurfaceFormat:
    """
    Qt's 'QSurfaceFormat Qt3DRender::Render::AbstractRenderer::format()', an
    abstract method: a class built on AbstractRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html#format

    Returns
    -------

    QSurfaceFormat
      A new cute QSurfaceFormat around the copy Qt gave back. Python owns it.
    """

  @overload(QByteArray, QByteArray)
  def insertGeneratedShaderGraph(
      self,
      key: QByteArray,
      shaderCode: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::AbstractRenderer::insertGeneratedShaderGraph(const
    QByteArray &key, const QByteArray shaderCode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    key : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    shaderCode : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::AbstractRenderer::insertGeneratedShaderGraph(
    #      const QByteArray &key, const QByteArray shaderCode)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16AbstractRenderer26insertGeneratedSha'
        'derGraphERK10QByteArrayS2_',
        self._valueOf(key), self._valueOf(shaderCode),
    )

  @overload(QByteArray)
  def removeGeneratedShaderGraph(self, key: QByteArray) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::AbstractRenderer::removeGeneratedShaderGraph(const
    QByteArray &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractrenderer.html

    Parameters
    ----------

    key : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::AbstractRenderer::removeGeneratedShaderGraph(
    #      const QByteArray &key)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16AbstractRenderer26removeGeneratedSha'
        'derGraphERK10QByteArray',
        self._valueOf(key),
    )

  @staticmethod
  def preRenderingJobs(*__, **_) -> Never:
    """
    Qt's 'std::vector<Qt3DCore::QAspectJobPtr>
    Qt3DRender::Render::AbstractRenderer::preRenderingJobs()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.AbstractRenderer.preRenderingJobs' has no cute "
        "function yet. Qt's 'std::vector<Qt3DCore::QAspectJobPtr> "
        "Qt3DRender::Render::AbstractRenderer::preRenderingJobs()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def renderBinJobs(*__, **_) -> Never:
    """
    Qt's 'std::vector<Qt3DCore::QAspectJobPtr>
    Qt3DRender::Render::AbstractRenderer::renderBinJobs()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.AbstractRenderer.renderBinJobs' has no cute "
        "function yet. Qt's 'std::vector<Qt3DCore::QAspectJobPtr> "
        "Qt3DRender::Render::AbstractRenderer::renderBinJobs()': gives a "
        "type Python has no way to take yet.")
