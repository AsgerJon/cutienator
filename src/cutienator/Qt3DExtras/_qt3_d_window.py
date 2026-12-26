"""
Qt3DExtras::Qt3DWindow binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/qt3dwindow.h, Qt 6.12.0. Changes made here are lost, save
#  'activeFrameGraph', '__init__', '_mayDraw', '_askToDraw', written by hand
#  on 2026-12-24, and 'setActiveFrameGraph', 'registerAspect', written by
#  hand on 2026-12-24, and 'defaultFrameGraph', 'camera', 'renderSettings',
#  written by hand on 2026-12-24, and '__init__', written by hand on
#  2026-12-26 (the ledger's P358), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtGui import QWindow
from .. import Qt3DCore
from .. import Qt3DRender
from .. import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QEvent, QMetaObject
  from ..QtGui import QResizeEvent, QScreen, QShowEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QResizeEvent = WAIT['QResizeEvent']
  QScreen = WAIT['QScreen']
  QShowEvent = WAIT['QShowEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Qt3DWindow(QWindow):
  """
  The cute side of Qt's Qt3DExtras::Qt3DWindow: a plain Python object
  standing in front of one C++ Qt3DExtras::Qt3DWindow.

  It is built on the cute 'QWindow', as Qt's Qt3DExtras::Qt3DWindow is built
  on Qt's QWindow, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::Qt3DWindow that has a ritual and that
  Python can call so far, 12 names in all: 'metaObject', 'tr',
  'registerAspect', 'setRootEntity', 'setActiveFrameGraph',
  'activeFrameGraph', 'defaultFrameGraph', 'camera', 'renderSettings',
  'showEvent', 'resizeEvent', 'event'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DExtras::Qt3DWindow::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Qt3DExtras::Qt3DWindow::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DExtras::Qt3DWindow::~Qt3DWindow()': the destructor: Python
    never removes a C++ Qt3DExtras::Qt3DWindow.

  What has no ritual
  ------------------

  4 of the 21 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ Qt3DExtras::Qt3DWindow is created by
    'Qt3DExtras::Qt3DWindow(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ Qt3DExtras::Qt3DWindow.
  - Qt tells when it has removed the C++ Qt3DExtras::Qt3DWindow. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString Qt3DExtras::Qt3DWindow::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#tr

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
    #  QString Qt3DExtras::Qt3DWindow::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras10Qt3DWindow2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::Qt3DWindow'

  #  What C++ makes a Qt3DExtras::Qt3DWindow of, unasked, where a
  #  Qt3DExtras::Qt3DWindow is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  Qt3DExtras::Qt3DWindow is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QScreen',)

  #  A C++ Qt3DExtras::Qt3DWindow Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_Qt3DWindow'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DExtras::Qt3DWindow::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DExtras::Qt3DWindow::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras10Qt3DWindow10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def activeFrameGraph(self) -> Optional[Qt3DRender.QFrameGraphNode]:
    """
    Calls Qt's 'Qt3DRender::QFrameGraphNode
    *Qt3DExtras::Qt3DWindow::activeFrameGraph() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#activeFrameGraph

    Returns
    -------

    Optional[Qt3DRender.QFrameGraphNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DRender::QFrameGraphNode
    #      *Qt3DExtras::Qt3DWindow::activeFrameGraph() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras10Qt3DWindow16activeFrameGraphEv',
    )
    return self._keepsPart(
        Qt3DRender.QRenderSettings._frameGraphAt(address))

  def defaultFrameGraph(self) -> Optional[Qt3DExtras.QForwardRenderer]:
    """
    Calls Qt's 'Qt3DExtras::QForwardRenderer
    *Qt3DExtras::Qt3DWindow::defaultFrameGraph() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#defaultFrameGraph

    Returns
    -------

    Optional[Qt3DExtras.QForwardRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DExtras::QForwardRenderer
    #      *Qt3DExtras::Qt3DWindow::defaultFrameGraph() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras10Qt3DWindow17defaultFrameGraphEv',
    )
    return self._keepsPart(Qt3DExtras.QForwardRenderer._cuteAt(address))

  def camera(self) -> Optional[Qt3DRender.QCamera]:
    """
    Calls Qt's 'Qt3DRender::QCamera *Qt3DExtras::Qt3DWindow::camera() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#camera

    Returns
    -------

    Optional[Qt3DRender.QCamera]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DRender::QCamera *Qt3DExtras::Qt3DWindow::camera() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras10Qt3DWindow6cameraEv',
    )
    return self._keepsPart(Qt3DRender.QCamera._cuteAt(address))

  def renderSettings(self) -> Optional[Qt3DRender.QRenderSettings]:
    """
    Calls Qt's 'Qt3DRender::QRenderSettings
    *Qt3DExtras::Qt3DWindow::renderSettings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#renderSettings

    Returns
    -------

    Optional[Qt3DRender.QRenderSettings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DRender::QRenderSettings *Qt3DExtras::Qt3DWindow::renderSettings()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras10Qt3DWindow14renderSettingsEv',
    )
    return self._keepsPart(Qt3DRender.QRenderSettings._cuteAt(address))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DCore.QEntity'])
  @overload(NoneType)
  def setRootEntity(self, root: Optional[Qt3DCore.QEntity]) -> None:
    """
    Calls Qt's 'void Qt3DExtras::Qt3DWindow::setRootEntity(Qt3DCore::QEntity
    *root)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#setRootEntity

    Parameters
    ----------

    root : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::Qt3DWindow::setRootEntity(Qt3DCore::QEntity *root)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras10Qt3DWindow13setRootEntityEPN8Qt3DCore7QEnti'
        'tyE',
        self._addressOf(root),
    )

  @overload(WAIT['Qt3DRender.QFrameGraphNode'])
  @overload(NoneType)
  def setActiveFrameGraph(
      self,
      activeFrameGraph: Optional[Qt3DRender.QFrameGraphNode],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::Qt3DWindow::setActiveFrameGraph(Qt3DRender::QFrameGraphNode
    *activeFrameGraph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#setActiveFrameGraph

    Parameters
    ----------

    activeFrameGraph : Optional[Qt3DRender.QFrameGraphNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    ValueError
      It is in the scene of another window; see '_refuseElsewhere'.
    """
    Qt3DWindow.renderSettings(self)._refuseElsewhere(activeFrameGraph)
    #  void Qt3DExtras::Qt3DWindow::setActiveFrameGraph(Qt3DRender::
    #      QFrameGraphNode *activeFrameGraph)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras10Qt3DWindow19setActiveFrameGraphEPN10Qt3DRen'
        'der15QFrameGraphNodeE',
        self._addressOf(activeFrameGraph),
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
  @overload(QScreen)
  @overload(NoneType)
  @overload(QScreen, Qt3DRender.API)
  @overload(NoneType, Qt3DRender.API)
  def __init__(
      self,
      screen: Optional[QScreen] = None,
      api: Qt3DRender.API = Qt3DRender.API.RHI,
  ) -> None:
    """
    Calls Qt's 'Qt3DExtras::Qt3DWindow::Qt3DWindow(QScreen *screen,
    Qt3DRender::API a1)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#Qt3DWindow

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    api : Qt3DRender.API
      Passed on as its number. May be left out, as in Qt: it is then
      Qt3DRender.API.RHI.
    """
    #  The engine it makes takes the names of the aspects there are.
    Qt3DCore.QAspectEngine._learnAspects()
    #  Qt3DExtras::Qt3DWindow::Qt3DWindow(QScreen *screen, Qt3DRender::API
    #      a1)
    self._noteCreation(Qt3DWindow, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras10Qt3DWindowC1EP7QScreenN10Qt3DRender3APIE',
        self._addressOf(screen), api.value,
    ))
    self._askToDraw()
    settings = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras10Qt3DWindow14renderSettingsEv')
    Rituals.callFrom(
        'Qt3DRender', 'ritual_cute_frame_graph_always', settings,
        self._addressAs('QWindow'))

  #  What C++ calls before a window starts Qt 3D, handed over once.
  __may_draw__ = None  # type: Any

  @staticmethod
  def _mayDraw() -> bool:
    """Says to C++ whether Qt 3D has what it draws by, OpenGL and the
    formats of the textures, and has the error raised where it has not.
    Written by hand on 2026-12-24 (the ledger's P260)."""
    try:
      Qt3DRender.QRenderAspect._needDrawing()
      Qt3DRender.QAbstractTexture._lookAtFormats()
    except (RuntimeError, ValueError) as error:
      Rituals.keepException(error)
      return False
    return True

  @classmethod
  def _askToDraw(cls) -> None:
    """Hands '_mayDraw' to C++, which asks it as a window is shown, whoever
    shows it."""
    if Qt3DWindow.__may_draw__ is None:
      function = ctypes.CFUNCTYPE(ctypes.c_bool)(Qt3DWindow._mayDraw)
      type.__setattr__(Qt3DWindow, '__may_draw__', function)
      Rituals.callFrom(
          'Qt3DExtras', 'ritual_cute_3d_window_ask',
          ctypes.cast(function, ctypes.c_void_p).value,
          Rituals.callFrom('Qt3DRender', 'ritual_cute_frame_graph_bringer'))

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

  @overload(WAIT['Qt3DCore.QAbstractAspect'])
  def registerAspect(
      self,
      aspect: Qt3DCore.QAbstractAspect,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::Qt3DWindow::registerAspect(Qt3DCore::QAbstractAspect
    *aspect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#registerAspect

    Parameters
    ----------

    aspect : Qt3DCore.QAbstractAspect
      Passed on as the address of its C++ object. The engine of the window
      has it from then on, and removes it: 'deleteLater' and 'setParent' of
      it raise RuntimeError.

    Raises
    ------

    ValueError
      An engine has the aspect already; see 'QAspectEngine.registerAspect'.
    """
    Qt3DCore.QAspectEngine._refuseHad(aspect)
    #  void Qt3DExtras::Qt3DWindow::registerAspect(Qt3DCore::QAbstractAspect
    #      *aspect)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras10Qt3DWindow14registerAspectEPN8Qt3DCore15QAb'
        'stractAspectE',
        self._addressOf(aspect),
    )
    self._keptByQt(aspect, 'its Qt3DWindow', handed=True)

  @overload(str)
  def registerAspect(self, name: str) -> None:
    """
    Calls Qt's 'void Qt3DExtras::Qt3DWindow::registerAspect(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#registerAspect

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DExtras::Qt3DWindow::registerAspect(const QString &name)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras10Qt3DWindow14registerAspectERK7QString', name,
    )

  @overload(QShowEvent)
  @overload(NoneType)
  def showEvent(self, e: Optional[QShowEvent]) -> None:
    """
    Calls Qt's 'void Qt3DExtras::Qt3DWindow::showEvent(QShowEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#showEvent

    Parameters
    ----------

    e : Optional[QShowEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::Qt3DWindow::showEvent(QShowEvent *e)
    self._needEvent(e)
    ritual = 'ritual_ZN10Qt3DExtras10Qt3DWindow9showEventEP10QShowEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DExtras10Qt3DWindow9showEventEP10QShowEvent')
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QResizeEvent)
  @overload(NoneType)
  def resizeEvent(self, a0: Optional[QResizeEvent]) -> None:
    """
    Calls Qt's 'void Qt3DExtras::Qt3DWindow::resizeEvent(QResizeEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#resizeEvent

    Parameters
    ----------

    a0 : Optional[QResizeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::Qt3DWindow::resizeEvent(QResizeEvent *a0)
    ritual = 'ritual_ZN10Qt3DExtras10Qt3DWindow11resizeEventEP12QResizeEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DExtras10Qt3DWindow11resizeEventEP12QResizeEve'
          'nt')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QEvent)
  def event(self, e: QEvent) -> bool:
    """
    Calls Qt's 'bool Qt3DExtras::Qt3DWindow::event(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html#event

    Parameters
    ----------

    e : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool Qt3DExtras::Qt3DWindow::event(QEvent *e)
    ritual = 'ritual_ZN10Qt3DExtras10Qt3DWindow5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10Qt3DExtras10Qt3DWindow5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))
