"""
QRhiImplementation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QRhiImplementation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QSet
from . import QRhi, QRhiBuffer, QRhiCommandBuffer, QRhiRenderBuffer
from . import QRhiSampler, QRhiShaderResourceBinding, QRhiTexture
from . import QRhiTextureRenderTarget, QRhiVertexInputAttribute
from . import QShaderDescription

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QPoint, QSize
  from . import QColor, QMatrix4x4, QRhiAdapter, QRhiComputePipeline
  from . import QRhiDepthStencilClearValue, QRhiDriverInfo
  from . import QRhiGraphicsPipeline, QRhiNativeHandles, QRhiRenderTarget
  from . import QRhiResource, QRhiResourceUpdateBatch, QRhiScissor
  from . import QRhiShaderResourceBindings, QRhiShadingRateMap, QRhiStats
  from . import QRhiSwapChain, QRhiTextureRenderTargetDescription
  from . import QRhiViewport
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QColor = WAIT['QColor']
  QPoint = WAIT['QPoint']
  QRhiAdapter = WAIT['QRhiAdapter']
  QRhiComputePipeline = WAIT['QRhiComputePipeline']
  QRhiDepthStencilClearValue = WAIT['QRhiDepthStencilClearValue']
  QRhiGraphicsPipeline = WAIT['QRhiGraphicsPipeline']
  QRhiNativeHandles = WAIT['QRhiNativeHandles']
  QRhiRenderTarget = WAIT['QRhiRenderTarget']
  QRhiResource = WAIT['QRhiResource']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QRhiScissor = WAIT['QRhiScissor']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
  QRhiSwapChain = WAIT['QRhiSwapChain']
  QRhiTextureRenderTargetDescription = WAIT['QRhiTextureRenderTargetDescription']
  QRhiViewport = WAIT['QRhiViewport']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiImplementation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiImplementation: a plain Python object standing in
  front of one C++ QRhiImplementation.

  What exists
  -----------

  Every function of Qt's QRhiImplementation that has a ritual and that Python
  can call so far, 84 names in all: 'create', 'destroy',
  'enumerateAdaptersBeforeCreate', 'createGraphicsPipeline',
  'createComputePipeline', 'createShaderResourceBindings', 'createBuffer',
  'createRenderBuffer', 'createTexture', 'createSampler',
  'createTextureRenderTarget', 'createShadingRateMap', 'createSwapChain',
  'endFrame', 'endOffscreenFrame', 'finish', 'resourceUpdate', 'beginPass',
  'endPass', 'setGraphicsPipeline', 'setShaderResources', 'setVertexInput',
  'setViewport', 'setScissor', 'setBlendConstants', 'setStencilRef',
  'setShadingRate', 'draw', 'drawIndexed', 'drawIndirect',
  'drawIndexedIndirect', 'debugMarkBegin', 'debugMarkEnd', 'debugMarkMsg',
  'beginComputePass', 'endComputePass', 'setComputePipeline', 'dispatch',
  'nativeHandles', 'beginExternal', 'endExternal', 'lastCompletedGpuTime',
  'supportedSampleCounts', 'ubufAlignment', 'supportedShadingRates',
  'isYUpInFramebuffer', 'isYUpInNDC', 'isClipDepthZeroToOne',
  'clipSpaceCorrMatrix', 'isTextureFormatSupported', 'isFeatureSupported',
  'resourceLimit', 'driverInfo', 'statistics',
  'makeThreadLocalNativeContextCurrent', 'setQueueSubmitParams',
  'releaseCachedResources', 'isDeviceLost', 'pipelineCacheData',
  'setPipelineCacheData', 'prepareForCreate', 'isCompressedFormat',
  'compressedFormatInfo', 'textureFormatInfo', 'isStencilSupportingFormat',
  'registerResource', 'unregisterResource', 'addDeleteLater',
  'removeCleanupCallback', 'sanityCheckGraphicsPipeline',
  'sanityCheckShaderResourceBindings', 'sanityCheckResourceOwnership',
  'updateLayoutDesc', 'pipelineCacheRhiId', 'pipelineCreationStart',
  'pipelineCreationEnd', 'totalPipelineCreationTime',
  'shaderDescVariableFormatToVertexInputFormat',
  'byteSizePerVertexForVertexInputFormat', 'shaderResourceBindingData',
  'sortedBindingLessThan', 'clampedSubResourceUploadSize',
  'clampedSubResourceUploadSizeForSourceData', 'runCleanup'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QRhiImplementation that Python can read are attributes, 13 in all: 'q',
  'debugMarkers', 'currentFrameSlot', 'inFrame', 'requestedRhiAdapter',
  'implType', 'implThread', 'resUpdPoolMap', 'lastResUpdIdx', 'resources',
  'pendingDeleteResources', 'pipelineCreationTimer',
  'accumulatedPipelineCreationTime'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiImplementation::~QRhiImplementation()': the destructor: Python
    never removes a C++ QRhiImplementation.
  - Qt's 'QRhi::FrameOpResult QRhiImplementation::beginFrame(QRhiSwapChain
    *swapChain, QRhi::BeginFrameFlags flags)': names the enum
    'QRhi::BeginFrameFlag', whose class cannot be named here.
  - Qt's 'QRhi::FrameOpResult
    QRhiImplementation::beginOffscreenFrame(QRhiCommandBuffer **cb,
    QRhi::BeginFrameFlags flags)': names the enum 'QRhi::BeginFrameFlag',
    whose class cannot be named here.
  - Qt's 'void QRhiImplementation::addCleanupCallback(const
    QRhi::CleanupCallback &callback)': names 'QRhi::CleanupCallback', which
    has no cute class yet.
  - Qt's 'void QRhiImplementation::addCleanupCallback(const void *key, const
    QRhi::CleanupCallback &callback)': names 'QRhi::CleanupCallback', which
    has no cute class yet.
  - Qt's 'QRhiShaderResourceBinding::Data
    *QRhiImplementation::shaderResourceBindingData(QRhiShaderResourceBinding
    &binding)': takes in Python what 'const QRhiShaderResourceBinding::Data
    *QRhiImplementation::shaderResourceBindingData(const
    QRhiShaderResourceBinding &binding)' takes.

  What has no ritual
  ------------------

  2 of the 94 functions Qt declares: 1 leans on 'QRhiMetal; 1 leans on
  'QRHI_LOG_INFO()', which Qt's source does not mark for use from outside Qt
  and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QRhiImplementation is created at the first use, not by
    'QRhiImplementation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiImplementation.
  - Each name of Qt's QRhiImplementation that has no cute function yet,
    'addCleanupCallback', 'beginFrame', 'beginOffscreenFrame',
    'effectiveSampleCount', 'newInstance', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - A class of a program built on QRhiImplementation writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QRhiShaderResourceBinding)
  def shaderResourceBindingData(
      binding: QRhiShaderResourceBinding,
  ) -> Optional[QRhiShaderResourceBinding.Data]:
    """
    Calls Qt's 'const QRhiShaderResourceBinding::Data
    *QRhiImplementation::shaderResourceBindingData(const
    QRhiShaderResourceBinding &binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#shaderResourceBindingData

    Parameters
    ----------

    binding : QRhiShaderResourceBinding
      Passed on as a value: Qt reads the C++ QRhiShaderResourceBinding, which
      stays Python's own.

    Returns
    -------

    Optional[QRhiShaderResourceBinding.Data]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderResourceBinding::Data
    #      *QRhiImplementation::shaderResourceBindingData(const
    #      QRhiShaderResourceBinding &binding)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QRhiImplementation25shaderResourceBindingDataERK25QRhiS'
        'haderResourceBinding',
        CuteMixin._valueOf(binding),
    )
    return QRhiShaderResourceBinding.Data._cuteAt(address)

  @staticmethod
  @overload(QRhiShaderResourceBinding, QRhiShaderResourceBinding)
  def sortedBindingLessThan(
      a: QRhiShaderResourceBinding,
      b: QRhiShaderResourceBinding,
  ) -> bool:
    """
    Calls Qt's 'bool QRhiImplementation::sortedBindingLessThan(const
    QRhiShaderResourceBinding &a, const QRhiShaderResourceBinding &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#sortedBindingLessThan

    Parameters
    ----------

    a : QRhiShaderResourceBinding
      Passed on as a value: Qt reads the C++ QRhiShaderResourceBinding, which
      stays Python's own.

    b : QRhiShaderResourceBinding
      Passed on as a value: Qt reads the C++ QRhiShaderResourceBinding, which
      stays Python's own.
    """
    #  bool QRhiImplementation::sortedBindingLessThan(const
    #      QRhiShaderResourceBinding &a, const QRhiShaderResourceBinding &b)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QRhiImplementation21sortedBindingLessThanERK25QRhiShade'
        'rResourceBindingS2_',
        CuteMixin._valueOf(a), CuteMixin._valueOf(b),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiImplementation'

  #  A C++ QRhiImplementation Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiImplementation'

  #  The functions Qt calls itself that QRhiImplementation is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'beginOffscreenFrame': (
          'QRhi::FrameOpResult '
          'QRhiImplementation::beginOffscreenFrame(QRhiCommandBuffer **, '
          'QRhi::BeginFrameFlags)',
      ),
  }

  #  The functions Qt calls itself that QRhiImplementation is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'create': (
          ('_ZN18QRhiImplementation6createE6QFlagsIN4QRhi4FlagEE',
           ('bool', 'number', ''),
           (
               ('int', 'flags', 'QtGui:QRhi.Flag'),
           )),
      ),
      'destroy': (
          ('_ZN18QRhiImplementation7destroyEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'enumerateAdaptersBeforeCreate': (
          ('_ZNK18QRhiImplementation29enumerateAdaptersBeforeCreateEP17QRhi'
           'NativeHandles',
           ('address', 'list', 'QList|QtGui:QRhiAdapter'),
           (
               ('address', 'address', 'QtGui:QRhiNativeHandles'),
           )),
      ),
      'createGraphicsPipeline': (
          ('_ZN18QRhiImplementation22createGraphicsPipelineEv',
           ('address', 'address', 'QtGui:QRhiGraphicsPipeline'),
           ()),
      ),
      'createComputePipeline': (
          ('_ZN18QRhiImplementation21createComputePipelineEv',
           ('address', 'address', 'QtGui:QRhiComputePipeline'),
           ()),
      ),
      'createShaderResourceBindings': (
          ('_ZN18QRhiImplementation28createShaderResourceBindingsEv',
           ('address', 'address', 'QtGui:QRhiShaderResourceBindings'),
           ()),
      ),
      'createBuffer': (
          ('_ZN18QRhiImplementation12createBufferEN10QRhiBuffer4TypeE6QFlag'
           'sINS0_9UsageFlagEEj',
           ('address', 'address', 'QtGui:QRhiBuffer'),
           (
               ('int', 'enum', 'QtGui:QRhiBuffer.Type'),
               ('int', 'flags', 'QtGui:QRhiBuffer.UsageFlag'),
               ('unsigned int', 'number', ''),
           )),
      ),
      'createRenderBuffer': (
          ('_ZN18QRhiImplementation18createRenderBufferEN16QRhiRenderBuffer'
           '4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE',
           ('address', 'address', 'QtGui:QRhiRenderBuffer'),
           (
               ('int', 'enum', 'QtGui:QRhiRenderBuffer.Type'),
               ('address', 'value', 'QtCore:QSize'),
               ('int', 'number', ''),
               ('int', 'flags', 'QtGui:QRhiRenderBuffer.Flag'),
               ('int', 'enum', 'QtGui:QRhiTexture.Format'),
           )),
      ),
      'createTexture': (
          ('_ZN18QRhiImplementation13createTextureEN11QRhiTexture6FormatERK'
           '5QSizeiii6QFlagsINS0_4FlagEE',
           ('address', 'address', 'QtGui:QRhiTexture'),
           (
               ('int', 'enum', 'QtGui:QRhiTexture.Format'),
               ('address', 'value', 'QtCore:QSize'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'flags', 'QtGui:QRhiTexture.Flag'),
           )),
      ),
      'createSampler': (
          ('_ZN18QRhiImplementation13createSamplerEN11QRhiSampler6FilterES1'
           '_S1_NS0_11AddressModeES2_S2_',
           ('address', 'address', 'QtGui:QRhiSampler'),
           (
               ('int', 'enum', 'QtGui:QRhiSampler.Filter'),
               ('int', 'enum', 'QtGui:QRhiSampler.Filter'),
               ('int', 'enum', 'QtGui:QRhiSampler.Filter'),
               ('int', 'enum', 'QtGui:QRhiSampler.AddressMode'),
               ('int', 'enum', 'QtGui:QRhiSampler.AddressMode'),
               ('int', 'enum', 'QtGui:QRhiSampler.AddressMode'),
           )),
      ),
      'createTextureRenderTarget': (
          ('_ZN18QRhiImplementation25createTextureRenderTargetERK34QRhiText'
           'ureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4Fl'
           'agEE',
           ('address', 'address', 'QtGui:QRhiTextureRenderTarget'),
           (
               ('address', 'value',
                'QtGui:QRhiTextureRenderTargetDescription'),
               ('int', 'flags', 'QtGui:QRhiTextureRenderTarget.Flag'),
           )),
      ),
      'createShadingRateMap': (
          ('_ZN18QRhiImplementation20createShadingRateMapEv',
           ('address', 'address', 'QtGui:QRhiShadingRateMap'),
           ()),
      ),
      'createSwapChain': (
          ('_ZN18QRhiImplementation15createSwapChainEv',
           ('address', 'address', 'QtGui:QRhiSwapChain'),
           ()),
      ),
      'beginFrame': (
          ('_ZN18QRhiImplementation10beginFrameEP13QRhiSwapChain6QFlagsIN4Q'
           'Rhi14BeginFrameFlagEE',
           ('int', 'enum', 'QtGui:QRhi.FrameOpResult'),
           (
               ('address', 'address', 'QtGui:QRhiSwapChain'),
               ('int', 'flags', 'QtGui:QRhi.BeginFrameFlag'),
           )),
      ),
      'endFrame': (
          ('_ZN18QRhiImplementation8endFrameEP13QRhiSwapChain6QFlagsIN4QRhi'
           '12EndFrameFlagEE',
           ('int', 'enum', 'QtGui:QRhi.FrameOpResult'),
           (
               ('address', 'address', 'QtGui:QRhiSwapChain'),
               ('int', 'flags', 'QtGui:QRhi.EndFrameFlag'),
           )),
      ),
      'endOffscreenFrame': (
          ('_ZN18QRhiImplementation17endOffscreenFrameE6QFlagsIN4QRhi12EndF'
           'rameFlagEE',
           ('int', 'enum', 'QtGui:QRhi.FrameOpResult'),
           (
               ('int', 'flags', 'QtGui:QRhi.EndFrameFlag'),
           )),
      ),
      'finish': (
          ('_ZN18QRhiImplementation6finishEv',
           ('int', 'enum', 'QtGui:QRhi.FrameOpResult'),
           ()),
      ),
      'resourceUpdate': (
          ('_ZN18QRhiImplementation14resourceUpdateEP17QRhiCommandBufferP23'
           'QRhiResourceUpdateBatch',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiResourceUpdateBatch'),
           )),
      ),
      'beginPass': (
          ('_ZN18QRhiImplementation9beginPassEP17QRhiCommandBufferP16QRhiRe'
           'nderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourc'
           'eUpdateBatch6QFlagsINS0_13BeginPassFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiRenderTarget'),
               ('address', 'value', 'QtGui:QColor'),
               ('address', 'value', 'QtGui:QRhiDepthStencilClearValue'),
               ('address', 'address', 'QtGui:QRhiResourceUpdateBatch'),
               ('int', 'flags', 'QtGui:QRhiCommandBuffer.BeginPassFlag'),
           )),
      ),
      'endPass': (
          ('_ZN18QRhiImplementation7endPassEP17QRhiCommandBufferP23QRhiReso'
           'urceUpdateBatch',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiResourceUpdateBatch'),
           )),
      ),
      'setGraphicsPipeline': (
          ('_ZN18QRhiImplementation19setGraphicsPipelineEP17QRhiCommandBuff'
           'erP20QRhiGraphicsPipeline',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiGraphicsPipeline'),
           )),
      ),
      'setShaderResources': (
          ('_ZN18QRhiImplementation18setShaderResourcesEP17QRhiCommandBuffe'
           'rP26QRhiShaderResourceBindingsiPKSt4pairIijE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiShaderResourceBindings'),
               ('int', 'number', ''),
               ('address', 'memory', ''),
           )),
      ),
      'setVertexInput': (
          ('_ZN18QRhiImplementation14setVertexInputEP17QRhiCommandBufferiiP'
           'KSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'memory', ''),
               ('address', 'address', 'QtGui:QRhiBuffer'),
               ('unsigned int', 'number', ''),
               ('int', 'enum', 'QtGui:QRhiCommandBuffer.IndexFormat'),
           )),
      ),
      'setViewport': (
          ('_ZN18QRhiImplementation11setViewportEP17QRhiCommandBufferRK12QR'
           'hiViewport',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'value', 'QtGui:QRhiViewport'),
           )),
      ),
      'setScissor': (
          ('_ZN18QRhiImplementation10setScissorEP17QRhiCommandBufferRK11QRh'
           'iScissor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'value', 'QtGui:QRhiScissor'),
           )),
      ),
      'setBlendConstants': (
          ('_ZN18QRhiImplementation17setBlendConstantsEP17QRhiCommandBuffer'
           'RK6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'setStencilRef': (
          ('_ZN18QRhiImplementation13setStencilRefEP17QRhiCommandBufferj',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('unsigned int', 'number', ''),
           )),
      ),
      'setShadingRate': (
          ('_ZN18QRhiImplementation14setShadingRateEP17QRhiCommandBufferRK5'
           'QSize',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'value', 'QtCore:QSize'),
           )),
      ),
      'draw': (
          ('_ZN18QRhiImplementation4drawEP17QRhiCommandBufferjjjj',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('unsigned int', 'number', ''),
               ('unsigned int', 'number', ''),
               ('unsigned int', 'number', ''),
               ('unsigned int', 'number', ''),
           )),
      ),
      'drawIndexed': (
          ('_ZN18QRhiImplementation11drawIndexedEP17QRhiCommandBufferjjjij',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('unsigned int', 'number', ''),
               ('unsigned int', 'number', ''),
               ('unsigned int', 'number', ''),
               ('int', 'number', ''),
               ('unsigned int', 'number', ''),
           )),
      ),
      'drawIndirect': (
          ('_ZN18QRhiImplementation12drawIndirectEP17QRhiCommandBufferP10QR'
           'hiBufferjjj',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiBuffer'),
               ('unsigned int', 'number', ''),
               ('unsigned int', 'number', ''),
               ('unsigned int', 'number', ''),
           )),
      ),
      'drawIndexedIndirect': (
          ('_ZN18QRhiImplementation19drawIndexedIndirectEP17QRhiCommandBuff'
           'erP10QRhiBufferjjj',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiBuffer'),
               ('unsigned int', 'number', ''),
               ('unsigned int', 'number', ''),
               ('unsigned int', 'number', ''),
           )),
      ),
      'debugMarkBegin': (
          ('_ZN18QRhiImplementation14debugMarkBeginEP17QRhiCommandBufferRK1'
           '0QByteArray',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'debugMarkEnd': (
          ('_ZN18QRhiImplementation12debugMarkEndEP17QRhiCommandBuffer',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
           )),
      ),
      'debugMarkMsg': (
          ('_ZN18QRhiImplementation12debugMarkMsgEP17QRhiCommandBufferRK10Q'
           'ByteArray',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'beginComputePass': (
          ('_ZN18QRhiImplementation16beginComputePassEP17QRhiCommandBufferP'
           '23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiResourceUpdateBatch'),
               ('int', 'flags', 'QtGui:QRhiCommandBuffer.BeginPassFlag'),
           )),
      ),
      'endComputePass': (
          ('_ZN18QRhiImplementation14endComputePassEP17QRhiCommandBufferP23'
           'QRhiResourceUpdateBatch',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiResourceUpdateBatch'),
           )),
      ),
      'setComputePipeline': (
          ('_ZN18QRhiImplementation18setComputePipelineEP17QRhiCommandBuffe'
           'rP19QRhiComputePipeline',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'address', 'QtGui:QRhiComputePipeline'),
           )),
      ),
      'dispatch': (
          ('_ZN18QRhiImplementation8dispatchEP17QRhiCommandBufferiii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'nativeHandles': (
          ('_ZN18QRhiImplementation13nativeHandlesEP17QRhiCommandBuffer',
           ('address', 'address', 'QtGui:QRhiNativeHandles'),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
           )),
          ('_ZN18QRhiImplementation13nativeHandlesEv',
           ('address', 'address', 'QtGui:QRhiNativeHandles'),
           ()),
      ),
      'beginExternal': (
          ('_ZN18QRhiImplementation13beginExternalEP17QRhiCommandBuffer',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
           )),
      ),
      'endExternal': (
          ('_ZN18QRhiImplementation11endExternalEP17QRhiCommandBuffer',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
           )),
      ),
      'lastCompletedGpuTime': (
          ('_ZN18QRhiImplementation20lastCompletedGpuTimeEP17QRhiCommandBuf'
           'fer',
           ('double', 'number', ''),
           (
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
           )),
      ),
      'supportedSampleCounts': (
          ('_ZNK18QRhiImplementation21supportedSampleCountsEv',
           ('address', 'list', 'QList|number:int'),
           ()),
      ),
      'ubufAlignment': (
          ('_ZNK18QRhiImplementation13ubufAlignmentEv',
           ('int', 'number', ''),
           ()),
      ),
      'supportedShadingRates': (
          ('_ZNK18QRhiImplementation21supportedShadingRatesEi',
           ('address', 'list', 'QList|QtCore:QSize'),
           (
               ('int', 'number', ''),
           )),
      ),
      'isYUpInFramebuffer': (
          ('_ZNK18QRhiImplementation18isYUpInFramebufferEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isYUpInNDC': (
          ('_ZNK18QRhiImplementation10isYUpInNDCEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isClipDepthZeroToOne': (
          ('_ZNK18QRhiImplementation20isClipDepthZeroToOneEv',
           ('bool', 'number', ''),
           ()),
      ),
      'clipSpaceCorrMatrix': (
          ('_ZNK18QRhiImplementation19clipSpaceCorrMatrixEv',
           ('address', 'value', 'QtGui:QMatrix4x4'),
           ()),
      ),
      'isTextureFormatSupported': (
          ('_ZNK18QRhiImplementation24isTextureFormatSupportedEN11QRhiTextu'
           're6FormatE6QFlagsINS0_4FlagEE',
           ('bool', 'number', ''),
           (
               ('int', 'enum', 'QtGui:QRhiTexture.Format'),
               ('int', 'flags', 'QtGui:QRhiTexture.Flag'),
           )),
      ),
      'isFeatureSupported': (
          ('_ZNK18QRhiImplementation18isFeatureSupportedEN4QRhi7FeatureE',
           ('bool', 'number', ''),
           (
               ('int', 'enum', 'QtGui:QRhi.Feature'),
           )),
      ),
      'resourceLimit': (
          ('_ZNK18QRhiImplementation13resourceLimitEN4QRhi13ResourceLimitE',
           ('int', 'number', ''),
           (
               ('int', 'enum', 'QtGui:QRhi.ResourceLimit'),
           )),
      ),
      'driverInfo': (
          ('_ZNK18QRhiImplementation10driverInfoEv',
           ('address', 'value', 'QtGui:QRhiDriverInfo'),
           ()),
      ),
      'statistics': (
          ('_ZN18QRhiImplementation10statisticsEv',
           ('address', 'value', 'QtGui:QRhiStats'),
           ()),
      ),
      'makeThreadLocalNativeContextCurrent': (
          ('_ZN18QRhiImplementation35makeThreadLocalNativeContextCurrentEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setQueueSubmitParams': (
          ('_ZN18QRhiImplementation20setQueueSubmitParamsEP17QRhiNativeHand'
           'les',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhiNativeHandles'),
           )),
      ),
      'releaseCachedResources': (
          ('_ZN18QRhiImplementation22releaseCachedResourcesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'isDeviceLost': (
          ('_ZNK18QRhiImplementation12isDeviceLostEv',
           ('bool', 'number', ''),
           ()),
      ),
      'pipelineCacheData': (
          ('_ZN18QRhiImplementation17pipelineCacheDataEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
      'setPipelineCacheData': (
          ('_ZN18QRhiImplementation20setPipelineCacheDataERK10QByteArray',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiImplementation, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q = Field()
  debugMarkers = Field()
  currentFrameSlot = Field()
  inFrame = Field()
  requestedRhiAdapter = Field()
  implType = Field()
  implThread = Field()
  resUpdPoolMap = Field()
  lastResUpdIdx = Field()
  resources = Field()
  pendingDeleteResources = Field()
  pipelineCreationTimer = Field()
  accumulatedPipelineCreationTime = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.GET
  def _getQ(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QRhiImplementation::q'.
    """
    #  reads the data member QRhi * QRhiImplementation::q
    address = self.uglySide.call('ritual_get_18QRhiImplementation1q')
    return QRhi._cuteAt(address)

  @debugMarkers.GET
  def _getDebugMarkers(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiImplementation::debugMarkers'.
    """
    #  reads the data member bool QRhiImplementation::debugMarkers
    return self.uglySide.call(
        'ritual_get_18QRhiImplementation12debugMarkers',
    )

  @currentFrameSlot.GET
  def _getCurrentFrameSlot(self) -> int:
    """
    Reads Qt's data member 'int QRhiImplementation::currentFrameSlot'.
    """
    #  reads the data member int QRhiImplementation::currentFrameSlot
    return self.uglySide.call(
        'ritual_get_18QRhiImplementation16currentFrameSlot',
    )

  @inFrame.GET
  def _getInFrame(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiImplementation::inFrame'.
    """
    #  reads the data member bool QRhiImplementation::inFrame
    return self.uglySide.call('ritual_get_18QRhiImplementation7inFrame')

  @requestedRhiAdapter.GET
  def _getRequestedRhiAdapter(self) -> Optional[QRhiAdapter]:
    """
    Reads Qt's data member 'QRhiAdapter *
    QRhiImplementation::requestedRhiAdapter'.
    """
    #  reads the data member QRhiAdapter *
    #      QRhiImplementation::requestedRhiAdapter
    address = self.uglySide.call(
        'ritual_get_18QRhiImplementation19requestedRhiAdapter',
    )
    from . import QRhiAdapter
    return QRhiAdapter._cuteAt(address)

  @implType.GET
  def _getImplType(self) -> QRhi.Implementation:
    """
    Reads Qt's data member 'QRhi::Implementation
    QRhiImplementation::implType'.
    """
    #  reads the data member QRhi::Implementation
    #      QRhiImplementation::implType
    return QRhi.Implementation(self.uglySide.call(
        'ritual_get_18QRhiImplementation8implType',
    ))

  @implThread.GET
  def _getImplThread(self) -> Optional[QThread]:
    """
    Reads Qt's data member 'QThread * QRhiImplementation::implThread'.
    """
    #  reads the data member QThread * QRhiImplementation::implThread
    address = self.uglySide.call(
        'ritual_get_18QRhiImplementation10implThread',
    )
    from ..QtCore import QThread
    return QThread._cuteAt(address)

  @resUpdPoolMap.GET
  def _getResUpdPoolMap(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiImplementation::resUpdPoolMap'.
    """
    #  reads the data member quint64 QRhiImplementation::resUpdPoolMap
    return self.uglySide.call(
        'ritual_get_18QRhiImplementation13resUpdPoolMap',
    )

  @lastResUpdIdx.GET
  def _getLastResUpdIdx(self) -> int:
    """
    Reads Qt's data member 'int QRhiImplementation::lastResUpdIdx'.
    """
    #  reads the data member int QRhiImplementation::lastResUpdIdx
    return self.uglySide.call(
        'ritual_get_18QRhiImplementation13lastResUpdIdx',
    )

  @resources.GET
  def _getResources(self) -> QHash[QRhiResource, 'bool']:
    """
    Reads Qt's data member 'QHash<QRhiResource *, bool>
    QRhiImplementation::resources' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QRhiImplementation. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QRhiResource *, bool>
    #      QRhiImplementation::resources
    address = self.uglySide.call('ritual_get_18QRhiImplementation9resources')
    from . import QRhiResource
    return QHash[QRhiResource, 'bool']._cuteInside(address, self)

  @pendingDeleteResources.GET
  def _getPendingDeleteResources(self) -> QSet[QRhiResource]:
    """
    Reads Qt's data member 'QSet<QRhiResource *>
    QRhiImplementation::pendingDeleteResources' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRhiImplementation. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QRhiResource *>
    #      QRhiImplementation::pendingDeleteResources
    address = self.uglySide.call(
        'ritual_get_18QRhiImplementation22pendingDeleteResources',
    )
    from . import QRhiResource
    return QSet[QRhiResource]._cuteInside(address, self)

  @pipelineCreationTimer.GET
  def _getPipelineCreationTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QRhiImplementation::pipelineCreationTimer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRhiImplementation. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QRhiImplementation::pipelineCreationTimer
    address = self.uglySide.call(
        'ritual_get_18QRhiImplementation21pipelineCreationTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @accumulatedPipelineCreationTime.GET
  def _getAccumulatedPipelineCreationTime(self) -> int:
    """
    Reads Qt's data member 'qint64
    QRhiImplementation::accumulatedPipelineCreationTime'.
    """
    #  reads the data member qint64
    #      QRhiImplementation::accumulatedPipelineCreationTime
    return self.uglySide.call(
        'ritual_get_18QRhiImplementation31accumulatedPipelineCreationTime',
    )

  @overload(QRhiNativeHandles)
  @overload(NoneType)
  def enumerateAdaptersBeforeCreate(
      self,
      nativeHandles: Optional[QRhiNativeHandles],
  ) -> QList[QRhiAdapter]:
    """
    Calls Qt's 'QRhi::AdapterList
    QRhiImplementation::enumerateAdaptersBeforeCreate(QRhiNativeHandles
    *nativeHandles) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html

    Parameters
    ----------

    nativeHandles : Optional[QRhiNativeHandles]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QRhiAdapter]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QRhi::AdapterList QRhiImplementation::enumerateAdaptersBeforeCreate(
    #      QRhiNativeHandles *nativeHandles) const
    ritual = (
        'ritual_ZNK18QRhiImplementation29enumerateAdaptersBeforeCreateEP17Q'
        'RhiNativeHandles')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QRhiImplementation29enumerateAdaptersBeforeCreat'
          'eEP17QRhiNativeHandles')
    address = self.uglySide.call(ritual, self._addressOf(nativeHandles))
    from . import QRhiAdapter
    return QList[QRhiAdapter]._cuteOwning(address)

  @abstract
  def supportedSampleCounts(self) -> QList[int]:
    """
    Qt's 'QList<int> QRhiImplementation::supportedSampleCounts() const', an
    abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#supportedSampleCounts

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def ubufAlignment(self) -> int:
    """
    Qt's 'int QRhiImplementation::ubufAlignment() const', an abstract method:
    a class built on QRhiImplementation writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#ubufAlignment
    """

  @overload(int)
  @abstract
  def supportedShadingRates(self, sampleCount: int) -> QList[QSize]:
    """
    Qt's 'QList<QSize> QRhiImplementation::supportedShadingRates(int
    sampleCount) const', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#supportedShadingRates

    Parameters
    ----------

    sampleCount : int
      Passed on as it is.

    Returns
    -------

    QList[QSize]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def isYUpInFramebuffer(self) -> bool:
    """
    Qt's 'bool QRhiImplementation::isYUpInFramebuffer() const', an abstract
    method: a class built on QRhiImplementation writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#isYUpInFramebuffer
    """

  @abstract
  def isYUpInNDC(self) -> bool:
    """
    Qt's 'bool QRhiImplementation::isYUpInNDC() const', an abstract method: a
    class built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#isYUpInNDC
    """

  @abstract
  def isClipDepthZeroToOne(self) -> bool:
    """
    Qt's 'bool QRhiImplementation::isClipDepthZeroToOne() const', an abstract
    method: a class built on QRhiImplementation writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#isClipDepthZeroToOne
    """

  @abstract
  def clipSpaceCorrMatrix(self) -> QMatrix4x4:
    """
    Qt's 'QMatrix4x4 QRhiImplementation::clipSpaceCorrMatrix() const', an
    abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#clipSpaceCorrMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """

  @overload(QRhiTexture.Format, QRhiTexture.Flags)
  @abstract
  def isTextureFormatSupported(
      self,
      format: QRhiTexture.Format,
      flags: QRhiTexture.Flags,
  ) -> bool:
    """
    Qt's 'bool
    QRhiImplementation::isTextureFormatSupported(QRhiTexture::Format format,
    QRhiTexture::Flags flags) const', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#isTextureFormatSupported

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.

    flags : QRhiTexture.Flags
      Passed on as its number.
    """

  @overload(QRhi.Feature)
  @abstract
  def isFeatureSupported(self, feature: QRhi.Feature) -> bool:
    """
    Qt's 'bool QRhiImplementation::isFeatureSupported(QRhi::Feature feature)
    const', an abstract method: a class built on QRhiImplementation writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#isFeatureSupported

    Parameters
    ----------

    feature : QRhi.Feature
      Passed on as its number.
    """

  @overload(QRhi.ResourceLimit)
  @abstract
  def resourceLimit(self, limit: QRhi.ResourceLimit) -> int:
    """
    Qt's 'int QRhiImplementation::resourceLimit(QRhi::ResourceLimit limit)
    const', an abstract method: a class built on QRhiImplementation writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#resourceLimit

    Parameters
    ----------

    limit : QRhi.ResourceLimit
      Passed on as its number.
    """

  @abstract
  def driverInfo(self) -> QRhiDriverInfo:
    """
    Qt's 'QRhiDriverInfo QRhiImplementation::driverInfo() const', an abstract
    method: a class built on QRhiImplementation writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#driverInfo

    Returns
    -------

    QRhiDriverInfo
      A new cute QRhiDriverInfo around the copy Qt gave back. Python owns it.
    """

  @abstract
  def isDeviceLost(self) -> bool:
    """
    Qt's 'bool QRhiImplementation::isDeviceLost() const', an abstract method:
    a class built on QRhiImplementation writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#isDeviceLost
    """

  @overload(QRhiTexture.Format)
  def isCompressedFormat(self, format: QRhiTexture.Format) -> bool:
    """
    Calls Qt's 'bool
    QRhiImplementation::isCompressedFormat(QRhiTexture::Format format)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#isCompressedFormat

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.
    """
    #  bool QRhiImplementation::isCompressedFormat(QRhiTexture::Format
    #      format) const
    return self.uglySide.call(
        'ritual_ZNK18QRhiImplementation18isCompressedFormatEN11QRhiTexture6'
        'FormatE',
        format.value,
    )

  @overload(QRhiTexture.Format, QSize, QSize)
  @overload(QRhiTexture.Format, QSize, NoneType)
  def compressedFormatInfo(
      self,
      format: QRhiTexture.Format,
      size: QSize,
      blockDim: Optional[QSize],
  ) -> Tuple[bool, int, int]:
    """
    Calls Qt's 'bool
    QRhiImplementation::compressedFormatInfo(QRhiTexture::Format format,
    const QSize &size, quint32 *bpl, quint32 *byteSize, QSize *blockDim)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#compressedFormatInfo

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    blockDim : Optional[QSize]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int, int]
      What Qt gave back. Then what Qt left in 'bpl' and 'byteSize'.
    """
    #  bool QRhiImplementation::compressedFormatInfo(QRhiTexture::Format
    #      format, const QSize &size, quint32 *bpl, quint32 *byteSize, QSize
    #      *blockDim) const
    bpl = ctypes.c_uint()
    byteSize = ctypes.c_uint()
    given = self.uglySide.call(
        'ritual_ZNK18QRhiImplementation20compressedFormatInfoEN11QRhiTextur'
        'e6FormatERK5QSizePjS5_PS2_',
        format.value, self._valueOf(size), ctypes.addressof(bpl),
        ctypes.addressof(byteSize), self._addressOf(blockDim),
    )
    return given, bpl.value, byteSize.value

  @overload(QRhiTexture.Format, QSize)
  def textureFormatInfo(
      self,
      format: QRhiTexture.Format,
      size: QSize,
  ) -> Tuple[bool, int, int, int]:
    """
    Calls Qt's 'bool
    QRhiImplementation::textureFormatInfo(QRhiTexture::Format format, const
    QSize &size, quint32 *bpl, quint32 *byteSize, quint32 *bytesPerPixel)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#textureFormatInfo

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    Tuple[bool, int, int, int]
      What Qt gave back. Then what Qt left in 'bpl', 'byteSize' and
      'bytesPerPixel'.
    """
    #  bool QRhiImplementation::textureFormatInfo(QRhiTexture::Format format,
    #      const QSize &size, quint32 *bpl, quint32 *byteSize, quint32
    #      *bytesPerPixel) const
    bpl = ctypes.c_uint()
    byteSize = ctypes.c_uint()
    bytesPerPixel = ctypes.c_uint()
    given = self.uglySide.call(
        'ritual_ZNK18QRhiImplementation17textureFormatInfoEN11QRhiTexture6F'
        'ormatERK5QSizePjS5_S5_',
        format.value, self._valueOf(size), ctypes.addressof(bpl),
        ctypes.addressof(byteSize), ctypes.addressof(bytesPerPixel),
    )
    return given, bpl.value, byteSize.value, bytesPerPixel.value

  @overload(QRhiTexture.Format)
  def isStencilSupportingFormat(self, format: QRhiTexture.Format) -> bool:
    """
    Calls Qt's 'bool
    QRhiImplementation::isStencilSupportingFormat(QRhiTexture::Format format)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#isStencilSupportingFormat

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.
    """
    #  bool QRhiImplementation::isStencilSupportingFormat(QRhiTexture::Format
    #      format) const
    return self.uglySide.call(
        'ritual_ZNK18QRhiImplementation25isStencilSupportingFormatEN11QRhiT'
        'exture6FormatE',
        format.value,
    )

  def pipelineCacheRhiId(self) -> int:
    """
    Calls Qt's 'quint32 QRhiImplementation::pipelineCacheRhiId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#pipelineCacheRhiId
    """
    #  quint32 QRhiImplementation::pipelineCacheRhiId() const
    return self.uglySide.call(
        'ritual_ZNK18QRhiImplementation18pipelineCacheRhiIdEv',
    )

  def totalPipelineCreationTime(self) -> int:
    """
    Calls Qt's 'qint64 QRhiImplementation::totalPipelineCreationTime()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#totalPipelineCreationTime
    """
    #  qint64 QRhiImplementation::totalPipelineCreationTime() const
    return self.uglySide.call(
        'ritual_ZNK18QRhiImplementation25totalPipelineCreationTimeEv',
    )

  @overload(QShaderDescription.VariableType)
  def shaderDescVariableFormatToVertexInputFormat(
      self,
      type: QShaderDescription.VariableType,
  ) -> QRhiVertexInputAttribute.Format:
    """
    Calls Qt's 'QRhiVertexInputAttribute::Format
    QRhiImplementation::shaderDescVariableFormatToVertexInputFormat(
    QShaderDescription::VariableType type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html

    Parameters
    ----------

    type : QShaderDescription.VariableType
      Passed on as its number.

    Returns
    -------

    QRhiVertexInputAttribute.Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiVertexInputAttribute.Format(number)' gives.
    """
    #  QRhiVertexInputAttribute::Format
    #      QRhiImplementation::shaderDescVariableFormatToVertexInputFormat(
    #      QShaderDescription::VariableType type) const
    return QRhiVertexInputAttribute.Format(self.uglySide.call(
        'ritual_ZNK18QRhiImplementation43shaderDescVariableFormatToVertexIn'
        'putFormatEN18QShaderDescription12VariableTypeE',
        type.value,
    ))

  @overload(QRhiVertexInputAttribute.Format)
  def byteSizePerVertexForVertexInputFormat(
      self,
      format: QRhiVertexInputAttribute.Format,
  ) -> int:
    """
    Calls Qt's 'quint32
    QRhiImplementation::byteSizePerVertexForVertexInputFormat(
    QRhiVertexInputAttribute::Format format) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html

    Parameters
    ----------

    format : QRhiVertexInputAttribute.Format
      Passed on as its number.
    """
    #  quint32 QRhiImplementation::byteSizePerVertexForVertexInputFormat(
    #      QRhiVertexInputAttribute::Format format) const
    return self.uglySide.call(
        'ritual_ZNK18QRhiImplementation37byteSizePerVertexForVertexInputFor'
        'matEN24QRhiVertexInputAttribute6FormatE',
        format.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.SET
  def _setQ(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QRhiImplementation::q'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('q', value, QRhi, NoneType)
    #  writes the data member QRhi * QRhiImplementation::q
    self.uglySide.call(
        'ritual_set_18QRhiImplementation1q', self._addressOf(value),
    )

  @debugMarkers.SET
  def _setDebugMarkers(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiImplementation::debugMarkers'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('debugMarkers', value, bool)
    #  writes the data member bool QRhiImplementation::debugMarkers
    self.uglySide.call(
        'ritual_set_18QRhiImplementation12debugMarkers', value,
    )

  @currentFrameSlot.SET
  def _setCurrentFrameSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiImplementation::currentFrameSlot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentFrameSlot', value, int)
    #  writes the data member int QRhiImplementation::currentFrameSlot
    self.uglySide.call(
        'ritual_set_18QRhiImplementation16currentFrameSlot', value,
    )

  @inFrame.SET
  def _setInFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiImplementation::inFrame'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inFrame', value, bool)
    #  writes the data member bool QRhiImplementation::inFrame
    self.uglySide.call('ritual_set_18QRhiImplementation7inFrame', value)

  @requestedRhiAdapter.SET
  def _setRequestedRhiAdapter(self, value: QRhiAdapter) -> None:
    """
    Writes Qt's data member 'QRhiAdapter *
    QRhiImplementation::requestedRhiAdapter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiAdapter
    if not isinstance(value, (QRhiAdapter, NoneType)):
      raise TypeException(
          'requestedRhiAdapter', value, QRhiAdapter, NoneType)
    #  writes the data member QRhiAdapter *
    #      QRhiImplementation::requestedRhiAdapter
    self.uglySide.call(
        'ritual_set_18QRhiImplementation19requestedRhiAdapter',
        self._addressOf(value),
    )

  @implType.SET
  def _setImplType(self, value: QRhi.Implementation) -> None:
    """
    Writes Qt's data member 'QRhi::Implementation
    QRhiImplementation::implType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhi.Implementation):
      raise TypeException('implType', value, QRhi.Implementation)
    #  writes the data member QRhi::Implementation
    #      QRhiImplementation::implType
    self.uglySide.call(
        'ritual_set_18QRhiImplementation8implType', value.value,
    )

  @implThread.SET
  def _setImplThread(self, value: QThread) -> None:
    """
    Writes Qt's data member 'QThread * QRhiImplementation::implThread'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QThread
    if not isinstance(value, (QThread, NoneType)):
      raise TypeException('implThread', value, QThread, NoneType)
    #  writes the data member QThread * QRhiImplementation::implThread
    self.uglySide.call(
        'ritual_set_18QRhiImplementation10implThread',
        self._addressOf(value),
    )

  @resUpdPoolMap.SET
  def _setResUpdPoolMap(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiImplementation::resUpdPoolMap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resUpdPoolMap', value, int)
    #  writes the data member quint64 QRhiImplementation::resUpdPoolMap
    self.uglySide.call(
        'ritual_set_18QRhiImplementation13resUpdPoolMap', value,
    )

  @lastResUpdIdx.SET
  def _setLastResUpdIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiImplementation::lastResUpdIdx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastResUpdIdx', value, int)
    #  writes the data member int QRhiImplementation::lastResUpdIdx
    self.uglySide.call(
        'ritual_set_18QRhiImplementation13lastResUpdIdx', value,
    )

  @resources.SET
  def _setResources(self, value: QHash[QRhiResource, 'bool']) -> None:
    """
    Writes Qt's data member 'QHash<QRhiResource *, bool>
    QRhiImplementation::resources'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QRhiResource
    if isinstance(value, (list, tuple)):
      value = QHash[QRhiResource, 'bool'](value)
    if not isinstance(value, QHash[QRhiResource, 'bool']):
      raise TypeException('resources', value, QHash[QRhiResource, 'bool'])
    #  writes the data member QHash<QRhiResource *, bool>
    #      QRhiImplementation::resources
    self.uglySide.call(
        'ritual_set_18QRhiImplementation9resources', self._valueOf(value),
    )

  @pendingDeleteResources.SET
  def _setPendingDeleteResources(self, value: QSet[QRhiResource]) -> None:
    """
    Writes Qt's data member 'QSet<QRhiResource *>
    QRhiImplementation::pendingDeleteResources'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiResource
    if isinstance(value, (list, tuple)):
      value = QSet[QRhiResource](value)
    if not isinstance(value, QSet[QRhiResource]):
      raise TypeException(
          'pendingDeleteResources', value, QSet[QRhiResource])
    #  writes the data member QSet<QRhiResource *>
    #      QRhiImplementation::pendingDeleteResources
    self.uglySide.call(
        'ritual_set_18QRhiImplementation22pendingDeleteResources',
        self._valueOf(value),
    )

  @pipelineCreationTimer.SET
  def _setPipelineCreationTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QRhiImplementation::pipelineCreationTimer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('pipelineCreationTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QRhiImplementation::pipelineCreationTimer
    self.uglySide.call(
        'ritual_set_18QRhiImplementation21pipelineCreationTimer',
        self._valueOf(value),
    )

  @accumulatedPipelineCreationTime.SET
  def _setAccumulatedPipelineCreationTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QRhiImplementation::accumulatedPipelineCreationTime'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('accumulatedPipelineCreationTime', value, int)
    #  writes the data member qint64
    #      QRhiImplementation::accumulatedPipelineCreationTime
    self.uglySide.call(
        'ritual_set_18QRhiImplementation31accumulatedPipelineCreationTime',
        value,
    )

  @overload(QRhiCommandBuffer, QRhiGraphicsPipeline)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiGraphicsPipeline)
  @overload(NoneType, NoneType)
  @abstract
  def setGraphicsPipeline(
      self,
      cb: Optional[QRhiCommandBuffer],
      ps: Optional[QRhiGraphicsPipeline],
  ) -> None:
    """
    Qt's 'void QRhiImplementation::setGraphicsPipeline(QRhiCommandBuffer *cb,
    QRhiGraphicsPipeline *ps)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setGraphicsPipeline

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : Optional[QRhiGraphicsPipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhiCommandBuffer, QRhiShaderResourceBindings, int, int)
  @overload(QRhiCommandBuffer, QRhiShaderResourceBindings, int, NoneType)
  @overload(QRhiCommandBuffer, NoneType, int, int)
  @overload(QRhiCommandBuffer, NoneType, int, NoneType)
  @overload(NoneType, QRhiShaderResourceBindings, int, int)
  @overload(NoneType, QRhiShaderResourceBindings, int, NoneType)
  @overload(NoneType, NoneType, int, int)
  @overload(NoneType, NoneType, int, NoneType)
  def setShaderResources(
      self,
      cb: Optional[QRhiCommandBuffer],
      srb: Optional[QRhiShaderResourceBindings],
      dynamicOffsetCount: int,
      dynamicOffsets: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QRhiImplementation::setShaderResources(QRhiCommandBuffer
    *cb, QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
    QRhiCommandBuffer::DynamicOffset *dynamicOffsets)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setShaderResources

    In Qt it is an abstract method: a class built on QRhiImplementation
    writes it, and Qt calls what it wrote, in the shape of this function. It
    is no worktoy '@abstract': 'QRhiGles2', 'QRhiMetal', 'QRhiNull' and
    'QRhiVulkan', built on QRhiImplementation, write it anew taking other
    signatures, or none, which that would leave abstract. So a class of a
    program leaving it unwritten is made, and its C++ object answers Qt with
    what the type of the answer is made of from nothing.

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dynamicOffsetCount : int
      Passed on as it is.

    dynamicOffsets : Optional[int]
      The address of a 'QRhiCommandBuffer::DynamicOffset', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QRhiImplementation, as 'super().setShaderResources(cb, srb,
      dynamicOffsetCount, dynamicOffsets)': Qt has no 'setShaderResources' of
      its own to run.
    """
    #  void QRhiImplementation::setShaderResources(QRhiCommandBuffer *cb,
    #      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
    #      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QRhiImplementation has no 'setShaderResources' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN18QRhiImplementation18setShaderResourcesEP17QRhiCommandBu'
        'fferP26QRhiShaderResourceBindingsiPKSt4pairIijE',
        self._addressOf(cb), self._addressOf(srb), dynamicOffsetCount,
        dynamicOffsets,
    )

  @overload(
      QRhiCommandBuffer, int, int, int, QRhiBuffer, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      QRhiCommandBuffer, int, int, int, NoneType, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      QRhiCommandBuffer, int, int, NoneType, QRhiBuffer, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      QRhiCommandBuffer, int, int, NoneType, NoneType, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      NoneType, int, int, int, QRhiBuffer, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      NoneType, int, int, int, NoneType, int, QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      NoneType, int, int, NoneType, QRhiBuffer, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      NoneType, int, int, NoneType, NoneType, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @abstract
  def setVertexInput(
      self,
      cb: Optional[QRhiCommandBuffer],
      startBinding: int,
      bindingCount: int,
      bindings: Optional[int],
      indexBuf: Optional[QRhiBuffer],
      indexOffset: int,
      indexFormat: QRhiCommandBuffer.IndexFormat,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::setVertexInput(QRhiCommandBuffer *cb, int
    startBinding, int bindingCount, const QRhiCommandBuffer::VertexInput
    *bindings, QRhiBuffer *indexBuf, quint32 indexOffset,
    QRhiCommandBuffer::IndexFormat indexFormat)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setVertexInput

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    startBinding : int
      Passed on as it is.

    bindingCount : int
      Passed on as it is.

    bindings : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    indexBuf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indexOffset : int
      Passed on as it is.

    indexFormat : QRhiCommandBuffer.IndexFormat
      Passed on as its number.
    """

  @overload(QRhiCommandBuffer, QRhiViewport)
  @overload(NoneType, QRhiViewport)
  @abstract
  def setViewport(
      self,
      cb: Optional[QRhiCommandBuffer],
      viewport: QRhiViewport,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::setViewport(QRhiCommandBuffer *cb, const
    QRhiViewport &viewport)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setViewport

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewport : QRhiViewport
      Passed on as a value: Qt reads the C++ QRhiViewport, which stays
      Python's own.
    """

  @overload(QRhiCommandBuffer, QRhiScissor)
  @overload(NoneType, QRhiScissor)
  @abstract
  def setScissor(
      self,
      cb: Optional[QRhiCommandBuffer],
      scissor: QRhiScissor,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::setScissor(QRhiCommandBuffer *cb, const
    QRhiScissor &scissor)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#setScissor

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scissor : QRhiScissor
      Passed on as a value: Qt reads the C++ QRhiScissor, which stays
      Python's own.
    """

  @overload(QRhiCommandBuffer, QColor)
  @overload(NoneType, QColor)
  @abstract
  def setBlendConstants(
      self,
      cb: Optional[QRhiCommandBuffer],
      c: QColor,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::setBlendConstants(QRhiCommandBuffer *cb,
    const QColor &c)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setBlendConstants

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """

  @overload(QRhiCommandBuffer, int)
  @overload(NoneType, int)
  @abstract
  def setStencilRef(
      self,
      cb: Optional[QRhiCommandBuffer],
      refValue: int,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::setStencilRef(QRhiCommandBuffer *cb,
    quint32 refValue)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setStencilRef

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    refValue : int
      Passed on as it is.
    """

  @overload(QRhiCommandBuffer, QSize)
  @overload(NoneType, QSize)
  @abstract
  def setShadingRate(
      self,
      cb: Optional[QRhiCommandBuffer],
      coarsePixelSize: QSize,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::setShadingRate(QRhiCommandBuffer *cb,
    const QSize &coarsePixelSize)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setShadingRate

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    coarsePixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """

  @overload(QRhiCommandBuffer, QRhiComputePipeline)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiComputePipeline)
  @overload(NoneType, NoneType)
  @abstract
  def setComputePipeline(
      self,
      cb: Optional[QRhiCommandBuffer],
      ps: Optional[QRhiComputePipeline],
  ) -> None:
    """
    Qt's 'void QRhiImplementation::setComputePipeline(QRhiCommandBuffer *cb,
    QRhiComputePipeline *ps)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setComputePipeline

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : Optional[QRhiComputePipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhiNativeHandles)
  @overload(NoneType)
  @abstract
  def setQueueSubmitParams(
      self,
      params: Optional[QRhiNativeHandles],
  ) -> None:
    """
    Qt's 'void QRhiImplementation::setQueueSubmitParams(QRhiNativeHandles
    *params)', an abstract method: a class built on QRhiImplementation writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setQueueSubmitParams

    Parameters
    ----------

    params : Optional[QRhiNativeHandles]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QByteArray)
  @abstract
  def setPipelineCacheData(self, data: QByteArray) -> None:
    """
    Qt's 'void QRhiImplementation::setPipelineCacheData(const QByteArray
    &data)', an abstract method: a class built on QRhiImplementation writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#setPipelineCacheData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiImplementation::QRhiImplementation()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#QRhiImplementation
    """
    #  QRhiImplementation::QRhiImplementation()
    self._noteCreation(QRhiImplementation, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QRhiImplementationC1Ev',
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

  @overload(QRhi.Flags)
  @abstract
  def create(self, flags: QRhi.Flags) -> bool:
    """
    Qt's 'bool QRhiImplementation::create(QRhi::Flags flags)', an abstract
    method: a class built on QRhiImplementation writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#create

    Parameters
    ----------

    flags : QRhi.Flags
      Passed on as its number.
    """

  @abstract
  def destroy(self) -> None:
    """
    Qt's 'void QRhiImplementation::destroy()', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#destroy
    """

  @abstract
  def createGraphicsPipeline(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Qt's 'QRhiGraphicsPipeline
    *QRhiImplementation::createGraphicsPipeline()', an abstract method: a
    class built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#createGraphicsPipeline

    Returns
    -------

    Optional[QRhiGraphicsPipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def createComputePipeline(self) -> Optional[QRhiComputePipeline]:
    """
    Qt's 'QRhiComputePipeline *QRhiImplementation::createComputePipeline()',
    an abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#createComputePipeline

    Returns
    -------

    Optional[QRhiComputePipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def createShaderResourceBindings(
      self,
  ) -> Optional[QRhiShaderResourceBindings]:
    """
    Qt's 'QRhiShaderResourceBindings
    *QRhiImplementation::createShaderResourceBindings()', an abstract method:
    a class built on QRhiImplementation writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html

    Returns
    -------

    Optional[QRhiShaderResourceBindings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QRhiBuffer.Type, QRhiBuffer.UsageFlags, int)
  @abstract
  def createBuffer(
      self,
      type: QRhiBuffer.Type,
      usage: QRhiBuffer.UsageFlags,
      size: int,
  ) -> Optional[QRhiBuffer]:
    """
    Qt's 'QRhiBuffer *QRhiImplementation::createBuffer(QRhiBuffer::Type type,
    QRhiBuffer::UsageFlags usage, quint32 size)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#createBuffer

    Parameters
    ----------

    type : QRhiBuffer.Type
      Passed on as its number.

    usage : QRhiBuffer.UsageFlags
      Passed on as its number.

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(
      QRhiRenderBuffer.Type, QSize, int, QRhiRenderBuffer.Flags,
      QRhiTexture.Format,
  )
  @abstract
  def createRenderBuffer(
      self,
      type: QRhiRenderBuffer.Type,
      pixelSize: QSize,
      sampleCount: int,
      flags: QRhiRenderBuffer.Flags,
      backingFormatHint: QRhiTexture.Format,
  ) -> Optional[QRhiRenderBuffer]:
    """
    Qt's 'QRhiRenderBuffer
    *QRhiImplementation::createRenderBuffer(QRhiRenderBuffer::Type type,
    const QSize &pixelSize, int sampleCount, QRhiRenderBuffer::Flags flags,
    QRhiTexture::Format backingFormatHint)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#createRenderBuffer

    Parameters
    ----------

    type : QRhiRenderBuffer.Type
      Passed on as its number.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is.

    flags : QRhiRenderBuffer.Flags
      Passed on as its number.

    backingFormatHint : QRhiTexture.Format
      Passed on as its number.

    Returns
    -------

    Optional[QRhiRenderBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QRhiTexture.Format, QSize, int, int, int, QRhiTexture.Flags)
  @abstract
  def createTexture(
      self,
      format: QRhiTexture.Format,
      pixelSize: QSize,
      depth: int,
      arraySize: int,
      sampleCount: int,
      flags: QRhiTexture.Flags,
  ) -> Optional[QRhiTexture]:
    """
    Qt's 'QRhiTexture *QRhiImplementation::createTexture(QRhiTexture::Format
    format, const QSize &pixelSize, int depth, int arraySize, int
    sampleCount, QRhiTexture::Flags flags)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#createTexture

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    depth : int
      Passed on as it is.

    arraySize : int
      Passed on as it is.

    sampleCount : int
      Passed on as it is.

    flags : QRhiTexture.Flags
      Passed on as its number.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(
      QRhiSampler.Filter, QRhiSampler.Filter, QRhiSampler.Filter,
      QRhiSampler.AddressMode, QRhiSampler.AddressMode,
      QRhiSampler.AddressMode,
  )
  @abstract
  def createSampler(
      self,
      magFilter: QRhiSampler.Filter,
      minFilter: QRhiSampler.Filter,
      mipmapMode: QRhiSampler.Filter,
      u: QRhiSampler.AddressMode,
      v: QRhiSampler.AddressMode,
      w: QRhiSampler.AddressMode,
  ) -> Optional[QRhiSampler]:
    """
    Qt's 'QRhiSampler *QRhiImplementation::createSampler(QRhiSampler::Filter
    magFilter, QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
    QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
    QRhiSampler::AddressMode w)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#createSampler

    Parameters
    ----------

    magFilter : QRhiSampler.Filter
      Passed on as its number.

    minFilter : QRhiSampler.Filter
      Passed on as its number.

    mipmapMode : QRhiSampler.Filter
      Passed on as its number.

    u : QRhiSampler.AddressMode
      Passed on as its number.

    v : QRhiSampler.AddressMode
      Passed on as its number.

    w : QRhiSampler.AddressMode
      Passed on as its number.

    Returns
    -------

    Optional[QRhiSampler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(
      QRhiTextureRenderTargetDescription, QRhiTextureRenderTarget.Flags,
  )
  @abstract
  def createTextureRenderTarget(
      self,
      desc: QRhiTextureRenderTargetDescription,
      flags: QRhiTextureRenderTarget.Flags,
  ) -> Optional[QRhiTextureRenderTarget]:
    """
    Qt's 'QRhiTextureRenderTarget
    *QRhiImplementation::createTextureRenderTarget(const
    QRhiTextureRenderTargetDescription &desc, QRhiTextureRenderTarget::Flags
    flags)', an abstract method: a class built on QRhiImplementation writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#createTextureRenderTarget

    Parameters
    ----------

    desc : QRhiTextureRenderTargetDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureRenderTargetDescription, which stays Python's own.

    flags : QRhiTextureRenderTarget.Flags
      Passed on as its number.

    Returns
    -------

    Optional[QRhiTextureRenderTarget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def createShadingRateMap(self) -> Optional[QRhiShadingRateMap]:
    """
    Qt's 'QRhiShadingRateMap *QRhiImplementation::createShadingRateMap()', an
    abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#createShadingRateMap

    Returns
    -------

    Optional[QRhiShadingRateMap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def createSwapChain(self) -> Optional[QRhiSwapChain]:
    """
    Qt's 'QRhiSwapChain *QRhiImplementation::createSwapChain()', an abstract
    method: a class built on QRhiImplementation writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#createSwapChain

    Returns
    -------

    Optional[QRhiSwapChain]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QRhiSwapChain, QRhi.EndFrameFlags)
  @overload(NoneType, QRhi.EndFrameFlags)
  @abstract
  def endFrame(
      self,
      swapChain: Optional[QRhiSwapChain],
      flags: QRhi.EndFrameFlags,
  ) -> QRhi.FrameOpResult:
    """
    Qt's 'QRhi::FrameOpResult QRhiImplementation::endFrame(QRhiSwapChain
    *swapChain, QRhi::EndFrameFlags flags)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#endFrame

    Parameters
    ----------

    swapChain : Optional[QRhiSwapChain]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QRhi.EndFrameFlags
      Passed on as its number.

    Returns
    -------

    QRhi.FrameOpResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhi.FrameOpResult(number)' gives.
    """

  @overload(QRhi.EndFrameFlags)
  @abstract
  def endOffscreenFrame(
      self,
      flags: QRhi.EndFrameFlags,
  ) -> QRhi.FrameOpResult:
    """
    Qt's 'QRhi::FrameOpResult
    QRhiImplementation::endOffscreenFrame(QRhi::EndFrameFlags flags)', an
    abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#endOffscreenFrame

    Parameters
    ----------

    flags : QRhi.EndFrameFlags
      Passed on as its number.

    Returns
    -------

    QRhi.FrameOpResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhi.FrameOpResult(number)' gives.
    """

  @abstract
  def finish(self) -> QRhi.FrameOpResult:
    """
    Qt's 'QRhi::FrameOpResult QRhiImplementation::finish()', an abstract
    method: a class built on QRhiImplementation writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#finish

    Returns
    -------

    QRhi.FrameOpResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhi.FrameOpResult(number)' gives.
    """

  @overload(QRhiCommandBuffer, QRhiResourceUpdateBatch)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  @abstract
  def resourceUpdate(
      self,
      cb: Optional[QRhiCommandBuffer],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Qt's 'void QRhiImplementation::resourceUpdate(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#resourceUpdate

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(
      QRhiCommandBuffer, QRhiRenderTarget, QColor,
      QRhiDepthStencilClearValue, QRhiResourceUpdateBatch,
      QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      QRhiCommandBuffer, QRhiRenderTarget, QColor,
      QRhiDepthStencilClearValue, NoneType, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      QRhiCommandBuffer, NoneType, QColor, QRhiDepthStencilClearValue,
      QRhiResourceUpdateBatch, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      QRhiCommandBuffer, NoneType, QColor, QRhiDepthStencilClearValue,
      NoneType, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      NoneType, QRhiRenderTarget, QColor, QRhiDepthStencilClearValue,
      QRhiResourceUpdateBatch, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      NoneType, QRhiRenderTarget, QColor, QRhiDepthStencilClearValue,
      NoneType, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      NoneType, NoneType, QColor, QRhiDepthStencilClearValue,
      QRhiResourceUpdateBatch, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      NoneType, NoneType, QColor, QRhiDepthStencilClearValue, NoneType,
      QRhiCommandBuffer.BeginPassFlags,
  )
  @abstract
  def beginPass(
      self,
      cb: Optional[QRhiCommandBuffer],
      rt: Optional[QRhiRenderTarget],
      colorClearValue: QColor,
      depthStencilClearValue: QRhiDepthStencilClearValue,
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
      flags: QRhiCommandBuffer.BeginPassFlags,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::beginPass(QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt, const QColor &colorClearValue, const
    QRhiDepthStencilClearValue &depthStencilClearValue,
    QRhiResourceUpdateBatch *resourceUpdates,
    QRhiCommandBuffer::BeginPassFlags flags)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#beginPass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rt : Optional[QRhiRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    colorClearValue : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    depthStencilClearValue : QRhiDepthStencilClearValue
      Passed on as a value: Qt reads the C++ QRhiDepthStencilClearValue,
      which stays Python's own.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QRhiCommandBuffer.BeginPassFlags
      Passed on as its number.
    """

  @overload(QRhiCommandBuffer, QRhiResourceUpdateBatch)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  @abstract
  def endPass(
      self,
      cb: Optional[QRhiCommandBuffer],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Qt's 'void QRhiImplementation::endPass(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#endPass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhiCommandBuffer, int, int, int, int)
  @overload(NoneType, int, int, int, int)
  @abstract
  def draw(
      self,
      cb: Optional[QRhiCommandBuffer],
      vertexCount: int,
      instanceCount: int,
      firstVertex: int,
      firstInstance: int,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::draw(QRhiCommandBuffer *cb, quint32
    vertexCount, quint32 instanceCount, quint32 firstVertex, quint32
    firstInstance)', an abstract method: a class built on QRhiImplementation
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#draw

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    vertexCount : int
      Passed on as it is.

    instanceCount : int
      Passed on as it is.

    firstVertex : int
      Passed on as it is.

    firstInstance : int
      Passed on as it is.
    """

  @overload(QRhiCommandBuffer, int, int, int, int, int)
  @overload(NoneType, int, int, int, int, int)
  @abstract
  def drawIndexed(
      self,
      cb: Optional[QRhiCommandBuffer],
      indexCount: int,
      instanceCount: int,
      firstIndex: int,
      vertexOffset: int,
      firstInstance: int,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::drawIndexed(QRhiCommandBuffer *cb, quint32
    indexCount, quint32 instanceCount, quint32 firstIndex, qint32
    vertexOffset, quint32 firstInstance)', an abstract method: a class built
    on QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#drawIndexed

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indexCount : int
      Passed on as it is.

    instanceCount : int
      Passed on as it is.

    firstIndex : int
      Passed on as it is.

    vertexOffset : int
      Passed on as it is.

    firstInstance : int
      Passed on as it is.
    """

  @overload(QRhiCommandBuffer, QRhiBuffer, int, int, int)
  @overload(QRhiCommandBuffer, NoneType, int, int, int)
  @overload(NoneType, QRhiBuffer, int, int, int)
  @overload(NoneType, NoneType, int, int, int)
  @abstract
  def drawIndirect(
      self,
      cb: Optional[QRhiCommandBuffer],
      indirectBuffer: Optional[QRhiBuffer],
      offset: int,
      drawCount: int,
      stride: int,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::drawIndirect(QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer, quint32 offset, quint32 drawCount, quint32
    stride)', an abstract method: a class built on QRhiImplementation writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#drawIndirect

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indirectBuffer : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : int
      Passed on as it is.

    drawCount : int
      Passed on as it is.

    stride : int
      Passed on as it is.
    """

  @overload(QRhiCommandBuffer, QRhiBuffer, int, int, int)
  @overload(QRhiCommandBuffer, NoneType, int, int, int)
  @overload(NoneType, QRhiBuffer, int, int, int)
  @overload(NoneType, NoneType, int, int, int)
  @abstract
  def drawIndexedIndirect(
      self,
      cb: Optional[QRhiCommandBuffer],
      indirectBuffer: Optional[QRhiBuffer],
      offset: int,
      drawCount: int,
      stride: int,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::drawIndexedIndirect(QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer, quint32 offset, quint32 drawCount, quint32
    stride)', an abstract method: a class built on QRhiImplementation writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#drawIndexedIndirect

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indirectBuffer : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : int
      Passed on as it is.

    drawCount : int
      Passed on as it is.

    stride : int
      Passed on as it is.
    """

  @overload(QRhiCommandBuffer, QByteArray)
  @overload(NoneType, QByteArray)
  @abstract
  def debugMarkBegin(
      self,
      cb: Optional[QRhiCommandBuffer],
      name: QByteArray,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::debugMarkBegin(QRhiCommandBuffer *cb,
    const QByteArray &name)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#debugMarkBegin

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  @abstract
  def debugMarkEnd(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Qt's 'void QRhiImplementation::debugMarkEnd(QRhiCommandBuffer *cb)', an
    abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#debugMarkEnd

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhiCommandBuffer, QByteArray)
  @overload(NoneType, QByteArray)
  @abstract
  def debugMarkMsg(
      self,
      cb: Optional[QRhiCommandBuffer],
      msg: QByteArray,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::debugMarkMsg(QRhiCommandBuffer *cb, const
    QByteArray &msg)', an abstract method: a class built on
    QRhiImplementation writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#debugMarkMsg

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    msg : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """

  @overload(
      QRhiCommandBuffer, QRhiResourceUpdateBatch,
      QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(QRhiCommandBuffer, NoneType, QRhiCommandBuffer.BeginPassFlags)
  @overload(
      NoneType, QRhiResourceUpdateBatch, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(NoneType, NoneType, QRhiCommandBuffer.BeginPassFlags)
  @abstract
  def beginComputePass(
      self,
      cb: Optional[QRhiCommandBuffer],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
      flags: QRhiCommandBuffer.BeginPassFlags,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::beginComputePass(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates,
    QRhiCommandBuffer::BeginPassFlags flags)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#beginComputePass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QRhiCommandBuffer.BeginPassFlags
      Passed on as its number.
    """

  @overload(QRhiCommandBuffer, QRhiResourceUpdateBatch)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  @abstract
  def endComputePass(
      self,
      cb: Optional[QRhiCommandBuffer],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Qt's 'void QRhiImplementation::endComputePass(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)', an abstract method: a class
    built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#endComputePass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhiCommandBuffer, int, int, int)
  @overload(NoneType, int, int, int)
  @abstract
  def dispatch(
      self,
      cb: Optional[QRhiCommandBuffer],
      x: int,
      y: int,
      z: int,
  ) -> None:
    """
    Qt's 'void QRhiImplementation::dispatch(QRhiCommandBuffer *cb, int x, int
    y, int z)', an abstract method: a class built on QRhiImplementation
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#dispatch

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  @abstract
  def nativeHandles(
      self,
      cb: Optional[QRhiCommandBuffer],
  ) -> Optional[QRhiNativeHandles]:
    """
    Qt's 'const QRhiNativeHandles
    *QRhiImplementation::nativeHandles(QRhiCommandBuffer *cb)', an abstract
    method: a class built on QRhiImplementation writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#nativeHandles

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiNativeHandles]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload()
  @abstract
  def nativeHandles(self) -> Optional[QRhiNativeHandles]:
    """
    Qt's 'const QRhiNativeHandles *QRhiImplementation::nativeHandles()', an
    abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#nativeHandles

    Returns
    -------

    Optional[QRhiNativeHandles]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  @abstract
  def beginExternal(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Qt's 'void QRhiImplementation::beginExternal(QRhiCommandBuffer *cb)', an
    abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#beginExternal

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  @abstract
  def endExternal(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Qt's 'void QRhiImplementation::endExternal(QRhiCommandBuffer *cb)', an
    abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#endExternal

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  @abstract
  def lastCompletedGpuTime(self, cb: Optional[QRhiCommandBuffer]) -> float:
    """
    Qt's 'double QRhiImplementation::lastCompletedGpuTime(QRhiCommandBuffer
    *cb)', an abstract method: a class built on QRhiImplementation writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#lastCompletedGpuTime

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @abstract
  def statistics(self) -> QRhiStats:
    """
    Qt's 'QRhiStats QRhiImplementation::statistics()', an abstract method: a
    class built on QRhiImplementation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#statistics

    Returns
    -------

    QRhiStats
      A new cute QRhiStats around the copy Qt gave back. Python owns it.
    """

  @abstract
  def makeThreadLocalNativeContextCurrent(self) -> bool:
    """
    Qt's 'bool QRhiImplementation::makeThreadLocalNativeContextCurrent()', an
    abstract method: a class built on QRhiImplementation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html
    """

  @abstract
  def releaseCachedResources(self) -> None:
    """
    Qt's 'void QRhiImplementation::releaseCachedResources()', an abstract
    method: a class built on QRhiImplementation writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#releaseCachedResources
    """

  @abstract
  def pipelineCacheData(self) -> QByteArray:
    """
    Qt's 'QByteArray QRhiImplementation::pipelineCacheData()', an abstract
    method: a class built on QRhiImplementation writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#pipelineCacheData

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """

  @overload(QRhi, QRhi.Implementation, QRhi.Flags, QRhiAdapter)
  @overload(QRhi, QRhi.Implementation, QRhi.Flags, NoneType)
  @overload(NoneType, QRhi.Implementation, QRhi.Flags, QRhiAdapter)
  @overload(NoneType, QRhi.Implementation, QRhi.Flags, NoneType)
  def prepareForCreate(
      self,
      rhi: Optional[QRhi],
      impl: QRhi.Implementation,
      flags: QRhi.Flags,
      adapter: Optional[QRhiAdapter],
  ) -> None:
    """
    Calls Qt's 'void QRhiImplementation::prepareForCreate(QRhi *rhi,
    QRhi::Implementation impl, QRhi::Flags flags, QRhiAdapter *adapter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#prepareForCreate

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    impl : QRhi.Implementation
      Passed on as its number.

    flags : QRhi.Flags
      Passed on as its number.

    adapter : Optional[QRhiAdapter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiImplementation::prepareForCreate(QRhi *rhi,
    #      QRhi::Implementation impl, QRhi::Flags flags, QRhiAdapter
    #      *adapter)
    self.uglySide.call(
        'ritual_ZN18QRhiImplementation16prepareForCreateEP4QRhiNS0_14Implem'
        'entationE6QFlagsINS0_4FlagEEP11QRhiAdapter',
        self._addressOf(rhi), impl.value, flags.value,
        self._addressOf(adapter),
    )

  @overload(QRhiResource)
  @overload(NoneType)
  @overload(QRhiResource, bool)
  @overload(NoneType, bool)
  def registerResource(
      self,
      res: Optional[QRhiResource],
      ownsNativeResources: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QRhiImplementation::registerResource(QRhiResource *res,
    bool ownsNativeResources)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#registerResource

    Parameters
    ----------

    res : Optional[QRhiResource]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ownsNativeResources : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QRhiImplementation::registerResource(QRhiResource *res, bool
    #      ownsNativeResources)
    self.uglySide.call(
        'ritual_ZN18QRhiImplementation16registerResourceEP12QRhiResourceb',
        self._addressOf(res), ownsNativeResources,
    )

  @overload(QRhiResource)
  @overload(NoneType)
  def unregisterResource(self, res: Optional[QRhiResource]) -> None:
    """
    Calls Qt's 'void QRhiImplementation::unregisterResource(QRhiResource
    *res)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#unregisterResource

    Parameters
    ----------

    res : Optional[QRhiResource]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiImplementation::unregisterResource(QRhiResource *res)
    self.uglySide.call(
        'ritual_ZN18QRhiImplementation18unregisterResourceEP12QRhiResource',
        self._addressOf(res),
    )

  @overload(QRhiResource)
  @overload(NoneType)
  def addDeleteLater(self, res: Optional[QRhiResource]) -> None:
    """
    Calls Qt's 'void QRhiImplementation::addDeleteLater(QRhiResource *res)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#addDeleteLater

    Parameters
    ----------

    res : Optional[QRhiResource]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiImplementation::addDeleteLater(QRhiResource *res)
    self.uglySide.call(
        'ritual_ZN18QRhiImplementation14addDeleteLaterEP12QRhiResource',
        self._addressOf(res),
    )

  @overload(object)
  def removeCleanupCallback(self, key: object) -> None:
    """
    Calls Qt's 'void QRhiImplementation::removeCleanupCallback(const void
    *key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#removeCleanupCallback

    Parameters
    ----------

    key : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QRhiImplementation::removeCleanupCallback(const void *key)
    key = self._memoryOf(key, None, False)
    self.uglySide.call(
        'ritual_ZN18QRhiImplementation21removeCleanupCallbackEPKv', key[0],
    )

  @overload(QRhiGraphicsPipeline)
  @overload(NoneType)
  def sanityCheckGraphicsPipeline(
      self,
      ps: Optional[QRhiGraphicsPipeline],
  ) -> bool:
    """
    Calls Qt's 'bool
    QRhiImplementation::sanityCheckGraphicsPipeline(QRhiGraphicsPipeline
    *ps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html

    Parameters
    ----------

    ps : Optional[QRhiGraphicsPipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QRhiImplementation::sanityCheckGraphicsPipeline(
    #      QRhiGraphicsPipeline *ps)
    return self.uglySide.call(
        'ritual_ZN18QRhiImplementation27sanityCheckGraphicsPipelineEP20QRhi'
        'GraphicsPipeline',
        self._addressOf(ps),
    )

  @overload(QRhiShaderResourceBindings)
  @overload(NoneType)
  def sanityCheckShaderResourceBindings(
      self,
      srb: Optional[QRhiShaderResourceBindings],
  ) -> bool:
    """
    Calls Qt's 'bool QRhiImplementation::sanityCheckShaderResourceBindings(
    QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html

    Parameters
    ----------

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QRhiImplementation::sanityCheckShaderResourceBindings(
    #      QRhiShaderResourceBindings *srb)
    return self.uglySide.call(
        'ritual_ZN18QRhiImplementation33sanityCheckShaderResourceBindingsEP'
        '26QRhiShaderResourceBindings',
        self._addressOf(srb),
    )

  @overload(QRhiResource)
  @overload(NoneType)
  def sanityCheckResourceOwnership(
      self,
      maybeResource: Optional[QRhiResource],
  ) -> bool:
    """
    Calls Qt's 'bool
    QRhiImplementation::sanityCheckResourceOwnership(QRhiResource
    *maybeResource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html

    Parameters
    ----------

    maybeResource : Optional[QRhiResource]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QRhiImplementation::sanityCheckResourceOwnership(QRhiResource
    #      *maybeResource)
    return self.uglySide.call(
        'ritual_ZN18QRhiImplementation28sanityCheckResourceOwnershipEP12QRh'
        'iResource',
        self._addressOf(maybeResource),
    )

  @overload(QRhiShaderResourceBindings)
  @overload(NoneType)
  def updateLayoutDesc(
      self,
      srb: Optional[QRhiShaderResourceBindings],
  ) -> None:
    """
    Calls Qt's 'void
    QRhiImplementation::updateLayoutDesc(QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#updateLayoutDesc

    Parameters
    ----------

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiImplementation::updateLayoutDesc(QRhiShaderResourceBindings
    #      *srb)
    self.uglySide.call(
        'ritual_ZN18QRhiImplementation16updateLayoutDescEP26QRhiShaderResou'
        'rceBindings',
        self._addressOf(srb),
    )

  def pipelineCreationStart(self) -> None:
    """
    Calls Qt's 'void QRhiImplementation::pipelineCreationStart()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#pipelineCreationStart
    """
    #  void QRhiImplementation::pipelineCreationStart()
    self.uglySide.call(
        'ritual_ZN18QRhiImplementation21pipelineCreationStartEv',
    )

  def pipelineCreationEnd(self) -> None:
    """
    Calls Qt's 'void QRhiImplementation::pipelineCreationEnd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html#pipelineCreationEnd
    """
    #  void QRhiImplementation::pipelineCreationEnd()
    self.uglySide.call(
        'ritual_ZN18QRhiImplementation19pipelineCreationEndEv',
    )

  @overload(QSize, QPoint, int, QSize)
  @overload(QSize, QPoint, int, QSize, bool)
  def clampedSubResourceUploadSize(
      self,
      size: QSize,
      dstPos: QPoint,
      level: int,
      textureSizeAtLevelZero: QSize,
      warn: bool = True,
  ) -> QSize:
    """
    Calls Qt's 'QSize QRhiImplementation::clampedSubResourceUploadSize(QSize
    size, QPoint dstPos, int level, QSize textureSizeAtLevelZero, bool
    warn)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    dstPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    level : int
      Passed on as it is.

    textureSizeAtLevelZero : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    warn : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QRhiImplementation::clampedSubResourceUploadSize(QSize size,
    #      QPoint dstPos, int level, QSize textureSizeAtLevelZero, bool warn)
    address = self.uglySide.call(
        'ritual_ZN18QRhiImplementation28clampedSubResourceUploadSizeE5QSize'
        '6QPointiS0_b',
        self._valueOf(size), self._valueOf(dstPos), level,
        self._valueOf(textureSizeAtLevelZero), warn,
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QSize, int, int, int)
  @overload(QSize, int, int, int, bool)
  def clampedSubResourceUploadSizeForSourceData(
      self,
      size: QSize,
      bpl: int,
      bytesPerPixel: int,
      dataSize: int,
      warn: bool = True,
  ) -> QSize:
    """
    Calls Qt's 'QSize
    QRhiImplementation::clampedSubResourceUploadSizeForSourceData(QSize size,
    quint32 bpl, quint32 bytesPerPixel, qsizetype dataSize, bool warn)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiimplementation.html

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    bpl : int
      Passed on as it is.

    bytesPerPixel : int
      Passed on as it is.

    dataSize : int
      Passed on as it is.

    warn : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QRhiImplementation::clampedSubResourceUploadSizeForSourceData(
    #      QSize size, quint32 bpl, quint32 bytesPerPixel, qsizetype
    #      dataSize, bool warn)
    address = self.uglySide.call(
        'ritual_ZN18QRhiImplementation41clampedSubResourceUploadSizeForSour'
        'ceDataE5QSizejjxb',
        self._valueOf(size), bpl, bytesPerPixel, dataSize, warn,
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def runCleanup(self) -> None:
    """
    Calls Qt's 'void QRhiImplementation::runCleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiimplementation.html#runCleanup
    """
    #  void QRhiImplementation::runCleanup()
    self.uglySide.call('ritual_ZN18QRhiImplementation10runCleanupEv')

  @staticmethod
  def addCleanupCallback(*__, **_) -> Never:
    """
    - Qt's 'void QRhiImplementation::addCleanupCallback(const
      QRhi::CleanupCallback &callback)': names 'QRhi::CleanupCallback', which
      has no cute class yet.
    - Qt's 'void QRhiImplementation::addCleanupCallback(const void *key,
      const QRhi::CleanupCallback &callback)': names 'QRhi::CleanupCallback',
      which has no cute class yet.
    """
    raise NotImplementedError(
        "'QRhiImplementation.addCleanupCallback' has no cute function yet. "
        "Qt's 'void QRhiImplementation::addCleanupCallback(const "
        "QRhi::CleanupCallback &callback)': names 'QRhi::CleanupCallback', "
        "which has no cute class yet. Qt's 'void "
        "QRhiImplementation::addCleanupCallback(const void *key, const "
        "QRhi::CleanupCallback &callback)': names 'QRhi::CleanupCallback', "
        "which has no cute class yet.")

  @staticmethod
  def beginFrame(*__, **_) -> Never:
    """
    Qt's 'QRhi::FrameOpResult QRhiImplementation::beginFrame(QRhiSwapChain
    *swapChain, QRhi::BeginFrameFlags flags)': names the enum
    'QRhi::BeginFrameFlag', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QRhiImplementation.beginFrame' has no cute function yet. Qt's "
        "'QRhi::FrameOpResult QRhiImplementation::beginFrame(QRhiSwapChain "
        "*swapChain, QRhi::BeginFrameFlags flags)': names the enum "
        "'QRhi::BeginFrameFlag', whose class cannot be named here.")

  @staticmethod
  def beginOffscreenFrame(*__, **_) -> Never:
    """
    Qt's 'QRhi::FrameOpResult
    QRhiImplementation::beginOffscreenFrame(QRhiCommandBuffer **cb,
    QRhi::BeginFrameFlags flags)': names the enum 'QRhi::BeginFrameFlag',
    whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QRhiImplementation.beginOffscreenFrame' has no cute function yet. "
        "Qt's 'QRhi::FrameOpResult "
        "QRhiImplementation::beginOffscreenFrame(QRhiCommandBuffer **cb, "
        "QRhi::BeginFrameFlags flags)': names the enum "
        "'QRhi::BeginFrameFlag', whose class cannot be named here.")

  @staticmethod
  def effectiveSampleCount(*__, **_) -> Never:
    """
    Qt's 'int QRhiImplementation::effectiveSampleCount(int sampleCount)
    const': leans on 'QRHI_LOG_INFO()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRhiImplementation.effectiveSampleCount' has no cute function "
        "yet. Qt's 'int QRhiImplementation::effectiveSampleCount(int "
        "sampleCount) const': leans on 'QRHI_LOG_INFO()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def newInstance(*__, **_) -> Never:
    """
    Qt's 'QRhiImplementation
    *QRhiImplementation::newInstance(QRhi::Implementation impl,
    QRhiInitParams *params, QRhiNativeHandles *importDevice)': leans on
    'QRhiMetal::QRhiMetal(QRhiMetalInitParams*, QRhiMetalNativeHandles*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QRhiImplementation.newInstance' has no cute function yet. Qt's "
        "'QRhiImplementation "
        "*QRhiImplementation::newInstance(QRhi::Implementation impl, "
        "QRhiInitParams *params, QRhiNativeHandles *importDevice)': leans "
        "on 'QRhiMetal::QRhiMetal(QRhiMetalInitParams*, "
        "QRhiMetalNativeHandles*)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")
