"""
QMetalCommandBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QMetalCommandBuffer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from . import QRhiCommandBuffer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetalCommandBuffer(QRhiCommandBuffer):
  """
  The cute side of Qt's QMetalCommandBuffer: a plain Python object standing
  in front of one C++ QMetalCommandBuffer.

  It is built on the cute 'QRhiCommandBuffer', as Qt's QMetalCommandBuffer is
  built on Qt's QRhiCommandBuffer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMetalCommandBuffer that has a ritual and that
  Python can call so far, 1 name in all: 'destroy'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QMetalCommandBuffer that Python can read are
  attributes, 25 in all: 'd', 'nativeHandlesStruct', 'recordingPass',
  'currentTarget', 'currentGraphicsPipeline', 'currentComputePipeline',
  'currentPipelineGeneration', 'currentGraphicsSrb', 'currentComputeSrb',
  'currentSrbGeneration', 'currentResSlot', 'currentIndexBuffer',
  'currentIndexOffset', 'currentIndexFormat', 'currentCullMode',
  'currentTriangleFillMode', 'currentDepthClipMode',
  'currentFrontFaceWinding', 'hasCustomScissorSet', 'currentScissor',
  'currentViewport', 'hasBlendConstantsSet', 'currentBlendConstants',
  'hasStencilRefSet', 'currentStencilRef'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QMetalCommandBufferData *
    QMetalCommandBuffer::d': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  6 of the 7 functions Qt declares: 6 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QMetalCommandBuffer is created at the first use, not by
    'QMetalCommandBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMetalCommandBuffer.
  - Each name of Qt's QMetalCommandBuffer that has no cute function yet,
    '__init__', 'resetPerPassCachedState', 'resetPerPassState', 'resetState',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QMetalCommandBuffer, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class PassType(CuteNum):
    """
    The enum 'QMetalCommandBuffer::PassType' of Qt, with the 3 names Qt gives
    in it.
    """

    NoPass = Kee[int](0)
    RenderPass = Kee[int](1)
    ComputePass = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetalCommandBuffer'

  #  A C++ QMetalCommandBuffer Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMetalCommandBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetalCommandBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()
  nativeHandlesStruct = Field()
  recordingPass = Field()
  currentTarget = Field()
  currentGraphicsPipeline = Field()
  currentComputePipeline = Field()
  currentPipelineGeneration = Field()
  currentGraphicsSrb = Field()
  currentComputeSrb = Field()
  currentSrbGeneration = Field()
  currentResSlot = Field()
  currentIndexBuffer = Field()
  currentIndexOffset = Field()
  currentIndexFormat = Field()
  currentCullMode = Field()
  currentTriangleFillMode = Field()
  currentDepthClipMode = Field()
  currentFrontFaceWinding = Field()
  hasCustomScissorSet = Field()
  currentScissor = Field()
  currentViewport = Field()
  hasBlendConstantsSet = Field()
  currentBlendConstants = Field()
  hasStencilRefSet = Field()
  currentStencilRef = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QMetalCommandBufferData *
    QMetalCommandBuffer::d'.
    """
    #  reads the data member QMetalCommandBufferData * QMetalCommandBuffer::d
    return self.uglySide.call('ritual_get_19QMetalCommandBuffer1d')

  @nativeHandlesStruct.GET
  def _getNativeHandlesStruct(self) -> QRhiMetalCommandBufferNativeHandles:
    """
    Reads Qt's data member 'QRhiMetalCommandBufferNativeHandles
    QMetalCommandBuffer::nativeHandlesStruct' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMetalCommandBuffer. It keeps this object alive while it is held.
    """
    #  reads the data member QRhiMetalCommandBufferNativeHandles
    #      QMetalCommandBuffer::nativeHandlesStruct
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer19nativeHandlesStruct',
    )
    from . import QRhiMetalCommandBufferNativeHandles
    return QRhiMetalCommandBufferNativeHandles._cuteInside(address, self)

  @recordingPass.GET
  def _getRecordingPass(self) -> PassType:
    """
    Reads Qt's data member 'QMetalCommandBuffer::PassType
    QMetalCommandBuffer::recordingPass'.
    """
    #  reads the data member PassType QMetalCommandBuffer::recordingPass
    return QMetalCommandBuffer.PassType(self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer13recordingPass',
    ))

  @currentTarget.GET
  def _getCurrentTarget(self) -> Optional[QRhiRenderTarget]:
    """
    Reads Qt's data member 'QRhiRenderTarget *
    QMetalCommandBuffer::currentTarget'.
    """
    #  reads the data member QRhiRenderTarget *
    #      QMetalCommandBuffer::currentTarget
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer13currentTarget',
    )
    from . import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  @currentGraphicsPipeline.GET
  def _getCurrentGraphicsPipeline(self) -> Optional[QMetalGraphicsPipeline]:
    """
    Reads Qt's data member 'QMetalGraphicsPipeline *
    QMetalCommandBuffer::currentGraphicsPipeline'.
    """
    #  reads the data member QMetalGraphicsPipeline *
    #      QMetalCommandBuffer::currentGraphicsPipeline
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer23currentGraphicsPipeline',
    )
    from . import QMetalGraphicsPipeline
    return QMetalGraphicsPipeline._cuteAt(address)

  @currentComputePipeline.GET
  def _getCurrentComputePipeline(self) -> Optional[QMetalComputePipeline]:
    """
    Reads Qt's data member 'QMetalComputePipeline *
    QMetalCommandBuffer::currentComputePipeline'.
    """
    #  reads the data member QMetalComputePipeline *
    #      QMetalCommandBuffer::currentComputePipeline
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer22currentComputePipeline',
    )
    from . import QMetalComputePipeline
    return QMetalComputePipeline._cuteAt(address)

  @currentPipelineGeneration.GET
  def _getCurrentPipelineGeneration(self) -> int:
    """
    Reads Qt's data member 'uint
    QMetalCommandBuffer::currentPipelineGeneration'.
    """
    #  reads the data member uint
    #      QMetalCommandBuffer::currentPipelineGeneration
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer25currentPipelineGeneration',
    )

  @currentGraphicsSrb.GET
  def _getCurrentGraphicsSrb(self) -> Optional[QMetalShaderResourceBindings]:
    """
    Reads Qt's data member 'QMetalShaderResourceBindings *
    QMetalCommandBuffer::currentGraphicsSrb'.
    """
    #  reads the data member QMetalShaderResourceBindings *
    #      QMetalCommandBuffer::currentGraphicsSrb
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer18currentGraphicsSrb',
    )
    from . import QMetalShaderResourceBindings
    return QMetalShaderResourceBindings._cuteAt(address)

  @currentComputeSrb.GET
  def _getCurrentComputeSrb(self) -> Optional[QMetalShaderResourceBindings]:
    """
    Reads Qt's data member 'QMetalShaderResourceBindings *
    QMetalCommandBuffer::currentComputeSrb'.
    """
    #  reads the data member QMetalShaderResourceBindings *
    #      QMetalCommandBuffer::currentComputeSrb
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer17currentComputeSrb',
    )
    from . import QMetalShaderResourceBindings
    return QMetalShaderResourceBindings._cuteAt(address)

  @currentSrbGeneration.GET
  def _getCurrentSrbGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QMetalCommandBuffer::currentSrbGeneration'.
    """
    #  reads the data member uint QMetalCommandBuffer::currentSrbGeneration
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer20currentSrbGeneration',
    )

  @currentResSlot.GET
  def _getCurrentResSlot(self) -> int:
    """
    Reads Qt's data member 'int QMetalCommandBuffer::currentResSlot'.
    """
    #  reads the data member int QMetalCommandBuffer::currentResSlot
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer14currentResSlot',
    )

  @currentIndexBuffer.GET
  def _getCurrentIndexBuffer(self) -> Optional[QMetalBuffer]:
    """
    Reads Qt's data member 'QMetalBuffer *
    QMetalCommandBuffer::currentIndexBuffer'.
    """
    #  reads the data member QMetalBuffer *
    #      QMetalCommandBuffer::currentIndexBuffer
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer18currentIndexBuffer',
    )
    from . import QMetalBuffer
    return QMetalBuffer._cuteAt(address)

  @currentIndexOffset.GET
  def _getCurrentIndexOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QMetalCommandBuffer::currentIndexOffset'.
    """
    #  reads the data member quint32 QMetalCommandBuffer::currentIndexOffset
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer18currentIndexOffset',
    )

  @currentIndexFormat.GET
  def _getCurrentIndexFormat(self) -> QRhiCommandBuffer.IndexFormat:
    """
    Reads Qt's data member 'QRhiCommandBuffer::IndexFormat
    QMetalCommandBuffer::currentIndexFormat'.
    """
    #  reads the data member QRhiCommandBuffer::IndexFormat
    #      QMetalCommandBuffer::currentIndexFormat
    return QRhiCommandBuffer.IndexFormat(self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer18currentIndexFormat',
    ))

  @currentCullMode.GET
  def _getCurrentCullMode(self) -> int:
    """
    Reads Qt's data member 'int QMetalCommandBuffer::currentCullMode'.
    """
    #  reads the data member int QMetalCommandBuffer::currentCullMode
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer15currentCullMode',
    )

  @currentTriangleFillMode.GET
  def _getCurrentTriangleFillMode(self) -> int:
    """
    Reads Qt's data member 'int
    QMetalCommandBuffer::currentTriangleFillMode'.
    """
    #  reads the data member int QMetalCommandBuffer::currentTriangleFillMode
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer23currentTriangleFillMode',
    )

  @currentDepthClipMode.GET
  def _getCurrentDepthClipMode(self) -> int:
    """
    Reads Qt's data member 'int QMetalCommandBuffer::currentDepthClipMode'.
    """
    #  reads the data member int QMetalCommandBuffer::currentDepthClipMode
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer20currentDepthClipMode',
    )

  @currentFrontFaceWinding.GET
  def _getCurrentFrontFaceWinding(self) -> int:
    """
    Reads Qt's data member 'int
    QMetalCommandBuffer::currentFrontFaceWinding'.
    """
    #  reads the data member int QMetalCommandBuffer::currentFrontFaceWinding
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer23currentFrontFaceWinding',
    )

  @hasCustomScissorSet.GET
  def _getHasCustomScissorSet(self) -> bool:
    """
    Reads Qt's data member 'bool QMetalCommandBuffer::hasCustomScissorSet'.
    """
    #  reads the data member bool QMetalCommandBuffer::hasCustomScissorSet
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer19hasCustomScissorSet',
    )

  @currentScissor.GET
  def _getCurrentScissor(self) -> QRhiScissor:
    """
    Reads Qt's data member 'QRhiScissor QMetalCommandBuffer::currentScissor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QMetalCommandBuffer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRhiScissor QMetalCommandBuffer::currentScissor
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer14currentScissor',
    )
    from . import QRhiScissor
    return QRhiScissor._cuteInside(address, self)

  @currentViewport.GET
  def _getCurrentViewport(self) -> QRhiViewport:
    """
    Reads Qt's data member 'QRhiViewport
    QMetalCommandBuffer::currentViewport' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QMetalCommandBuffer. It keeps this object alive while it is held.
    """
    #  reads the data member QRhiViewport
    #      QMetalCommandBuffer::currentViewport
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer15currentViewport',
    )
    from . import QRhiViewport
    return QRhiViewport._cuteInside(address, self)

  @hasBlendConstantsSet.GET
  def _getHasBlendConstantsSet(self) -> bool:
    """
    Reads Qt's data member 'bool QMetalCommandBuffer::hasBlendConstantsSet'.
    """
    #  reads the data member bool QMetalCommandBuffer::hasBlendConstantsSet
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer20hasBlendConstantsSet',
    )

  @currentBlendConstants.GET
  def _getCurrentBlendConstants(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QMetalCommandBuffer::currentBlendConstants' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMetalCommandBuffer. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QMetalCommandBuffer::currentBlendConstants
    address = self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer21currentBlendConstants',
    )
    from . import QColor
    return QColor._cuteInside(address, self)

  @hasStencilRefSet.GET
  def _getHasStencilRefSet(self) -> bool:
    """
    Reads Qt's data member 'bool QMetalCommandBuffer::hasStencilRefSet'.
    """
    #  reads the data member bool QMetalCommandBuffer::hasStencilRefSet
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer16hasStencilRefSet',
    )

  @currentStencilRef.GET
  def _getCurrentStencilRef(self) -> int:
    """
    Reads Qt's data member 'quint32 QMetalCommandBuffer::currentStencilRef'.
    """
    #  reads the data member quint32 QMetalCommandBuffer::currentStencilRef
    return self.uglySide.call(
        'ritual_get_19QMetalCommandBuffer17currentStencilRef',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nativeHandlesStruct.SET
  def _setNativeHandlesStruct(
      self,
      value: QRhiMetalCommandBufferNativeHandles,
  ) -> None:
    """
    Writes Qt's data member 'QRhiMetalCommandBufferNativeHandles
    QMetalCommandBuffer::nativeHandlesStruct'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiMetalCommandBufferNativeHandles
    if not isinstance(value, QRhiMetalCommandBufferNativeHandles):
      raise TypeException(
          'nativeHandlesStruct', value, QRhiMetalCommandBufferNativeHandles)
    #  writes the data member QRhiMetalCommandBufferNativeHandles
    #      QMetalCommandBuffer::nativeHandlesStruct
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer19nativeHandlesStruct',
        self._valueOf(value),
    )

  @recordingPass.SET
  def _setRecordingPass(self, value: PassType) -> None:
    """
    Writes Qt's data member 'QMetalCommandBuffer::PassType
    QMetalCommandBuffer::recordingPass'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QMetalCommandBuffer.PassType):
      raise TypeException(
          'recordingPass', value, QMetalCommandBuffer.PassType)
    #  writes the data member PassType QMetalCommandBuffer::recordingPass
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer13recordingPass', value.value,
    )

  @currentTarget.SET
  def _setCurrentTarget(self, value: QRhiRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiRenderTarget *
    QMetalCommandBuffer::currentTarget'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRhiRenderTarget
    if not isinstance(value, (QRhiRenderTarget, NoneType)):
      raise TypeException('currentTarget', value, QRhiRenderTarget, NoneType)
    #  writes the data member QRhiRenderTarget *
    #      QMetalCommandBuffer::currentTarget
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer13currentTarget',
        self._addressOf(value),
    )

  @currentGraphicsPipeline.SET
  def _setCurrentGraphicsPipeline(
      self,
      value: QMetalGraphicsPipeline,
  ) -> None:
    """
    Writes Qt's data member 'QMetalGraphicsPipeline *
    QMetalCommandBuffer::currentGraphicsPipeline'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QMetalGraphicsPipeline
    if not isinstance(value, (QMetalGraphicsPipeline, NoneType)):
      raise TypeException(
          'currentGraphicsPipeline', value, QMetalGraphicsPipeline, NoneType)
    #  writes the data member QMetalGraphicsPipeline *
    #      QMetalCommandBuffer::currentGraphicsPipeline
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer23currentGraphicsPipeline',
        self._addressOf(value),
    )

  @currentComputePipeline.SET
  def _setCurrentComputePipeline(self, value: QMetalComputePipeline) -> None:
    """
    Writes Qt's data member 'QMetalComputePipeline *
    QMetalCommandBuffer::currentComputePipeline'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QMetalComputePipeline
    if not isinstance(value, (QMetalComputePipeline, NoneType)):
      raise TypeException(
          'currentComputePipeline', value, QMetalComputePipeline, NoneType)
    #  writes the data member QMetalComputePipeline *
    #      QMetalCommandBuffer::currentComputePipeline
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer22currentComputePipeline',
        self._addressOf(value),
    )

  @currentPipelineGeneration.SET
  def _setCurrentPipelineGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QMetalCommandBuffer::currentPipelineGeneration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentPipelineGeneration', value, int)
    #  writes the data member uint
    #      QMetalCommandBuffer::currentPipelineGeneration
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer25currentPipelineGeneration', value,
    )

  @currentGraphicsSrb.SET
  def _setCurrentGraphicsSrb(
      self,
      value: QMetalShaderResourceBindings,
  ) -> None:
    """
    Writes Qt's data member 'QMetalShaderResourceBindings *
    QMetalCommandBuffer::currentGraphicsSrb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMetalShaderResourceBindings
    if not isinstance(value, (QMetalShaderResourceBindings, NoneType)):
      raise TypeException(
          'currentGraphicsSrb', value, QMetalShaderResourceBindings, NoneType)
    #  writes the data member QMetalShaderResourceBindings *
    #      QMetalCommandBuffer::currentGraphicsSrb
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer18currentGraphicsSrb',
        self._addressOf(value),
    )

  @currentComputeSrb.SET
  def _setCurrentComputeSrb(
      self,
      value: QMetalShaderResourceBindings,
  ) -> None:
    """
    Writes Qt's data member 'QMetalShaderResourceBindings *
    QMetalCommandBuffer::currentComputeSrb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMetalShaderResourceBindings
    if not isinstance(value, (QMetalShaderResourceBindings, NoneType)):
      raise TypeException(
          'currentComputeSrb', value, QMetalShaderResourceBindings, NoneType)
    #  writes the data member QMetalShaderResourceBindings *
    #      QMetalCommandBuffer::currentComputeSrb
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer17currentComputeSrb',
        self._addressOf(value),
    )

  @currentSrbGeneration.SET
  def _setCurrentSrbGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMetalCommandBuffer::currentSrbGeneration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentSrbGeneration', value, int)
    #  writes the data member uint QMetalCommandBuffer::currentSrbGeneration
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer20currentSrbGeneration', value,
    )

  @currentResSlot.SET
  def _setCurrentResSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMetalCommandBuffer::currentResSlot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentResSlot', value, int)
    #  writes the data member int QMetalCommandBuffer::currentResSlot
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer14currentResSlot', value,
    )

  @currentIndexBuffer.SET
  def _setCurrentIndexBuffer(self, value: QMetalBuffer) -> None:
    """
    Writes Qt's data member 'QMetalBuffer *
    QMetalCommandBuffer::currentIndexBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMetalBuffer
    if not isinstance(value, (QMetalBuffer, NoneType)):
      raise TypeException(
          'currentIndexBuffer', value, QMetalBuffer, NoneType)
    #  writes the data member QMetalBuffer *
    #      QMetalCommandBuffer::currentIndexBuffer
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer18currentIndexBuffer',
        self._addressOf(value),
    )

  @currentIndexOffset.SET
  def _setCurrentIndexOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QMetalCommandBuffer::currentIndexOffset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentIndexOffset', value, int)
    #  writes the data member quint32 QMetalCommandBuffer::currentIndexOffset
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer18currentIndexOffset', value,
    )

  @currentIndexFormat.SET
  def _setCurrentIndexFormat(
      self,
      value: QRhiCommandBuffer.IndexFormat,
  ) -> None:
    """
    Writes Qt's data member 'QRhiCommandBuffer::IndexFormat
    QMetalCommandBuffer::currentIndexFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiCommandBuffer.IndexFormat):
      raise TypeException(
          'currentIndexFormat', value, QRhiCommandBuffer.IndexFormat)
    #  writes the data member QRhiCommandBuffer::IndexFormat
    #      QMetalCommandBuffer::currentIndexFormat
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer18currentIndexFormat', value.value,
    )

  @currentCullMode.SET
  def _setCurrentCullMode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMetalCommandBuffer::currentCullMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentCullMode', value, int)
    #  writes the data member int QMetalCommandBuffer::currentCullMode
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer15currentCullMode', value,
    )

  @currentTriangleFillMode.SET
  def _setCurrentTriangleFillMode(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QMetalCommandBuffer::currentTriangleFillMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentTriangleFillMode', value, int)
    #  writes the data member int
    #      QMetalCommandBuffer::currentTriangleFillMode
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer23currentTriangleFillMode', value,
    )

  @currentDepthClipMode.SET
  def _setCurrentDepthClipMode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMetalCommandBuffer::currentDepthClipMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentDepthClipMode', value, int)
    #  writes the data member int QMetalCommandBuffer::currentDepthClipMode
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer20currentDepthClipMode', value,
    )

  @currentFrontFaceWinding.SET
  def _setCurrentFrontFaceWinding(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QMetalCommandBuffer::currentFrontFaceWinding'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentFrontFaceWinding', value, int)
    #  writes the data member int
    #      QMetalCommandBuffer::currentFrontFaceWinding
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer23currentFrontFaceWinding', value,
    )

  @hasCustomScissorSet.SET
  def _setHasCustomScissorSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMetalCommandBuffer::hasCustomScissorSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasCustomScissorSet', value, bool)
    #  writes the data member bool QMetalCommandBuffer::hasCustomScissorSet
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer19hasCustomScissorSet', value,
    )

  @currentScissor.SET
  def _setCurrentScissor(self, value: QRhiScissor) -> None:
    """
    Writes Qt's data member 'QRhiScissor
    QMetalCommandBuffer::currentScissor'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRhiScissor
    if not isinstance(value, QRhiScissor):
      raise TypeException('currentScissor', value, QRhiScissor)
    #  writes the data member QRhiScissor QMetalCommandBuffer::currentScissor
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer14currentScissor',
        self._valueOf(value),
    )

  @currentViewport.SET
  def _setCurrentViewport(self, value: QRhiViewport) -> None:
    """
    Writes Qt's data member 'QRhiViewport
    QMetalCommandBuffer::currentViewport'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRhiViewport
    if not isinstance(value, QRhiViewport):
      raise TypeException('currentViewport', value, QRhiViewport)
    #  writes the data member QRhiViewport
    #      QMetalCommandBuffer::currentViewport
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer15currentViewport',
        self._valueOf(value),
    )

  @hasBlendConstantsSet.SET
  def _setHasBlendConstantsSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMetalCommandBuffer::hasBlendConstantsSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasBlendConstantsSet', value, bool)
    #  writes the data member bool QMetalCommandBuffer::hasBlendConstantsSet
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer20hasBlendConstantsSet', value,
    )

  @currentBlendConstants.SET
  def _setCurrentBlendConstants(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QMetalCommandBuffer::currentBlendConstants'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QColor
    if not isinstance(value, QColor):
      raise TypeException('currentBlendConstants', value, QColor)
    #  writes the data member QColor
    #      QMetalCommandBuffer::currentBlendConstants
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer21currentBlendConstants',
        self._valueOf(value),
    )

  @hasStencilRefSet.SET
  def _setHasStencilRefSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMetalCommandBuffer::hasStencilRefSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasStencilRefSet', value, bool)
    #  writes the data member bool QMetalCommandBuffer::hasStencilRefSet
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer16hasStencilRefSet', value,
    )

  @currentStencilRef.SET
  def _setCurrentStencilRef(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QMetalCommandBuffer::currentStencilRef'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentStencilRef', value, int)
    #  writes the data member quint32 QMetalCommandBuffer::currentStencilRef
    self.uglySide.call(
        'ritual_set_19QMetalCommandBuffer17currentStencilRef', value,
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
    Qt's 'QMetalCommandBuffer::QMetalCommandBuffer(QRhiImplementation *rhi)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QMetalCommandBuffer.__init__' has no cute function yet. Qt's "
        "'QMetalCommandBuffer::QMetalCommandBuffer(QRhiImplementation "
        "*rhi)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QMetalCommandBuffer::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qmetalcommandbuffer.html#destroy
    """
    #  void QMetalCommandBuffer::destroy()
    self.uglySide.call('ritual_ZN19QMetalCommandBuffer7destroyEv')

  @staticmethod
  def resetPerPassCachedState(*__, **_) -> Never:
    """
    Qt's 'void QMetalCommandBuffer::resetPerPassCachedState()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QMetalCommandBuffer.resetPerPassCachedState' has no cute function "
        "yet. Qt's 'void QMetalCommandBuffer::resetPerPassCachedState()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def resetPerPassState(*__, **_) -> Never:
    """
    Qt's 'void QMetalCommandBuffer::resetPerPassState()': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QMetalCommandBuffer.resetPerPassState' has no cute function yet. "
        "Qt's 'void QMetalCommandBuffer::resetPerPassState()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def resetState(*__, **_) -> Never:
    """
    Qt's 'void QMetalCommandBuffer::resetState(double lastGpuTime)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QMetalCommandBuffer.resetState' has no cute function yet. Qt's "
        "'void QMetalCommandBuffer::resetState(double lastGpuTime)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")
