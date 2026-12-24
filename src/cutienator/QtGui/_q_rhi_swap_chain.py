"""
QRhiSwapChain binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiSwapChain in 'rhi/qrhi.h',
#  a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteFlags, CuteNum, WAIT
from ..occult import SoughtUgly
from ..QtCore import QSize
from . import QRhiResource, QRhiSwapChainHdrInfo, QRhiSwapChainProxyData
from . import QRhiSwapChainRenderTarget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRhiCommandBuffer

#  The cute classes this file names and is not built on. Each is brought
#  in by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QRhiRenderBuffer = WAIT['QRhiRenderBuffer']
QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
QRhiShadingRateMap = WAIT['QRhiShadingRateMap']
QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QRhiSwapChain(QRhiResource):
  """
  The cute side of Qt's QRhiSwapChain: the pictures a window shows one
  after another. A program draws the next one while the last is shown, and
  the swap chain holds them all.

  It is built on the cute 'QRhiResource', as Qt's QRhiSwapChain is built on
  Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one by calling the class. Qt
  makes them, by 'QRhi.newSwapChain()', and hands out the one Qt Quick
  draws a window with, by 'QQuickWindow.swapChain()'. Python never removes
  the C++ object by itself; see 'QRhiResource'.

  What exists
  -----------

  'window', 'setWindow', 'proxyData', 'setProxyData', 'flags', 'setFlags',
  'format', 'setFormat', 'depthStencil', 'setDepthStencil', 'sampleCount',
  'setSampleCount', 'renderPassDescriptor', 'setRenderPassDescriptor',
  'shadingRateMap', 'setShadingRateMap', 'currentPixelSize',
  'surfacePixelSize', 'isFormatSupported', 'hdrInfo',
  'currentFrameCommandBuffer', 'currentFrameRenderTarget' in 2 ways,
  'newCompatibleRenderPassDescriptor' and 'createOrResize'; and the
  enumerating classes 'Flag', 'Format' and 'StereoTargetBuffer'. Every
  function Qt's QRhiSwapChain has is here.

  How a program draws into a window
  ---------------------------------

  Once, with 'rhi' a QRhi and 'window' a QWindow:

    swapChain = rhi.newSwapChain()
    swapChain.setWindow(window)
    descriptor = swapChain.newCompatibleRenderPassDescriptor()
    swapChain.setRenderPassDescriptor(descriptor)
    swapChain.createOrResize()

  Then, for each picture:

    if swapChain.currentPixelSize() != swapChain.surfacePixelSize():
      swapChain.createOrResize()
    result = rhi.beginFrame(swapChain)
    cb = swapChain.currentFrameCommandBuffer()
    target = swapChain.currentFrameRenderTarget()
    cb.beginPass(target, QColor(0, 0, 0), QRhiDepthStencilClearValue())
    ...
    cb.endPass()
    rhi.endFrame(swapChain)

  What to expect
  --------------

  - The window comes first: with a backend that draws, Qt reads it in
    'createOrResize', 'surfacePixelSize' and 'isFormatSupported' without
    looking whether there is one. The Null backend needs none.
  - 'beginFrame' gives 'QRhi.FrameOpResult.FrameOpSwapChainOutOfDate' where
    the window has changed: 'createOrResize()', and begin again.
  - What 'currentFrameCommandBuffer' and 'currentFrameRenderTarget' give is
    good for one frame, and is asked for anew in the next. Each holds this
    cute object.
  - A swap chain is 'destroy()'ed while its window is still there, which
    Qt tells of with a 'QPlatformSurfaceEvent' of the type
    'SurfaceAboutToBeDestroyed'.
  - The swap chain holds the address of its window, its depth and stencil
    buffer, its descriptor and its map, and keeps none of them alive.
  """

  class Flag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QRhiSwapChain::Flag' of Qt, with the 6 names Qt gives
    in it. Qt names the type of its combinations 'QRhiSwapChain::Flags'.
    """

    SurfaceHasPreMulAlpha = 0x1
    SurfaceHasNonPreMulAlpha = 0x2
    sRGB = 0x4
    UsedAsTransferSource = 0x8
    NoVSync = 0x10
    MinimalBufferCount = 0x20

  Flags = Flag

  class Format(CuteNum):
    """
    The enum 'QRhiSwapChain::Format' of Qt, with the 4 names Qt gives in
    it.
    """

    SDR = Kee[int](0)
    HDRExtendedSrgbLinear = Kee[int](1)
    HDR10 = Kee[int](2)
    HDRExtendedDisplayP3Linear = Kee[int](3)

  class StereoTargetBuffer(CuteNum):
    """
    The enum 'QRhiSwapChain::StereoTargetBuffer' of Qt, with the 2 names
    Qt gives in it.
    """

    LeftBuffer = Kee[int](0)
    RightBuffer = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiSwapChain'
  #  That of a QQuickWindow goes with it, and nobody is told: it is looked
  #  for before each use (2026-12-24, the ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A program may use a QRhiSwapChain and may not make one: Qt's QRhi
  #  alone makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  Where the C++ window is that 'createOrResize()' was last called for, and
  #  the cute descriptor it was called with, which Qt gives its targets.
  __made_window__: Optional[int] = None
  __made_descriptor__: Optional[QRhiRenderPassDescriptor] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def window(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QRhiSwapChain::window() const'.

    Returns
    -------

    Optional[QWindow]
      The cute QWindow standing for the window that shows the pictures, or
      None where none is set.
    """
    #  QWindow *QRhiSwapChain::window() const
    address = self.uglySide.call('ritual_cute_rhi_swap_chain_window')
    from . import QWindow
    return QWindow._cuteAt(address)

  def proxyData(self) -> QRhiSwapChainProxyData:
    """
    Calls Qt's 'QRhiSwapChainProxyData QRhiSwapChain::proxyData() const'.

    Returns
    -------

    QRhiSwapChainProxyData
      A new cute QRhiSwapChainProxyData around the copy Qt gave back.
      Python owns it; changing it changes nothing in the swap chain.
    """
    #  QRhiSwapChainProxyData QRhiSwapChain::proxyData() const
    address = self.uglySide.call('ritual_cute_rhi_swap_chain_proxy_data')
    return QRhiSwapChainProxyData._cuteOwning(address)

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QRhiSwapChain::flags() const'.

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QRhiSwapChain::flags() const
    return QRhiSwapChain.Flags(self.uglySide.call(
        'ritual_cute_rhi_swap_chain_flags',
    ))

  def format(self) -> Format:
    """Calls Qt's 'Format QRhiSwapChain::format() const': SDR until
    another one is set."""
    #  Format QRhiSwapChain::format() const
    return QRhiSwapChain.Format(self.uglySide.call(
        'ritual_cute_rhi_swap_chain_format',
    ))

  def depthStencil(self) -> Optional[QRhiRenderBuffer]:
    """
    Calls Qt's 'QRhiRenderBuffer *QRhiSwapChain::depthStencil() const'.

    Returns
    -------

    Optional[QRhiRenderBuffer]
      What depth and stencil are drawn into: the very cute QRhiRenderBuffer
      the program handed over, or the one standing for what Qt set. None
      where none is set.
    """
    #  QRhiRenderBuffer *QRhiSwapChain::depthStencil() const
    address = self.uglySide.call('ritual_cute_rhi_swap_chain_depth_stencil')
    from . import QRhiRenderBuffer
    return self._giveHanded('depthStencil', QRhiRenderBuffer, address)

  def sampleCount(self) -> int:
    """Calls Qt's 'int QRhiSwapChain::sampleCount() const': how many
    samples each point has, 1 until another number is set."""
    #  int QRhiSwapChain::sampleCount() const
    return self.uglySide.call('ritual_cute_rhi_swap_chain_sample_count')

  def renderPassDescriptor(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QRhiSwapChain::renderPassDescriptor() const'.

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The descriptor the swap chain has: the very cute object the program
      handed over, or the one standing for what Qt set. None where none is
      set.
    """
    #  QRhiRenderPassDescriptor *QRhiSwapChain::renderPassDescriptor() const
    address = self.uglySide.call(
        'ritual_cute_rhi_swap_chain_render_pass_descriptor')
    from . import QRhiRenderPassDescriptor
    return self._giveHanded(
        'renderPassDescriptor', QRhiRenderPassDescriptor, address)

  def shadingRateMap(self) -> Optional[QRhiShadingRateMap]:
    """
    Calls Qt's 'QRhiShadingRateMap *QRhiSwapChain::shadingRateMap()
    const'.

    Returns
    -------

    Optional[QRhiShadingRateMap]
      The map the swap chain has: the very cute object the program handed
      over, or None where none is set.
    """
    #  QRhiShadingRateMap *QRhiSwapChain::shadingRateMap() const
    address = self.uglySide.call(
        'ritual_cute_rhi_swap_chain_shading_rate_map')
    from . import QRhiShadingRateMap
    return self._giveHanded('shadingRateMap', QRhiShadingRateMap, address)

  def currentPixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QRhiSwapChain::currentPixelSize() const': the size of
    the pictures as 'createOrResize()' last made them. What depends on the
    size in a frame, as the viewport, goes by this one.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QRhiSwapChain::currentPixelSize() const
    address = self.uglySide.call(
        'ritual_cute_rhi_swap_chain_current_pixel_size')
    return QSize._cuteOwning(address)

  def surfacePixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QRhiSwapChain::surfacePixelSize()': the size the
    window has now, in points of the screen. Where it differs from
    'currentPixelSize()', 'createOrResize()' is called again.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it. With
      the Null backend it is 1280 by 720, whatever the window.
    """
    #  QSize QRhiSwapChain::surfacePixelSize()
    address = self.uglySide.call(
        'ritual_cute_rhi_swap_chain_surface_pixel_size')
    return QSize._cuteOwning(address)

  def hdrInfo(self) -> QRhiSwapChainHdrInfo:
    """
    Calls Qt's 'QRhiSwapChainHdrInfo QRhiSwapChain::hdrInfo()': how bright
    the screen of the window gets. Qt asks the system each time, which may
    take a while.

    Returns
    -------

    QRhiSwapChainHdrInfo
      A new cute QRhiSwapChainHdrInfo around the copy Qt gave back. Python
      owns it.
    """
    #  QRhiSwapChainHdrInfo QRhiSwapChain::hdrInfo()
    address = self.uglySide.call('ritual_cute_rhi_swap_chain_hdr_info')
    return QRhiSwapChainHdrInfo._cuteOwning(address)

  def currentFrameCommandBuffer(self) -> QRhiCommandBuffer:
    """
    Calls Qt's 'QRhiCommandBuffer
    *QRhiSwapChain::currentFrameCommandBuffer()': what the drawing of the
    frame is written into, between 'QRhi.beginFrame' and 'QRhi.endFrame' of
    this swap chain. It is asked for anew in each frame.

    Returns
    -------

    QRhiCommandBuffer
      The cute QRhiCommandBuffer standing for the command buffer, which is
      the swap chain's own. It holds this cute object.
    """
    #  QRhiCommandBuffer *QRhiSwapChain::currentFrameCommandBuffer()
    address = self.uglySide.call('ritual_cute_rhi_swap_chain_command_buffer')
    from . import QRhiCommandBuffer
    return self._keptPart(QRhiCommandBuffer._cuteAt(address))

  @overload()
  def currentFrameRenderTarget(self) -> QRhiSwapChainRenderTarget:
    """
    Calls Qt's 'QRhiRenderTarget
    *QRhiSwapChain::currentFrameRenderTarget()': what a pass draws the
    picture of the frame into, between 'QRhi.beginFrame' and
    'QRhi.endFrame' of this swap chain. It is asked for anew in each frame.

    Returns
    -------

    QRhiSwapChainRenderTarget
      The cute QRhiSwapChainRenderTarget standing for the target, which is
      the swap chain's own. Qt declares it as a QRhiRenderTarget, which it
      is too, and C++ casts it. It holds this cute object.
    """
    #  QRhiRenderTarget *QRhiSwapChain::currentFrameRenderTarget()
    return self._keptTarget(self.uglySide.call(
        'ritual_cute_rhi_swap_chain_render_target'))

  @overload(StereoTargetBuffer)
  def currentFrameRenderTarget(
      self,
      targetBuffer: StereoTargetBuffer,
  ) -> QRhiSwapChainRenderTarget:
    """
    Calls Qt's 'QRhiRenderTarget
    *QRhiSwapChain::currentFrameRenderTarget(StereoTargetBuffer
    targetBuffer)': the target for the picture of one eye, in a window
    with two, made with 'QSurfaceFormat.FormatOption.StereoBuffers'. Where
    Qt does not draw for two eyes, as with Metal and the Null backend, it
    is the target the other form gives.

    Parameters
    ----------

    targetBuffer : StereoTargetBuffer
      Passed on as its number.
    """
    #  QRhiRenderTarget *QRhiSwapChain::currentFrameRenderTarget(
    #      StereoTargetBuffer targetBuffer)
    return self._keptTarget(self.uglySide.call(
        'ritual_cute_rhi_swap_chain_render_target_of_buffer',
        self._namedNumber('targetBuffer', targetBuffer)))

  def _keptTarget(self, address: int) -> QRhiSwapChainRenderTarget:
    """Gives the cute QRhiSwapChainRenderTarget standing for a target of
    this swap chain, holding this cute object. One that stands there as a
    plain QRhiRenderTarget, as Qt declares it elsewhere, knows no
    'swapChain()', and a new one takes its place."""
    target = QRhiSwapChainRenderTarget._cuteAt(address)
    if not isinstance(target, QRhiSwapChainRenderTarget):
      target = QRhiSwapChainRenderTarget._cuteAnew(address)
    return self._keptPart(target)

  def _keptPart(self, part: Any) -> Any:
    """Gives a cute object standing for a part of this swap chain, which it
    holds, and which ends with it."""
    if part.__kept_swap_chain__ is not self:
      part.__kept_swap_chain__ = self
      self._noteMember(part)
    return part

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWindow)
  @overload(NoneType)
  def setWindow(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QRhiSwapChain::setWindow(QWindow *window)': the window
    that shows the pictures. It counts from the next 'createOrResize()' on.

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object, which the swap chain does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiSwapChain::setWindow(QWindow *window)
    self.uglySide.call(
        'ritual_cute_rhi_swap_chain_set_window', self._addressOf(window))

  @overload(QRhiSwapChainProxyData)
  def setProxyData(self, d: QRhiSwapChainProxyData) -> None:
    """
    Calls Qt's 'void QRhiSwapChain::setProxyData(const
    QRhiSwapChainProxyData &d)': what
    'QRhi.updateSwapChainProxyData(impl, window)' gave on the main thread,
    for a swap chain used on another one. A program that draws on the main
    thread needs none.

    Parameters
    ----------

    d : QRhiSwapChainProxyData
      Passed on as a value: the swap chain keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QRhiSwapChain::setProxyData(const QRhiSwapChainProxyData &d)
    self.uglySide.call(
        'ritual_cute_rhi_swap_chain_set_proxy_data', self._valueOf(d))

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """Calls Qt's 'void QRhiSwapChain::setFlags(Flags f)'. It counts from
    the next 'createOrResize()' on."""
    #  void QRhiSwapChain::setFlags(Flags f)
    self.uglySide.call(
        'ritual_cute_rhi_swap_chain_set_flags', self._namedNumber('f', f))

  @overload(Format)
  def setFormat(self, f: Format) -> None:
    """Calls Qt's 'void QRhiSwapChain::setFormat(Format f)', for a format
    'isFormatSupported(f)' is True for. It counts from the next
    'createOrResize()' on."""
    #  void QRhiSwapChain::setFormat(Format f)
    self.uglySide.call(
        'ritual_cute_rhi_swap_chain_set_format', self._namedNumber('f', f))

  @overload(QRhiRenderBuffer)
  @overload(NoneType)
  def setDepthStencil(self, ds: Optional[QRhiRenderBuffer]) -> None:
    """
    Calls Qt's 'void QRhiSwapChain::setDepthStencil(QRhiRenderBuffer *ds)':
    what depth and stencil are drawn into. One made with the flag
    'QRhiRenderBuffer.Flag.UsedWithSwapChainOnly' gets the size of the
    window from 'createOrResize()' by itself.

    Parameters
    ----------

    ds : Optional[QRhiRenderBuffer]
      Passed on as the address of its C++ object, which the swap chain does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiSwapChain::setDepthStencil(QRhiRenderBuffer *ds)
    self.uglySide.call(
        'ritual_cute_rhi_swap_chain_set_depth_stencil', self._addressOf(ds))
    self._noteHanded(depthStencil=ds)

  @overload(int)
  def setSampleCount(self, samples: int) -> None:
    """Calls Qt's 'void QRhiSwapChain::setSampleCount(int samples)', for
    one of the numbers 'QRhi.supportedSampleCounts()' gives. Qt brings the
    samples of each point down to one as the pass ends."""
    #  void QRhiSwapChain::setSampleCount(int samples)
    self.uglySide.call(
        'ritual_cute_rhi_swap_chain_set_sample_count', samples)

  @overload(QRhiRenderPassDescriptor)
  @overload(NoneType)
  def setRenderPassDescriptor(
      self,
      desc: Optional[QRhiRenderPassDescriptor],
  ) -> None:
    """
    Calls Qt's 'void QRhiSwapChain::setRenderPassDescriptor(
    QRhiRenderPassDescriptor *desc)', for the one
    'newCompatibleRenderPassDescriptor()' gave. Qt wants it set before
    'createOrResize()'.

    Parameters
    ----------

    desc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object, which the swap chain does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiSwapChain::setRenderPassDescriptor(QRhiRenderPassDescriptor
    #      *desc)
    self.uglySide.call(
        'ritual_cute_rhi_swap_chain_set_render_pass_descriptor',
        self._addressOf(desc))
    self._noteHanded(renderPassDescriptor=desc)

  @overload(QRhiShadingRateMap)
  @overload(NoneType)
  def setShadingRateMap(self, map: Optional[QRhiShadingRateMap]) -> None:
    """
    Calls Qt's 'void QRhiSwapChain::setShadingRateMap(QRhiShadingRateMap
    *map)': how finely each part of the picture is shaded. A new
    descriptor, 'setRenderPassDescriptor' and 'createOrResize()' come after
    it, and each pipeline is made anew.

    Parameters
    ----------

    map : Optional[QRhiShadingRateMap]
      Passed on as the address of its C++ object, which the swap chain does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiSwapChain::setShadingRateMap(QRhiShadingRateMap *map)
    self.uglySide.call(
        'ritual_cute_rhi_swap_chain_set_shading_rate_map',
        self._addressOf(map))
    self._noteHanded(shadingRateMap=map)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(Format)
  def isFormatSupported(self, f: Format) -> bool:
    """Calls Qt's 'bool QRhiSwapChain::isFormatSupported(Format f)':
    whether the screen the window is on takes pictures of that format. SDR
    is always taken; the window is set before the others are asked for."""
    #  bool QRhiSwapChain::isFormatSupported(Format f)
    return self.uglySide.call(
        'ritual_cute_rhi_swap_chain_is_format_supported',
        self._namedNumber('f', f))

  def newCompatibleRenderPassDescriptor(self) -> QRhiRenderPassDescriptor:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QRhiSwapChain::newCompatibleRenderPassDescriptor()': what a pipeline
    has to know of this swap chain to draw into it, for
    'setRenderPassDescriptor' of the swap chain and of each such pipeline.
    The window, the format, the flags and the depth and stencil buffer are
    set before it.

    Returns
    -------

    QRhiRenderPassDescriptor
      A new cute QRhiRenderPassDescriptor around the descriptor Qt made. As
      in C++, the program says when it goes, with 'deleteLater()'. It holds
      the cute QRhi this swap chain holds.
    """
    #  QRhiRenderPassDescriptor
    #      *QRhiSwapChain::newCompatibleRenderPassDescriptor()
    address = self.uglySide.call(
        'ritual_cute_rhi_swap_chain_new_render_pass')
    from . import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteMade(address)

  def createOrResize(self) -> bool:
    """
    Calls Qt's 'bool QRhiSwapChain::createOrResize()': makes the pictures
    in the size the window has now, the first time and each time that size
    changes.

    Returns
    -------

    bool
      Whether Qt made them. Where it is False, the swap chain is no good
      for 'QRhi.beginFrame'.

    Raises
    ------

    RuntimeError
      The render buffer, the descriptor or the map it was handed was removed:
      Qt reads each without looking.
    """
    self._lookAtHanded()
    place = self.uglySide.call('ritual_cute_rhi_swap_chain_window')
    #  Qt notes a swap chain with its QRhi for a window it was not made for
    #  before, and not where 'destroy()' took it out since: it goes on naming
    #  the QRhi then, and is not to be removed after that.
    noted = self.__made_by__ is not None or place != self.__made_window__
    #  bool QRhiSwapChain::createOrResize()
    made = self.uglySide.call('ritual_cute_rhi_swap_chain_create_or_resize')
    self.__made_window__ = place
    self.__made_descriptor__ = (self.__handed_in__ or {}).get(
        'renderPassDescriptor', None)
    self._noteMade(made and noted)
    return made
