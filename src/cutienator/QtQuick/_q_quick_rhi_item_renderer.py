"""
QQuickRhiItemRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qquickrhiitem.h, Qt 6.12.0. Changes made here are lost, save
#  'rhi', 'colorTexture', 'resolveTexture', 'renderTarget', 'initialize',
#  'render', '__virtual_functions__', '__virtual_left_out__',
#  'msaaColorBuffer', 'depthStencilBuffer', written by hand on 2026-12-14,
#  the last two on 2026-12-15, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhi, QRhiCommandBuffer, QRhiRenderBuffer
  from ..QtGui import QRhiRenderTarget, QRhiTexture
  from . import QQuickRhiItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickRhiItem = WAIT['QQuickRhiItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRhiItemRenderer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickRhiItemRenderer: a plain Python object standing
  in front of one C++ QQuickRhiItemRenderer.

  What exists
  -----------

  Every function of Qt's QQuickRhiItemRenderer that has a ritual and that
  Python can call so far, 2 names in all: 'synchronize', 'update'. It can be
  made from Python, in 1 way; see '__init__'.

  Written by hand on 2026-12-14, beside those: 'initialize' and 'render',
  which a class of a program built on QQuickRhiItemRenderer writes to
  draw, and which take a QRhiCommandBuffer; and 'rhi', 'colorTexture',
  'resolveTexture' and 'renderTarget', which give a QRhi, a QRhiTexture
  and a QRhiRenderTarget; on 2026-12-15 'msaaColorBuffer' and
  'depthStencilBuffer', which give a QRhiRenderBuffer. Those are eldritch
  classes of Qt's rendering layer. Qt allows the last six inside
  'initialize' and 'render' alone.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickRhiItemRenderer::~QQuickRhiItemRenderer()': the destructor:
    Python never removes a C++ QQuickRhiItemRenderer.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQuickRhiItemRenderer is created at the first use, not by
    'QQuickRhiItemRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickRhiItemRenderer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRhiItemRenderer'

  #  A C++ QQuickRhiItemRenderer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickRhiItemRenderer'

  #  The functions Qt calls itself that QQuickRhiItemRenderer is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {}

  #  The functions Qt calls itself that QQuickRhiItemRenderer is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initialize': (
          ('_ZN21QQuickRhiItemRenderer10initializeEP17QRhiCommandBuffer',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
           )),
      ),
      'render': (
          ('_ZN21QQuickRhiItemRenderer6renderEP17QRhiCommandBuffer',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
           )),
      ),
      'synchronize': (
          ('_ZN21QQuickRhiItemRenderer11synchronizeEP13QQuickRhiItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickRhiItem'),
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

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QQuickRhiItemRenderer::rhi() const'. Written by hand
    on 2026-12-14: QRhi is an eldritch class, which Qt hands out here.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#rhi

    Returns
    -------

    Optional[QRhi]
      The cute QRhi standing for the rendering layer the item draws with,
      or None where it has none yet. Qt owns it. Qt allows the call inside
      'initialize' and 'render' alone.
    """
    #  QRhi *QQuickRhiItemRenderer::rhi() const
    address = self.uglySide.call('ritual_cute_quick_rhi_item_renderer_rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  def colorTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QQuickRhiItemRenderer::colorTexture() const'.
    Written by hand on 2026-12-14: QRhiTexture is an eldritch class, which
    Qt hands out here.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#colorTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute QRhiTexture standing for the texture the item draws into,
      or None: Qt gives none where the item's 'sampleCount' is larger than
      1. Qt owns it. Qt allows the call inside 'initialize' and 'render'
      alone.
    """
    #  QRhiTexture *QQuickRhiItemRenderer::colorTexture() const
    address = self.uglySide.call(
        'ritual_cute_quick_rhi_item_renderer_color_texture')
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def msaaColorBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Calls Qt's 'QRhiRenderBuffer *QQuickRhiItemRenderer::msaaColorBuffer()
    const'. Written by hand on 2026-12-15: QRhiRenderBuffer is an eldritch
    class, which Qt hands out here.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#msaaColorBuffer

    Returns
    -------

    Optional[QRhiRenderBuffer]
      The cute QRhiRenderBuffer standing for what the item draws its
      colors into with several samples a point, or None: Qt gives none
      where the item's 'sampleCount' is 1, and 'colorTexture' is drawn
      into then. Qt owns it. Qt allows the call inside 'initialize' and
      'render' alone.
    """
    #  QRhiRenderBuffer *QQuickRhiItemRenderer::msaaColorBuffer() const
    address = self.uglySide.call(
        'ritual_cute_quick_rhi_item_renderer_msaa_color_buffer')
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  def resolveTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QQuickRhiItemRenderer::resolveTexture()
    const'. Written by hand on 2026-12-14: QRhiTexture is an eldritch
    class, which Qt hands out here.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#resolveTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute QRhiTexture standing for the texture Qt brings down to one
      sample a point what was drawn with more, or None: Qt gives none
      where the item's 'sampleCount' is 1. Qt owns it. Qt allows the call
      inside 'initialize' and 'render' alone.
    """
    #  QRhiTexture *QQuickRhiItemRenderer::resolveTexture() const
    address = self.uglySide.call(
        'ritual_cute_quick_rhi_item_renderer_resolve_texture')
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def depthStencilBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Calls Qt's 'QRhiRenderBuffer
    *QQuickRhiItemRenderer::depthStencilBuffer() const'. Written by hand
    on 2026-12-15: QRhiRenderBuffer is an eldritch class, which Qt hands
    out here.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#depthStencilBuffer

    Returns
    -------

    Optional[QRhiRenderBuffer]
      The cute QRhiRenderBuffer standing for what the item draws depth and
      stencil into, or None: Qt gives none where the item's
      'isAutoRenderTargetEnabled' is False. Qt owns it. Qt allows the call
      inside 'initialize' and 'render' alone.
    """
    #  QRhiRenderBuffer *QQuickRhiItemRenderer::depthStencilBuffer() const
    address = self.uglySide.call(
        'ritual_cute_quick_rhi_item_renderer_depth_stencil_buffer')
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  def renderTarget(self) -> Optional[QRhiRenderTarget]:
    """
    Calls Qt's 'QRhiRenderTarget *QQuickRhiItemRenderer::renderTarget()
    const'. Written by hand on 2026-12-14: QRhiRenderTarget is an eldritch
    class, which Qt hands out here.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#renderTarget

    Returns
    -------

    Optional[QRhiRenderTarget]
      The cute QRhiRenderTarget standing for what the item draws into,
      which 'QRhiCommandBuffer.beginPass' takes, or None: Qt gives none
      where the item's 'isAutoRenderTargetEnabled' is False. Qt owns it.
      Qt allows the call inside 'initialize' and 'render' alone.
    """
    #  QRhiRenderTarget *QQuickRhiItemRenderer::renderTarget() const
    address = self.uglySide.call(
        'ritual_cute_quick_rhi_item_renderer_render_target')
    from ..QtGui import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    'QQuickRhiItemRenderer::QQuickRhiItemRenderer()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#QQuickRhiItemRenderer
    """
    #  QQuickRhiItemRenderer::QQuickRhiItemRenderer()
    self._noteCreation(QQuickRhiItemRenderer, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickRhiItemRendererC1Ev',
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

  @overload(WAIT['QRhiCommandBuffer'])
  @AbstractCute
  def initialize(self, cb: QRhiCommandBuffer) -> None:
    """
    Calls Qt's 'void QQuickRhiItemRenderer::initialize(QRhiCommandBuffer
    *cb)'. Written by hand on 2026-12-14: QRhiCommandBuffer is an eldritch
    class, which Qt takes here.

    Qt calls this before the first 'render', and again whenever the item's
    QRhi or its texture has changed. An abstract method: a class of a
    program built on QQuickRhiItemRenderer writes it, to make what it
    draws with.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#initialize

    Parameters
    ----------

    cb : QRhiCommandBuffer
      The command buffer of the frame, passed on as the address of its
      C++ object. It is good for the length of the call.
    """
    #  void QQuickRhiItemRenderer::initialize(QRhiCommandBuffer *cb)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QQuickRhiItemRenderer has no 'initialize' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_cute_quick_rhi_item_renderer_initialize',
        self._addressOf(cb),
    )

  @overload(QQuickRhiItem)
  @overload(NoneType)
  @AbstractCute
  def synchronize(self, item: Optional[QQuickRhiItem]) -> None:
    """
    Qt's 'void QQuickRhiItemRenderer::synchronize(QQuickRhiItem *item)', an
    abstract method: a class built on QQuickRhiItemRenderer writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#synchronize

    Parameters
    ----------

    item : Optional[QQuickRhiItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QQuickRhiItemRenderer, as 'super().synchronize(item)': Qt has no
      'synchronize' of its own to run.
    """
    #  void QQuickRhiItemRenderer::synchronize(QQuickRhiItem *item)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QQuickRhiItemRenderer has no 'synchronize' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN21QQuickRhiItemRenderer11synchronizeEP13QQuickRhiItem',
        self._addressOf(item),
    )

  @overload(WAIT['QRhiCommandBuffer'])
  @AbstractCute
  def render(self, cb: QRhiCommandBuffer) -> None:
    """
    Calls Qt's 'void QQuickRhiItemRenderer::render(QRhiCommandBuffer *cb)'.
    Written by hand on 2026-12-14: QRhiCommandBuffer is an eldritch class,
    which Qt takes here.

    Qt calls this whenever the item has to draw its content anew. An
    abstract method: a class of a program built on QQuickRhiItemRenderer
    writes it, to draw, between 'cb.beginPass(self.renderTarget(), ...)'
    and 'cb.endPass()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#render

    Parameters
    ----------

    cb : QRhiCommandBuffer
      The command buffer of the frame, passed on as the address of its
      C++ object. It is good for the length of the call.
    """
    #  void QQuickRhiItemRenderer::render(QRhiCommandBuffer *cb)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QQuickRhiItemRenderer has no 'render' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_cute_quick_rhi_item_renderer_render', self._addressOf(cb))

  def update(self) -> None:
    """
    Calls Qt's 'void QQuickRhiItemRenderer::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemrenderer.html#update
    """
    #  void QQuickRhiItemRenderer::update()
    self.uglySide.call('ritual_ZN21QQuickRhiItemRenderer6updateEv')
