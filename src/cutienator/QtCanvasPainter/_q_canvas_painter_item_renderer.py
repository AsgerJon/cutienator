"""
QCanvasPainterItemRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written first by the dev tooling from the records of
#  QtCanvasPainter/qcanvaspainteritemrenderer.h, Qt 6.12.0, and kept by hand,
#  whole, since 2026-12-16: it is built on QQuickRhiItemRenderer, of a
#  package ClassGenerator does not know this one to need. 'grabCanvas' is
#  written by hand, on 2026-12-06, and 'initialize' and 'render', on
#  2026-12-16. See bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtQuick import QQuickRhiItemRenderer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QObject
  from typing import Callable, Never, Optional

  from ..QtGui import QColor, QRhiCommandBuffer
  from . import QCanvasOffscreenCanvas, QCanvasPainter, QCanvasPainterItem
  from ..QtQuick import QQuickRhiItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasOffscreenCanvas = WAIT['QCanvasOffscreenCanvas']
  QCanvasPainter = WAIT['QCanvasPainter']
  QCanvasPainterItem = WAIT['QCanvasPainterItem']
  QObject = WAIT['QObject']
  QQuickRhiItem = WAIT['QQuickRhiItem']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasPainterItemRenderer(QQuickRhiItemRenderer):
  """
  The cute side of Qt's QCanvasPainterItemRenderer: a plain Python object
  standing in front of one C++ QCanvasPainterItemRenderer.

  It is built on the cute 'QQuickRhiItemRenderer', as Qt's
  QCanvasPainterItemRenderer is built on Qt's QQuickRhiItemRenderer, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QCanvasPainterItemRenderer that has a ritual and
  that Python can call so far, 16 names in all: 'fillColor', 'painter',
  'width', 'height', 'hasSharedPainter', 'setSharedPainter',
  'initializeResources', 'prePaint', 'paint', 'synchronizeData',
  'initialize', 'render', 'synchronize', 'beginCanvasPainting',
  'endCanvasPainting', 'grabCanvas'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanvasPainterItemRenderer::~QCanvasPainterItemRenderer()': the
    destructor: Python never removes a C++ QCanvasPainterItemRenderer.

  What has no ritual
  ------------------

  None of the 21 functions Qt declares: its 1 template, 'grabCanvas', has a
  ritual written by hand.

  What to expect
  --------------

  - The C++ QCanvasPainterItemRenderer is created at the first use, not by
    'QCanvasPainterItemRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCanvasPainterItemRenderer.
  - Qt's template taking a functor, 'grabCanvas', is written by hand, on a
    ritual written by hand: any function of Python is taken, as
    'grabCanvas(canvas, context, function)', and Qt calls it, on the thread
    that renders, with the picture, a QImage that is Python's own. Python
    holds the function as long as Qt holds its functor, and what it raises
    is kept and raised where Python next comes back from Qt. What cannot
    be called with the picture or with nothing is refused and never reaches
    C++; and a renderer whose 'painter()' gives None has no painter to grab
    by, which C++ ends the program for and Python refuses with
    'RuntimeError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasPainterItemRenderer'

  #  A C++ QCanvasPainterItemRenderer Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanvasPainterItemRenderer'

  #  The functions Qt calls itself that QCanvasPainterItemRenderer is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'initializeResources': (
          ('_ZN26QCanvasPainterItemRenderer19initializeResourcesEP14QCanvas'
           'Painter',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCanvasPainter:QCanvasPainter'),
           )),
      ),
      'prePaint': (
          ('_ZN26QCanvasPainterItemRenderer8prePaintEP14QCanvasPainter',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCanvasPainter:QCanvasPainter'),
           )),
      ),
      'paint': (
          ('_ZN26QCanvasPainterItemRenderer5paintEP14QCanvasPainter',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCanvasPainter:QCanvasPainter'),
           )),
      ),
      'synchronizeData': (
          ('_ZN26QCanvasPainterItemRenderer15synchronizeDataEP18QCanvasPain'
           'terItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCanvasPainter:QCanvasPainterItem'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def fillColor(self) -> QColor:
    """
    Calls Qt's 'QColor QCanvasPainterItemRenderer::fillColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#fillColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QCanvasPainterItemRenderer::fillColor() const
    address = self.uglySide.call(
        'ritual_ZNK26QCanvasPainterItemRenderer9fillColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def painter(self) -> Optional[QCanvasPainter]:
    """
    Calls Qt's 'QCanvasPainter *QCanvasPainterItemRenderer::painter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#painter

    Returns
    -------

    Optional[QCanvasPainter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasPainter *QCanvasPainterItemRenderer::painter() const
    address = self.uglySide.call(
        'ritual_ZNK26QCanvasPainterItemRenderer7painterEv',
    )
    from . import QCanvasPainter
    return QCanvasPainter._cuteAt(address)

  def width(self) -> float:
    """
    Calls Qt's 'qreal QCanvasPainterItemRenderer::width() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#width
    """
    #  qreal QCanvasPainterItemRenderer::width() const
    return self.uglySide.call(
        'ritual_ZNK26QCanvasPainterItemRenderer5widthEv',
    )

  def height(self) -> float:
    """
    Calls Qt's 'qreal QCanvasPainterItemRenderer::height() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#height
    """
    #  qreal QCanvasPainterItemRenderer::height() const
    return self.uglySide.call(
        'ritual_ZNK26QCanvasPainterItemRenderer6heightEv',
    )

  def hasSharedPainter(self) -> bool:
    """
    Calls Qt's 'bool QCanvasPainterItemRenderer::hasSharedPainter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#hasSharedPainter
    """
    #  bool QCanvasPainterItemRenderer::hasSharedPainter() const
    return self.uglySide.call(
        'ritual_ZNK26QCanvasPainterItemRenderer16hasSharedPainterEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setSharedPainter(self, enable: bool) -> None:
    """
    Calls Qt's 'void QCanvasPainterItemRenderer::setSharedPainter(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#setSharedPainter

    Parameters
    ----------

    enable : bool
      Passed on as it is.

    Raises
    ------

    RuntimeError
      The renderer has its painter already, as for a QCanvasPainterWidget. By
      hand on 2026-12-24 (the ledger's P261).
    """
    if QCanvasPainterItemRenderer.rhi(self) is not None and enable != (
        QCanvasPainterItemRenderer.hasSharedPainter(self)):
      infoSpec = """The renderer has its painter already, as it has drawn:
      'setSharedPainter' is for before that, as in its '__init__'."""
      raise RuntimeError(' '.join(infoSpec.split()))
    #  void QCanvasPainterItemRenderer::setSharedPainter(bool enable)
    self.uglySide.call(
        'ritual_ZN26QCanvasPainterItemRenderer16setSharedPainterEb', enable,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasPainterItemRenderer::QCanvasPainterItemRenderer()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html
    """
    #  QCanvasPainterItemRenderer::QCanvasPainterItemRenderer()
    self._noteCreation(QCanvasPainterItemRenderer, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN26QCanvasPainterItemRendererC1Ev',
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

  @overload(QCanvasPainter)
  @overload(NoneType)
  def initializeResources(self, painter: Optional[QCanvasPainter]) -> None:
    """
    Calls Qt's 'void
    QCanvasPainterItemRenderer::initializeResources(QCanvasPainter
    *painter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCanvasPainterItemRenderer::initializeResources(QCanvasPainter
    #      *painter)
    ritual = (
        'ritual_ZN26QCanvasPainterItemRenderer19initializeResourcesEP14QCan'
        'vasPainter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QCanvasPainterItemRenderer19initializeResourcesEP'
          '14QCanvasPainter')
    self.uglySide.call(ritual, self._addressOf(painter))

  @overload(QCanvasPainter)
  @overload(NoneType)
  def prePaint(self, painter: Optional[QCanvasPainter]) -> None:
    """
    Calls Qt's 'void QCanvasPainterItemRenderer::prePaint(QCanvasPainter
    *painter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#prePaint

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCanvasPainterItemRenderer::prePaint(QCanvasPainter *painter)
    ritual = (
        'ritual_ZN26QCanvasPainterItemRenderer8prePaintEP14QCanvasPainter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QCanvasPainterItemRenderer8prePaintEP14QCanvasPai'
          'nter')
    self.uglySide.call(ritual, self._addressOf(painter))

  @overload(QCanvasPainter)
  @overload(NoneType)
  def paint(self, painter: Optional[QCanvasPainter]) -> None:
    """
    Calls Qt's 'void QCanvasPainterItemRenderer::paint(QCanvasPainter
    *painter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#paint

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCanvasPainterItemRenderer::paint(QCanvasPainter *painter)
    ritual = 'ritual_ZN26QCanvasPainterItemRenderer5paintEP14QCanvasPainter'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QCanvasPainterItemRenderer5paintEP14QCanvasPainte'
          'r')
    self.uglySide.call(ritual, self._addressOf(painter))

  @overload(QCanvasPainterItem)
  @overload(NoneType)
  def synchronizeData(self, item: Optional[QCanvasPainterItem]) -> None:
    """
    Calls Qt's 'void
    QCanvasPainterItemRenderer::synchronizeData(QCanvasPainterItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#synchronizeData

    Parameters
    ----------

    item : Optional[QCanvasPainterItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCanvasPainterItemRenderer::synchronizeData(QCanvasPainterItem
    #      *item)
    ritual = (
        'ritual_ZN26QCanvasPainterItemRenderer15synchronizeDataEP18QCanvasP'
        'ainterItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QCanvasPainterItemRenderer15synchronizeDataEP18QC'
          'anvasPainterItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(WAIT['QRhiCommandBuffer'])
  @overload(NoneType)
  def initialize(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void
    QCanvasPainterItemRenderer::initialize(QRhiCommandBuffer *cb)'.
    Written by hand on 2026-12-16.

    Qt calls this before the first 'render', and again whenever the item's
    QRhi or its texture has changed. Its own 'synchronize' calls it too,
    with None, as long as the painter is not made.

    Qt's own makes the painter. 'synchronize' calls 'initializeResources'
    after it: that is the one a class of a program writes. One that writes
    this anew calls 'super().initialize(cb)' first.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      The command buffer of the frame, passed on as the address of its
      C++ object. It is good for the length of the call. None is passed on
      as no object: Qt's own does not read it.
    """
    #  void QCanvasPainterItemRenderer::initialize(QRhiCommandBuffer *cb)
    ritual = 'ritual_cute_quick_rhi_item_renderer_initialize'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QCanvasPainterItemRenderer10initializeEP17QRhiComm'
          'andBuffer')
    self.uglySide.call(ritual, self._addressOf(cb))

  @overload(WAIT['QRhiCommandBuffer'])
  def render(self, cb: QRhiCommandBuffer) -> None:
    """
    Calls Qt's 'void
    QCanvasPainterItemRenderer::render(QRhiCommandBuffer *cb)'.
    Written by hand on 2026-12-16.

    Qt calls this whenever the item has to draw its content anew.

    Qt's own calls 'prePaint' and 'paint': 'paint' is the one a class of a
    program writes. One that writes this anew calls 'super().render(cb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html

    Parameters
    ----------

    cb : QRhiCommandBuffer
      The command buffer of the frame, passed on as the address of its
      C++ object. It is good for the length of the call.
    """
    #  void QCanvasPainterItemRenderer::render(QRhiCommandBuffer *cb)
    ritual = 'ritual_cute_quick_rhi_item_renderer_render'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QCanvasPainterItemRenderer6renderEP17QRhiCommandBu'
          'ffer')
    self.uglySide.call(ritual, self._addressOf(cb))

  @overload(QQuickRhiItem)
  @overload(NoneType)
  def synchronize(self, item: Optional[QQuickRhiItem]) -> None:
    """
    Calls Qt's 'void QCanvasPainterItemRenderer::synchronize(QQuickRhiItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#synchronize

    Parameters
    ----------

    item : Optional[QQuickRhiItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    TypeError
      The item is no QCanvasPainterItem, for which Qt takes it.

    RuntimeError
      It is in no window, or Qt has not given the renderer anything to draw
      by: Qt calls this itself in every frame. By hand on 2026-12-24 (the
      ledger's P261).
    """
    if item is not None:
      from . import QCanvasPainterItem
      if not isinstance(item, QCanvasPainterItem):
        raise TypeException('item', item, QCanvasPainterItem)
      if QCanvasPainterItemRenderer.rhi(self) is None or (
          QCanvasPainterItem.window(item) is None):
        infoSpec = """Qt calls 'synchronize' while it draws a frame of the
        window the item is in: outside of one there is nothing to draw
        by."""
        raise RuntimeError(' '.join(infoSpec.split()))
    #  void QCanvasPainterItemRenderer::synchronize(QQuickRhiItem *item)
    ritual = (
        'ritual_ZN26QCanvasPainterItemRenderer11synchronizeEP13QQuickRhiIte'
        'm')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QCanvasPainterItemRenderer11synchronizeEP13QQuick'
          'RhiItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QCanvasOffscreenCanvas)
  def beginCanvasPainting(self, canvas: QCanvasOffscreenCanvas) -> None:
    """
    Calls Qt's 'void
    QCanvasPainterItemRenderer::beginCanvasPainting(QCanvasOffscreenCanvas
    &canvas)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html

    Parameters
    ----------

    canvas : QCanvasOffscreenCanvas
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCanvasPainterItemRenderer::beginCanvasPainting(
    #      QCanvasOffscreenCanvas &canvas)
    self.uglySide.call(
        'ritual_ZN26QCanvasPainterItemRenderer19beginCanvasPaintingER22QCan'
        'vasOffscreenCanvas',
        self._addressOf(canvas),
    )

  def endCanvasPainting(self) -> None:
    """
    Calls Qt's 'void QCanvasPainterItemRenderer::endCanvasPainting()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#endCanvasPainting
    """
    #  void QCanvasPainterItemRenderer::endCanvasPainting()
    self.uglySide.call(
        'ritual_ZN26QCanvasPainterItemRenderer17endCanvasPaintingEv',
    )

  @overload(QCanvasOffscreenCanvas, QObject, object)
  @overload(QCanvasOffscreenCanvas, NoneType, object)
  def grabCanvas(
      self,
      canvas: QCanvasOffscreenCanvas,
      context: Optional[QObject],
      callback: Callable,
  ) -> None:
    """
    Asks for the picture of an offscreen canvas and hands it to a
    function, as Qt's template 'void
    QCanvasPainterItemRenderer::grabCanvas<Functor>(const
    QCanvasOffscreenCanvas &canvas, const QObject *context, Functor
    &&callback)': 'renderer.grabCanvas(canvas, context, lambda image:
    image.save("result.png"))'. Written by hand, on a ritual written by
    hand, which calls Qt's template with a functor of C++ around the
    function.

    Qt calls the function on the thread that renders, once the texture
    is read back, before this returns or later, with the picture, a
    QImage: a copy with pixels of its own, which is Python's and may be
    kept, where the image of C++ is good for the call alone. A function
    taking nothing is called with nothing, as Qt calls a functor of C++
    that takes nothing. What the function raises is kept by
    'Rituals.keepException' and raised where Python next comes back from
    Qt.

    Python holds the function as long as Qt holds its functor: until it
    is called, or until Qt lets go of it uncalled, which it does for a
    null canvas and where the context is removed first.

    Qt's own reads the painter of the renderer without asking whether it
    is there, and the renderer has none before its first 'initialize':
    C++ ends the program there. Python refuses instead: the ritual asks
    'painter()' first.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemrenderer.html#grabCanvas

    Parameters
    ----------

    canvas : QCanvasOffscreenCanvas
      Passed on as a value: Qt reads the C++ QCanvasOffscreenCanvas, which
      stays Python's own.

    context : Optional[QObject]
      Passed on as the address of its C++ object. Where Qt removes it
      before the picture is there, the function is not called. None is
      passed on as no object.

    callback : Callable
      Any function of Python taking the picture, or nothing.

    Raises
    ------

    TypeException
      'callback' cannot be called.

    TypeError
      'callback' cannot be called with one argument or with none, which
      the C++ compiler refuses. Neither reaches C++.

    RuntimeError
      The renderer has no painter: 'painter()' gives None. Qt's
      'grabCanvas' is not called.
    """
    from . import QCanvasRhiPaintDriver
    given = (self._valueOf(canvas), self._addressOf(context, 'QObject'))
    held = QCanvasRhiPaintDriver._holdGrab(
        'QCanvasPainterItemRenderer', callback)
    try:
      taken = self.uglySide.call(
          'ritual_cute_canvas_painter_item_renderer_grab_canvas',
          *given, *held)
    except BaseException as error:
      #  Raised before C++, where the target file here has no such
      #  ritual or Qt has removed the object: Qt never took the
      #  function, and will not say when to let go of it.
      if isinstance(error, NotImplementedError) or (
          self.uglySide.isGone()):
        QCanvasRhiPaintDriver._dropGrabbed(held[2])
      raise
    if not taken:
      infoSpec = """Qt's 'QCanvasPainterItemRenderer::grabCanvas' reads
      the painter of the renderer, and this renderer has none: 'painter()'
      gives None. The painter is there from 'initializeResources' on, as
      in 'prePaint' and 'paint'."""
      raise RuntimeError(' '.join(infoSpec.split()))
