"""
QRhiCommandBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiCommandBuffer in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum, WAIT
from ..QtCore import QByteArray, QSize
from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

  from . import QRhiNativeHandles

#  The cute classes this file names and is not built on. Each is brought
#  in by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QColor = WAIT['QColor']
QRhiBuffer = WAIT['QRhiBuffer']
QRhiComputePipeline = WAIT['QRhiComputePipeline']
QRhiDepthStencilClearValue = WAIT['QRhiDepthStencilClearValue']
QRhiGraphicsPipeline = WAIT['QRhiGraphicsPipeline']
QRhiRenderTarget = WAIT['QRhiRenderTarget']
QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
QRhiScissor = WAIT['QRhiScissor']
QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
QRhiViewport = WAIT['QRhiViewport']

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QRhiCommandBuffer(QRhiResource):
  """
  The cute side of Qt's QRhiCommandBuffer: what a program writes its
  drawing into, pass by pass, for Qt's rendering layer to carry out.

  It is built on the cute 'QRhiResource', as Qt's QRhiCommandBuffer is
  built on Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one. Qt hands one to the
  functions it calls to have something drawn, as 'QRhiWidget.initialize'
  and 'QRhiWidget.render', and it is good for the length of that call.
  'QRhi.beginOffscreenFrame()' gives one to draw with no window, good
  until 'QRhi.endOffscreenFrame()', and
  'QRhiSwapChain.currentFrameCommandBuffer()' one to draw into a window,
  good until 'QRhi.endFrame'. Python never removes the C++ object.

  What exists
  -----------

  'resourceUpdate', 'beginPass', 'endPass', 'setGraphicsPipeline',
  'setShaderResources', 'setVertexInput',
  'setViewport', 'setScissor', 'setBlendConstants', 'setStencilRef',
  'setShadingRate', 'draw', 'drawIndexed', 'drawIndirect',
  'drawIndexedIndirect', 'debugMarkBegin', 'debugMarkEnd',
  'debugMarkMsg', 'beginComputePass',
  'endComputePass', 'setComputePipeline', 'dispatch', 'beginExternal',
  'endExternal', 'nativeHandles' and
  'lastCompletedGpuTime', and the enums 'IndexFormat' and 'BeginPassFlag'.
  With them a program draws shapes: between 'beginPass' and 'endPass',
  'setGraphicsPipeline', 'setShaderResources', 'setViewport',
  'setVertexInput' and 'draw'. And it has the graphics card calculate:
  between 'beginComputePass' and 'endComputePass', 'setComputePipeline',
  'setShaderResources' and 'dispatch'; see 'QRhiComputePipeline'.

  What to expect
  --------------

  - A batch handed to 'resourceUpdate', 'beginPass', 'endPass',
    'beginComputePass' or 'endComputePass' is Qt's from then on: it goes
    back to its QRhi, as after 'QRhiResourceUpdateBatch.release()'.
  - A batch that reads back what the window shows, by a
    QRhiReadbackDescription that names no texture, is taken by
    'swapChain.currentFrameCommandBuffer()' alone, between
    'QRhi.beginFrame' and 'QRhi.endFrame'. Every other command buffer
    refuses it with 'ValueError', as Qt reads the swap chain of the frame
    without looking whether there is one; the batch stays the program's
    then.
  - The order of the calls is as in C++: 'beginPass', what is drawn,
    'endPass'. Qt does not check it everywhere.
  - 'setVertexInput' takes the buffers as a list of pairs, each a
    QRhiBuffer and the offset into it, where C++ takes their number and
    the address of the first: 'cb.setVertexInput(0, [(buffer, 0)])'.
    'setShaderResources' takes its dynamic offsets the same way, as a
    list of pairs, each the number of a binding and an offset.
  """

  class IndexFormat(CuteNum):
    """
    The enum 'QRhiCommandBuffer::IndexFormat' of Qt, with the 2 names Qt
    gives in it.
    """

    IndexUInt16 = Kee[int](0)
    IndexUInt32 = Kee[int](1)

  class BeginPassFlag(CuteFlags):
    """
    The flags enum 'QRhiCommandBuffer::BeginPassFlag' of Qt, with the 2
    names Qt gives in it. Qt names the type of its combinations
    'QRhiCommandBuffer::BeginPassFlags'.
    """

    ExternalContent = 0x1
    DoNotTrackResourcesForCompute = 0x2

  BeginPassFlags = BeginPassFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiCommandBuffer'

  #  A program may use a QRhiCommandBuffer and may not make one: Qt alone
  #  makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  The cute QRhiSwapChain this command buffer is of, where one gave it:
  #  it is part of that swap chain, and goes with it. None where it was
  #  given by anything else.
  __kept_swap_chain__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def lastCompletedGpuTime(self) -> float:
    """Calls Qt's 'double QRhiCommandBuffer::lastCompletedGpuTime()': the
    seconds the graphics card spent on the last frame Qt has the time
    of, 0.0 where Qt does not measure it."""
    #  double QRhiCommandBuffer::lastCompletedGpuTime()
    return self.uglySide.call(
        'ritual_cute_rhi_command_buffer_last_completed_gpu_time')

  def nativeHandles(self) -> Optional[QRhiNativeHandles]:
    """
    Calls Qt's 'const QRhiNativeHandles
    *QRhiCommandBuffer::nativeHandles()': what the graphics API itself
    records the drawing into.

    Returns
    -------

    Optional[QRhiNativeHandles]
      With Vulkan a cute QRhiVulkanCommandBufferNativeHandles, with Direct
      3D 12 a QRhiD3D12CommandBufferNativeHandles, with Metal a
      QRhiMetalCommandBufferNativeHandles. It stands for the struct inside
      this command buffer, keeps this cute object alive while it is held,
      and is for reading alone, as in C++; what it names is good while the
      frame is recorded. None with OpenGL, Direct 3D 11 and the Null
      backend, which have nothing of the sort.
    """
    #  const QRhiNativeHandles *QRhiCommandBuffer::nativeHandles()
    address = self.uglySide.call(
        'ritual_cute_rhi_command_buffer_native_handles')
    if address is None:
      return None
    from . import QRhi
    _, _, handlesClass = QRhi._structsOf(self.rhi().backend())
    return handlesClass._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QColor)
  def setBlendConstants(self, c: QColor) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::setBlendConstants(const QColor
    &c)'.

    Parameters
    ----------

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QRhiCommandBuffer::setBlendConstants(const QColor &c)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_set_blend_constants',
        self._valueOf(c),
    )

  @overload(int)
  def setStencilRef(self, refValue: int) -> None:
    """Calls Qt's 'void QRhiCommandBuffer::setStencilRef(quint32
    refValue)'."""
    #  void QRhiCommandBuffer::setStencilRef(quint32 refValue)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_set_stencil_ref', refValue)

  @overload(QSize)
  def setShadingRate(self, coarsePixelSize: QSize) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::setShadingRate(const QSize
    &coarsePixelSize)'.

    Parameters
    ----------

    coarsePixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's
      own.
    """
    #  void QRhiCommandBuffer::setShadingRate(const QSize &coarsePixelSize)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_set_shading_rate',
        self._valueOf(coarsePixelSize),
    )

  @overload(QRhiGraphicsPipeline)
  def setGraphicsPipeline(self, ps: QRhiGraphicsPipeline) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::setGraphicsPipeline(
    QRhiGraphicsPipeline *ps)': the pipeline the draws that follow in
    the pass use. Its 'create()' has to have answered True.

    Parameters
    ----------

    ps : QRhiGraphicsPipeline
      Passed on as the address of its C++ object. None is refused, with
      'DispatchException'.
    """
    #  void QRhiCommandBuffer::setGraphicsPipeline(QRhiGraphicsPipeline
    #      *ps)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_set_graphics_pipeline',
        self._addressOf(ps),
    )

  @overload(QRhiComputePipeline)
  def setComputePipeline(self, ps: QRhiComputePipeline) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::setComputePipeline(
    QRhiComputePipeline *ps)': the pipeline the 'dispatch' that follows in
    the pass runs. It belongs between 'beginComputePass' and
    'endComputePass', before 'setShaderResources', and the 'create()' of
    'ps' has to have answered True.

    Parameters
    ----------

    ps : QRhiComputePipeline
      Passed on as the address of its C++ object. None is refused, with
      'DispatchException'.
    """
    #  void QRhiCommandBuffer::setComputePipeline(QRhiComputePipeline *ps)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_set_compute_pipeline',
        self._addressOf(ps),
    )

  @overload()
  @overload(QRhiShaderResourceBindings)
  @overload(NoneType)
  @overload(QRhiShaderResourceBindings, list)
  @overload(NoneType, list)
  def setShaderResources(
      self,
      srb: Optional[QRhiShaderResourceBindings] = None,
      dynamicOffsets: Optional[List[Tuple[int, int]]] = None,
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::setShaderResources(
    QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
    DynamicOffset *dynamicOffsets)': what the shaders of the pipeline
    set read and write in the draws that follow.

    Parameters
    ----------

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as
      no object, for which Qt takes the one the pipeline was made with:
      a pipeline has to be set in the pass then, as Qt does not look
      whether one is. May be left out, as in Qt: it is then None.

    dynamicOffsets : Optional[List[Tuple[int, int]]]
      An offset for each binding made by
      'QRhiShaderResourceBinding.uniformBufferWithDynamicOffset': a
      list of pairs, each the number of the binding and the offset in
      bytes. C++ takes their number and the address of the first; here
      the list says both. May be left out, as in Qt: no offsets then.

    Raises
    ------

    TypeException
      An element of 'dynamicOffsets' is no pair of two ints. Nothing
      reaches C++ then.

    ValueError
      An offset is below 0.

    RuntimeError
      A buffer, a texture or a sampler 'srb' binds was removed: Qt reads each
      without looking.
    """
    if srb is not None:
      srb._lookAtHanded()
    bindings, offsets = [], []
    for pair in dynamicOffsets or ():
      if not isinstance(pair, (tuple, list)) or len(pair) != 2:
        raise TypeException('pair', pair, tuple)
      for number in pair:
        if isinstance(number, bool) or not isinstance(number, int):
          raise TypeException('number', number, int)
      if pair[1] < 0:
        infoSpec = """QRhiCommandBuffer.setShaderResources takes an
        offset as a number from 0 on, and was handed %d."""
        raise ValueError(' '.join((infoSpec % pair[1]).split()))
      bindings.append(pair[0])
      offsets.append(pair[1])
    #  Held by a name until the ritual has run: Qt reads both arrays
    #  before it returns.
    bindingArray = (ctypes.c_int * len(bindings))(*bindings)
    offsetArray = (ctypes.c_uint * len(offsets))(*offsets)
    #  void QRhiCommandBuffer::setShaderResources(
    #      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
    #      DynamicOffset *dynamicOffsets)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_set_shader_resources',
        self._addressOf(srb), len(bindings),
        ctypes.addressof(bindingArray), ctypes.addressof(offsetArray),
    )

  @overload(int, list)
  @overload(int, list, QRhiBuffer)
  @overload(int, list, NoneType)
  @overload(int, list, QRhiBuffer, int)
  @overload(int, list, NoneType, int)
  @overload(int, list, QRhiBuffer, int, IndexFormat)
  @overload(int, list, NoneType, int, IndexFormat)
  def setVertexInput(
      self,
      startBinding: int,
      bindings: List[Tuple[QRhiBuffer, int]],
      indexBuf: Optional[QRhiBuffer] = None,
      indexOffset: int = 0,
      indexFormat: IndexFormat = IndexFormat.IndexUInt16,
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::setVertexInput(int startBinding,
    int bindingCount, const VertexInput *bindings, QRhiBuffer *indexBuf,
    quint32 indexOffset, IndexFormat indexFormat)': says which buffers
    the next 'draw' reads its corners from, and for 'drawIndexed' the
    buffer that holds their order.
    'cb.setVertexInput(0, [(vertexBuffer, 0)])'.

    Parameters
    ----------

    startBinding : int
      The number of the first binding, passed on as it is.

    bindings : List[Tuple[QRhiBuffer, int]]
      The buffers, one for each binding from 'startBinding' on: a list
      of pairs, each a QRhiBuffer and the offset into it in bytes. C++
      takes their number and the address of the first; here the list
      says both. An empty list leaves the buffers as they are.

    indexBuf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as
      no object. May be left out, as in Qt: it is then None.

    indexOffset : int
      May be left out, as in Qt: it is then 0.

    indexFormat : IndexFormat
      Passed on as its number. May be left out, as in Qt: it is then
      IndexFormat.IndexUInt16.

    Raises
    ------

    TypeException
      An element of 'bindings' is no pair of a QRhiBuffer and an int.
      Nothing reaches C++ then.

    ValueError
      An offset is below 0.
    """
    #  Brought in here: the name at the top of the file stands for the
    #  class in a signature, and is no class to test an object against.
    from . import QRhiBuffer as Buffer
    addresses, offsets = [], []
    for pair in bindings:
      if not isinstance(pair, (tuple, list)) or len(pair) != 2:
        raise TypeException('pair', pair, tuple)
      buffer, offset = pair
      if not isinstance(buffer, Buffer):
        raise TypeException('buffer', buffer, Buffer)
      if isinstance(offset, bool) or not isinstance(offset, int):
        raise TypeException('offset', offset, int)
      if offset < 0:
        infoSpec = """QRhiCommandBuffer.setVertexInput takes the offset
        into a buffer as a number from 0 on, and was handed %d."""
        raise ValueError(' '.join((infoSpec % offset).split()))
      addresses.append(self._addressOf(buffer))
      offsets.append(offset)
    #  Held by a name until the ritual has run: Qt reads both arrays
    #  before it returns.
    bufferArray = (ctypes.c_void_p * len(addresses))(*addresses)
    offsetArray = (ctypes.c_uint * len(offsets))(*offsets)
    #  void QRhiCommandBuffer::setVertexInput(int startBinding, int
    #      bindingCount, const VertexInput *bindings, QRhiBuffer *indexBuf,
    #      quint32 indexOffset, IndexFormat indexFormat)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_set_vertex_input',
        startBinding, len(addresses), ctypes.addressof(bufferArray),
        ctypes.addressof(offsetArray), self._addressOf(indexBuf),
        indexOffset, self._namedNumber('indexFormat', indexFormat),
    )

  @overload(QRhiViewport)
  def setViewport(self, viewport: QRhiViewport) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::setViewport(const QRhiViewport
    &viewport)': the rectangle of what the pass draws into that it draws
    to from here on.

    Parameters
    ----------

    viewport : QRhiViewport
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QRhiCommandBuffer::setViewport(const QRhiViewport &viewport)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_set_viewport',
        self._valueOf(viewport),
    )

  @overload(QRhiScissor)
  def setScissor(self, scissor: QRhiScissor) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::setScissor(const QRhiScissor
    &scissor)': the rectangle outside which the pass draws nothing from
    here on, for a pipeline that uses one.

    Parameters
    ----------

    scissor : QRhiScissor
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QRhiCommandBuffer::setScissor(const QRhiScissor &scissor)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_set_scissor',
        self._valueOf(scissor),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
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

  def _checkRunnable(self, batch: Optional[QRhiResourceUpdateBatch]) -> None:
    """
    Refuses a batch that reads back what a window shows where this command
    buffer draws into none. Qt then reads the swap chain of the frame
    without looking whether the frame has one, which ends the program. And
    one that names a texture or a buffer that is gone, or that has nothing on
    the graphics card; see 'QRhiResourceUpdateBatch._checkUsed'.

    Raises
    ------

    ValueError
      The batch reads the swap chain of the frame, and this command buffer
      was not given by 'QRhiSwapChain.currentFrameCommandBuffer()', or no
      frame is under way. Nothing reaches C++ then.
    """
    if batch is None:
      return
    batch._checkUsed()
    if not batch.__reads_swap_chain__:
      return
    swapChain = self.__kept_swap_chain__
    if swapChain is not None and swapChain.rhi().isRecordingFrame():
      return
    info = """This batch reads back what a window shows: a
    QRhiReadbackDescription in it names no texture. The command buffer of
    'QRhiSwapChain.currentFrameCommandBuffer()' alone runs it, between
    'QRhi.beginFrame' and 'QRhi.endFrame'."""
    raise ValueError(' '.join(info.split()))

  @overload(QRhiResourceUpdateBatch)
  def resourceUpdate(self, resourceUpdates: QRhiResourceUpdateBatch) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::resourceUpdate(
    QRhiResourceUpdateBatch *resourceUpdates)': has the uploads and copies
    of the batch done outside a pass.

    Parameters
    ----------

    resourceUpdates : QRhiResourceUpdateBatch
      Passed on as the address of its C++ object. It is Qt's from then
      on.
    """
    #  void QRhiCommandBuffer::resourceUpdate(QRhiResourceUpdateBatch
    #      *resourceUpdates)
    self._checkRunnable(resourceUpdates)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_resource_update',
        self._addressOf(resourceUpdates),
    )

  @overload(QRhiRenderTarget, QColor, QRhiDepthStencilClearValue)
  @overload(
      QRhiRenderTarget, QColor, QRhiDepthStencilClearValue,
      QRhiResourceUpdateBatch)
  @overload(QRhiRenderTarget, QColor, QRhiDepthStencilClearValue, NoneType)
  @overload(
      QRhiRenderTarget, QColor, QRhiDepthStencilClearValue,
      QRhiResourceUpdateBatch, BeginPassFlags)
  @overload(
      QRhiRenderTarget, QColor, QRhiDepthStencilClearValue, NoneType,
      BeginPassFlags)
  def beginPass(
      self,
      rt: QRhiRenderTarget,
      colorClearValue: QColor,
      depthStencilClearValue: QRhiDepthStencilClearValue,
      resourceUpdates: Optional[QRhiResourceUpdateBatch] = None,
      flags: BeginPassFlags = BeginPassFlags(),
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::beginPass(QRhiRenderTarget *rt,
    const QColor &colorClearValue, const QRhiDepthStencilClearValue
    &depthStencilClearValue, QRhiResourceUpdateBatch *resourceUpdates,
    BeginPassFlags flags)': begins a pass that draws into 'rt', cleared
    first to the color and the two numbers given.

    Parameters
    ----------

    rt : QRhiRenderTarget
      Passed on as the address of its C++ object. None is refused, with
      'DispatchException': a pass draws into something.

    colorClearValue : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    depthStencilClearValue : QRhiDepthStencilClearValue
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object, and Qt's from then on.
      None is passed on as no object. May be left out, as in Qt: it is
      then None.

    flags : BeginPassFlags
      Passed on as its number. May be left out, as in Qt: it is then
      BeginPassFlags().

    Raises
    ------

    RuntimeError
      What 'rt' draws into, or its descriptor, was removed: Qt reads each
      without looking.
    """
    #  void QRhiCommandBuffer::beginPass(QRhiRenderTarget *rt, const QColor
    #      &colorClearValue, const QRhiDepthStencilClearValue
    #      &depthStencilClearValue, QRhiResourceUpdateBatch
    #      *resourceUpdates, BeginPassFlags flags)
    self._checkRunnable(resourceUpdates)
    rt._lookAtHanded()
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_begin_pass',
        self._addressOf(rt), self._valueOf(colorClearValue),
        self._valueOf(depthStencilClearValue),
        self._addressOf(resourceUpdates), self._namedNumber('flags', flags),
    )

  @overload()
  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def endPass(
      self,
      resourceUpdates: Optional[QRhiResourceUpdateBatch] = None,
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::endPass(QRhiResourceUpdateBatch
    *resourceUpdates)': ends the pass 'beginPass' began.

    Parameters
    ----------

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object, and Qt's from then on.
      None is passed on as no object. May be left out, as in Qt: it is
      then None.
    """
    #  void QRhiCommandBuffer::endPass(QRhiResourceUpdateBatch
    #      *resourceUpdates)
    self._checkRunnable(resourceUpdates)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_end_pass',
        self._addressOf(resourceUpdates),
    )

  @overload(int)
  @overload(int, int)
  @overload(int, int, int)
  @overload(int, int, int, int)
  def draw(
      self,
      vertexCount: int,
      instanceCount: int = 1,
      firstVertex: int = 0,
      firstInstance: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::draw(quint32 vertexCount, quint32
    instanceCount, quint32 firstVertex, quint32 firstInstance)'. Each
    number is passed on as it is; the last three may be left out, as in
    Qt: they are then 1, 0 and 0.
    """
    #  void QRhiCommandBuffer::draw(quint32 vertexCount, quint32
    #      instanceCount, quint32 firstVertex, quint32 firstInstance)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_draw',
        vertexCount, instanceCount, firstVertex, firstInstance,
    )

  @overload(int)
  @overload(int, int)
  @overload(int, int, int)
  @overload(int, int, int, int)
  @overload(int, int, int, int, int)
  def drawIndexed(
      self,
      indexCount: int,
      instanceCount: int = 1,
      firstIndex: int = 0,
      vertexOffset: int = 0,
      firstInstance: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::drawIndexed(quint32 indexCount,
    quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset,
    quint32 firstInstance)'. Each number is passed on as it is; the last
    four may be left out, as in Qt: they are then 1, 0, 0 and 0.
    """
    #  void QRhiCommandBuffer::drawIndexed(quint32 indexCount, quint32
    #      instanceCount, quint32 firstIndex, qint32 vertexOffset, quint32
    #      firstInstance)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_draw_indexed',
        indexCount, instanceCount, firstIndex, vertexOffset, firstInstance,
    )

  @overload(QRhiBuffer, int, int)
  @overload(QRhiBuffer, int, int, int)
  def drawIndirect(
      self,
      indirectBuffer: QRhiBuffer,
      indirectBufferOffset: int,
      drawCount: int,
      stride: int = 16,
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::drawIndirect(QRhiBuffer
    *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
    quint32 stride)': draws 'drawCount' times, each as the four numbers
    of 32 bits say that the buffer holds for it ('vertexCount',
    'instanceCount', 'firstVertex', 'firstInstance'). The buffer is
    passed on as the address of its C++ object, each number as it is;
    'stride' may be left out, as in Qt: it is then 16, the bytes of the
    four numbers.
    """
    #  void QRhiCommandBuffer::drawIndirect(QRhiBuffer *indirectBuffer,
    #      quint32 indirectBufferOffset, quint32 drawCount, quint32 stride)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_draw_indirect',
        self._addressOf(indirectBuffer), indirectBufferOffset, drawCount,
        stride,
    )

  @overload(QRhiBuffer, int, int)
  @overload(QRhiBuffer, int, int, int)
  def drawIndexedIndirect(
      self,
      indirectBuffer: QRhiBuffer,
      indirectBufferOffset: int,
      drawCount: int,
      stride: int = 20,
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::drawIndexedIndirect(QRhiBuffer
    *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
    quint32 stride)': draws 'drawCount' times, each as the five numbers
    of 32 bits say that the buffer holds for it ('indexCount',
    'instanceCount', 'firstIndex', 'vertexOffset', 'firstInstance'). The
    buffer is passed on as the address of its C++ object, each number as
    it is; 'stride' may be left out, as in Qt: it is then 20, the bytes
    of the five numbers.
    """
    #  void QRhiCommandBuffer::drawIndexedIndirect(QRhiBuffer
    #      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
    #      quint32 stride)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_draw_indexed_indirect',
        self._addressOf(indirectBuffer), indirectBufferOffset, drawCount,
        stride,
    )

  @overload(QByteArray)
  def debugMarkBegin(self, name: QByteArray) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::debugMarkBegin(const QByteArray
    &name)'.

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays
      Python's own.
    """
    #  void QRhiCommandBuffer::debugMarkBegin(const QByteArray &name)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_debug_mark_begin',
        self._valueOf(name),
    )

  def debugMarkEnd(self) -> None:
    """Calls Qt's 'void QRhiCommandBuffer::debugMarkEnd()'."""
    #  void QRhiCommandBuffer::debugMarkEnd()
    self.uglySide.call('ritual_cute_rhi_command_buffer_debug_mark_end')

  @overload(QByteArray)
  def debugMarkMsg(self, msg: QByteArray) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::debugMarkMsg(const QByteArray
    &msg)'.

    Parameters
    ----------

    msg : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays
      Python's own.
    """
    #  void QRhiCommandBuffer::debugMarkMsg(const QByteArray &msg)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_debug_mark_msg',
        self._valueOf(msg),
    )

  @overload()
  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  @overload(QRhiResourceUpdateBatch, BeginPassFlags)
  @overload(NoneType, BeginPassFlags)
  def beginComputePass(
      self,
      resourceUpdates: Optional[QRhiResourceUpdateBatch] = None,
      flags: BeginPassFlags = BeginPassFlags(),
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::beginComputePass(
    QRhiResourceUpdateBatch *resourceUpdates, BeginPassFlags flags)'.

    Parameters
    ----------

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object, and Qt's from then on.
      None is passed on as no object. May be left out, as in Qt: it is
      then None.

    flags : BeginPassFlags
      Passed on as its number. May be left out, as in Qt: it is then
      BeginPassFlags().
    """
    #  void QRhiCommandBuffer::beginComputePass(QRhiResourceUpdateBatch
    #      *resourceUpdates, BeginPassFlags flags)
    self._checkRunnable(resourceUpdates)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_begin_compute_pass',
        self._addressOf(resourceUpdates), self._namedNumber('flags', flags),
    )

  @overload()
  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def endComputePass(
      self,
      resourceUpdates: Optional[QRhiResourceUpdateBatch] = None,
  ) -> None:
    """
    Calls Qt's 'void QRhiCommandBuffer::endComputePass(
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Parameters
    ----------

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object, and Qt's from then on.
      None is passed on as no object. May be left out, as in Qt: it is
      then None.
    """
    #  void QRhiCommandBuffer::endComputePass(QRhiResourceUpdateBatch
    #      *resourceUpdates)
    self._checkRunnable(resourceUpdates)
    self.uglySide.call(
        'ritual_cute_rhi_command_buffer_end_compute_pass',
        self._addressOf(resourceUpdates),
    )

  @overload(int, int, int)
  def dispatch(self, x: int, y: int, z: int) -> None:
    """Calls Qt's 'void QRhiCommandBuffer::dispatch(int x, int y, int z)':
    has the compute pipeline run on that many groups in each direction."""
    #  void QRhiCommandBuffer::dispatch(int x, int y, int z)
    self.uglySide.call('ritual_cute_rhi_command_buffer_dispatch', x, y, z)

  def beginExternal(self) -> None:
    """Calls Qt's 'void QRhiCommandBuffer::beginExternal()': from here to
    'endExternal' a program talks to the graphics card itself."""
    #  void QRhiCommandBuffer::beginExternal()
    self.uglySide.call('ritual_cute_rhi_command_buffer_begin_external')

  def endExternal(self) -> None:
    """Calls Qt's 'void QRhiCommandBuffer::endExternal()'."""
    #  void QRhiCommandBuffer::endExternal()
    self.uglySide.call('ritual_cute_rhi_command_buffer_end_external')
