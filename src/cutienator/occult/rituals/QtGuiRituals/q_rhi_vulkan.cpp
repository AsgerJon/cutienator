//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: the whole file stands also under
//  '__has_include(<vulkan/vulkan.h>)', as Qt's 'qvulkaninstance.h' checks
//  it, since 'qrhivulkan_p.h' needs Vulkan's headers, which a machine may
//  lack though its Qt was built with Vulkan. Edited by hand on 2026-11-30:
//  the line pulling in 'qrhid3d12_p.h' stands under
//  '__has_include(<D3D12MemAlloc.h>)', as in q_rhi_gles2.cpp: that header
//  includes 'D3D12MemAlloc.h', a library Qt keeps in its source and never
//  installs, and no ritual here needs it; Windows dropped the line. Kept as
//  it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qmatrix4x4.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#include <QtGui/qpa/qplatformvulkaninstance.h>
#include <QtCore/qmath.h>
#include <QtGui/qwindow.h>
#include <QtGui/private/qvulkandefaultinstance_p.h>
#include <QtCore/q20memory.h>
#include <optional>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/rhi/qrhivulkan.cpp, line 7835, as _ZN10QVkSamplerC1EP18QRhiImplementationN11QRhiSampler6FilterES3_S3_NS2_11AddressModeES4_S4_
inline QVkSampler::QVkSampler(QRhiImplementation *rhi, Filter magFilter, Filter minFilter, Filter mipmapMode,
                       AddressMode u, AddressMode v, AddressMode w)
    : QRhiSampler(rhi, magFilter, minFilter, mipmapMode, u, v, w)
{
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7470, as _ZN10QVkTextureC1EP18QRhiImplementationN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS2_4FlagEE
inline QVkTexture::QVkTexture(QRhiImplementation *rhi, Format format, const QSize &pixelSize, int depth,
                       int arraySize, int sampleCount, Flags flags)
    : QRhiTexture(rhi, format, pixelSize, depth, arraySize, sampleCount, flags)
{
    for (int i = 0; i < QVK_FRAMES_IN_FLIGHT; ++i) {
        stagingBuffers[i] = VK_NULL_HANDLE;
        stagingAllocations[i] = nullptr;
    }
    for (int i = 0; i < QRhi::MAX_MIP_LEVELS; ++i)
        perLevelImageViews[i] = VK_NULL_HANDLE;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9109, as _ZN12QVkSwapChainC1EP18QRhiImplementation
inline QVkSwapChain::QVkSwapChain(QRhiImplementation *rhi)
    : QRhiSwapChain(rhi),
      rtWrapper(rhi, this),
      rtWrapperRight(rhi, this),
      cbWrapper(rhi)
{
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7361, as _ZN15QVkRenderBufferC1EP18QRhiImplementationN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS2_4FlagEEN11QRhiTexture6FormatE
inline QVkRenderBuffer::QVkRenderBuffer(QRhiImplementation *rhi, Type type, const QSize &pixelSize,
                                 int sampleCount, Flags flags,
                                 QRhiTexture::Format backingFormatHint)
    : QRhiRenderBuffer(rhi, type, pixelSize, sampleCount, flags, backingFormatHint)
{
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9089, as _ZN16QVkCommandBuffer13nativeHandlesEv
inline const QRhiNativeHandles *QVkCommandBuffer::nativeHandles()
{
    // Ok this is messy but no other way has been devised yet. Outside
    // begin(Compute)Pass - end(Compute)Pass it is simple - just return the
    // primary VkCommandBuffer. Inside, however, we need to provide the current
    // secondary command buffer (typically the one started by beginExternal(),
    // in case we are between beginExternal - endExternal inside a pass).

    if (recordingPass == QVkCommandBuffer::NoPass) {
        nativeHandlesStruct.commandBuffer = cb;
    } else {
        if (passUsesSecondaryCb && !activeSecondaryCbStack.isEmpty())
            nativeHandlesStruct.commandBuffer = activeSecondaryCbStack.last();
        else
            nativeHandlesStruct.commandBuffer = cb;
    }

    return &nativeHandlesStruct;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9073, as _ZN16QVkCommandBufferC1EP18QRhiImplementation
inline QVkCommandBuffer::QVkCommandBuffer(QRhiImplementation *rhi)
    : QRhiCommandBuffer(rhi)
{
    resetState();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8141, as _ZN17QVkShadingRateMapC1EP18QRhiImplementation
inline QVkShadingRateMap::QVkShadingRateMap(QRhiImplementation *rhi)
    : QRhiShadingRateMap(rhi)
{
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8967, as _ZN18QVkComputePipelineC1EP18QRhiImplementation
inline QVkComputePipeline::QVkComputePipeline(QRhiImplementation *rhi)
    : QRhiComputePipeline(rhi)
{
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8672, as _ZN19QVkGraphicsPipelineC1EP18QRhiImplementation
inline QVkGraphicsPipeline::QVkGraphicsPipeline(QRhiImplementation *rhi)
    : QRhiGraphicsPipeline(rhi)
{
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8199, as _ZN22QVkTextureRenderTargetC1EP18QRhiImplementationRK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE
inline QVkTextureRenderTarget::QVkTextureRenderTarget(QRhiImplementation *rhi,
                                               const QRhiTextureRenderTargetDescription &desc,
                                               Flags flags)
    : QRhiTextureRenderTarget(rhi, desc, flags)
{
    for (int att = 0; att < QVkRenderTargetData::MAX_COLOR_ATTACHMENTS; ++att) {
        rtv[att] = VK_NULL_HANDLE;
        resrtv[att] = VK_NULL_HANDLE;
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8523, as _ZN25QVkShaderResourceBindingsC1EP18QRhiImplementation
inline QVkShaderResourceBindings::QVkShaderResourceBindings(QRhiImplementation *rhi)
    : QRhiShaderResourceBindings(rhi)
{
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7206, as _ZN9QVkBufferC1EP18QRhiImplementationN10QRhiBuffer4TypeE6QFlagsINS2_9UsageFlagEEj
inline QVkBuffer::QVkBuffer(QRhiImplementation *rhi, Type type, UsageFlags usage, quint32 size)
    : QRhiBuffer(rhi, type, usage, size)
{
    for (int i = 0; i < QVK_FRAMES_IN_FLIGHT; ++i) {
        buffers[i] = stagingBuffers[i] = VK_NULL_HANDLE;
        allocations[i] = stagingAllocations[i] = nullptr;
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8169, as _ZN24QVkSwapChainRenderTargetC1EP18QRhiImplementationP13QRhiSwapChain
inline QVkSwapChainRenderTarget::QVkSwapChainRenderTarget(QRhiImplementation *rhi, QRhiSwapChain *swapchain)
    : QRhiSwapChainRenderTarget(rhi, swapchain)
{
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8174, as _ZN24QVkSwapChainRenderTargetD1Ev
inline QVkSwapChainRenderTarget::~QVkSwapChainRenderTarget()
{
    destroy();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5896, as _ZN10QRhiVulkan22createGraphicsPipelineEv
inline QRhiGraphicsPipeline *QRhiVulkan::createGraphicsPipeline()
{
    return new QVkGraphicsPipeline(this);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5901, as _ZN10QRhiVulkan21createComputePipelineEv
inline QRhiComputePipeline *QRhiVulkan::createComputePipeline()
{
    return new QVkComputePipeline(this);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5906, as _ZN10QRhiVulkan28createShaderResourceBindingsEv
inline QRhiShaderResourceBindings *QRhiVulkan::createShaderResourceBindings()
{
    return new QVkShaderResourceBindings(this);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5457, as _ZN10QRhiVulkan12createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj
inline QRhiBuffer *QRhiVulkan::createBuffer(QRhiBuffer::Type type, QRhiBuffer::UsageFlags usage, quint32 size)
{
    return new QVkBuffer(this, type, usage, size);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5864, as _ZN10QRhiVulkan18createRenderBufferEN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE
inline QRhiRenderBuffer *QRhiVulkan::createRenderBuffer(QRhiRenderBuffer::Type type, const QSize &pixelSize,
                                                 int sampleCount, QRhiRenderBuffer::Flags flags,
                                                 QRhiTexture::Format backingFormatHint)
{
    return new QVkRenderBuffer(this, type, pixelSize, sampleCount, flags, backingFormatHint);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5871, as _ZN10QRhiVulkan13createTextureEN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS0_4FlagEE
inline QRhiTexture *QRhiVulkan::createTexture(QRhiTexture::Format format,
                                       const QSize &pixelSize, int depth, int arraySize,
                                       int sampleCount, QRhiTexture::Flags flags)
{
    return new QVkTexture(this, format, pixelSize, depth, arraySize, sampleCount, flags);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5878, as _ZN10QRhiVulkan13createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_
inline QRhiSampler *QRhiVulkan::createSampler(QRhiSampler::Filter magFilter, QRhiSampler::Filter minFilter,
                                       QRhiSampler::Filter mipmapMode,
                                       QRhiSampler::AddressMode u, QRhiSampler::AddressMode v, QRhiSampler::AddressMode w)
{
    return new QVkSampler(this, magFilter, minFilter, mipmapMode, u, v, w);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5890, as _ZN10QRhiVulkan25createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE
inline QRhiTextureRenderTarget *QRhiVulkan::createTextureRenderTarget(const QRhiTextureRenderTargetDescription &desc,
                                                               QRhiTextureRenderTarget::Flags flags)
{
    return new QVkTextureRenderTarget(this, desc, flags);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5885, as _ZN10QRhiVulkan20createShadingRateMapEv
inline QRhiShadingRateMap *QRhiVulkan::createShadingRateMap()
{
    return new QVkShadingRateMap(this);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5444, as _ZN10QRhiVulkan15createSwapChainEv
inline QRhiSwapChain *QRhiVulkan::createSwapChain()
{
    if (!vkGetPhysicalDeviceSurfaceCapabilitiesKHR
        || !vkGetPhysicalDeviceSurfaceFormatsKHR
        || !vkGetPhysicalDeviceSurfacePresentModesKHR)
    {
        qWarning("Physical device surface queries not available");
        return nullptr;
    }

    return new QVkSwapChain(this);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3306, as _ZN10QRhiVulkan14resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiVulkan::resourceUpdate(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::NoPass);

    enqueueResourceUpdates(cbD, resourceUpdates);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3373, as _ZN10QRhiVulkan9beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE
inline void QRhiVulkan::beginPass(QRhiCommandBuffer *cb,
                           QRhiRenderTarget *rt,
                           const QColor &colorClearValue,
                           const QRhiDepthStencilClearValue &depthStencilClearValue,
                           QRhiResourceUpdateBatch *resourceUpdates,
                           QRhiCommandBuffer::BeginPassFlags flags)
{
    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::NoPass);

    if (resourceUpdates)
        enqueueResourceUpdates(cbD, resourceUpdates);

    // Insert a TransitionPassResources into the command stream, pointing to
    // the tracker this pass is going to use. That's how we generate the
    // barriers later during recording the real VkCommandBuffer, right before
    // the vkCmdBeginRenderPass.
    enqueueTransitionPassResources(cbD);

    QVkRenderTargetData *rtD = nullptr;
    switch (rt->resourceType()) {
    case QRhiResource::SwapChainRenderTarget:
        rtD = &QRHI_RES(QVkSwapChainRenderTarget, rt)->d;
        rtD->rp->lastActiveFrameSlot = currentFrameSlot;
        Q_ASSERT(currentSwapChain);
        currentSwapChain->imageRes[currentSwapChain->currentImageIndex].lastUse =
                QVkSwapChain::ImageResources::ScImageUseRender;
        if (currentSwapChain->shadingRateMapView) {
            QVkTexture *texD = QRHI_RES(QVkShadingRateMap, currentSwapChain->shadingRateMap())->texture;
            QRhiPassResourceTracker &passResTracker(cbD->passResTrackers[cbD->currentPassResTrackerIndex]);
            trackedRegisterTexture(&passResTracker, texD,
                                   QRhiPassResourceTracker::TexShadingRate,
                                   QRhiPassResourceTracker::TexColorOutputStage);
            texD->lastActiveFrameSlot = currentFrameSlot;
        }
        break;
    case QRhiResource::TextureRenderTarget:
    {
        QVkTextureRenderTarget *rtTex = QRHI_RES(QVkTextureRenderTarget, rt);
        rtD = &rtTex->d;
        activateTextureRenderTarget(cbD, rtTex);
    }
        break;
    default:
        Q_UNREACHABLE();
        break;
    }

    cbD->recordingPass = QVkCommandBuffer::RenderPass;
    cbD->passUsesSecondaryCb = flags.testFlag(QRhiCommandBuffer::ExternalContent);
    cbD->currentTarget = rt;

    // No copy operations or image layout transitions allowed after this point
    // (up until endPass) as we are going to begin the renderpass.

    VkRenderPassBeginInfo rpBeginInfo = {};
    rpBeginInfo.sType = VK_STRUCTURE_TYPE_RENDER_PASS_BEGIN_INFO;
    rpBeginInfo.renderPass = rtD->rp->rp;
    rpBeginInfo.framebuffer = rtD->fb;
    rpBeginInfo.renderArea.extent.width = uint32_t(rtD->pixelSize.width());
    rpBeginInfo.renderArea.extent.height = uint32_t(rtD->pixelSize.height());

    const bool rpHasAnyClearOp = std::any_of(rtD->rp->attDescs.cbegin(), rtD->rp->attDescs.cend(),
                                             [](const VkAttachmentDescription &attDesc) {
        return (attDesc.loadOp == VK_ATTACHMENT_LOAD_OP_CLEAR
                || attDesc.stencilLoadOp == VK_ATTACHMENT_LOAD_OP_CLEAR);
    });

    QVarLengthArray<VkClearValue, (QVkRenderTargetData::MAX_COLOR_ATTACHMENTS + 1) * 2 + 1> cvs;
    if (rpHasAnyClearOp) {
        for (int i = 0; i < rtD->colorAttCount; ++i) {
            VkClearValue cv = {};
            cv.color = { { colorClearValue.redF(), colorClearValue.greenF(), colorClearValue.blueF(),
                           colorClearValue.alphaF() } };
            cvs.append(cv);
        }
        for (int i = 0; i < rtD->dsAttCount; ++i) {
            VkClearValue cv = {};
            cv.depthStencil = { depthStencilClearValue.depthClearValue(), depthStencilClearValue.stencilClearValue() };
            cvs.append(cv);
        }
        for (int i = 0; i < rtD->resolveAttCount; ++i) {
            VkClearValue cv = {};
            cv.color = { { colorClearValue.redF(), colorClearValue.greenF(), colorClearValue.blueF(),
                           colorClearValue.alphaF() } };
            cvs.append(cv);
        }
        for (int i = 0; i < rtD->dsResolveAttCount; ++i) {
            VkClearValue cv = {};
            cv.depthStencil = { depthStencilClearValue.depthClearValue(), depthStencilClearValue.stencilClearValue() };
            cvs.append(cv);
        }
        for (int i = 0; i < rtD->shadingRateAttCount; ++i) {
            VkClearValue cv = {};
            cv.color = { { 0.0f, 0.0f, 0.0f, 0.0f } };
            cvs.append(cv);
        }
    }
    Q_ASSERT(!rpHasAnyClearOp || cvs.size() == rtD->rp->attDescs.size());
    rpBeginInfo.clearValueCount = uint32_t(cvs.size());

    QVkCommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QVkCommandBuffer::Command::BeginRenderPass;
    cmd.args.beginRenderPass.desc = rpBeginInfo;
    cmd.args.beginRenderPass.clearValueIndex = cbD->pools.clearValue.size();
    cmd.args.beginRenderPass.useSecondaryCb = cbD->passUsesSecondaryCb;
    cbD->pools.clearValue.append(cvs.constData(), cvs.size());

    if (cbD->passUsesSecondaryCb)
        cbD->activeSecondaryCbStack.append(startSecondaryCommandBuffer(rtD));

    if (cbD->hasShadingRateSet) {
        QVkCommandBuffer::Command &rateCmd(cbD->commands.get());
        rateCmd.cmd = QVkCommandBuffer::Command::SetShadingRate;
        rateCmd.args.setShadingRate.w = 1;
        rateCmd.args.setShadingRate.h = 1;
    }

    cbD->resetPerPassState();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3494, as _ZN10QRhiVulkan7endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiVulkan::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::RenderPass);

    if (cbD->passUsesSecondaryCb) {
        VkCommandBuffer secondaryCb = cbD->activeSecondaryCbStack.last();
        cbD->activeSecondaryCbStack.removeLast();
        endAndEnqueueSecondaryCommandBuffer(secondaryCb, cbD);
    }

    QVkCommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QVkCommandBuffer::Command::EndRenderPass;

    cbD->recordingPass = QVkCommandBuffer::NoPass;
    cbD->currentTarget = nullptr;

    if (resourceUpdates)
        enqueueResourceUpdates(cbD, resourceUpdates);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6432, as _ZN10QRhiVulkan14setShadingRateEP17QRhiCommandBufferRK5QSize
inline void QRhiVulkan::setShadingRate(QRhiCommandBuffer *cb, const QSize &coarsePixelSize)
{
#ifdef VK_KHR_fragment_shading_rate
    if (!vkCmdSetFragmentShadingRateKHR)
        return;

    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::RenderPass);
    Q_ASSERT(!cbD->currentGraphicsPipeline || QRHI_RES(QVkGraphicsPipeline, cbD->currentGraphicsPipeline)->m_flags.testFlag(QRhiGraphicsPipeline::UsesShadingRate));

    VkFragmentShadingRateCombinerOpKHR ops[2] = {
        VK_FRAGMENT_SHADING_RATE_COMBINER_OP_MAX_KHR,
        VK_FRAGMENT_SHADING_RATE_COMBINER_OP_MAX_KHR
    };
    VkExtent2D size = { uint32_t(coarsePixelSize.width()), uint32_t(coarsePixelSize.height()) };
    if (cbD->passUsesSecondaryCb) {
        vkCmdSetFragmentShadingRateKHR(cbD->activeSecondaryCbStack.last(), &size, ops);
    } else {
        QVkCommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QVkCommandBuffer::Command::SetShadingRate;
        cmd.args.setShadingRate.w = size.width;
        cmd.args.setShadingRate.h = size.height;
    }
    if (coarsePixelSize.width() != 1 || coarsePixelSize.height() != 1)
        cbD->hasShadingRateSet = true;
#else
    Q_UNUSED(cb);
    Q_UNUSED(coarsePixelSize);
#endif
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6609, as _ZN10QRhiVulkan14debugMarkBeginEP17QRhiCommandBufferRK10QByteArray
inline void QRhiVulkan::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray &name)
{
#ifdef VK_EXT_debug_utils
    if (!debugMarkers || !caps.debugUtils)
        return;

    VkDebugUtilsLabelEXT label = {};
    label.sType = VK_STRUCTURE_TYPE_DEBUG_UTILS_LABEL_EXT;

    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    if (cbD->recordingPass != QVkCommandBuffer::NoPass && cbD->passUsesSecondaryCb) {
        label.pLabelName = name.constData();
        vkCmdBeginDebugUtilsLabelEXT(cbD->activeSecondaryCbStack.last(), &label);
    } else {
        QVkCommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QVkCommandBuffer::Command::DebugMarkerBegin;
        cmd.args.debugMarkerBegin.label = label;
        cmd.args.debugMarkerBegin.labelNameIndex = cbD->pools.debugMarkerData.size();
        cbD->pools.debugMarkerData.append(name);
    }
#else
    Q_UNUSED(cb);
    Q_UNUSED(name);
#endif
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6635, as _ZN10QRhiVulkan12debugMarkEndEP17QRhiCommandBuffer
inline void QRhiVulkan::debugMarkEnd(QRhiCommandBuffer *cb)
{
#ifdef VK_EXT_debug_utils
    if (!debugMarkers || !caps.debugUtils)
        return;

    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    if (cbD->recordingPass != QVkCommandBuffer::NoPass && cbD->passUsesSecondaryCb) {
        vkCmdEndDebugUtilsLabelEXT(cbD->activeSecondaryCbStack.last());
    } else {
        QVkCommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QVkCommandBuffer::Command::DebugMarkerEnd;
    }
#else
    Q_UNUSED(cb);
#endif
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6653, as _ZN10QRhiVulkan12debugMarkMsgEP17QRhiCommandBufferRK10QByteArray
inline void QRhiVulkan::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray &msg)
{
#ifdef VK_EXT_debug_utils
    if (!debugMarkers || !caps.debugUtils)
        return;

    VkDebugUtilsLabelEXT label = {};
    label.sType = VK_STRUCTURE_TYPE_DEBUG_UTILS_LABEL_EXT;

    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    if (cbD->recordingPass != QVkCommandBuffer::NoPass && cbD->passUsesSecondaryCb) {
        label.pLabelName = msg.constData();
        vkCmdInsertDebugUtilsLabelEXT(cbD->activeSecondaryCbStack.last(), &label);
    } else {
        QVkCommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QVkCommandBuffer::Command::DebugMarkerInsert;
        cmd.args.debugMarkerInsert.label = label;
        cmd.args.debugMarkerInsert.labelNameIndex = cbD->pools.debugMarkerData.size();
        cbD->pools.debugMarkerData.append(msg);
    }
#else
    Q_UNUSED(cb);
    Q_UNUSED(msg);
#endif
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3515, as _ZN10QRhiVulkan16beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE
inline void QRhiVulkan::beginComputePass(QRhiCommandBuffer *cb,
                                  QRhiResourceUpdateBatch *resourceUpdates,
                                  QRhiCommandBuffer::BeginPassFlags flags)
{
    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::NoPass);

    if (resourceUpdates)
        enqueueResourceUpdates(cbD, resourceUpdates);

    enqueueTransitionPassResources(cbD);

    cbD->recordingPass = QVkCommandBuffer::ComputePass;
    cbD->passUsesSecondaryCb = flags.testFlag(QRhiCommandBuffer::ExternalContent);

    cbD->computePassState.reset();

    if (cbD->passUsesSecondaryCb)
        cbD->activeSecondaryCbStack.append(startSecondaryCommandBuffer());

    cbD->resetPerPassState();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3538, as _ZN10QRhiVulkan14endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiVulkan::endComputePass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::ComputePass);

    if (cbD->passUsesSecondaryCb) {
        VkCommandBuffer secondaryCb = cbD->activeSecondaryCbStack.last();
        cbD->activeSecondaryCbStack.removeLast();
        endAndEnqueueSecondaryCommandBuffer(secondaryCb, cbD);
    }

    cbD->recordingPass = QVkCommandBuffer::NoPass;

    if (resourceUpdates)
        enqueueResourceUpdates(cbD, resourceUpdates);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6679, as _ZN10QRhiVulkan13nativeHandlesEP17QRhiCommandBuffer
inline const QRhiNativeHandles *QRhiVulkan::nativeHandles(QRhiCommandBuffer *cb)
{
    return QRHI_RES(QVkCommandBuffer, cb)->nativeHandles();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6757, as _ZN10QRhiVulkan20lastCompletedGpuTimeEP17QRhiCommandBuffer
inline double QRhiVulkan::lastCompletedGpuTime(QRhiCommandBuffer *cb)
{
    QVkCommandBuffer *cbD = QRHI_RES(QVkCommandBuffer, cb);
    return cbD->lastGpuTime;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5462, as _ZNK10QRhiVulkan13ubufAlignmentEv
inline int QRhiVulkan::ubufAlignment() const
{
    return int(ubufAlign); // typically 256 (bytes)
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5467, as _ZNK10QRhiVulkan18isYUpInFramebufferEv
inline bool QRhiVulkan::isYUpInFramebuffer() const
{
    return false;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5472, as _ZNK10QRhiVulkan10isYUpInNDCEv
inline bool QRhiVulkan::isYUpInNDC() const
{
    return false;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5477, as _ZNK10QRhiVulkan20isClipDepthZeroToOneEv
inline bool QRhiVulkan::isClipDepthZeroToOne() const
{
    return true;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5482, as _ZNK10QRhiVulkan19clipSpaceCorrMatrixEv
inline QMatrix4x4 QRhiVulkan::clipSpaceCorrMatrix() const
{
    // See https://matthewwellings.com/blog/the-new-vulkan-coordinate-system/

    static QMatrix4x4 m;
    if (m.isIdentity()) {
        // NB the ctor takes row-major
        m = QMatrix4x4(1.0f, 0.0f, 0.0f, 0.0f,
                       0.0f, -1.0f, 0.0f, 0.0f,
                       0.0f, 0.0f, 0.5f, 0.5f,
                       0.0f, 0.0f, 0.0f, 1.0f);
    }
    return m;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5523, as _ZNK10QRhiVulkan18isFeatureSupportedEN4QRhi7FeatureE
inline bool QRhiVulkan::isFeatureSupported(QRhi::Feature feature) const
{
    switch (feature) {
    case QRhi::MultisampleTexture:
        return true;
    case QRhi::MultisampleRenderBuffer:
        return true;
    case QRhi::DebugMarkers:
        return caps.debugUtils;
    case QRhi::Timestamps:
        return timestampValidBits != 0;
    case QRhi::Instancing:
        return true;
    case QRhi::CustomInstanceStepRate:
        return caps.vertexAttribDivisor;
    case QRhi::PrimitiveRestart:
        return true;
    case QRhi::NonDynamicUniformBuffers:
        return true;
    case QRhi::NonFourAlignedEffectiveIndexBufferOffset:
        return true;
    case QRhi::NPOTTextureRepeat:
        return true;
    case QRhi::RedOrAlpha8IsRed:
        return true;
    case QRhi::ElementIndexUint:
        return true;
    case QRhi::Compute:
        return caps.compute;
    case QRhi::WideLines:
        return caps.wideLines;
    case QRhi::VertexShaderPointSize:
        return true;
    case QRhi::BaseVertex:
        return true;
    case QRhi::BaseInstance:
        return true;
    case QRhi::TriangleFanTopology:
        return true;
    case QRhi::ReadBackNonUniformBuffer:
        return true;
    case QRhi::ReadBackNonBaseMipLevel:
        return true;
    case QRhi::TexelFetch:
        return true;
    case QRhi::RenderToNonBaseMipLevel:
        return true;
    case QRhi::IntAttributes:
        return true;
    case QRhi::ScreenSpaceDerivatives:
        return true;
    case QRhi::ReadBackAnyTextureFormat:
        return true;
    case QRhi::PipelineCacheDataLoadSave:
        return true;
    case QRhi::ImageDataStride:
        return true;
    case QRhi::RenderBufferImport:
        return false;
    case QRhi::ThreeDimensionalTextures:
        return true;
    case QRhi::RenderTo3DTextureSlice:
        return caps.texture3DSliceAs2D;
    case QRhi::TextureArrays:
        return true;
    case QRhi::Tessellation:
        return caps.tessellation;
    case QRhi::GeometryShader:
        return caps.geometryShader;
    case QRhi::TextureArrayRange:
        return true;
    case QRhi::NonFillPolygonMode:
        return caps.nonFillPolygonMode;
    case QRhi::OneDimensionalTextures:
        return true;
    case QRhi::OneDimensionalTextureMipmaps:
        return true;
    case QRhi::HalfAttributes:
        return true;
    case QRhi::RenderToOneDimensionalTexture:
        return true;
    case QRhi::ThreeDimensionalTextureMipmaps:
        return true;
    case QRhi::MultiView:
        return caps.multiView;
    case QRhi::TextureViewFormat:
        return true;
    case QRhi::ResolveDepthStencil:
        return caps.renderPass2KHR && caps.depthStencilResolveKHR;
    case QRhi::VariableRateShading:
        return caps.renderPass2KHR && caps.perDrawShadingRate;
    case QRhi::VariableRateShadingMap:
    case QRhi::VariableRateShadingMapWithTexture:
        return caps.renderPass2KHR && caps.imageBasedShadingRate;
    case QRhi::PerRenderTargetBlending:
    case QRhi::SampleVariables:
        return true;
    case QRhi::InstanceIndexIncludesBaseInstance:
        return true;
    case QRhi::DepthClamp:
        return caps.depthClamp;
    case QRhi::DrawIndirect:
        return true; // available in Vulkan 1.0
    case QRhi::DrawIndirectMulti:
        return caps.drawIndirectMulti;
    case QRhi::ShaderDrawParameters:
        return caps.shaderDrawParameters;
    default:
        Q_UNREACHABLE_RETURN(false);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5635, as _ZNK10QRhiVulkan13resourceLimitEN4QRhi13ResourceLimitE
inline int QRhiVulkan::resourceLimit(QRhi::ResourceLimit limit) const
{
    switch (limit) {
    case QRhi::TextureSizeMin:
        return 1;
    case QRhi::TextureSizeMax:
        return int(physDevProperties.limits.maxImageDimension2D);
    case QRhi::MaxColorAttachments:
        return int(physDevProperties.limits.maxColorAttachments);
    case QRhi::FramesInFlight:
        return QVK_FRAMES_IN_FLIGHT;
    case QRhi::MaxAsyncReadbackFrames:
        return QVK_FRAMES_IN_FLIGHT;
    case QRhi::MaxThreadGroupsPerDimension:
        return int(qMin(physDevProperties.limits.maxComputeWorkGroupCount[0],
                   qMin(physDevProperties.limits.maxComputeWorkGroupCount[1],
                        physDevProperties.limits.maxComputeWorkGroupCount[2])));
    case QRhi::MaxThreadsPerThreadGroup:
        return int(physDevProperties.limits.maxComputeWorkGroupInvocations);
    case QRhi::MaxThreadGroupX:
        return int(physDevProperties.limits.maxComputeWorkGroupSize[0]);
    case QRhi::MaxThreadGroupY:
        return int(physDevProperties.limits.maxComputeWorkGroupSize[1]);
    case QRhi::MaxThreadGroupZ:
        return int(physDevProperties.limits.maxComputeWorkGroupSize[2]);
    case QRhi::TextureArraySizeMax:
        return int(physDevProperties.limits.maxImageArrayLayers);
    case QRhi::MaxUniformBufferRange:
        return int(qMin<uint32_t>(INT_MAX, physDevProperties.limits.maxUniformBufferRange));
    case QRhi::MaxVertexInputs:
        return physDevProperties.limits.maxVertexInputAttributes;
    case QRhi::MaxVertexOutputs:
        return physDevProperties.limits.maxVertexOutputComponents / 4;
    case QRhi::ShadingRateImageTileSize:
        return caps.imageBasedShadingRateTileSize;
    default:
        Q_UNREACHABLE_RETURN(0);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5675, as _ZN10QRhiVulkan13nativeHandlesEv
inline const QRhiNativeHandles *QRhiVulkan::nativeHandles()
{
    return &nativeHandlesStruct;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5680, as _ZNK10QRhiVulkan10driverInfoEv
inline QRhiDriverInfo QRhiVulkan::driverInfo() const
{
    return driverInfoStruct;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5705, as _ZN10QRhiVulkan35makeThreadLocalNativeContextCurrentEv
inline bool QRhiVulkan::makeThreadLocalNativeContextCurrent()
{
    // not applicable
    return false;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5711, as _ZN10QRhiVulkan20setQueueSubmitParamsEP17QRhiNativeHandles
inline void QRhiVulkan::setQueueSubmitParams(QRhiNativeHandles *params)
{
    QRhiVulkanQueueSubmitParams *sp = static_cast<QRhiVulkanQueueSubmitParams *>(params);
    if (!sp)
        return;

    waitSemaphoresForQueueSubmit.clear();
    if (sp->waitSemaphoreCount)
        waitSemaphoresForQueueSubmit.append(sp->waitSemaphores, sp->waitSemaphoreCount);

    signalSemaphoresForQueueSubmit.clear();
    if (sp->signalSemaphoreCount)
        signalSemaphoresForQueueSubmit.append(sp->signalSemaphores, sp->signalSemaphoreCount);

    waitSemaphoresForPresent.clear();
    if (sp->presentWaitSemaphoreCount)
        waitSemaphoresForPresent.append(sp->presentWaitSemaphores, sp->presentWaitSemaphoreCount);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5730, as _ZN10QRhiVulkan22releaseCachedResourcesEv
inline void QRhiVulkan::releaseCachedResources()
{
    releaseCachedResourcesCalledBeforeFrameStart = true;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5735, as _ZNK10QRhiVulkan12isDeviceLostEv
inline bool QRhiVulkan::isDeviceLost() const
{
    return deviceLost;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5007, as _ZN10QRhiVulkan30enqueueTransitionPassResourcesEP16QVkCommandBuffer
inline void QRhiVulkan::enqueueTransitionPassResources(QVkCommandBuffer *cbD)
{
    cbD->passResTrackers.emplace_back();
    cbD->currentPassResTrackerIndex = cbD->passResTrackers.size() - 1;

    QVkCommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QVkCommandBuffer::Command::TransitionPassResources;
    cmd.args.transitionResources.trackerIndex = cbD->passResTrackers.size() - 1;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3998, as _ZN10QRhiVulkan27depthStencilExplicitBarrierEP16QVkCommandBufferP15QVkRenderBuffer
inline void QRhiVulkan::depthStencilExplicitBarrier(QVkCommandBuffer *cbD, QVkRenderBuffer *rbD)
{
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::NoPass);

    VkImageMemoryBarrier barrier = {};
    barrier.sType = VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER;
    barrier.subresourceRange.aspectMask = VK_IMAGE_ASPECT_DEPTH_BIT | VK_IMAGE_ASPECT_STENCIL_BIT;
    barrier.subresourceRange.baseMipLevel = 0;
    barrier.subresourceRange.levelCount = VK_REMAINING_MIP_LEVELS;
    barrier.subresourceRange.baseArrayLayer = 0;
    barrier.subresourceRange.layerCount = VK_REMAINING_ARRAY_LAYERS;
    barrier.oldLayout = VK_IMAGE_LAYOUT_UNDEFINED;
    barrier.newLayout = VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL;
    barrier.srcAccessMask = VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT;
    barrier.dstAccessMask = VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_READ_BIT
        | VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT;
    barrier.image = rbD->image;

    const VkPipelineStageFlags stages = VK_PIPELINE_STAGE_EARLY_FRAGMENT_TESTS_BIT
        | VK_PIPELINE_STAGE_LATE_FRAGMENT_TESTS_BIT;

    QVkCommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QVkCommandBuffer::Command::ImageBarrier;
    cmd.args.imageBarrier.srcStageMask = stages;
    cmd.args.imageBarrier.dstStageMask = stages;
    cmd.args.imageBarrier.count = 1;
    cmd.args.imageBarrier.index = cbD->pools.imageBarrier.size();
    cbD->pools.imageBarrier.append(barrier);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 2677, as _ZN10QRhiVulkan27elapsedSecondsFromTimestampEPyPb
inline double QRhiVulkan::elapsedSecondsFromTimestamp(quint64 timestamp[2], bool *ok)
{
    quint64 mask = 0;
    for (quint64 i = 0; i < timestampValidBits; i += 8)
        mask |= 0xFFULL << i;
    const quint64 ts0 = timestamp[0] & mask;
    const quint64 ts1 = timestamp[1] & mask;
    const float nsecsPerTick = physDevProperties.limits.timestampPeriod;
    if (!qFuzzyIsNull(nsecsPerTick)) {
        const float elapsedMs = float(ts1 - ts0) * nsecsPerTick / 1000000.0f;
        const double elapsedSec = elapsedMs / 1000.0;
        *ok = true;
        return elapsedSec;
    }
    *ok = false;
    return 0;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 4192, as _ZNK10QRhiVulkan24printDeviceLossErrorInfoEv
inline void QRhiVulkan::printDeviceLossErrorInfo() const
{
#ifdef VK_EXT_device_fault
    if (!dev || !caps.deviceFault || !vkGetDeviceFaultInfoEXT)
        return;

    VkDeviceFaultCountsEXT faultCounts{};
    faultCounts.sType = VK_STRUCTURE_TYPE_DEVICE_FAULT_COUNTS_EXT;
    faultCounts.pNext = nullptr;

    VkResult result = vkGetDeviceFaultInfoEXT(dev, &faultCounts, nullptr);
    if (result != VK_SUCCESS && result != VK_INCOMPLETE) {
        qWarning("vkGetDeviceFaultInfoEXT failed with %d", result);
        return;
    }
    faultCounts.vendorBinarySize = 0;

    const auto numAddressInfos = faultCounts.addressInfoCount;
    const auto addressInfos
        = q20::make_unique_for_overwrite<VkDeviceFaultAddressInfoEXT[]>(numAddressInfos);

    const auto numVendorInfos = faultCounts.vendorInfoCount;
    const auto vendorInfos
        = q20::make_unique_for_overwrite<VkDeviceFaultVendorInfoEXT[]>(numVendorInfos);

    VkDeviceFaultInfoEXT info{};
    info.sType             = VK_STRUCTURE_TYPE_DEVICE_FAULT_INFO_EXT;
    info.pNext             = nullptr;
    info.pAddressInfos     = numAddressInfos ? addressInfos.get() : nullptr;
    info.pVendorInfos      = numVendorInfos  ? vendorInfos.get()  : nullptr;
    info.pVendorBinaryData = nullptr;

    result = vkGetDeviceFaultInfoEXT(dev, &faultCounts, &info);
    if (result != VK_SUCCESS && result != VK_INCOMPLETE) {
        qWarning("vkGetDeviceFaultInfoEXT failed with %d", result);
        return;
    }

    const char *desc = info.description[0] ? info.description : "n/a";
    qWarning("VK_ERROR_DEVICE_LOST (VK_EXT_device_fault): %u address infos, %u vendor infos, %llu bytes vendor binary: %s",
             faultCounts.addressInfoCount,
             faultCounts.vendorInfoCount,
             (unsigned long long)faultCounts.vendorBinarySize,
             desc);

    for (uint32_t i = 0; i < faultCounts.addressInfoCount; ++i) {
        const auto &a = addressInfos[i];
        auto addressTypeString = [](const VkDeviceFaultAddressTypeEXT type) {
            switch (type) {
            case VK_DEVICE_FAULT_ADDRESS_TYPE_NONE_EXT: return "NONE";
            case VK_DEVICE_FAULT_ADDRESS_TYPE_READ_INVALID_EXT: return "READ_INVALID";
            case VK_DEVICE_FAULT_ADDRESS_TYPE_WRITE_INVALID_EXT: return "WRITE_INVALID";
            case VK_DEVICE_FAULT_ADDRESS_TYPE_EXECUTE_INVALID_EXT: return "EXECUTE_INVALID";
            case VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_UNKNOWN_EXT: return "INSTRUCTION_POINTER_UNKNOWN";
            case VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_INVALID_EXT: return "INSTRUCTION_POINTER_INVALID";
            case VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_FAULT_EXT: return "INSTRUCTION_POINTER_FAULT";
            default: return "UNKNOWN";
            };
        };
        qWarning("  AddressInfo[%02u]: type=%s addr=0x%llx precision=%llu",
                 i,
                 addressTypeString(a.addressType),
                 (unsigned long long)a.reportedAddress,
                 (unsigned long long)a.addressPrecision);
    }

    for (uint32_t i = 0; i < faultCounts.vendorInfoCount; ++i) {
        const auto &v = vendorInfos[i];
        qWarning("  VendorInfo[%02u]: code=%llu data=%llu desc=%s",
                 i,
                 (unsigned long long)v.vendorFaultCode,
                 (unsigned long long)v.vendorFaultData,
                 v.description);
    }
#endif // VK_EXT_device_fault
}
//  -----------------------------------------------------------------------

//  A QRhiVulkan that Python can take functions over in. Every QRhiVulkan
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQRhiVulkanCall0)(const void *, int, int *);
typedef void (*CuteQRhiVulkanCall1)(const void *, int *);
typedef const QList<QRhiAdapter *> * (*CuteQRhiVulkanCall2)(const void *, QRhiNativeHandles *, int *);
typedef void * (*CuteQRhiVulkanCall3)(const void *, int *);
typedef void * (*CuteQRhiVulkanCall4)(const void *, int *);
typedef void * (*CuteQRhiVulkanCall5)(const void *, int *);
typedef void * (*CuteQRhiVulkanCall6)(const void *, int, int, quint32, int *);
typedef void * (*CuteQRhiVulkanCall7)(const void *, int, const QSize *, int, int, int, int *);
typedef void * (*CuteQRhiVulkanCall8)(const void *, int, const QSize *, int, int, int, int, int *);
typedef void * (*CuteQRhiVulkanCall9)(const void *, int, int, int, int, int, int, int *);
typedef void * (*CuteQRhiVulkanCall10)(const void *, const QRhiTextureRenderTargetDescription *, int, int *);
typedef void * (*CuteQRhiVulkanCall11)(const void *, int *);
typedef void * (*CuteQRhiVulkanCall12)(const void *, int *);
typedef int (*CuteQRhiVulkanCall13)(const void *, QRhiSwapChain *, int, int *);
typedef int (*CuteQRhiVulkanCall14)(const void *, QRhiSwapChain *, int, int *);
typedef int (*CuteQRhiVulkanCall15)(const void *, QRhiCommandBuffer **, int, int *);
typedef int (*CuteQRhiVulkanCall16)(const void *, int, int *);
typedef int (*CuteQRhiVulkanCall17)(const void *, int *);
typedef void (*CuteQRhiVulkanCall18)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int *);
typedef void (*CuteQRhiVulkanCall19)(const void *, QRhiCommandBuffer *, QRhiRenderTarget *, const QColor *, const QRhiDepthStencilClearValue *, QRhiResourceUpdateBatch *, int, int *);
typedef void (*CuteQRhiVulkanCall20)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int *);
typedef void (*CuteQRhiVulkanCall21)(const void *, QRhiCommandBuffer *, QRhiGraphicsPipeline *, int *);
typedef void (*CuteQRhiVulkanCall22)(const void *, QRhiCommandBuffer *, QRhiShaderResourceBindings *, int, const QRhiCommandBuffer::DynamicOffset *, int *);
typedef void (*CuteQRhiVulkanCall23)(const void *, QRhiCommandBuffer *, int, int, const QRhiCommandBuffer::VertexInput *, QRhiBuffer *, quint32, int, int *);
typedef void (*CuteQRhiVulkanCall24)(const void *, QRhiCommandBuffer *, const QRhiViewport *, int *);
typedef void (*CuteQRhiVulkanCall25)(const void *, QRhiCommandBuffer *, const QRhiScissor *, int *);
typedef void (*CuteQRhiVulkanCall26)(const void *, QRhiCommandBuffer *, const QColor *, int *);
typedef void (*CuteQRhiVulkanCall27)(const void *, QRhiCommandBuffer *, quint32, int *);
typedef void (*CuteQRhiVulkanCall28)(const void *, QRhiCommandBuffer *, const QSize *, int *);
typedef void (*CuteQRhiVulkanCall29)(const void *, QRhiCommandBuffer *, quint32, quint32, quint32, quint32, int *);
typedef void (*CuteQRhiVulkanCall30)(const void *, QRhiCommandBuffer *, quint32, quint32, quint32, qint32, quint32, int *);
typedef void (*CuteQRhiVulkanCall31)(const void *, QRhiCommandBuffer *, QRhiBuffer *, quint32, quint32, quint32, int *);
typedef void (*CuteQRhiVulkanCall32)(const void *, QRhiCommandBuffer *, QRhiBuffer *, quint32, quint32, quint32, int *);
typedef void (*CuteQRhiVulkanCall33)(const void *, QRhiCommandBuffer *, const QByteArray *, int *);
typedef void (*CuteQRhiVulkanCall34)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiVulkanCall35)(const void *, QRhiCommandBuffer *, const QByteArray *, int *);
typedef void (*CuteQRhiVulkanCall36)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int, int *);
typedef void (*CuteQRhiVulkanCall37)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int *);
typedef void (*CuteQRhiVulkanCall38)(const void *, QRhiCommandBuffer *, QRhiComputePipeline *, int *);
typedef void (*CuteQRhiVulkanCall39)(const void *, QRhiCommandBuffer *, int, int, int, int *);
typedef void * (*CuteQRhiVulkanCall40)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiVulkanCall41)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiVulkanCall42)(const void *, QRhiCommandBuffer *, int *);
typedef double (*CuteQRhiVulkanCall43)(const void *, QRhiCommandBuffer *, int *);
typedef const QList<int> * (*CuteQRhiVulkanCall44)(const void *, int *);
typedef const QList<QSize> * (*CuteQRhiVulkanCall45)(const void *, int, int *);
typedef int (*CuteQRhiVulkanCall46)(const void *, int *);
typedef bool (*CuteQRhiVulkanCall47)(const void *, int *);
typedef bool (*CuteQRhiVulkanCall48)(const void *, int *);
typedef bool (*CuteQRhiVulkanCall49)(const void *, int *);
typedef const QMatrix4x4 * (*CuteQRhiVulkanCall50)(const void *, int *);
typedef bool (*CuteQRhiVulkanCall51)(const void *, int, int, int *);
typedef bool (*CuteQRhiVulkanCall52)(const void *, int, int *);
typedef int (*CuteQRhiVulkanCall53)(const void *, int, int *);
typedef void * (*CuteQRhiVulkanCall54)(const void *, int *);
typedef const QRhiDriverInfo * (*CuteQRhiVulkanCall55)(const void *, int *);
typedef const QRhiStats * (*CuteQRhiVulkanCall56)(const void *, int *);
typedef bool (*CuteQRhiVulkanCall57)(const void *, int *);
typedef void (*CuteQRhiVulkanCall58)(const void *, QRhiNativeHandles *, int *);
typedef void (*CuteQRhiVulkanCall59)(const void *, int *);
typedef bool (*CuteQRhiVulkanCall60)(const void *, int *);
typedef const QByteArray * (*CuteQRhiVulkanCall61)(const void *, int *);
typedef void (*CuteQRhiVulkanCall62)(const void *, const QByteArray *, int *);
class CuteQRhiVulkan : public QRhiVulkan {
public:
  using QRhiVulkan::QRhiVulkan;
  CuteQRhiVulkan(const QRhiVulkan & other) : QRhiVulkan(other) {}
  void *taken[63] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18QRhiImplementation6createE6QFlagsIN4QRhi4FlagEE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation7destroyEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation29enumerateAdaptersBeforeCreateEP17QRhiNativeHandles")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation22createGraphicsPipelineEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation21createComputePipelineEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation28createShaderResourceBindingsEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation12createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation18createRenderBufferEN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13createTextureEN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS0_4FlagEE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation25createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation20createShadingRateMapEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation15createSwapChainEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation10beginFrameEP13QRhiSwapChain6QFlagsIN4QRhi14BeginFrameFlagEE")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation8endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFrameFlagEE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation19beginOffscreenFrameEPP17QRhiCommandBuffer6QFlagsIN4QRhi14BeginFrameFlagEE")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation17endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFlagEE")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation6finishEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation9beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation7endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation19setGraphicsPipelineEP17QRhiCommandBufferP20QRhiGraphicsPipeline")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation18setShaderResourcesEP17QRhiCommandBufferP26QRhiShaderResourceBindingsiPKSt4pairIijE")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14setVertexInputEP17QRhiCommandBufferiiPKSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation11setViewportEP17QRhiCommandBufferRK12QRhiViewport")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation10setScissorEP17QRhiCommandBufferRK11QRhiScissor")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation17setBlendConstantsEP17QRhiCommandBufferRK6QColor")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13setStencilRefEP17QRhiCommandBufferj")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14setShadingRateEP17QRhiCommandBufferRK5QSize")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation4drawEP17QRhiCommandBufferjjjj")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation11drawIndexedEP17QRhiCommandBufferjjjij")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation12drawIndirectEP17QRhiCommandBufferP10QRhiBufferjjj")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation19drawIndexedIndirectEP17QRhiCommandBufferP10QRhiBufferjjj")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14debugMarkBeginEP17QRhiCommandBufferRK10QByteArray")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation12debugMarkEndEP17QRhiCommandBuffer")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation12debugMarkMsgEP17QRhiCommandBufferRK10QByteArray")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation16beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation18setComputePipelineEP17QRhiCommandBufferP19QRhiComputePipeline")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation8dispatchEP17QRhiCommandBufferiii")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13nativeHandlesEP17QRhiCommandBuffer")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13beginExternalEP17QRhiCommandBuffer")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation11endExternalEP17QRhiCommandBuffer")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation20lastCompletedGpuTimeEP17QRhiCommandBuffer")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation21supportedSampleCountsEv")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation21supportedShadingRatesEi")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation13ubufAlignmentEv")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation18isYUpInFramebufferEv")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation10isYUpInNDCEv")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation20isClipDepthZeroToOneEv")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation19clipSpaceCorrMatrixEv")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation24isTextureFormatSupportedEN11QRhiTexture6FormatE6QFlagsINS0_4FlagEE")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation18isFeatureSupportedEN4QRhi7FeatureE")) {
      taken[52] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation13resourceLimitEN4QRhi13ResourceLimitE")) {
      taken[53] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13nativeHandlesEv")) {
      taken[54] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation10driverInfoEv")) {
      taken[55] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation10statisticsEv")) {
      taken[56] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation35makeThreadLocalNativeContextCurrentEv")) {
      taken[57] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation20setQueueSubmitParamsEP17QRhiNativeHandles")) {
      taken[58] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation22releaseCachedResourcesEv")) {
      taken[59] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation12isDeviceLostEv")) {
      taken[60] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation17pipelineCacheDataEv")) {
      taken[61] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation20setPipelineCacheDataERK10QByteArray")) {
      taken[62] = call;
      return true;
    }
    return false;
  }

  //  bool QRhiVulkan::create(QRhi::Flags flags)
  bool create(QRhi::Flags flags) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall0 cuteCall = reinterpret_cast<CuteQRhiVulkanCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::create(flags);
  }

  //  void QRhiVulkan::destroy()
  void destroy() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall1 cuteCall = reinterpret_cast<CuteQRhiVulkanCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::destroy();
  }

  //  QRhi::AdapterList
  //      QRhiVulkan::enumerateAdaptersBeforeCreate(QRhiNativeHandles
  //      *nativeHandles) const
  QRhi::AdapterList enumerateAdaptersBeforeCreate(
      QRhiNativeHandles *nativeHandles) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall2 cuteCall = reinterpret_cast<CuteQRhiVulkanCall2>(taken[2]);
      const QList<QRhiAdapter *> * cuteGiven = cuteCall(this, nativeHandles, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiVulkan::enumerateAdaptersBeforeCreate(nativeHandles);
  }

  //  QRhiGraphicsPipeline *QRhiVulkan::createGraphicsPipeline()
  QRhiGraphicsPipeline *createGraphicsPipeline() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall3 cuteCall = reinterpret_cast<CuteQRhiVulkanCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiGraphicsPipeline *>(cuteGiven);
    }
    return QRhiVulkan::createGraphicsPipeline();
  }

  //  QRhiComputePipeline *QRhiVulkan::createComputePipeline()
  QRhiComputePipeline *createComputePipeline() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall4 cuteCall = reinterpret_cast<CuteQRhiVulkanCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiComputePipeline *>(cuteGiven);
    }
    return QRhiVulkan::createComputePipeline();
  }

  //  QRhiShaderResourceBindings
  //      *QRhiVulkan::createShaderResourceBindings()
  QRhiShaderResourceBindings *createShaderResourceBindings() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall5 cuteCall = reinterpret_cast<CuteQRhiVulkanCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiShaderResourceBindings *>(cuteGiven);
    }
    return QRhiVulkan::createShaderResourceBindings();
  }

  //  QRhiBuffer *QRhiVulkan::createBuffer(QRhiBuffer::Type type,
  //      QRhiBuffer::UsageFlags usage, quint32 size)
  QRhiBuffer *createBuffer(
      QRhiBuffer::Type type,
      QRhiBuffer::UsageFlags usage,
      quint32 size) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall6 cuteCall = reinterpret_cast<CuteQRhiVulkanCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, static_cast<int>(type), static_cast<int>(usage.toInt()), size, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiBuffer *>(cuteGiven);
    }
    return QRhiVulkan::createBuffer(type, usage, size);
  }

  //  QRhiRenderBuffer
  //      *QRhiVulkan::createRenderBuffer(QRhiRenderBuffer::Type type,
  //      const QSize &pixelSize, int sampleCount, QRhiRenderBuffer::Flags
  //      flags, QRhiTexture::Format backingFormatHint)
  QRhiRenderBuffer *createRenderBuffer(
      QRhiRenderBuffer::Type type,
      const QSize &pixelSize,
      int sampleCount,
      QRhiRenderBuffer::Flags flags,
      QRhiTexture::Format backingFormatHint) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall7 cuteCall = reinterpret_cast<CuteQRhiVulkanCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, static_cast<int>(type), &pixelSize, sampleCount, static_cast<int>(flags.toInt()), static_cast<int>(backingFormatHint), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiRenderBuffer *>(cuteGiven);
    }
    return QRhiVulkan::createRenderBuffer(type, pixelSize, sampleCount, flags, backingFormatHint);
  }

  //  QRhiTexture *QRhiVulkan::createTexture(QRhiTexture::Format format,
  //      const QSize &pixelSize, int depth, int arraySize, int
  //      sampleCount, QRhiTexture::Flags flags)
  QRhiTexture *createTexture(
      QRhiTexture::Format format,
      const QSize &pixelSize,
      int depth,
      int arraySize,
      int sampleCount,
      QRhiTexture::Flags flags) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall8 cuteCall = reinterpret_cast<CuteQRhiVulkanCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, static_cast<int>(format), &pixelSize, depth, arraySize, sampleCount, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiTexture *>(cuteGiven);
    }
    return QRhiVulkan::createTexture(format, pixelSize, depth, arraySize, sampleCount, flags);
  }

  //  QRhiSampler *QRhiVulkan::createSampler(QRhiSampler::Filter magFilter,
  //      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
  //      QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
  //      QRhiSampler::AddressMode w)
  QRhiSampler *createSampler(
      QRhiSampler::Filter magFilter,
      QRhiSampler::Filter minFilter,
      QRhiSampler::Filter mipmapMode,
      QRhiSampler::AddressMode u,
      QRhiSampler::AddressMode v,
      QRhiSampler::AddressMode w) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall9 cuteCall = reinterpret_cast<CuteQRhiVulkanCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, static_cast<int>(magFilter), static_cast<int>(minFilter), static_cast<int>(mipmapMode), static_cast<int>(u), static_cast<int>(v), static_cast<int>(w), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiSampler *>(cuteGiven);
    }
    return QRhiVulkan::createSampler(magFilter, minFilter, mipmapMode, u, v, w);
  }

  //  QRhiTextureRenderTarget *QRhiVulkan::createTextureRenderTarget(const
  //      QRhiTextureRenderTargetDescription &desc,
  //      QRhiTextureRenderTarget::Flags flags)
  QRhiTextureRenderTarget *createTextureRenderTarget(
      const QRhiTextureRenderTargetDescription &desc,
      QRhiTextureRenderTarget::Flags flags) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall10 cuteCall = reinterpret_cast<CuteQRhiVulkanCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &desc, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiTextureRenderTarget *>(cuteGiven);
    }
    return QRhiVulkan::createTextureRenderTarget(desc, flags);
  }

  //  QRhiShadingRateMap *QRhiVulkan::createShadingRateMap()
  QRhiShadingRateMap *createShadingRateMap() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall11 cuteCall = reinterpret_cast<CuteQRhiVulkanCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiShadingRateMap *>(cuteGiven);
    }
    return QRhiVulkan::createShadingRateMap();
  }

  //  QRhiSwapChain *QRhiVulkan::createSwapChain()
  QRhiSwapChain *createSwapChain() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall12 cuteCall = reinterpret_cast<CuteQRhiVulkanCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiSwapChain *>(cuteGiven);
    }
    return QRhiVulkan::createSwapChain();
  }

  //  QRhi::FrameOpResult QRhiVulkan::beginFrame(QRhiSwapChain *swapChain,
  //      QRhi::BeginFrameFlags flags)
  QRhi::FrameOpResult beginFrame(
      QRhiSwapChain *swapChain,
      QRhi::BeginFrameFlags flags) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall13 cuteCall = reinterpret_cast<CuteQRhiVulkanCall13>(taken[13]);
      int cuteGiven = cuteCall(this, swapChain, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiVulkan::beginFrame(swapChain, flags);
  }

  //  QRhi::FrameOpResult QRhiVulkan::endFrame(QRhiSwapChain *swapChain,
  //      QRhi::EndFrameFlags flags)
  QRhi::FrameOpResult endFrame(
      QRhiSwapChain *swapChain,
      QRhi::EndFrameFlags flags) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall14 cuteCall = reinterpret_cast<CuteQRhiVulkanCall14>(taken[14]);
      int cuteGiven = cuteCall(this, swapChain, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiVulkan::endFrame(swapChain, flags);
  }

  //  QRhi::FrameOpResult QRhiVulkan::beginOffscreenFrame(QRhiCommandBuffer
  //      **cb, QRhi::BeginFrameFlags flags)
  QRhi::FrameOpResult beginOffscreenFrame(
      QRhiCommandBuffer **cb,
      QRhi::BeginFrameFlags flags) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall15 cuteCall = reinterpret_cast<CuteQRhiVulkanCall15>(taken[15]);
      int cuteGiven = cuteCall(this, cb, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiVulkan::beginOffscreenFrame(cb, flags);
  }

  //  QRhi::FrameOpResult QRhiVulkan::endOffscreenFrame(QRhi::EndFrameFlags
  //      flags)
  QRhi::FrameOpResult endOffscreenFrame(QRhi::EndFrameFlags flags) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall16 cuteCall = reinterpret_cast<CuteQRhiVulkanCall16>(taken[16]);
      int cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiVulkan::endOffscreenFrame(flags);
  }

  //  QRhi::FrameOpResult QRhiVulkan::finish()
  QRhi::FrameOpResult finish() override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall17 cuteCall = reinterpret_cast<CuteQRhiVulkanCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiVulkan::finish();
  }

  //  void QRhiVulkan::resourceUpdate(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates)
  void resourceUpdate(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall18 cuteCall = reinterpret_cast<CuteQRhiVulkanCall18>(taken[18]);
      cuteCall(this, cb, resourceUpdates, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::resourceUpdate(cb, resourceUpdates);
  }

  //  void QRhiVulkan::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget
  //      *rt, const QColor &colorClearValue, const
  //      QRhiDepthStencilClearValue &depthStencilClearValue,
  //      QRhiResourceUpdateBatch *resourceUpdates,
  //      QRhiCommandBuffer::BeginPassFlags flags)
  void beginPass(
      QRhiCommandBuffer *cb,
      QRhiRenderTarget *rt,
      const QColor &colorClearValue,
      const QRhiDepthStencilClearValue &depthStencilClearValue,
      QRhiResourceUpdateBatch *resourceUpdates,
      QRhiCommandBuffer::BeginPassFlags flags) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall19 cuteCall = reinterpret_cast<CuteQRhiVulkanCall19>(taken[19]);
      cuteCall(this, cb, rt, &colorClearValue, &depthStencilClearValue, resourceUpdates, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::beginPass(cb, rt, colorClearValue, depthStencilClearValue, resourceUpdates, flags);
  }

  //  void QRhiVulkan::endPass(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates)
  void endPass(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall20 cuteCall = reinterpret_cast<CuteQRhiVulkanCall20>(taken[20]);
      cuteCall(this, cb, resourceUpdates, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::endPass(cb, resourceUpdates);
  }

  //  void QRhiVulkan::setGraphicsPipeline(QRhiCommandBuffer *cb,
  //      QRhiGraphicsPipeline *ps)
  void setGraphicsPipeline(
      QRhiCommandBuffer *cb,
      QRhiGraphicsPipeline *ps) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall21 cuteCall = reinterpret_cast<CuteQRhiVulkanCall21>(taken[21]);
      cuteCall(this, cb, ps, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setGraphicsPipeline(cb, ps);
  }

  //  void QRhiVulkan::setShaderResources(QRhiCommandBuffer *cb,
  //      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
  //      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
  void setShaderResources(
      QRhiCommandBuffer *cb,
      QRhiShaderResourceBindings *srb,
      int dynamicOffsetCount,
      const QRhiCommandBuffer::DynamicOffset *dynamicOffsets) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall22 cuteCall = reinterpret_cast<CuteQRhiVulkanCall22>(taken[22]);
      cuteCall(this, cb, srb, dynamicOffsetCount, dynamicOffsets, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setShaderResources(cb, srb, dynamicOffsetCount, dynamicOffsets);
  }

  //  void QRhiVulkan::setVertexInput(QRhiCommandBuffer *cb, int
  //      startBinding, int bindingCount, const
  //      QRhiCommandBuffer::VertexInput *bindings, QRhiBuffer *indexBuf,
  //      quint32 indexOffset, QRhiCommandBuffer::IndexFormat indexFormat)
  void setVertexInput(
      QRhiCommandBuffer *cb,
      int startBinding,
      int bindingCount,
      const QRhiCommandBuffer::VertexInput *bindings,
      QRhiBuffer *indexBuf,
      quint32 indexOffset,
      QRhiCommandBuffer::IndexFormat indexFormat) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall23 cuteCall = reinterpret_cast<CuteQRhiVulkanCall23>(taken[23]);
      cuteCall(this, cb, startBinding, bindingCount, bindings, indexBuf, indexOffset, static_cast<int>(indexFormat), &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setVertexInput(cb, startBinding, bindingCount, bindings, indexBuf, indexOffset, indexFormat);
  }

  //  void QRhiVulkan::setViewport(QRhiCommandBuffer *cb, const
  //      QRhiViewport &viewport)
  void setViewport(
      QRhiCommandBuffer *cb,
      const QRhiViewport &viewport) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall24 cuteCall = reinterpret_cast<CuteQRhiVulkanCall24>(taken[24]);
      cuteCall(this, cb, &viewport, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setViewport(cb, viewport);
  }

  //  void QRhiVulkan::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
  //      &scissor)
  void setScissor(
      QRhiCommandBuffer *cb,
      const QRhiScissor &scissor) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall25 cuteCall = reinterpret_cast<CuteQRhiVulkanCall25>(taken[25]);
      cuteCall(this, cb, &scissor, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setScissor(cb, scissor);
  }

  //  void QRhiVulkan::setBlendConstants(QRhiCommandBuffer *cb, const
  //      QColor &c)
  void setBlendConstants(QRhiCommandBuffer *cb, const QColor &c) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall26 cuteCall = reinterpret_cast<CuteQRhiVulkanCall26>(taken[26]);
      cuteCall(this, cb, &c, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setBlendConstants(cb, c);
  }

  //  void QRhiVulkan::setStencilRef(QRhiCommandBuffer *cb, quint32
  //      refValue)
  void setStencilRef(QRhiCommandBuffer *cb, quint32 refValue) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall27 cuteCall = reinterpret_cast<CuteQRhiVulkanCall27>(taken[27]);
      cuteCall(this, cb, refValue, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setStencilRef(cb, refValue);
  }

  //  void QRhiVulkan::setShadingRate(QRhiCommandBuffer *cb, const QSize
  //      &coarsePixelSize)
  void setShadingRate(
      QRhiCommandBuffer *cb,
      const QSize &coarsePixelSize) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall28 cuteCall = reinterpret_cast<CuteQRhiVulkanCall28>(taken[28]);
      cuteCall(this, cb, &coarsePixelSize, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setShadingRate(cb, coarsePixelSize);
  }

  //  void QRhiVulkan::draw(QRhiCommandBuffer *cb, quint32 vertexCount,
  //      quint32 instanceCount, quint32 firstVertex, quint32
  //      firstInstance)
  void draw(
      QRhiCommandBuffer *cb,
      quint32 vertexCount,
      quint32 instanceCount,
      quint32 firstVertex,
      quint32 firstInstance) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall29 cuteCall = reinterpret_cast<CuteQRhiVulkanCall29>(taken[29]);
      cuteCall(this, cb, vertexCount, instanceCount, firstVertex, firstInstance, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::draw(cb, vertexCount, instanceCount, firstVertex, firstInstance);
  }

  //  void QRhiVulkan::drawIndexed(QRhiCommandBuffer *cb, quint32
  //      indexCount, quint32 instanceCount, quint32 firstIndex, qint32
  //      vertexOffset, quint32 firstInstance)
  void drawIndexed(
      QRhiCommandBuffer *cb,
      quint32 indexCount,
      quint32 instanceCount,
      quint32 firstIndex,
      qint32 vertexOffset,
      quint32 firstInstance) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall30 cuteCall = reinterpret_cast<CuteQRhiVulkanCall30>(taken[30]);
      cuteCall(this, cb, indexCount, instanceCount, firstIndex, vertexOffset, firstInstance, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::drawIndexed(cb, indexCount, instanceCount, firstIndex, vertexOffset, firstInstance);
  }

  //  void QRhiVulkan::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
  //      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
  //      quint32 stride)
  void drawIndirect(
      QRhiCommandBuffer *cb,
      QRhiBuffer *indirectBuffer,
      quint32 indirectBufferOffset,
      quint32 drawCount,
      quint32 stride) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall31 cuteCall = reinterpret_cast<CuteQRhiVulkanCall31>(taken[31]);
      cuteCall(this, cb, indirectBuffer, indirectBufferOffset, drawCount, stride, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::drawIndirect(cb, indirectBuffer, indirectBufferOffset, drawCount, stride);
  }

  //  void QRhiVulkan::drawIndexedIndirect(QRhiCommandBuffer *cb,
  //      QRhiBuffer *indirectBuffer, quint32 indirectBufferOffset, quint32
  //      drawCount, quint32 stride)
  void drawIndexedIndirect(
      QRhiCommandBuffer *cb,
      QRhiBuffer *indirectBuffer,
      quint32 indirectBufferOffset,
      quint32 drawCount,
      quint32 stride) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall32 cuteCall = reinterpret_cast<CuteQRhiVulkanCall32>(taken[32]);
      cuteCall(this, cb, indirectBuffer, indirectBufferOffset, drawCount, stride, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::drawIndexedIndirect(cb, indirectBuffer, indirectBufferOffset, drawCount, stride);
  }

  //  void QRhiVulkan::debugMarkBegin(QRhiCommandBuffer *cb, const
  //      QByteArray &name)
  void debugMarkBegin(
      QRhiCommandBuffer *cb,
      const QByteArray &name) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall33 cuteCall = reinterpret_cast<CuteQRhiVulkanCall33>(taken[33]);
      cuteCall(this, cb, &name, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::debugMarkBegin(cb, name);
  }

  //  void QRhiVulkan::debugMarkEnd(QRhiCommandBuffer *cb)
  void debugMarkEnd(QRhiCommandBuffer *cb) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall34 cuteCall = reinterpret_cast<CuteQRhiVulkanCall34>(taken[34]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::debugMarkEnd(cb);
  }

  //  void QRhiVulkan::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray
  //      &msg)
  void debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray &msg) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall35 cuteCall = reinterpret_cast<CuteQRhiVulkanCall35>(taken[35]);
      cuteCall(this, cb, &msg, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::debugMarkMsg(cb, msg);
  }

  //  void QRhiVulkan::beginComputePass(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates,
  //      QRhiCommandBuffer::BeginPassFlags flags)
  void beginComputePass(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates,
      QRhiCommandBuffer::BeginPassFlags flags) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall36 cuteCall = reinterpret_cast<CuteQRhiVulkanCall36>(taken[36]);
      cuteCall(this, cb, resourceUpdates, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::beginComputePass(cb, resourceUpdates, flags);
  }

  //  void QRhiVulkan::endComputePass(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates)
  void endComputePass(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall37 cuteCall = reinterpret_cast<CuteQRhiVulkanCall37>(taken[37]);
      cuteCall(this, cb, resourceUpdates, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::endComputePass(cb, resourceUpdates);
  }

  //  void QRhiVulkan::setComputePipeline(QRhiCommandBuffer *cb,
  //      QRhiComputePipeline *ps)
  void setComputePipeline(
      QRhiCommandBuffer *cb,
      QRhiComputePipeline *ps) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall38 cuteCall = reinterpret_cast<CuteQRhiVulkanCall38>(taken[38]);
      cuteCall(this, cb, ps, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setComputePipeline(cb, ps);
  }

  //  void QRhiVulkan::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
  void dispatch(QRhiCommandBuffer *cb, int x, int y, int z) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall39 cuteCall = reinterpret_cast<CuteQRhiVulkanCall39>(taken[39]);
      cuteCall(this, cb, x, y, z, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::dispatch(cb, x, y, z);
  }

  //  const QRhiNativeHandles *QRhiVulkan::nativeHandles(QRhiCommandBuffer
  //      *cb)
  const QRhiNativeHandles *nativeHandles(QRhiCommandBuffer *cb) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall40 cuteCall = reinterpret_cast<CuteQRhiVulkanCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return static_cast<const QRhiNativeHandles *>(cuteGiven);
    }
    return QRhiVulkan::nativeHandles(cb);
  }

  //  void QRhiVulkan::beginExternal(QRhiCommandBuffer *cb)
  void beginExternal(QRhiCommandBuffer *cb) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall41 cuteCall = reinterpret_cast<CuteQRhiVulkanCall41>(taken[41]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::beginExternal(cb);
  }

  //  void QRhiVulkan::endExternal(QRhiCommandBuffer *cb)
  void endExternal(QRhiCommandBuffer *cb) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall42 cuteCall = reinterpret_cast<CuteQRhiVulkanCall42>(taken[42]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::endExternal(cb);
  }

  //  double QRhiVulkan::lastCompletedGpuTime(QRhiCommandBuffer *cb)
  double lastCompletedGpuTime(QRhiCommandBuffer *cb) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall43 cuteCall = reinterpret_cast<CuteQRhiVulkanCall43>(taken[43]);
      double cuteGiven = cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::lastCompletedGpuTime(cb);
  }

  //  QList<int> QRhiVulkan::supportedSampleCounts() const
  QList<int> supportedSampleCounts() const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall44 cuteCall = reinterpret_cast<CuteQRhiVulkanCall44>(taken[44]);
      const QList<int> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiVulkan::supportedSampleCounts();
  }

  //  QList<QSize> QRhiVulkan::supportedShadingRates(int sampleCount) const
  QList<QSize> supportedShadingRates(int sampleCount) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall45 cuteCall = reinterpret_cast<CuteQRhiVulkanCall45>(taken[45]);
      const QList<QSize> * cuteGiven = cuteCall(this, sampleCount, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiVulkan::supportedShadingRates(sampleCount);
  }

  //  int QRhiVulkan::ubufAlignment() const
  int ubufAlignment() const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall46 cuteCall = reinterpret_cast<CuteQRhiVulkanCall46>(taken[46]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::ubufAlignment();
  }

  //  bool QRhiVulkan::isYUpInFramebuffer() const
  bool isYUpInFramebuffer() const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall47 cuteCall = reinterpret_cast<CuteQRhiVulkanCall47>(taken[47]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::isYUpInFramebuffer();
  }

  //  bool QRhiVulkan::isYUpInNDC() const
  bool isYUpInNDC() const override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall48 cuteCall = reinterpret_cast<CuteQRhiVulkanCall48>(taken[48]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::isYUpInNDC();
  }

  //  bool QRhiVulkan::isClipDepthZeroToOne() const
  bool isClipDepthZeroToOne() const override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall49 cuteCall = reinterpret_cast<CuteQRhiVulkanCall49>(taken[49]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::isClipDepthZeroToOne();
  }

  //  QMatrix4x4 QRhiVulkan::clipSpaceCorrMatrix() const
  QMatrix4x4 clipSpaceCorrMatrix() const override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall50 cuteCall = reinterpret_cast<CuteQRhiVulkanCall50>(taken[50]);
      const QMatrix4x4 * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiVulkan::clipSpaceCorrMatrix();
  }

  //  bool QRhiVulkan::isTextureFormatSupported(QRhiTexture::Format format,
  //      QRhiTexture::Flags flags) const
  bool isTextureFormatSupported(
      QRhiTexture::Format format,
      QRhiTexture::Flags flags) const override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall51 cuteCall = reinterpret_cast<CuteQRhiVulkanCall51>(taken[51]);
      bool cuteGiven = cuteCall(this, static_cast<int>(format), static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::isTextureFormatSupported(format, flags);
  }

  //  bool QRhiVulkan::isFeatureSupported(QRhi::Feature feature) const
  bool isFeatureSupported(QRhi::Feature feature) const override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall52 cuteCall = reinterpret_cast<CuteQRhiVulkanCall52>(taken[52]);
      bool cuteGiven = cuteCall(this, static_cast<int>(feature), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::isFeatureSupported(feature);
  }

  //  int QRhiVulkan::resourceLimit(QRhi::ResourceLimit limit) const
  int resourceLimit(QRhi::ResourceLimit limit) const override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall53 cuteCall = reinterpret_cast<CuteQRhiVulkanCall53>(taken[53]);
      int cuteGiven = cuteCall(this, static_cast<int>(limit), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::resourceLimit(limit);
  }

  //  const QRhiNativeHandles *QRhiVulkan::nativeHandles()
  const QRhiNativeHandles *nativeHandles() override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall54 cuteCall = reinterpret_cast<CuteQRhiVulkanCall54>(taken[54]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QRhiNativeHandles *>(cuteGiven);
    }
    return QRhiVulkan::nativeHandles();
  }

  //  QRhiDriverInfo QRhiVulkan::driverInfo() const
  QRhiDriverInfo driverInfo() const override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall55 cuteCall = reinterpret_cast<CuteQRhiVulkanCall55>(taken[55]);
      const QRhiDriverInfo * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiVulkan::driverInfo();
  }

  //  QRhiStats QRhiVulkan::statistics()
  QRhiStats statistics() override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall56 cuteCall = reinterpret_cast<CuteQRhiVulkanCall56>(taken[56]);
      const QRhiStats * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiVulkan::statistics();
  }

  //  bool QRhiVulkan::makeThreadLocalNativeContextCurrent()
  bool makeThreadLocalNativeContextCurrent() override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall57 cuteCall = reinterpret_cast<CuteQRhiVulkanCall57>(taken[57]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::makeThreadLocalNativeContextCurrent();
  }

  //  void QRhiVulkan::setQueueSubmitParams(QRhiNativeHandles *params)
  void setQueueSubmitParams(QRhiNativeHandles *params) override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall58 cuteCall = reinterpret_cast<CuteQRhiVulkanCall58>(taken[58]);
      cuteCall(this, params, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setQueueSubmitParams(params);
  }

  //  void QRhiVulkan::releaseCachedResources()
  void releaseCachedResources() override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall59 cuteCall = reinterpret_cast<CuteQRhiVulkanCall59>(taken[59]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::releaseCachedResources();
  }

  //  bool QRhiVulkan::isDeviceLost() const
  bool isDeviceLost() const override {
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall60 cuteCall = reinterpret_cast<CuteQRhiVulkanCall60>(taken[60]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiVulkan::isDeviceLost();
  }

  //  QByteArray QRhiVulkan::pipelineCacheData()
  QByteArray pipelineCacheData() override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall61 cuteCall = reinterpret_cast<CuteQRhiVulkanCall61>(taken[61]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiVulkan::pipelineCacheData();
  }

  //  void QRhiVulkan::setPipelineCacheData(const QByteArray &data)
  void setPipelineCacheData(const QByteArray &data) override {
    if (taken[62]) {
      int cuteHandled = 0;
      CuteQRhiVulkanCall62 cuteCall = reinterpret_cast<CuteQRhiVulkanCall62>(taken[62]);
      cuteCall(this, &data, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiVulkan::setPipelineCacheData(data);
  }
};

//  QRhiGraphicsPipeline *QRhiVulkan::createGraphicsPipeline()
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_ZN10QRhiVulkan22createGraphicsPipelineEv(
    QRhiVulkan *self) {
  return self->createGraphicsPipeline();
}

//  QRhiComputePipeline *QRhiVulkan::createComputePipeline()
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_ZN10QRhiVulkan21createComputePipelineEv(
    QRhiVulkan *self) {
  return self->createComputePipeline();
}

//  QRhiShaderResourceBindings *QRhiVulkan::createShaderResourceBindings()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_ZN10QRhiVulkan28createShaderResourceBindingsEv(
    QRhiVulkan *self) {
  return self->createShaderResourceBindings();
}

//  QRhiBuffer *QRhiVulkan::createBuffer(QRhiBuffer::Type type,
//      QRhiBuffer::UsageFlags usage, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_ZN10QRhiVulkan12createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj(
    QRhiVulkan *self,
    QRhiBuffer::Type type,
    int usage,
    quint32 size) {
  return self->createBuffer(
      type,
      QFlags<QRhiBuffer::UsageFlag>::fromInt(usage),
      size);
}

//  QRhiRenderBuffer *QRhiVulkan::createRenderBuffer(QRhiRenderBuffer::Type
//      type, const QSize &pixelSize, int sampleCount,
//      QRhiRenderBuffer::Flags flags, QRhiTexture::Format backingFormatHint)
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_ZN10QRhiVulkan18createRenderBufferEN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE(
    QRhiVulkan *self,
    QRhiRenderBuffer::Type type,
    const QSize *pixelSize,
    int sampleCount,
    int flags,
    QRhiTexture::Format backingFormatHint) {
  return self->createRenderBuffer(
      type,
      *pixelSize,
      sampleCount,
      QFlags<QRhiRenderBuffer::Flag>::fromInt(flags),
      backingFormatHint);
}

//  QRhiTexture *QRhiVulkan::createTexture(QRhiTexture::Format format, const
//      QSize &pixelSize, int depth, int arraySize, int sampleCount,
//      QRhiTexture::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZN10QRhiVulkan13createTextureEN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS0_4FlagEE(
    QRhiVulkan *self,
    QRhiTexture::Format format,
    const QSize *pixelSize,
    int depth,
    int arraySize,
    int sampleCount,
    int flags) {
  return self->createTexture(
      format,
      *pixelSize,
      depth,
      arraySize,
      sampleCount,
      QFlags<QRhiTexture::Flag>::fromInt(flags));
}

//  QRhiSampler *QRhiVulkan::createSampler(QRhiSampler::Filter magFilter,
//      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
//      QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
//      QRhiSampler::AddressMode w)
extern "C" Q_DECL_EXPORT
QRhiSampler *ritual_ZN10QRhiVulkan13createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_(
    QRhiVulkan *self,
    QRhiSampler::Filter magFilter,
    QRhiSampler::Filter minFilter,
    QRhiSampler::Filter mipmapMode,
    QRhiSampler::AddressMode u,
    QRhiSampler::AddressMode v,
    QRhiSampler::AddressMode w) {
  return self->createSampler(magFilter, minFilter, mipmapMode, u, v, w);
}

//  QRhiTextureRenderTarget *QRhiVulkan::createTextureRenderTarget(const
//      QRhiTextureRenderTargetDescription &desc,
//      QRhiTextureRenderTarget::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_ZN10QRhiVulkan25createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE(
    QRhiVulkan *self,
    const QRhiTextureRenderTargetDescription *desc,
    int flags) {
  return self->createTextureRenderTarget(
      *desc,
      QFlags<QRhiTextureRenderTarget::Flag>::fromInt(flags));
}

//  QRhiShadingRateMap *QRhiVulkan::createShadingRateMap()
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_ZN10QRhiVulkan20createShadingRateMapEv(
    QRhiVulkan *self) {
  return self->createShadingRateMap();
}

//  QRhiSwapChain *QRhiVulkan::createSwapChain()
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_ZN10QRhiVulkan15createSwapChainEv(QRhiVulkan *self) {
  return self->createSwapChain();
}

//  void QRhiVulkan::resourceUpdate(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan14resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->resourceUpdate(cb, resourceUpdates);
}

//  void QRhiVulkan::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget *rt,
//      const QColor &colorClearValue, const QRhiDepthStencilClearValue
//      &depthStencilClearValue, QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan9beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt,
    const QColor *colorClearValue,
    const QRhiDepthStencilClearValue *depthStencilClearValue,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->beginPass(
      cb,
      rt,
      *colorClearValue,
      *depthStencilClearValue,
      resourceUpdates,
      QFlags<QRhiCommandBuffer::BeginPassFlag>::fromInt(flags));
}

//  void QRhiVulkan::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch
//      *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan7endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->endPass(cb, resourceUpdates);
}

//  void QRhiVulkan::setShadingRate(QRhiCommandBuffer *cb, const QSize
//      &coarsePixelSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan14setShadingRateEP17QRhiCommandBufferRK5QSize(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    const QSize *coarsePixelSize) {
  self->setShadingRate(cb, *coarsePixelSize);
}

//  void QRhiVulkan::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan14debugMarkBeginEP17QRhiCommandBufferRK10QByteArray(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    const QByteArray *name) {
  self->debugMarkBegin(cb, *name);
}

//  void QRhiVulkan::debugMarkEnd(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan12debugMarkEndEP17QRhiCommandBuffer(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb) {
  self->debugMarkEnd(cb);
}

//  void QRhiVulkan::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray
//      &msg)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan12debugMarkMsgEP17QRhiCommandBufferRK10QByteArray(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    const QByteArray *msg) {
  self->debugMarkMsg(cb, *msg);
}

//  void QRhiVulkan::beginComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan16beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->beginComputePass(
      cb,
      resourceUpdates,
      QFlags<QRhiCommandBuffer::BeginPassFlag>::fromInt(flags));
}

//  void QRhiVulkan::endComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan14endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->endComputePass(cb, resourceUpdates);
}

//  const QRhiNativeHandles *QRhiVulkan::nativeHandles(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_ZN10QRhiVulkan13nativeHandlesEP17QRhiCommandBuffer(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb) {
  return self->nativeHandles(cb);
}

//  double QRhiVulkan::lastCompletedGpuTime(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
double ritual_ZN10QRhiVulkan20lastCompletedGpuTimeEP17QRhiCommandBuffer(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb) {
  return self->lastCompletedGpuTime(cb);
}

//  int QRhiVulkan::ubufAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QRhiVulkan13ubufAlignmentEv(const QRhiVulkan *self) {
  return self->ubufAlignment();
}

//  bool QRhiVulkan::isYUpInFramebuffer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRhiVulkan18isYUpInFramebufferEv(const QRhiVulkan *self) {
  return self->isYUpInFramebuffer();
}

//  bool QRhiVulkan::isYUpInNDC() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRhiVulkan10isYUpInNDCEv(const QRhiVulkan *self) {
  return self->isYUpInNDC();
}

//  bool QRhiVulkan::isClipDepthZeroToOne() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRhiVulkan20isClipDepthZeroToOneEv(const QRhiVulkan *self) {
  return self->isClipDepthZeroToOne();
}

//  QMatrix4x4 QRhiVulkan::clipSpaceCorrMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK10QRhiVulkan19clipSpaceCorrMatrixEv(
    const QRhiVulkan *self) {
  return new QMatrix4x4(self->clipSpaceCorrMatrix());
}

//  bool QRhiVulkan::isFeatureSupported(QRhi::Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRhiVulkan18isFeatureSupportedEN4QRhi7FeatureE(
    const QRhiVulkan *self,
    QRhi::Feature feature) {
  return self->isFeatureSupported(feature);
}

//  int QRhiVulkan::resourceLimit(QRhi::ResourceLimit limit) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QRhiVulkan13resourceLimitEN4QRhi13ResourceLimitE(
    const QRhiVulkan *self,
    QRhi::ResourceLimit limit) {
  return self->resourceLimit(limit);
}

//  const QRhiNativeHandles *QRhiVulkan::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_ZN10QRhiVulkan13nativeHandlesEv(
    QRhiVulkan *self) {
  return self->nativeHandles();
}

//  QRhiDriverInfo QRhiVulkan::driverInfo() const
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_ZNK10QRhiVulkan10driverInfoEv(
    const QRhiVulkan *self) {
  return new QRhiDriverInfo(self->driverInfo());
}

//  bool QRhiVulkan::makeThreadLocalNativeContextCurrent()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QRhiVulkan35makeThreadLocalNativeContextCurrentEv(
    QRhiVulkan *self) {
  return self->makeThreadLocalNativeContextCurrent();
}

//  void QRhiVulkan::setQueueSubmitParams(QRhiNativeHandles *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan20setQueueSubmitParamsEP17QRhiNativeHandles(
    QRhiVulkan *self,
    QRhiNativeHandles *params) {
  self->setQueueSubmitParams(params);
}

//  void QRhiVulkan::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan22releaseCachedResourcesEv(QRhiVulkan *self) {
  self->releaseCachedResources();
}

//  bool QRhiVulkan::isDeviceLost() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRhiVulkan12isDeviceLostEv(const QRhiVulkan *self) {
  return self->isDeviceLost();
}

//  void QRhiVulkan::enqueueTransitionPassResources(QVkCommandBuffer *cbD)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan30enqueueTransitionPassResourcesEP16QVkCommandBuffer(
    QRhiVulkan *self,
    QVkCommandBuffer *cbD) {
  self->enqueueTransitionPassResources(cbD);
}

//  void QRhiVulkan::depthStencilExplicitBarrier(QVkCommandBuffer *cbD,
//      QVkRenderBuffer *rbD)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan27depthStencilExplicitBarrierEP16QVkCommandBufferP15QVkRenderBuffer(
    QRhiVulkan *self,
    QVkCommandBuffer *cbD,
    QVkRenderBuffer *rbD) {
  self->depthStencilExplicitBarrier(cbD, rbD);
}

//  double QRhiVulkan::elapsedSecondsFromTimestamp(quint64 *timestamp, bool
//      *ok)
extern "C" Q_DECL_EXPORT
double ritual_ZN10QRhiVulkan27elapsedSecondsFromTimestampEPyPb(
    QRhiVulkan *self,
    quint64 *timestamp,
    bool *ok) {
  return self->elapsedSecondsFromTimestamp(timestamp, ok);
}

//  void QRhiVulkan::printDeviceLossErrorInfo() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QRhiVulkan24printDeviceLossErrorInfoEv(
    const QRhiVulkan *self) {
  self->printDeviceLossErrorInfo();
}

//  QRhiVulkan::~QRhiVulkan()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkanD1Ev(QRhiVulkan *self) {
  delete self;
}

//  a Python function taken by a CuteQRhiVulkan, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiVulkan(QRhiVulkan *self, const char *key, void *call) {
  return static_cast<CuteQRhiVulkan *>(self)->take(key, call);
}

//  void QRhiVulkan::setShadingRate(QRhiCommandBuffer *cb, const QSize
//      &coarsePixelSize)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiVulkan14setShadingRateEP17QRhiCommandBufferRK5QSize(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    const QSize *coarsePixelSize) {
  self->QRhiVulkan::setShadingRate(cb, *coarsePixelSize);
}

//  void QRhiVulkan::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiVulkan14debugMarkBeginEP17QRhiCommandBufferRK10QByteArray(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    const QByteArray *name) {
  self->QRhiVulkan::debugMarkBegin(cb, *name);
}

//  void QRhiVulkan::debugMarkEnd(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiVulkan12debugMarkEndEP17QRhiCommandBuffer(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb) {
  self->QRhiVulkan::debugMarkEnd(cb);
}

//  void QRhiVulkan::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray
//      &msg)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiVulkan12debugMarkMsgEP17QRhiCommandBufferRK10QByteArray(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    const QByteArray *msg) {
  self->QRhiVulkan::debugMarkMsg(cb, *msg);
}

//  const QRhiNativeHandles *QRhiVulkan::nativeHandles(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_own_ZN10QRhiVulkan13nativeHandlesEP17QRhiCommandBuffer(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb) {
  return self->QRhiVulkan::nativeHandles(cb);
}

//  double QRhiVulkan::lastCompletedGpuTime(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
double ritual_own_ZN10QRhiVulkan20lastCompletedGpuTimeEP17QRhiCommandBuffer(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb) {
  return self->QRhiVulkan::lastCompletedGpuTime(cb);
}

//  int QRhiVulkan::ubufAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QRhiVulkan13ubufAlignmentEv(const QRhiVulkan *self) {
  return self->QRhiVulkan::ubufAlignment();
}

//  bool QRhiVulkan::isYUpInFramebuffer() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QRhiVulkan18isYUpInFramebufferEv(
    const QRhiVulkan *self) {
  return self->QRhiVulkan::isYUpInFramebuffer();
}

//  bool QRhiVulkan::isYUpInNDC() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QRhiVulkan10isYUpInNDCEv(const QRhiVulkan *self) {
  return self->QRhiVulkan::isYUpInNDC();
}

//  bool QRhiVulkan::isClipDepthZeroToOne() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QRhiVulkan20isClipDepthZeroToOneEv(
    const QRhiVulkan *self) {
  return self->QRhiVulkan::isClipDepthZeroToOne();
}

//  QMatrix4x4 QRhiVulkan::clipSpaceCorrMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_own_ZNK10QRhiVulkan19clipSpaceCorrMatrixEv(
    const QRhiVulkan *self) {
  return new QMatrix4x4(self->QRhiVulkan::clipSpaceCorrMatrix());
}

//  bool QRhiVulkan::isFeatureSupported(QRhi::Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QRhiVulkan18isFeatureSupportedEN4QRhi7FeatureE(
    const QRhiVulkan *self,
    QRhi::Feature feature) {
  return self->QRhiVulkan::isFeatureSupported(feature);
}

//  int QRhiVulkan::resourceLimit(QRhi::ResourceLimit limit) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QRhiVulkan13resourceLimitEN4QRhi13ResourceLimitE(
    const QRhiVulkan *self,
    QRhi::ResourceLimit limit) {
  return self->QRhiVulkan::resourceLimit(limit);
}

//  const QRhiNativeHandles *QRhiVulkan::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_own_ZN10QRhiVulkan13nativeHandlesEv(
    QRhiVulkan *self) {
  return self->QRhiVulkan::nativeHandles();
}

//  QRhiDriverInfo QRhiVulkan::driverInfo() const
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_own_ZNK10QRhiVulkan10driverInfoEv(
    const QRhiVulkan *self) {
  return new QRhiDriverInfo(self->QRhiVulkan::driverInfo());
}

//  bool QRhiVulkan::makeThreadLocalNativeContextCurrent()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QRhiVulkan35makeThreadLocalNativeContextCurrentEv(
    QRhiVulkan *self) {
  return self->QRhiVulkan::makeThreadLocalNativeContextCurrent();
}

//  void QRhiVulkan::setQueueSubmitParams(QRhiNativeHandles *params)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiVulkan20setQueueSubmitParamsEP17QRhiNativeHandles(
    QRhiVulkan *self,
    QRhiNativeHandles *params) {
  self->QRhiVulkan::setQueueSubmitParams(params);
}

//  void QRhiVulkan::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QRhiVulkan22releaseCachedResourcesEv(QRhiVulkan *self) {
  self->QRhiVulkan::releaseCachedResources();
}

//  bool QRhiVulkan::isDeviceLost() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QRhiVulkan12isDeviceLostEv(const QRhiVulkan *self) {
  return self->QRhiVulkan::isDeviceLost();
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)
#include <QtCore/qbitarray.h>
#include <QtGui/rhi/qrhi_platform.h>
#include <QtCore/qlist.h>

//  reads the data member QVulkanInstance * QRhiVulkan::inst
extern "C" Q_DECL_EXPORT
QVulkanInstance *ritual_get_10QRhiVulkan4inst(QRhiVulkan *self) {
  return self->inst;
}

//  writes the data member QVulkanInstance * QRhiVulkan::inst
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan4inst(QRhiVulkan *self, QVulkanInstance *value) {
  self->inst = value;
}

//  reads the data member QWindow * QRhiVulkan::maybeWindow
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_10QRhiVulkan11maybeWindow(QRhiVulkan *self) {
  return self->maybeWindow;
}

//  writes the data member QWindow * QRhiVulkan::maybeWindow
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan11maybeWindow(QRhiVulkan *self, QWindow *value) {
  self->maybeWindow = value;
}

//  reads the data member QByteArrayList
//      QRhiVulkan::requestedDeviceExtensions
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_10QRhiVulkan25requestedDeviceExtensions(
    QRhiVulkan *self) {
  return &self->requestedDeviceExtensions;
}

//  writes the data member QByteArrayList
//      QRhiVulkan::requestedDeviceExtensions
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan25requestedDeviceExtensions(
    QRhiVulkan *self,
    const QList<QByteArray> *value) {
  self->requestedDeviceExtensions = *value;
}

//  reads the data member bool QRhiVulkan::importedDevice
extern "C" Q_DECL_EXPORT
bool ritual_get_10QRhiVulkan14importedDevice(QRhiVulkan *self) {
  return self->importedDevice;
}

//  writes the data member bool QRhiVulkan::importedDevice
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan14importedDevice(QRhiVulkan *self, bool value) {
  self->importedDevice = value;
}

//  reads the data member VkPhysicalDevice QRhiVulkan::physDev
extern "C" Q_DECL_EXPORT
VkPhysicalDevice ritual_get_10QRhiVulkan7physDev(QRhiVulkan *self) {
  return self->physDev;
}

//  writes the data member VkPhysicalDevice QRhiVulkan::physDev
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan7physDev(
    QRhiVulkan *self,
    VkPhysicalDevice value) {
  self->physDev = value;
}

//  reads the data member VkDevice QRhiVulkan::dev
extern "C" Q_DECL_EXPORT
VkDevice ritual_get_10QRhiVulkan3dev(QRhiVulkan *self) {
  return self->dev;
}

//  writes the data member VkDevice QRhiVulkan::dev
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan3dev(QRhiVulkan *self, VkDevice value) {
  self->dev = value;
}

//  reads the data member quint32 QRhiVulkan::gfxQueueFamilyIdx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_10QRhiVulkan17gfxQueueFamilyIdx(QRhiVulkan *self) {
  return self->gfxQueueFamilyIdx;
}

//  writes the data member quint32 QRhiVulkan::gfxQueueFamilyIdx
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan17gfxQueueFamilyIdx(
    QRhiVulkan *self,
    quint32 value) {
  self->gfxQueueFamilyIdx = value;
}

//  reads the data member quint32 QRhiVulkan::gfxQueueIdx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_10QRhiVulkan11gfxQueueIdx(QRhiVulkan *self) {
  return self->gfxQueueIdx;
}

//  writes the data member quint32 QRhiVulkan::gfxQueueIdx
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan11gfxQueueIdx(QRhiVulkan *self, quint32 value) {
  self->gfxQueueIdx = value;
}

//  reads the data member VkQueue QRhiVulkan::gfxQueue
extern "C" Q_DECL_EXPORT
VkQueue ritual_get_10QRhiVulkan8gfxQueue(QRhiVulkan *self) {
  return self->gfxQueue;
}

//  writes the data member VkQueue QRhiVulkan::gfxQueue
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan8gfxQueue(QRhiVulkan *self, VkQueue value) {
  self->gfxQueue = value;
}

//  reads the data member quint32 QRhiVulkan::timestampValidBits
extern "C" Q_DECL_EXPORT
quint32 ritual_get_10QRhiVulkan18timestampValidBits(QRhiVulkan *self) {
  return self->timestampValidBits;
}

//  writes the data member quint32 QRhiVulkan::timestampValidBits
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan18timestampValidBits(
    QRhiVulkan *self,
    quint32 value) {
  self->timestampValidBits = value;
}

//  reads the data member bool QRhiVulkan::importedAllocator
extern "C" Q_DECL_EXPORT
bool ritual_get_10QRhiVulkan17importedAllocator(QRhiVulkan *self) {
  return self->importedAllocator;
}

//  writes the data member bool QRhiVulkan::importedAllocator
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan17importedAllocator(
    QRhiVulkan *self,
    bool value) {
  self->importedAllocator = value;
}

//  reads the data member QVkAllocator QRhiVulkan::allocator
extern "C" Q_DECL_EXPORT
QVkAllocator ritual_get_10QRhiVulkan9allocator(QRhiVulkan *self) {
  return self->allocator;
}

//  writes the data member QVkAllocator QRhiVulkan::allocator
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan9allocator(
    QRhiVulkan *self,
    QVkAllocator value) {
  self->allocator = value;
}

//  reads the data member QVulkanFunctions * QRhiVulkan::f
extern "C" Q_DECL_EXPORT
QVulkanFunctions *ritual_get_10QRhiVulkan1f(QRhiVulkan *self) {
  return self->f;
}

//  writes the data member QVulkanFunctions * QRhiVulkan::f
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan1f(QRhiVulkan *self, QVulkanFunctions *value) {
  self->f = value;
}

//  reads the data member QVulkanDeviceFunctions * QRhiVulkan::df
extern "C" Q_DECL_EXPORT
QVulkanDeviceFunctions *ritual_get_10QRhiVulkan2df(QRhiVulkan *self) {
  return self->df;
}

//  writes the data member QVulkanDeviceFunctions * QRhiVulkan::df
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan2df(
    QRhiVulkan *self,
    QVulkanDeviceFunctions *value) {
  self->df = value;
}

//  reads the data member QRhi::Flags QRhiVulkan::rhiFlags
extern "C" Q_DECL_EXPORT
int ritual_get_10QRhiVulkan8rhiFlags(QRhiVulkan *self) {
  return static_cast<int>(self->rhiFlags.toInt());
}

//  writes the data member QRhi::Flags QRhiVulkan::rhiFlags
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan8rhiFlags(QRhiVulkan *self, int value) {
  self->rhiFlags = QFlags<QRhi::Flag>::fromInt(value);
}

//  reads the data member VkDeviceSize QRhiVulkan::ubufAlign
extern "C" Q_DECL_EXPORT
unsigned long long ritual_get_10QRhiVulkan9ubufAlign(QRhiVulkan *self) {
  return self->ubufAlign;
}

//  writes the data member VkDeviceSize QRhiVulkan::ubufAlign
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan9ubufAlign(
    QRhiVulkan *self,
    unsigned long long value) {
  self->ubufAlign = value;
}

//  reads the data member VkDeviceSize QRhiVulkan::texbufAlign
extern "C" Q_DECL_EXPORT
unsigned long long ritual_get_10QRhiVulkan11texbufAlign(QRhiVulkan *self) {
  return self->texbufAlign;
}

//  writes the data member VkDeviceSize QRhiVulkan::texbufAlign
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan11texbufAlign(
    QRhiVulkan *self,
    unsigned long long value) {
  self->texbufAlign = value;
}

//  reads the data member bool QRhiVulkan::deviceLost
extern "C" Q_DECL_EXPORT
bool ritual_get_10QRhiVulkan10deviceLost(QRhiVulkan *self) {
  return self->deviceLost;
}

//  writes the data member bool QRhiVulkan::deviceLost
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan10deviceLost(QRhiVulkan *self, bool value) {
  self->deviceLost = value;
}

//  reads the data member bool
//      QRhiVulkan::releaseCachedResourcesCalledBeforeFrameStart
extern "C" Q_DECL_EXPORT
bool ritual_get_10QRhiVulkan44releaseCachedResourcesCalledBeforeFrameStart(
    QRhiVulkan *self) {
  return self->releaseCachedResourcesCalledBeforeFrameStart;
}

//  writes the data member bool
//      QRhiVulkan::releaseCachedResourcesCalledBeforeFrameStart
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan44releaseCachedResourcesCalledBeforeFrameStart(
    QRhiVulkan *self,
    bool value) {
  self->releaseCachedResourcesCalledBeforeFrameStart = value;
}

#if defined(VK_EXT_debug_utils)
//  reads the data member PFN_vkSetDebugUtilsObjectNameEXT
//      QRhiVulkan::vkSetDebugUtilsObjectNameEXT
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan28vkSetDebugUtilsObjectNameEXT(
    QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkSetDebugUtilsObjectNameEXT);
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  writes the data member PFN_vkSetDebugUtilsObjectNameEXT
//      QRhiVulkan::vkSetDebugUtilsObjectNameEXT
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan28vkSetDebugUtilsObjectNameEXT(
    QRhiVulkan *self,
    void *value) {
  self->vkSetDebugUtilsObjectNameEXT = reinterpret_cast<PFN_vkSetDebugUtilsObjectNameEXT>(value);
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  reads the data member PFN_vkCmdBeginDebugUtilsLabelEXT
//      QRhiVulkan::vkCmdBeginDebugUtilsLabelEXT
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan28vkCmdBeginDebugUtilsLabelEXT(
    QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkCmdBeginDebugUtilsLabelEXT);
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  writes the data member PFN_vkCmdBeginDebugUtilsLabelEXT
//      QRhiVulkan::vkCmdBeginDebugUtilsLabelEXT
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan28vkCmdBeginDebugUtilsLabelEXT(
    QRhiVulkan *self,
    void *value) {
  self->vkCmdBeginDebugUtilsLabelEXT = reinterpret_cast<PFN_vkCmdBeginDebugUtilsLabelEXT>(value);
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  reads the data member PFN_vkCmdEndDebugUtilsLabelEXT
//      QRhiVulkan::vkCmdEndDebugUtilsLabelEXT
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan26vkCmdEndDebugUtilsLabelEXT(QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkCmdEndDebugUtilsLabelEXT);
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  writes the data member PFN_vkCmdEndDebugUtilsLabelEXT
//      QRhiVulkan::vkCmdEndDebugUtilsLabelEXT
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan26vkCmdEndDebugUtilsLabelEXT(
    QRhiVulkan *self,
    void *value) {
  self->vkCmdEndDebugUtilsLabelEXT = reinterpret_cast<PFN_vkCmdEndDebugUtilsLabelEXT>(value);
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  reads the data member PFN_vkCmdInsertDebugUtilsLabelEXT
//      QRhiVulkan::vkCmdInsertDebugUtilsLabelEXT
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan29vkCmdInsertDebugUtilsLabelEXT(
    QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkCmdInsertDebugUtilsLabelEXT);
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  writes the data member PFN_vkCmdInsertDebugUtilsLabelEXT
//      QRhiVulkan::vkCmdInsertDebugUtilsLabelEXT
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan29vkCmdInsertDebugUtilsLabelEXT(
    QRhiVulkan *self,
    void *value) {
  self->vkCmdInsertDebugUtilsLabelEXT = reinterpret_cast<PFN_vkCmdInsertDebugUtilsLabelEXT>(value);
}
#endif  // defined(VK_EXT_debug_utils)

//  reads the data member PFN_vkCreateSwapchainKHR
//      QRhiVulkan::vkCreateSwapchainKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan20vkCreateSwapchainKHR(QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkCreateSwapchainKHR);
}

//  writes the data member PFN_vkCreateSwapchainKHR
//      QRhiVulkan::vkCreateSwapchainKHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan20vkCreateSwapchainKHR(
    QRhiVulkan *self,
    void *value) {
  self->vkCreateSwapchainKHR = reinterpret_cast<PFN_vkCreateSwapchainKHR>(value);
}

//  reads the data member PFN_vkDestroySwapchainKHR
//      QRhiVulkan::vkDestroySwapchainKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan21vkDestroySwapchainKHR(QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkDestroySwapchainKHR);
}

//  writes the data member PFN_vkDestroySwapchainKHR
//      QRhiVulkan::vkDestroySwapchainKHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan21vkDestroySwapchainKHR(
    QRhiVulkan *self,
    void *value) {
  self->vkDestroySwapchainKHR = reinterpret_cast<PFN_vkDestroySwapchainKHR>(value);
}

//  reads the data member PFN_vkGetSwapchainImagesKHR
//      QRhiVulkan::vkGetSwapchainImagesKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan23vkGetSwapchainImagesKHR(QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkGetSwapchainImagesKHR);
}

//  writes the data member PFN_vkGetSwapchainImagesKHR
//      QRhiVulkan::vkGetSwapchainImagesKHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan23vkGetSwapchainImagesKHR(
    QRhiVulkan *self,
    void *value) {
  self->vkGetSwapchainImagesKHR = reinterpret_cast<PFN_vkGetSwapchainImagesKHR>(value);
}

//  reads the data member PFN_vkAcquireNextImageKHR
//      QRhiVulkan::vkAcquireNextImageKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan21vkAcquireNextImageKHR(QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkAcquireNextImageKHR);
}

//  writes the data member PFN_vkAcquireNextImageKHR
//      QRhiVulkan::vkAcquireNextImageKHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan21vkAcquireNextImageKHR(
    QRhiVulkan *self,
    void *value) {
  self->vkAcquireNextImageKHR = reinterpret_cast<PFN_vkAcquireNextImageKHR>(value);
}

//  reads the data member PFN_vkQueuePresentKHR QRhiVulkan::vkQueuePresentKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan17vkQueuePresentKHR(QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkQueuePresentKHR);
}

//  writes the data member PFN_vkQueuePresentKHR
//      QRhiVulkan::vkQueuePresentKHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan17vkQueuePresentKHR(
    QRhiVulkan *self,
    void *value) {
  self->vkQueuePresentKHR = reinterpret_cast<PFN_vkQueuePresentKHR>(value);
}

//  reads the data member PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
//      QRhiVulkan::vkGetPhysicalDeviceSurfaceCapabilitiesKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan41vkGetPhysicalDeviceSurfaceCapabilitiesKHR(
    QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkGetPhysicalDeviceSurfaceCapabilitiesKHR);
}

//  writes the data member PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
//      QRhiVulkan::vkGetPhysicalDeviceSurfaceCapabilitiesKHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan41vkGetPhysicalDeviceSurfaceCapabilitiesKHR(
    QRhiVulkan *self,
    void *value) {
  self->vkGetPhysicalDeviceSurfaceCapabilitiesKHR = reinterpret_cast<PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR>(value);
}

//  reads the data member PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
//      QRhiVulkan::vkGetPhysicalDeviceSurfaceFormatsKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan36vkGetPhysicalDeviceSurfaceFormatsKHR(
    QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkGetPhysicalDeviceSurfaceFormatsKHR);
}

//  writes the data member PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
//      QRhiVulkan::vkGetPhysicalDeviceSurfaceFormatsKHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan36vkGetPhysicalDeviceSurfaceFormatsKHR(
    QRhiVulkan *self,
    void *value) {
  self->vkGetPhysicalDeviceSurfaceFormatsKHR = reinterpret_cast<PFN_vkGetPhysicalDeviceSurfaceFormatsKHR>(value);
}

//  reads the data member PFN_vkGetPhysicalDeviceSurfacePresentModesKHR
//      QRhiVulkan::vkGetPhysicalDeviceSurfacePresentModesKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan41vkGetPhysicalDeviceSurfacePresentModesKHR(
    QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkGetPhysicalDeviceSurfacePresentModesKHR);
}

//  writes the data member PFN_vkGetPhysicalDeviceSurfacePresentModesKHR
//      QRhiVulkan::vkGetPhysicalDeviceSurfacePresentModesKHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan41vkGetPhysicalDeviceSurfacePresentModesKHR(
    QRhiVulkan *self,
    void *value) {
  self->vkGetPhysicalDeviceSurfacePresentModesKHR = reinterpret_cast<PFN_vkGetPhysicalDeviceSurfacePresentModesKHR>(value);
}

#if defined(VK_KHR_create_renderpass2)
//  reads the data member PFN_vkCreateRenderPass2KHR
//      QRhiVulkan::vkCreateRenderPass2KHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan22vkCreateRenderPass2KHR(QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkCreateRenderPass2KHR);
}
#endif  // defined(VK_KHR_create_renderpass2)

#if defined(VK_KHR_create_renderpass2)
//  writes the data member PFN_vkCreateRenderPass2KHR
//      QRhiVulkan::vkCreateRenderPass2KHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan22vkCreateRenderPass2KHR(
    QRhiVulkan *self,
    void *value) {
  self->vkCreateRenderPass2KHR = reinterpret_cast<PFN_vkCreateRenderPass2KHR>(value);
}
#endif  // defined(VK_KHR_create_renderpass2)

#if defined(VK_EXT_device_fault)
//  reads the data member PFN_vkGetDeviceFaultInfoEXT
//      QRhiVulkan::vkGetDeviceFaultInfoEXT
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan23vkGetDeviceFaultInfoEXT(QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkGetDeviceFaultInfoEXT);
}
#endif  // defined(VK_EXT_device_fault)

#if defined(VK_EXT_device_fault)
//  writes the data member PFN_vkGetDeviceFaultInfoEXT
//      QRhiVulkan::vkGetDeviceFaultInfoEXT
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan23vkGetDeviceFaultInfoEXT(
    QRhiVulkan *self,
    void *value) {
  self->vkGetDeviceFaultInfoEXT = reinterpret_cast<PFN_vkGetDeviceFaultInfoEXT>(value);
}
#endif  // defined(VK_EXT_device_fault)

//  reads the data member VkPipelineCache QRhiVulkan::pipelineCache
extern "C" Q_DECL_EXPORT
VkPipelineCache ritual_get_10QRhiVulkan13pipelineCache(QRhiVulkan *self) {
  return self->pipelineCache;
}

//  writes the data member VkPipelineCache QRhiVulkan::pipelineCache
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan13pipelineCache(
    QRhiVulkan *self,
    VkPipelineCache value) {
  self->pipelineCache = value;
}

//  reads the data member VkQueryPool QRhiVulkan::timestampQueryPool
extern "C" Q_DECL_EXPORT
VkQueryPool ritual_get_10QRhiVulkan18timestampQueryPool(QRhiVulkan *self) {
  return self->timestampQueryPool;
}

//  writes the data member VkQueryPool QRhiVulkan::timestampQueryPool
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan18timestampQueryPool(
    QRhiVulkan *self,
    VkQueryPool value) {
  self->timestampQueryPool = value;
}

//  reads the data member QBitArray QRhiVulkan::timestampQueryPoolMap
extern "C" Q_DECL_EXPORT
QBitArray *ritual_get_10QRhiVulkan21timestampQueryPoolMap(QRhiVulkan *self) {
  return &self->timestampQueryPoolMap;
}

//  writes the data member QBitArray QRhiVulkan::timestampQueryPoolMap
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan21timestampQueryPoolMap(
    QRhiVulkan *self,
    const QBitArray *value) {
  self->timestampQueryPoolMap = *value;
}

//  reads the data member QMatrix4x4 QRhiVulkan::clipCorrectMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10QRhiVulkan17clipCorrectMatrix(QRhiVulkan *self) {
  return &self->clipCorrectMatrix;
}

//  writes the data member QMatrix4x4 QRhiVulkan::clipCorrectMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan17clipCorrectMatrix(
    QRhiVulkan *self,
    const QMatrix4x4 *value) {
  self->clipCorrectMatrix = *value;
}

//  reads the data member QVkSwapChain * QRhiVulkan::currentSwapChain
extern "C" Q_DECL_EXPORT
QVkSwapChain *ritual_get_10QRhiVulkan16currentSwapChain(QRhiVulkan *self) {
  return self->currentSwapChain;
}

//  writes the data member QVkSwapChain * QRhiVulkan::currentSwapChain
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan16currentSwapChain(
    QRhiVulkan *self,
    QVkSwapChain *value) {
  self->currentSwapChain = value;
}

//  reads the data member QRhiVulkanNativeHandles
//      QRhiVulkan::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
QRhiVulkanNativeHandles *ritual_get_10QRhiVulkan19nativeHandlesStruct(
    QRhiVulkan *self) {
  return &self->nativeHandlesStruct;
}

//  writes the data member QRhiVulkanNativeHandles
//      QRhiVulkan::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan19nativeHandlesStruct(
    QRhiVulkan *self,
    const QRhiVulkanNativeHandles *value) {
  self->nativeHandlesStruct = *value;
}

//  reads the data member QRhiDriverInfo QRhiVulkan::driverInfoStruct
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_get_10QRhiVulkan16driverInfoStruct(QRhiVulkan *self) {
  return &self->driverInfoStruct;
}

//  writes the data member QRhiDriverInfo QRhiVulkan::driverInfoStruct
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan16driverInfoStruct(
    QRhiVulkan *self,
    const QRhiDriverInfo *value) {
  self->driverInfoStruct = *value;
}

//  reads the data member QList<DeferredReleaseEntry>
//      QRhiVulkan::releaseQueue
extern "C" Q_DECL_EXPORT
QList<QRhiVulkan::DeferredReleaseEntry> *ritual_get_10QRhiVulkan12releaseQueue(
    QRhiVulkan *self) {
  return &self->releaseQueue;
}

//  writes the data member QList<DeferredReleaseEntry>
//      QRhiVulkan::releaseQueue
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan12releaseQueue(
    QRhiVulkan *self,
    const QList<QRhiVulkan::DeferredReleaseEntry> *value) {
  self->releaseQueue = *value;
}

#if defined(VK_KHR_fragment_shading_rate)
//  reads the data member PFN_vkCmdSetFragmentShadingRateKHR
//      QRhiVulkan::vkCmdSetFragmentShadingRateKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_10QRhiVulkan30vkCmdSetFragmentShadingRateKHR(
    QRhiVulkan *self) {
  return reinterpret_cast<void *>(self->vkCmdSetFragmentShadingRateKHR);
}
#endif  // defined(VK_KHR_fragment_shading_rate)

#if defined(VK_KHR_fragment_shading_rate)
//  writes the data member PFN_vkCmdSetFragmentShadingRateKHR
//      QRhiVulkan::vkCmdSetFragmentShadingRateKHR
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan30vkCmdSetFragmentShadingRateKHR(
    QRhiVulkan *self,
    void *value) {
  self->vkCmdSetFragmentShadingRateKHR = reinterpret_cast<PFN_vkCmdSetFragmentShadingRateKHR>(value);
}
#endif  // defined(VK_KHR_fragment_shading_rate)

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#include <QtCore/QLoggingCategory>
#include <QtCore/private/qloggingregistry_p.h>
#include <QtGui/private/qrhinull_p.h>
#ifndef QT_NO_OPENGL
#include <QtGui/private/qrhigles2_p.h>
#endif
#if QT_CONFIG(vulkan)
#endif
#ifdef Q_OS_WIN
#include <QtGui/private/qrhid3d11_p.h>
#if __has_include(<D3D12MemAlloc.h>)
#include <QtGui/private/qrhid3d12_p.h>
#endif
#endif
#if QT_CONFIG(metal)
#include <QtGui/private/qrhimetal_p.h>
#endif
#include <limits>
#include <memory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/rhi/qrhi.cpp, line 8567, as local:qrhi.cpp:resourceTypeStr
static const char *resourceTypeStr(const QRhiResource *res)
{
    switch (res->resourceType()) {
    case QRhiResource::Buffer:
        return "Buffer";
    case QRhiResource::Texture:
        return "Texture";
    case QRhiResource::Sampler:
        return "Sampler";
    case QRhiResource::RenderBuffer:
        return "RenderBuffer";
    case QRhiResource::RenderPassDescriptor:
        return "RenderPassDescriptor";
    case QRhiResource::SwapChainRenderTarget:
        return "SwapChainRenderTarget";
    case QRhiResource::TextureRenderTarget:
        return "TextureRenderTarget";
    case QRhiResource::ShaderResourceBindings:
        return "ShaderResourceBindings";
    case QRhiResource::GraphicsPipeline:
        return "GraphicsPipeline";
    case QRhiResource::SwapChain:
        return "SwapChain";
    case QRhiResource::ComputePipeline:
        return "ComputePipeline";
    case QRhiResource::CommandBuffer:
        return "CommandBuffer";
    case QRhiResource::ShadingRateMap:
        return "ShadingRateMap";
    }

    Q_UNREACHABLE_RETURN("");
}

//  from src/gui/rhi/qrhi.cpp, line 12099, as local:qrhi.cpp:earlierStage
static inline QRhiPassResourceTracker::BufferStage earlierStage(QRhiPassResourceTracker::BufferStage a,
                                                                QRhiPassResourceTracker::BufferStage b)
{
    return QRhiPassResourceTracker::BufferStage(qMin(int(a), int(b)));
}

//  from src/gui/rhi/qrhi.cpp, line 12132, as local:qrhi.cpp:earlierStage@12132
static inline QRhiPassResourceTracker::TextureStage earlierStage(QRhiPassResourceTracker::TextureStage a,
                                                                 QRhiPassResourceTracker::TextureStage b)
{
    return QRhiPassResourceTracker::TextureStage(qMin(int(a), int(b)));
}

//  from src/gui/rhi/qrhi.cpp, line 12138, as local:qrhi.cpp:isImageLoadStore
static inline bool isImageLoadStore(QRhiPassResourceTracker::TextureAccess access)
{
    return access == QRhiPassResourceTracker::TexStorageLoad
            || access == QRhiPassResourceTracker::TexStorageStore
            || access == QRhiPassResourceTracker::TexStorageLoadStore;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 374, as local:qrhivulkan.cpp:aligned
template <class Int>
inline Int aligned(Int v, Int byteAlign)
{
    return (v + byteAlign - 1) & ~(byteAlign - 1);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 523, as local:qrhivulkan.cpp:addToChain
template<typename T>
static inline void addToChain(T *head, void *entry)
{
    VkBaseOutStructure *s = reinterpret_cast<VkBaseOutStructure *>(head);
    for ( ; ; ) {
        VkBaseOutStructure *next = reinterpret_cast<VkBaseOutStructure *>(s->pNext);
        if (next)
            s = next;
        else
            break;
    }
    s->pNext = reinterpret_cast<VkBaseOutStructure *>(entry);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 1358, as local:qrhivulkan.cpp:toVkTextureFormat
static inline VkFormat toVkTextureFormat(QRhiTexture::Format format, QRhiTexture::Flags flags)
{
    const bool srgb = flags.testFlag(QRhiTexture::sRGB);
    switch (format) {
    case QRhiTexture::RGBA8:
        return srgb ? VK_FORMAT_R8G8B8A8_SRGB : VK_FORMAT_R8G8B8A8_UNORM;
    case QRhiTexture::BGRA8:
        return srgb ? VK_FORMAT_B8G8R8A8_SRGB : VK_FORMAT_B8G8R8A8_UNORM;
    case QRhiTexture::R8:
        return srgb ? VK_FORMAT_R8_SRGB : VK_FORMAT_R8_UNORM;
    case QRhiTexture::RG8:
        return srgb ? VK_FORMAT_R8G8_SRGB : VK_FORMAT_R8G8_UNORM;
    case QRhiTexture::R16:
        return VK_FORMAT_R16_UNORM;
    case QRhiTexture::RG16:
        return VK_FORMAT_R16G16_UNORM;
    case QRhiTexture::RED_OR_ALPHA8:
        return VK_FORMAT_R8_UNORM;

    case QRhiTexture::RGBA16F:
        return VK_FORMAT_R16G16B16A16_SFLOAT;
    case QRhiTexture::RGBA32F:
        return VK_FORMAT_R32G32B32A32_SFLOAT;
    case QRhiTexture::R16F:
        return VK_FORMAT_R16_SFLOAT;
    case QRhiTexture::R32F:
        return VK_FORMAT_R32_SFLOAT;

    case QRhiTexture::RGB10A2:
        // intentionally A2B10G10R10, not A2R10G10B10
        return VK_FORMAT_A2B10G10R10_UNORM_PACK32;

    case QRhiTexture::R8SI:
        return VK_FORMAT_R8_SINT;
    case QRhiTexture::R32SI:
        return VK_FORMAT_R32_SINT;
    case QRhiTexture::RG32SI:
        return VK_FORMAT_R32G32_SINT;
    case QRhiTexture::RGBA32SI:
        return VK_FORMAT_R32G32B32A32_SINT;

    case QRhiTexture::R8UI:
        return VK_FORMAT_R8_UINT;
    case QRhiTexture::R32UI:
        return VK_FORMAT_R32_UINT;
    case QRhiTexture::RG32UI:
        return VK_FORMAT_R32G32_UINT;
    case QRhiTexture::RGBA32UI:
        return VK_FORMAT_R32G32B32A32_UINT;

    case QRhiTexture::D16:
        return VK_FORMAT_D16_UNORM;
    case QRhiTexture::D24:
        return VK_FORMAT_X8_D24_UNORM_PACK32;
    case QRhiTexture::D24S8:
        return VK_FORMAT_D24_UNORM_S8_UINT;
    case QRhiTexture::D32F:
        return VK_FORMAT_D32_SFLOAT;
    case QRhiTexture::D32FS8:
        return VK_FORMAT_D32_SFLOAT_S8_UINT;

    case QRhiTexture::BC1:
        return srgb ? VK_FORMAT_BC1_RGB_SRGB_BLOCK : VK_FORMAT_BC1_RGB_UNORM_BLOCK;
    case QRhiTexture::BC2:
        return srgb ? VK_FORMAT_BC2_SRGB_BLOCK : VK_FORMAT_BC2_UNORM_BLOCK;
    case QRhiTexture::BC3:
        return srgb ? VK_FORMAT_BC3_SRGB_BLOCK : VK_FORMAT_BC3_UNORM_BLOCK;
    case QRhiTexture::BC4:
        return VK_FORMAT_BC4_UNORM_BLOCK;
    case QRhiTexture::BC5:
        return VK_FORMAT_BC5_UNORM_BLOCK;
    case QRhiTexture::BC6H:
        return VK_FORMAT_BC6H_UFLOAT_BLOCK;
    case QRhiTexture::BC7:
        return srgb ? VK_FORMAT_BC7_SRGB_BLOCK : VK_FORMAT_BC7_UNORM_BLOCK;

    case QRhiTexture::ETC2_RGB8:
        return srgb ? VK_FORMAT_ETC2_R8G8B8_SRGB_BLOCK : VK_FORMAT_ETC2_R8G8B8_UNORM_BLOCK;
    case QRhiTexture::ETC2_RGB8A1:
        return srgb ? VK_FORMAT_ETC2_R8G8B8A1_SRGB_BLOCK : VK_FORMAT_ETC2_R8G8B8A1_UNORM_BLOCK;
    case QRhiTexture::ETC2_RGBA8:
        return srgb ? VK_FORMAT_ETC2_R8G8B8A8_SRGB_BLOCK : VK_FORMAT_ETC2_R8G8B8A8_UNORM_BLOCK;

    case QRhiTexture::ASTC_4x4:
        return srgb ? VK_FORMAT_ASTC_4x4_SRGB_BLOCK : VK_FORMAT_ASTC_4x4_UNORM_BLOCK;
    case QRhiTexture::ASTC_5x4:
        return srgb ? VK_FORMAT_ASTC_5x4_SRGB_BLOCK : VK_FORMAT_ASTC_5x4_UNORM_BLOCK;
    case QRhiTexture::ASTC_5x5:
        return srgb ? VK_FORMAT_ASTC_5x5_SRGB_BLOCK : VK_FORMAT_ASTC_5x5_UNORM_BLOCK;
    case QRhiTexture::ASTC_6x5:
        return srgb ? VK_FORMAT_ASTC_6x5_SRGB_BLOCK : VK_FORMAT_ASTC_6x5_UNORM_BLOCK;
    case QRhiTexture::ASTC_6x6:
        return srgb ? VK_FORMAT_ASTC_6x6_SRGB_BLOCK : VK_FORMAT_ASTC_6x6_UNORM_BLOCK;
    case QRhiTexture::ASTC_8x5:
        return srgb ? VK_FORMAT_ASTC_8x5_SRGB_BLOCK : VK_FORMAT_ASTC_8x5_UNORM_BLOCK;
    case QRhiTexture::ASTC_8x6:
        return srgb ? VK_FORMAT_ASTC_8x6_SRGB_BLOCK : VK_FORMAT_ASTC_8x6_UNORM_BLOCK;
    case QRhiTexture::ASTC_8x8:
        return srgb ? VK_FORMAT_ASTC_8x8_SRGB_BLOCK : VK_FORMAT_ASTC_8x8_UNORM_BLOCK;
    case QRhiTexture::ASTC_10x5:
        return srgb ? VK_FORMAT_ASTC_10x5_SRGB_BLOCK : VK_FORMAT_ASTC_10x5_UNORM_BLOCK;
    case QRhiTexture::ASTC_10x6:
        return srgb ? VK_FORMAT_ASTC_10x6_SRGB_BLOCK : VK_FORMAT_ASTC_10x6_UNORM_BLOCK;
    case QRhiTexture::ASTC_10x8:
        return srgb ? VK_FORMAT_ASTC_10x8_SRGB_BLOCK : VK_FORMAT_ASTC_10x8_UNORM_BLOCK;
    case QRhiTexture::ASTC_10x10:
        return srgb ? VK_FORMAT_ASTC_10x10_SRGB_BLOCK : VK_FORMAT_ASTC_10x10_UNORM_BLOCK;
    case QRhiTexture::ASTC_12x10:
        return srgb ? VK_FORMAT_ASTC_12x10_SRGB_BLOCK : VK_FORMAT_ASTC_12x10_UNORM_BLOCK;
    case QRhiTexture::ASTC_12x12:
        return srgb ? VK_FORMAT_ASTC_12x12_SRGB_BLOCK : VK_FORMAT_ASTC_12x12_UNORM_BLOCK;

    default:
        Q_UNREACHABLE_RETURN(VK_FORMAT_R8G8B8A8_UNORM);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 1503, as local:qrhivulkan.cpp:isDepthTextureFormat
static constexpr inline bool isDepthTextureFormat(QRhiTexture::Format format)
{
    switch (format) {
    case QRhiTexture::Format::D16:
    case QRhiTexture::Format::D24:
    case QRhiTexture::Format::D24S8:
    case QRhiTexture::Format::D32F:
    case QRhiTexture::Format::D32FS8:
        return true;

    default:
        return false;
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 1518, as local:qrhivulkan.cpp:isStencilTextureFormat
static constexpr inline bool isStencilTextureFormat(QRhiTexture::Format format)
{
    switch (format) {
    case QRhiTexture::Format::D24S8:
    case QRhiTexture::Format::D32FS8:
        return true;

    default:
        return false;
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 1530, as local:qrhivulkan.cpp:aspectMaskForTextureFormat
static constexpr inline VkImageAspectFlags aspectMaskForTextureFormat(QRhiTexture::Format format)
{
    if (isDepthTextureFormat(format)) {
        if (isStencilTextureFormat(format))
            return VK_IMAGE_ASPECT_DEPTH_BIT | VK_IMAGE_ASPECT_STENCIL_BIT;
        else
            return VK_IMAGE_ASPECT_DEPTH_BIT;
    } else {
        return VK_IMAGE_ASPECT_COLOR_BIT;
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 1718, as local:qrhivulkan.cpp:MultiViewRenderPassSetupHelper
struct MultiViewRenderPassSetupHelper
{
    bool prepare(VkRenderPassCreateInfo *rpInfo, int multiViewCount, bool multiViewCap)
    {
        if (multiViewCount < 2)
            return true;
        if (!multiViewCap) {
            qWarning("Cannot create multiview render pass without support for the Vulkan 1.1 multiview feature");
            return false;
        }
#ifdef VK_VERSION_1_1
        uint32_t allViewsMask = 0;
        for (uint32_t i = 0; i < uint32_t(multiViewCount); ++i)
            allViewsMask |= (1 << i);
        multiViewMask = allViewsMask;
        multiViewCorrelationMask = allViewsMask;
        multiViewInfo.sType = VK_STRUCTURE_TYPE_RENDER_PASS_MULTIVIEW_CREATE_INFO;
        multiViewInfo.subpassCount = 1;
        multiViewInfo.pViewMasks = &multiViewMask;
        multiViewInfo.correlationMaskCount = 1;
        multiViewInfo.pCorrelationMasks = &multiViewCorrelationMask;
        rpInfo->pNext = &multiViewInfo;
#endif
        return true;
    }

#ifdef VK_VERSION_1_1
    VkRenderPassMultiviewCreateInfo multiViewInfo = {};
    uint32_t multiViewMask = 0;
    uint32_t multiViewCorrelationMask = 0;
#endif
};

//  from src/gui/rhi/qrhivulkan.cpp, line 1755, as local:qrhivulkan.cpp:RenderPass2SetupHelper
#if defined(VK_KHR_create_renderpass2)
struct RenderPass2SetupHelper
{
    RenderPass2SetupHelper(QRhiVulkan *rhiD) : rhiD(rhiD) { }

    bool prepare(VkRenderPassCreateInfo2 *rpInfo2, const VkRenderPassCreateInfo *rpInfo, const QVkRenderPassDescriptor *rpD, int multiViewCount) {
        *rpInfo2 = {};

        viewMask = 0;
        if (multiViewCount >= 2) {
            for (uint32_t i = 0; i < uint32_t(multiViewCount); ++i)
                viewMask |= (1 << i);
        }

        attDescs2.resize(rpInfo->attachmentCount);
        for (qsizetype i = 0; i < attDescs2.count(); ++i) {
            VkAttachmentDescription2KHR &att2(attDescs2[i]);
            const VkAttachmentDescription &att(rpInfo->pAttachments[i]);
            att2 = {};
            att2.sType = VK_STRUCTURE_TYPE_ATTACHMENT_DESCRIPTION_2;
            att2.flags = att.flags;
            att2.format = att.format;
            att2.samples = att.samples;
            att2.loadOp = att.loadOp;
            att2.storeOp = att.storeOp;
            att2.stencilLoadOp = att.stencilLoadOp;
            att2.stencilStoreOp = att.stencilStoreOp;
            att2.initialLayout = att.initialLayout;
            att2.finalLayout = att.finalLayout;
        }

        attRefs2.clear();
        subpass2 = {};
        subpass2.sType = VK_STRUCTURE_TYPE_SUBPASS_DESCRIPTION_2_KHR;
        const VkSubpassDescription &subpassDesc(rpInfo->pSubpasses[0]);
        subpass2.flags = subpassDesc.flags;
        subpass2.pipelineBindPoint = subpassDesc.pipelineBindPoint;
        if (multiViewCount >= 2)
            subpass2.viewMask = viewMask;

        // color attachment refs
        qsizetype startIndex = attRefs2.count();
        for (uint32_t j = 0; j < subpassDesc.colorAttachmentCount; ++j) {
            attRefs2.append({});
            VkAttachmentReference2KHR &attref2(attRefs2.last());
            const VkAttachmentReference &attref(subpassDesc.pColorAttachments[j]);
            attref2.sType = VK_STRUCTURE_TYPE_ATTACHMENT_REFERENCE_2_KHR;
            attref2.attachment = attref.attachment;
            attref2.layout = attref.layout;
            attref2.aspectMask = VK_IMAGE_ASPECT_COLOR_BIT;
        }
        subpass2.colorAttachmentCount = subpassDesc.colorAttachmentCount;
        subpass2.pColorAttachments = attRefs2.constData() + startIndex;

        // color resolve refs
        if (subpassDesc.pResolveAttachments) {
            startIndex = attRefs2.count();
            for (uint32_t j = 0; j < subpassDesc.colorAttachmentCount; ++j) {
                attRefs2.append({});
                VkAttachmentReference2KHR &attref2(attRefs2.last());
                const VkAttachmentReference &attref(subpassDesc.pResolveAttachments[j]);
                attref2.sType = VK_STRUCTURE_TYPE_ATTACHMENT_REFERENCE_2_KHR;
                attref2.attachment = attref.attachment;
                attref2.layout = attref.layout;
                attref2.aspectMask = VK_IMAGE_ASPECT_COLOR_BIT;
            }
            subpass2.pResolveAttachments = attRefs2.constData() + startIndex;
        }

        // depth-stencil ref
        if (subpassDesc.pDepthStencilAttachment) {
            startIndex = attRefs2.count();
            attRefs2.append({});
            VkAttachmentReference2KHR &attref2(attRefs2.last());
            const VkAttachmentReference &attref(*subpassDesc.pDepthStencilAttachment);
            attref2.sType = VK_STRUCTURE_TYPE_ATTACHMENT_REFERENCE_2_KHR;
            attref2.attachment = attref.attachment;
            attref2.layout = attref.layout;
            attref2.aspectMask = VK_IMAGE_ASPECT_DEPTH_BIT | VK_IMAGE_ASPECT_STENCIL_BIT;
            subpass2.pDepthStencilAttachment = attRefs2.constData() + startIndex;
        }

        // depth-stencil resolve ref
#ifdef VK_KHR_depth_stencil_resolve
        dsResolveDesc = {};
        if (rpD->hasDepthStencilResolve) {
            startIndex = attRefs2.count();
            attRefs2.append({});
            VkAttachmentReference2KHR &attref2(attRefs2.last());
            attref2.sType = VK_STRUCTURE_TYPE_ATTACHMENT_REFERENCE_2_KHR;
            attref2.attachment = rpD->dsResolveRef.attachment;
            attref2.layout = rpD->dsResolveRef.layout;
            attref2.aspectMask = VK_IMAGE_ASPECT_DEPTH_BIT | VK_IMAGE_ASPECT_STENCIL_BIT;
            dsResolveDesc.sType = VK_STRUCTURE_TYPE_SUBPASS_DESCRIPTION_DEPTH_STENCIL_RESOLVE_KHR;
            dsResolveDesc.depthResolveMode = VK_RESOLVE_MODE_SAMPLE_ZERO_BIT;
            dsResolveDesc.stencilResolveMode = VK_RESOLVE_MODE_SAMPLE_ZERO_BIT;
            dsResolveDesc.pDepthStencilResolveAttachment = attRefs2.constData() + startIndex;
            addToChain(&subpass2, &dsResolveDesc);
        }
#endif

#ifdef VK_KHR_fragment_shading_rate
        shadingRateAttInfo = {};
        if (rpD->hasShadingRateMap) {
            startIndex = attRefs2.count();
            attRefs2.append({});
            VkAttachmentReference2KHR &attref2(attRefs2.last());
            attref2.sType = VK_STRUCTURE_TYPE_ATTACHMENT_REFERENCE_2_KHR;
            attref2.attachment = rpD->shadingRateRef.attachment;
            attref2.layout = rpD->shadingRateRef.layout;
            shadingRateAttInfo.sType = VK_STRUCTURE_TYPE_FRAGMENT_SHADING_RATE_ATTACHMENT_INFO_KHR;
            shadingRateAttInfo.pFragmentShadingRateAttachment = attRefs2.constData() + startIndex;
            shadingRateAttInfo.shadingRateAttachmentTexelSize.width = rhiD->caps.imageBasedShadingRateTileSize;
            shadingRateAttInfo.shadingRateAttachmentTexelSize.height = rhiD->caps.imageBasedShadingRateTileSize;
            addToChain(&subpass2, &shadingRateAttInfo);
        }
#endif

        // subpass dependencies, typically 0, 1, 2 of them,
        // depending on targeting swapchain or texture
        subpassDeps2.clear();
        for (uint32_t i = 0; i < rpInfo->dependencyCount; ++i) {
            const VkSubpassDependency &dep(rpInfo->pDependencies[i]);
            subpassDeps2.append({});
            VkSubpassDependency2 &dep2(subpassDeps2.last());
            dep2.sType = VK_STRUCTURE_TYPE_SUBPASS_DEPENDENCY_2_KHR;
            dep2.srcSubpass = dep.srcSubpass;
            dep2.dstSubpass = dep.dstSubpass;
            dep2.srcStageMask = dep.srcStageMask;
            dep2.dstStageMask = dep.dstStageMask;
            dep2.srcAccessMask = dep.srcAccessMask;
            dep2.dstAccessMask = dep.dstAccessMask;
            dep2.dependencyFlags = dep.dependencyFlags;
        }

        rpInfo2->sType = VK_STRUCTURE_TYPE_RENDER_PASS_CREATE_INFO_2_KHR;
        rpInfo2->pNext = nullptr; // the 1.1 VkRenderPassMultiviewCreateInfo is part of the '2' structs
        rpInfo2->flags = rpInfo->flags;
        rpInfo2->attachmentCount = rpInfo->attachmentCount;
        rpInfo2->pAttachments = attDescs2.constData();
        rpInfo2->subpassCount = 1;
        rpInfo2->pSubpasses = &subpass2;
        rpInfo2->dependencyCount = subpassDeps2.count();
        rpInfo2->pDependencies = !subpassDeps2.isEmpty() ? subpassDeps2.constData() : nullptr;
        if (multiViewCount >= 2) {
            rpInfo2->correlatedViewMaskCount = 1;
            rpInfo2->pCorrelatedViewMasks = &viewMask;
        }
        return true;
    }

    QRhiVulkan *rhiD;
    QVarLengthArray<VkAttachmentDescription2KHR, 8> attDescs2;
    QVarLengthArray<VkAttachmentReference2KHR, 8> attRefs2;
    VkSubpassDescription2KHR subpass2;
    QVarLengthArray<VkSubpassDependency2KHR, 4> subpassDeps2;
#ifdef VK_KHR_depth_stencil_resolve
    VkSubpassDescriptionDepthStencilResolveKHR dsResolveDesc;
#endif
#ifdef VK_KHR_fragment_shading_rate
    VkFragmentShadingRateAttachmentInfoKHR shadingRateAttInfo;
#endif
    uint32_t viewMask;
};
#endif  // defined(VK_KHR_create_renderpass2)

//  from src/gui/rhi/qrhivulkan.cpp, line 1920, as local:qrhivulkan.cpp:fillRenderPassCreateInfo
static void fillRenderPassCreateInfo(VkRenderPassCreateInfo *rpInfo,
                                     VkSubpassDescription *subpassDesc,
                                     QVkRenderPassDescriptor *rpD)
{
    memset(subpassDesc, 0, sizeof(VkSubpassDescription));
    subpassDesc->pipelineBindPoint = VK_PIPELINE_BIND_POINT_GRAPHICS;
    subpassDesc->colorAttachmentCount = uint32_t(rpD->colorRefs.size());
    subpassDesc->pColorAttachments = !rpD->colorRefs.isEmpty() ? rpD->colorRefs.constData() : nullptr;
    subpassDesc->pDepthStencilAttachment = rpD->hasDepthStencil ? &rpD->dsRef : nullptr;
    subpassDesc->pResolveAttachments = !rpD->resolveRefs.isEmpty() ? rpD->resolveRefs.constData() : nullptr;

    memset(rpInfo, 0, sizeof(VkRenderPassCreateInfo));
    rpInfo->sType = VK_STRUCTURE_TYPE_RENDER_PASS_CREATE_INFO;
    rpInfo->attachmentCount = uint32_t(rpD->attDescs.size());
    rpInfo->pAttachments = rpD->attDescs.constData();
    rpInfo->subpassCount = 1;
    rpInfo->pSubpasses = subpassDesc;
    rpInfo->dependencyCount = uint32_t(rpD->subpassDeps.size());
    rpInfo->pDependencies = !rpD->subpassDeps.isEmpty() ? rpD->subpassDeps.constData() : nullptr;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3224, as local:qrhivulkan.cpp:toPassTrackerUsageState
static inline QRhiPassResourceTracker::UsageState toPassTrackerUsageState(const QVkBuffer::UsageState &bufUsage)
{
    QRhiPassResourceTracker::UsageState u;
    u.layout = 0; // unused with buffers
    u.access = int(bufUsage.access);
    u.stage = int(bufUsage.stage);
    return u;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3233, as local:qrhivulkan.cpp:toPassTrackerUsageState@3233
static inline QRhiPassResourceTracker::UsageState toPassTrackerUsageState(const QVkTexture::UsageState &texUsage)
{
    QRhiPassResourceTracker::UsageState u;
    u.layout = texUsage.layout;
    u.access = int(texUsage.access);
    u.stage = int(texUsage.stage);
    return u;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3580, as local:qrhivulkan.cpp:qrhivk_accumulateComputeResource
template<typename T>
inline void qrhivk_accumulateComputeResource(T *writtenResources, QRhiResource *resource,
                                             QRhiShaderResourceBinding::Type bindingType,
                                             int loadTypeVal, int storeTypeVal, int loadStoreTypeVal)
{
    VkAccessFlags access = 0;
    if (bindingType == loadTypeVal) {
        access = VK_ACCESS_SHADER_READ_BIT;
    } else {
        access = VK_ACCESS_SHADER_WRITE_BIT;
        if (bindingType == loadStoreTypeVal)
            access |= VK_ACCESS_SHADER_READ_BIT;
    }
    auto it = writtenResources->find(resource);
    if (it != writtenResources->end())
        it->second.accessFlags |= access;
    else if (bindingType == storeTypeVal || bindingType == loadStoreTypeVal)
        writtenResources->insert(resource, { access, true });
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3906, as local:qrhivulkan.cpp:accessIsWrite
static inline bool accessIsWrite(VkAccessFlags access)
{
    return (access & VK_ACCESS_SHADER_WRITE_BIT) != 0
            || (access & VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT) != 0
            || (access & VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT) != 0
            || (access & VK_ACCESS_TRANSFER_WRITE_BIT) != 0
            || (access & VK_ACCESS_HOST_WRITE_BIT) != 0
            || (access & VK_ACCESS_MEMORY_WRITE_BIT) != 0;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5196, as local:qrhivulkan.cpp:toVkAccess
static inline VkAccessFlags toVkAccess(QRhiPassResourceTracker::BufferAccess access)
{
    switch (access) {
    case QRhiPassResourceTracker::BufIndirectDraw:
        return VK_ACCESS_INDIRECT_COMMAND_READ_BIT;
    case QRhiPassResourceTracker::BufVertexInput:
        return VK_ACCESS_VERTEX_ATTRIBUTE_READ_BIT;
    case QRhiPassResourceTracker::BufIndexRead:
        return VK_ACCESS_INDEX_READ_BIT;
    case QRhiPassResourceTracker::BufUniformRead:
        return VK_ACCESS_UNIFORM_READ_BIT;
    case QRhiPassResourceTracker::BufStorageLoad:
        return VK_ACCESS_SHADER_READ_BIT;
    case QRhiPassResourceTracker::BufStorageStore:
        return VK_ACCESS_SHADER_WRITE_BIT;
    case QRhiPassResourceTracker::BufStorageLoadStore:
        return VK_ACCESS_SHADER_READ_BIT | VK_ACCESS_SHADER_WRITE_BIT;
    default:
        Q_UNREACHABLE();
        break;
    }
    return 0;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5220, as local:qrhivulkan.cpp:toVkPipelineStage
static inline VkPipelineStageFlags toVkPipelineStage(QRhiPassResourceTracker::BufferStage stage)
{
    switch (stage) {
    case QRhiPassResourceTracker::BufIndirectDrawStage:
        return VK_PIPELINE_STAGE_DRAW_INDIRECT_BIT;
    case QRhiPassResourceTracker::BufVertexInputStage:
        return VK_PIPELINE_STAGE_VERTEX_INPUT_BIT;
    case QRhiPassResourceTracker::BufVertexStage:
        return VK_PIPELINE_STAGE_VERTEX_SHADER_BIT;
    case QRhiPassResourceTracker::BufTCStage:
        return VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT;
    case QRhiPassResourceTracker::BufTEStage:
        return VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT;
    case QRhiPassResourceTracker::BufFragmentStage:
        return VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT;
    case QRhiPassResourceTracker::BufComputeStage:
        return VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT;
    case QRhiPassResourceTracker::BufGeometryStage:
        return VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT;
    default:
        Q_UNREACHABLE();
        break;
    }
    return 0;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5246, as local:qrhivulkan.cpp:toVkBufferUsageState
static inline QVkBuffer::UsageState toVkBufferUsageState(QRhiPassResourceTracker::UsageState usage)
{
    QVkBuffer::UsageState u;
    u.access = VkAccessFlags(usage.access);
    u.stage = VkPipelineStageFlags(usage.stage);
    return u;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5254, as local:qrhivulkan.cpp:toVkLayout
static inline VkImageLayout toVkLayout(QRhiPassResourceTracker::TextureAccess access)
{
    switch (access) {
    case QRhiPassResourceTracker::TexSample:
        return VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL;
    case QRhiPassResourceTracker::TexColorOutput:
        return VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL;
    case QRhiPassResourceTracker::TexDepthOutput:
    case QRhiPassResourceTracker::TexDepthResolveOutput:
        return VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL;
    case QRhiPassResourceTracker::TexStorageLoad:
    case QRhiPassResourceTracker::TexStorageStore:
    case QRhiPassResourceTracker::TexStorageLoadStore:
        return VK_IMAGE_LAYOUT_GENERAL;
    case QRhiPassResourceTracker::TexShadingRate:
#ifdef VK_KHR_fragment_shading_rate
        return VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR;
#else
        return VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL;
#endif
    default:
        Q_UNREACHABLE();
        break;
    }
    return VK_IMAGE_LAYOUT_GENERAL;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5281, as local:qrhivulkan.cpp:toVkAccess@5281
static inline VkAccessFlags toVkAccess(QRhiPassResourceTracker::TextureAccess access)
{
    switch (access) {
    case QRhiPassResourceTracker::TexSample:
        return VK_ACCESS_SHADER_READ_BIT;
    case QRhiPassResourceTracker::TexColorOutput:
        return VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT;
    case QRhiPassResourceTracker::TexDepthOutput:
        return VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT;
    case QRhiPassResourceTracker::TexDepthResolveOutput:
        // a multisample resolve, even for depth-stencil, is a color attachment
        // write as far as synchronization is concerned
        return VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT;
    case QRhiPassResourceTracker::TexStorageLoad:
        return VK_ACCESS_SHADER_READ_BIT;
    case QRhiPassResourceTracker::TexStorageStore:
        return VK_ACCESS_SHADER_WRITE_BIT;
    case QRhiPassResourceTracker::TexStorageLoadStore:
        return VK_ACCESS_SHADER_READ_BIT | VK_ACCESS_SHADER_WRITE_BIT;
    case QRhiPassResourceTracker::TexShadingRate:
        return 0;
    default:
        Q_UNREACHABLE();
        break;
    }
    return 0;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5309, as local:qrhivulkan.cpp:toVkPipelineStage@5309
static inline VkPipelineStageFlags toVkPipelineStage(QRhiPassResourceTracker::TextureStage stage)
{
    switch (stage) {
    case QRhiPassResourceTracker::TexVertexStage:
        return VK_PIPELINE_STAGE_VERTEX_SHADER_BIT;
    case QRhiPassResourceTracker::TexTCStage:
        return VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT;
    case QRhiPassResourceTracker::TexTEStage:
        return VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT;
    case QRhiPassResourceTracker::TexFragmentStage:
        return VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT;
    case QRhiPassResourceTracker::TexColorOutputStage:
        return VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT;
    case QRhiPassResourceTracker::TexDepthOutputStage:
        return VK_PIPELINE_STAGE_LATE_FRAGMENT_TESTS_BIT;
    case QRhiPassResourceTracker::TexComputeStage:
        return VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT;
    case QRhiPassResourceTracker::TexGeometryStage:
        return VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT;
    default:
        Q_UNREACHABLE();
        break;
    }
    return 0;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5740, as local:qrhivulkan.cpp:QVkPipelineCacheDataHeader
struct QVkPipelineCacheDataHeader
{
    quint32 rhiId;
    quint32 arch;
    quint32 driverVersion;
    quint32 vendorId;
    quint32 deviceId;
    quint32 dataSize;
    quint32 uuidSize;
    quint32 reserved;
};

//  from src/gui/rhi/qrhivulkan.cpp, line 6684, as local:qrhivulkan.cpp:maybeRenderTargetData
static inline QVkRenderTargetData *maybeRenderTargetData(QVkCommandBuffer *cbD)
{
    Q_ASSERT(cbD->currentTarget);
    QVkRenderTargetData *rtD = nullptr;
    if (cbD->recordingPass == QVkCommandBuffer::RenderPass) {
        switch (cbD->currentTarget->resourceType()) {
        case QRhiResource::SwapChainRenderTarget:
            rtD = &QRHI_RES(QVkSwapChainRenderTarget, cbD->currentTarget)->d;
            break;
        case QRhiResource::TextureRenderTarget:
            rtD = &QRHI_RES(QVkTextureRenderTarget, cbD->currentTarget)->d;
            break;
        default:
            Q_UNREACHABLE();
            break;
        }
    }
    return rtD;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6801, as local:qrhivulkan.cpp:toVkBufferUsage
static inline VkBufferUsageFlagBits toVkBufferUsage(QRhiBuffer::UsageFlags usage)
{
    int u = 0;
    if (usage.testFlag(QRhiBuffer::VertexBuffer))
        u |= VK_BUFFER_USAGE_VERTEX_BUFFER_BIT;
    if (usage.testFlag(QRhiBuffer::IndexBuffer))
        u |= VK_BUFFER_USAGE_INDEX_BUFFER_BIT;
    if (usage.testFlag(QRhiBuffer::UniformBuffer))
        u |= VK_BUFFER_USAGE_UNIFORM_BUFFER_BIT;
    if (usage.testFlag(QRhiBuffer::StorageBuffer))
        u |= VK_BUFFER_USAGE_STORAGE_BUFFER_BIT;
    if (usage.testFlag(QRhiBuffer::IndirectBuffer))
        u |= VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT;
    return VkBufferUsageFlagBits(u);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6817, as local:qrhivulkan.cpp:toVkFilter
static inline VkFilter toVkFilter(QRhiSampler::Filter f)
{
    switch (f) {
    case QRhiSampler::Nearest:
        return VK_FILTER_NEAREST;
    case QRhiSampler::Linear:
        return VK_FILTER_LINEAR;
    default:
        Q_UNREACHABLE_RETURN(VK_FILTER_NEAREST);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6829, as local:qrhivulkan.cpp:toVkMipmapMode
static inline VkSamplerMipmapMode toVkMipmapMode(QRhiSampler::Filter f)
{
    switch (f) {
    case QRhiSampler::None:
        return VK_SAMPLER_MIPMAP_MODE_NEAREST;
    case QRhiSampler::Nearest:
        return VK_SAMPLER_MIPMAP_MODE_NEAREST;
    case QRhiSampler::Linear:
        return VK_SAMPLER_MIPMAP_MODE_LINEAR;
    default:
        Q_UNREACHABLE_RETURN(VK_SAMPLER_MIPMAP_MODE_NEAREST);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6843, as local:qrhivulkan.cpp:toVkAddressMode
static inline VkSamplerAddressMode toVkAddressMode(QRhiSampler::AddressMode m)
{
    switch (m) {
    case QRhiSampler::Repeat:
        return VK_SAMPLER_ADDRESS_MODE_REPEAT;
    case QRhiSampler::ClampToEdge:
        return VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE;
    case QRhiSampler::Mirror:
        return VK_SAMPLER_ADDRESS_MODE_MIRRORED_REPEAT;
    default:
        Q_UNREACHABLE_RETURN(VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7133, as local:qrhivulkan.cpp:toVkDescriptorType
static inline VkDescriptorType toVkDescriptorType(const QRhiShaderResourceBinding::Data *b)
{
    switch (b->type) {
    case QRhiShaderResourceBinding::UniformBuffer:
        return b->u.ubuf.hasDynamicOffset ? VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC
                                          : VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER;

    case QRhiShaderResourceBinding::SampledTexture:
        return VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER;

    case QRhiShaderResourceBinding::Texture:
        return VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE;

    case QRhiShaderResourceBinding::Sampler:
        return VK_DESCRIPTOR_TYPE_SAMPLER;

    case QRhiShaderResourceBinding::ImageLoad:
    case QRhiShaderResourceBinding::ImageStore:
    case QRhiShaderResourceBinding::ImageLoadStore:
        return VK_DESCRIPTOR_TYPE_STORAGE_IMAGE;

    case QRhiShaderResourceBinding::BufferLoad:
    case QRhiShaderResourceBinding::BufferStore:
    case QRhiShaderResourceBinding::BufferLoadStore:
        return VK_DESCRIPTOR_TYPE_STORAGE_BUFFER;

    default:
        Q_UNREACHABLE_RETURN(VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7164, as local:qrhivulkan.cpp:toVkShaderStageFlags
static inline VkShaderStageFlags toVkShaderStageFlags(QRhiShaderResourceBinding::StageFlags stage)
{
    int s = 0;
    if (stage.testFlag(QRhiShaderResourceBinding::VertexStage))
        s |= VK_SHADER_STAGE_VERTEX_BIT;
    if (stage.testFlag(QRhiShaderResourceBinding::FragmentStage))
        s |= VK_SHADER_STAGE_FRAGMENT_BIT;
    if (stage.testFlag(QRhiShaderResourceBinding::ComputeStage))
        s |= VK_SHADER_STAGE_COMPUTE_BIT;
    if (stage.testFlag(QRhiShaderResourceBinding::TessellationControlStage))
        s |= VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT;
    if (stage.testFlag(QRhiShaderResourceBinding::TessellationEvaluationStage))
        s |= VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT;
    if (stage.testFlag(QRhiShaderResourceBinding::GeometryStage))
        s |= VK_SHADER_STAGE_GEOMETRY_BIT;
    return VkShaderStageFlags(s);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7182, as local:qrhivulkan.cpp:toVkTextureCompareOp
static inline VkCompareOp toVkTextureCompareOp(QRhiSampler::CompareOp op)
{
    switch (op) {
    case QRhiSampler::Never:
        return VK_COMPARE_OP_NEVER;
    case QRhiSampler::Less:
        return VK_COMPARE_OP_LESS;
    case QRhiSampler::Equal:
        return VK_COMPARE_OP_EQUAL;
    case QRhiSampler::LessOrEqual:
        return VK_COMPARE_OP_LESS_OR_EQUAL;
    case QRhiSampler::Greater:
        return VK_COMPARE_OP_GREATER;
    case QRhiSampler::NotEqual:
        return VK_COMPARE_OP_NOT_EQUAL;
    case QRhiSampler::GreaterOrEqual:
        return VK_COMPARE_OP_GREATER_OR_EQUAL;
    case QRhiSampler::Always:
        return VK_COMPARE_OP_ALWAYS;
    default:
        Q_UNREACHABLE_RETURN(VK_COMPARE_OP_NEVER);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9178, as local:qrhivulkan.cpp:hdrFormatMatchesVkSurfaceFormat
static inline bool hdrFormatMatchesVkSurfaceFormat(QRhiSwapChain::Format f, const VkSurfaceFormatKHR &s)
{
    switch (f) {
    case QRhiSwapChain::HDRExtendedSrgbLinear:
        return s.format == VK_FORMAT_R16G16B16A16_SFLOAT
                && s.colorSpace == VK_COLOR_SPACE_EXTENDED_SRGB_LINEAR_EXT;
    case QRhiSwapChain::HDR10:
        return s.format == VK_FORMAT_A2B10G10R10_UNORM_PACK32
                && s.colorSpace == VK_COLOR_SPACE_HDR10_ST2084_EXT;
    case QRhiSwapChain::HDRExtendedDisplayP3Linear:
        return s.format == VK_FORMAT_R16G16B16A16_SFLOAT
               && s.colorSpace == VK_COLOR_SPACE_DISPLAY_P3_LINEAR_EXT;
    default:
        break;
    }
    return false;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9261, as local:qrhivulkan.cpp:isSrgbFormat
static inline bool isSrgbFormat(VkFormat format)
{
    switch (format) {
    case VK_FORMAT_R8_SRGB:
    case VK_FORMAT_R8G8_SRGB:
    case VK_FORMAT_R8G8B8_SRGB:
    case VK_FORMAT_B8G8R8_SRGB:
    case VK_FORMAT_R8G8B8A8_SRGB:
    case VK_FORMAT_B8G8R8A8_SRGB:
    case VK_FORMAT_A8B8G8R8_SRGB_PACK32:
        return true;
    default:
        return false;
    }
}

//  from src/gui/rhi/qrhi.cpp, line 12217, as _ZN18QRhiImplementation28clampedSubResourceUploadSizeE5QSize6QPointiS0_b
inline QSize QRhiImplementation::clampedSubResourceUploadSize(QSize size, QPoint dstPos, int level, QSize textureSizeAtLevelZero, bool warn)
{
    const QSize subResSize = q->sizeForMipLevel(level, textureSizeAtLevelZero);
    const bool outOfBoundsHoriz = dstPos.x() + size.width() > subResSize.width();
    const bool outOfBoundsVert = dstPos.y() + size.height() > subResSize.height();
    if (Q_UNLIKELY(outOfBoundsHoriz || outOfBoundsVert)) {
        if (warn) {
            qWarning("Invalid texture upload issued; size %dx%d dst.position %d,%d dst.subresource size %dx%d; size will be clamped",
                     size.width(), size.height(), dstPos.x(), dstPos.y(), subResSize.width(), subResSize.height());
        }
        if (outOfBoundsHoriz)
            size.setWidth(subResSize.width() - dstPos.x());
        if (outOfBoundsVert)
            size.setHeight(subResSize.height() - dstPos.y());
    }
    return size;
}

//  from src/gui/rhi/qrhi.cpp, line 12239, as _ZN18QRhiImplementation41clampedSubResourceUploadSizeForSourceDataE5QSizejjxb
inline QSize QRhiImplementation::clampedSubResourceUploadSizeForSourceData(QSize size, quint32 bpl,
                                                                    quint32 bytesPerPixel,
                                                                    qsizetype dataSize, bool warn)
{
    if (size.isEmpty() || !bytesPerPixel)
        return size;

    const quint64 rowBytes = quint64(bytesPerPixel) * quint64(size.width());
    if (!bpl)
        bpl = quint32(qMin(rowBytes, quint64(std::numeric_limits<quint32>::max())));

    if (quint64(bpl) < rowBytes) {
        if (warn) {
            qWarning("Invalid texture upload issued; source row stride %u is smaller than the %llu "
                     "bytes a row of %d pixels needs; upload will be skipped",
                     bpl, rowBytes, size.width());
        }
        return QSize(size.width(), 0);
    }

    // Row y is read from y * bpl and needs rowBytes bytes, so the last row ends
    // at (height - 1) * bpl + rowBytes.
    const quint64 needed = quint64(bpl) * quint64(size.height() - 1) + rowBytes;
    if (quint64(dataSize) >= needed)
        return size;

    int rows = 0;
    if (quint64(dataSize) >= rowBytes)
        rows = int((quint64(dataSize) - rowBytes) / quint64(bpl)) + 1;

    if (warn) {
        qWarning("Invalid texture upload issued; %lld bytes of data cannot back a %dx%d upload with "
                 "source row stride %u (needs %llu bytes); height will be clamped to %d",
                 qint64(dataSize), size.width(), size.height(), bpl, needed, rows);
    }

    return QSize(size.width(), rows);
}

//  from src/gui/rhi/qrhi.cpp, line 8782, as _ZNK18QRhiImplementation17textureFormatInfoEN11QRhiTexture6FormatERK5QSizePjS5_S5_
inline bool QRhiImplementation::textureFormatInfo(QRhiTexture::Format format, const QSize &size,
                                           quint32 *bpl, quint32 *byteSize, quint32 *bytesPerPixel) const
{
    if (isCompressedFormat(format))
        return compressedFormatInfo(format, size, bpl, byteSize, nullptr);

    quint32 bpc = 0;
    switch (format) {
    case QRhiTexture::RGBA8:
        bpc = 4;
        break;
    case QRhiTexture::BGRA8:
        bpc = 4;
        break;
    case QRhiTexture::R8:
        bpc = 1;
        break;
    case QRhiTexture::RG8:
        bpc = 2;
        break;
    case QRhiTexture::R16:
        bpc = 2;
        break;
    case QRhiTexture::RG16:
        bpc = 4;
        break;
    case QRhiTexture::RED_OR_ALPHA8:
        bpc = 1;
        break;

    case QRhiTexture::RGBA16F:
        bpc = 8;
        break;
    case QRhiTexture::RGBA32F:
        bpc = 16;
        break;
    case QRhiTexture::R16F:
        bpc = 2;
        break;
    case QRhiTexture::R32F:
        bpc = 4;
        break;

    case QRhiTexture::RGB10A2:
        bpc = 4;
        break;

    case QRhiTexture::D16:
        bpc = 2;
        break;
    case QRhiTexture::D24:
    case QRhiTexture::D24S8:
    case QRhiTexture::D32F:
        bpc = 4;
        break;

    case QRhiTexture::D32FS8:
        bpc = 8;
        break;

    case QRhiTexture::R8SI:
    case QRhiTexture::R8UI:
        bpc = 1;
        break;
    case QRhiTexture::R32SI:
    case QRhiTexture::R32UI:
        bpc = 4;
        break;
    case QRhiTexture::RG32SI:
    case QRhiTexture::RG32UI:
        bpc = 8;
        break;
    case QRhiTexture::RGBA32SI:
    case QRhiTexture::RGBA32UI:
        bpc = 16;
        break;

    default:
        Q_UNREACHABLE();
        break;
    }

    const quint32 width = uint(qMax(0, size.width()));
    const quint32 height = uint(qMax(0, size.height()));

    if (bytesPerPixel)
        *bytesPerPixel = bpc;

    // Compute in 64-bit, as safety for extreme geometry that would not fit.
    const quint64 bytesPerLine = quint64(width) * quint64(bpc);
    const quint64 pixelCount = quint64(width) * quint64(height);
    if (bytesPerLine > std::numeric_limits<quint32>::max()
        || pixelCount > std::numeric_limits<quint32>::max() / bpc)
    {
        qWarning("Texture of size %dx%d with format %d has a byte size "
                 "which is too large to be handled",
                 size.width(), size.height(), int(format));
        if (bpl)
            *bpl = 0;
        if (byteSize)
            *byteSize = 0;
        return false;
    }

    if (bpl)
        *bpl = quint32(bytesPerLine);
    if (byteSize)
        *byteSize = quint32(pixelCount * quint64(bpc));

    return true;
}

//  from src/gui/rhi/qrhi.cpp, line 8635, as _ZNK18QRhiImplementation18isCompressedFormatEN11QRhiTexture6FormatE
inline bool QRhiImplementation::isCompressedFormat(QRhiTexture::Format format) const
{
    return (format >= QRhiTexture::BC1 && format <= QRhiTexture::BC7)
            || (format >= QRhiTexture::ETC2_RGB8 && format <= QRhiTexture::ETC2_RGBA8)
            || (format >= QRhiTexture::ASTC_4x4 && format <= QRhiTexture::ASTC_12x12);
}

//  from src/gui/rhi/qrhi.cpp, line 8642, as _ZNK18QRhiImplementation20compressedFormatInfoEN11QRhiTexture6FormatERK5QSizePjS5_PS2_
inline bool QRhiImplementation::compressedFormatInfo(QRhiTexture::Format format, const QSize &size,
                                              quint32 *bpl, quint32 *byteSize,
                                              QSize *blockDim) const
{
    int xdim = 4;
    int ydim = 4;
    quint32 blockSize = 0;

    switch (format) {
    case QRhiTexture::BC1:
        blockSize = 8;
        break;
    case QRhiTexture::BC2:
        blockSize = 16;
        break;
    case QRhiTexture::BC3:
        blockSize = 16;
        break;
    case QRhiTexture::BC4:
        blockSize = 8;
        break;
    case QRhiTexture::BC5:
        blockSize = 16;
        break;
    case QRhiTexture::BC6H:
        blockSize = 16;
        break;
    case QRhiTexture::BC7:
        blockSize = 16;
        break;

    case QRhiTexture::ETC2_RGB8:
        blockSize = 8;
        break;
    case QRhiTexture::ETC2_RGB8A1:
        blockSize = 8;
        break;
    case QRhiTexture::ETC2_RGBA8:
        blockSize = 16;
        break;

    case QRhiTexture::ASTC_4x4:
        blockSize = 16;
        break;
    case QRhiTexture::ASTC_5x4:
        blockSize = 16;
        xdim = 5;
        break;
    case QRhiTexture::ASTC_5x5:
        blockSize = 16;
        xdim = ydim = 5;
        break;
    case QRhiTexture::ASTC_6x5:
        blockSize = 16;
        xdim = 6;
        ydim = 5;
        break;
    case QRhiTexture::ASTC_6x6:
        blockSize = 16;
        xdim = ydim = 6;
        break;
    case QRhiTexture::ASTC_8x5:
        blockSize = 16;
        xdim = 8;
        ydim = 5;
        break;
    case QRhiTexture::ASTC_8x6:
        blockSize = 16;
        xdim = 8;
        ydim = 6;
        break;
    case QRhiTexture::ASTC_8x8:
        blockSize = 16;
        xdim = ydim = 8;
        break;
    case QRhiTexture::ASTC_10x5:
        blockSize = 16;
        xdim = 10;
        ydim = 5;
        break;
    case QRhiTexture::ASTC_10x6:
        blockSize = 16;
        xdim = 10;
        ydim = 6;
        break;
    case QRhiTexture::ASTC_10x8:
        blockSize = 16;
        xdim = 10;
        ydim = 8;
        break;
    case QRhiTexture::ASTC_10x10:
        blockSize = 16;
        xdim = ydim = 10;
        break;
    case QRhiTexture::ASTC_12x10:
        blockSize = 16;
        xdim = 12;
        ydim = 10;
        break;
    case QRhiTexture::ASTC_12x12:
        blockSize = 16;
        xdim = ydim = 12;
        break;

    default:
        Q_UNREACHABLE();
        break;
    }

    const quint32 wblocks = quint32((qint64(qMax(0, size.width())) + xdim - 1) / xdim);
    const quint32 hblocks = quint32((qint64(qMax(0, size.height())) + ydim - 1) / ydim);

    if (blockDim)
        *blockDim = QSize(xdim, ydim);

    // Compute in 64-bit, as safety for extreme geometry that would not fit.
    // wblocks and hblocks are at most 2^29 and blockSize at most 16.
    const quint64 bytesPerLine = quint64(wblocks) * quint64(blockSize);
    const quint64 totalSize = quint64(wblocks) * quint64(hblocks) * quint64(blockSize);
    if (bytesPerLine > std::numeric_limits<quint32>::max()
        || totalSize > std::numeric_limits<quint32>::max())
    {
        qWarning("Compressed texture of size %dx%d with format %d has a byte size of %llu "
                 "which is too large to be handled",
                 size.width(), size.height(), int(format), totalSize);
        if (bpl)
            *bpl = 0;
        if (byteSize)
            *byteSize = 0;
        return false;
    }

    if (bpl)
        *bpl = quint32(bytesPerLine);
    if (byteSize)
        *byteSize = quint32(totalSize);

    return true;
}

//  from src/gui/rhi/qrhi.cpp, line 12105, as _ZN23QRhiPassResourceTracker14registerBufferEP10QRhiBufferiPNS_12BufferAccessEPNS_11BufferStageERKNS_10UsageStateE
inline void QRhiPassResourceTracker::registerBuffer(QRhiBuffer *buf, int slot, BufferAccess *access, BufferStage *stage,
                                             const UsageState &state)
{
    auto it = m_buffers.find(buf);
    if (it != m_buffers.end()) {
        Buffer &b = it->second;
        if (Q_UNLIKELY(b.access != *access)) {
            const QByteArray name = buf->name();
            qWarning("Buffer %p (%s) used with different accesses within the same pass, this is not allowed.",
                     buf, name.constData());
            return;
        }
        if (b.stage != *stage) {
            b.stage = earlierStage(b.stage, *stage);
            *stage = b.stage;
        }
        return;
    }

    Buffer b;
    b.slot = slot;
    b.access = *access;
    b.stage = *stage;
    b.stateAtPassBegin = state; // first use -> initial state
    m_buffers.insert(buf, b);
}

//  from src/gui/rhi/qrhi.cpp, line 12145, as _ZN23QRhiPassResourceTracker15registerTextureEP11QRhiTexturePNS_13TextureAccessEPNS_12TextureStageERKNS_10UsageStateE
inline void QRhiPassResourceTracker::registerTexture(QRhiTexture *tex, TextureAccess *access, TextureStage *stage,
                                              const UsageState &state)
{
    auto it = m_textures.find(tex);
    if (it != m_textures.end()) {
        Texture &t = it->second;
        if (t.access != *access) {
            // Different subresources of a texture may be used for both load
            // and store in the same pass. (think reading from one mip level
            // and writing to another one in a compute shader) This we can
            // handle by treating the entire resource as read-write.
            if (Q_LIKELY(isImageLoadStore(t.access) && isImageLoadStore(*access))) {
                t.access = QRhiPassResourceTracker::TexStorageLoadStore;
                *access = t.access;
            } else {
                const QByteArray name = tex->name();
                qWarning("Texture %p (%s) used with different accesses within the same pass, this is not allowed.",
                         tex, name.constData());
            }
        }
        if (t.stage != *stage) {
            t.stage = earlierStage(t.stage, *stage);
            *stage = t.stage;
        }
        return;
    }

    Texture t;
    t.access = *access;
    t.stage = *stage;
    t.stateAtPassBegin = state; // first use -> initial state
    m_textures.insert(tex, t);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8146, as _ZN17QVkShadingRateMapD1Ev
inline QVkShadingRateMap::~QVkShadingRateMap()
{
    destroy();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8151, as _ZN17QVkShadingRateMap7destroyEv
inline void QVkShadingRateMap::destroy()
{
    if (!texture)
        return;

    texture = nullptr;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8159, as _ZN17QVkShadingRateMap10createFromEP11QRhiTexture
inline bool QVkShadingRateMap::createFrom(QRhiTexture *src)
{
    if (texture)
        destroy();

    texture = QRHI_RES(QVkTexture, src);

    return true;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 4058, as _ZNK10QRhiVulkan20subresUploadByteSizeERK39QRhiTextureSubresourceUploadDescription
inline VkDeviceSize QRhiVulkan::subresUploadByteSize(const QRhiTextureSubresourceUploadDescription &subresDesc) const
{
    VkDeviceSize size = 0;
    const qsizetype imageSizeBytes = subresDesc.image().isNull() ?
                subresDesc.data().size() : subresDesc.image().sizeInBytes();
    if (imageSizeBytes > 0)
        size += aligned(VkDeviceSize(imageSizeBytes), texbufAlign);
    return size;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 4068, as _ZN10QRhiVulkan19prepareUploadSubresEP10QVkTextureiiRK39QRhiTextureSubresourceUploadDescriptionPmPvP15QVarLengthArrayI17VkBufferImageCopyLx16EE
inline void QRhiVulkan::prepareUploadSubres(QVkTexture *texD, int layer, int level,
                                     const QRhiTextureSubresourceUploadDescription &subresDesc,
                                     size_t *curOfs, void *mp,
                                     BufferImageCopyList *copyInfos)
{
    qsizetype copySizeBytes = 0;
    qsizetype imageSizeBytes = 0;
    const void *src = nullptr;
    const bool is3D = texD->m_flags.testFlag(QRhiTexture::ThreeDimensional);
    const bool is1D = texD->m_flags.testFlag(QRhiTexture::OneDimensional);

    VkBufferImageCopy copyInfo = {};
    copyInfo.bufferOffset = *curOfs;
    copyInfo.imageSubresource.aspectMask = VK_IMAGE_ASPECT_COLOR_BIT;
    copyInfo.imageSubresource.mipLevel = uint32_t(level);
    copyInfo.imageSubresource.baseArrayLayer = is3D ? 0 : uint32_t(layer);
    copyInfo.imageSubresource.layerCount = 1;
    copyInfo.imageExtent.depth = 1;
    if (is3D)
        copyInfo.imageOffset.z = uint32_t(layer);
    if (is1D)
        copyInfo.imageOffset.y = uint32_t(layer);

    const QByteArray rawData = subresDesc.data();
    const QPoint dp = subresDesc.destinationTopLeft();
    QImage image = subresDesc.image();
    if (!image.isNull()) {
        copySizeBytes = imageSizeBytes = image.sizeInBytes();
        QSize size = image.size();
        src = image.constBits();
        // Scanlines in QImage are 4 byte aligned so bpl must
        // be taken into account for bufferRowLength.
        int bpc = qMax(1, image.depth() / 8);
        // this is in pixels, not bytes, to make it more complicated...
        copyInfo.bufferRowLength = uint32_t(image.bytesPerLine() / bpc);
        if (!subresDesc.sourceSize().isEmpty() || !subresDesc.sourceTopLeft().isNull()) {
            const int sx = subresDesc.sourceTopLeft().x();
            const int sy = subresDesc.sourceTopLeft().y();
            if (!subresDesc.sourceSize().isEmpty())
                size = subresDesc.sourceSize();
            size = clampedSubResourceUploadSize(size, dp, level, texD->m_pixelSize);
            if (size.width() == image.width()) {
                // No need to make a QImage copy here, can copy from the source
                // QImage into staging directly.
                src = image.constBits() + sy * image.bytesPerLine() + sx * bpc;
                copySizeBytes = size.height() * image.bytesPerLine();
            } else {
                image = image.copy(sx, sy, size.width(), size.height());
                src = image.constBits();
                // The staging buffer gets the slice only. The rest of the
                // space reserved for this mip will be unused.
                copySizeBytes = image.sizeInBytes();
                bpc = qMax(1, image.depth() / 8);
                copyInfo.bufferRowLength = uint32_t(image.bytesPerLine() / bpc);
            }
        } else {
            size = clampedSubResourceUploadSize(size, dp, level, texD->m_pixelSize);
        }
        copyInfo.imageOffset.x = dp.x();
        copyInfo.imageOffset.y = dp.y();
        copyInfo.imageExtent.width = uint32_t(size.width());
        copyInfo.imageExtent.height = uint32_t(size.height());
        copyInfos->append(copyInfo);
    } else if (!rawData.isEmpty() && isCompressedFormat(texD->m_format)) {
        copySizeBytes = imageSizeBytes = rawData.size();
        src = rawData.constData();
        QSize size = q->sizeForMipLevel(level, texD->m_pixelSize);
        const int subresw = size.width();
        const int subresh = size.height();
        if (!subresDesc.sourceSize().isEmpty())
            size = subresDesc.sourceSize();
        const int w = size.width();
        const int h = size.height();
        QSize blockDim;
        compressedFormatInfo(texD->m_format, QSize(w, h), nullptr, nullptr, &blockDim);
        // x and y must be multiples of the block width and height
        copyInfo.imageOffset.x = aligned(dp.x(), blockDim.width());
        copyInfo.imageOffset.y = aligned(dp.y(), blockDim.height());
        // width and height must be multiples of the block width and height
        // or x + width and y + height must equal the subresource width and height
        copyInfo.imageExtent.width = uint32_t(dp.x() + w == subresw ? w : aligned(w, blockDim.width()));
        copyInfo.imageExtent.height = uint32_t(dp.y() + h == subresh ? h : aligned(h, blockDim.height()));
        copyInfos->append(copyInfo);
    } else if (!rawData.isEmpty()) {
        copySizeBytes = imageSizeBytes = rawData.size();
        src = rawData.constData();
        QSize size = q->sizeForMipLevel(level, texD->m_pixelSize);
        if (!subresDesc.sourceSize().isEmpty())
            size = subresDesc.sourceSize();
        size = clampedSubResourceUploadSize(size, dp, level, texD->m_pixelSize);

        quint32 bytesPerPixel = 0;
        textureFormatInfo(texD->m_format, size, nullptr, nullptr, &bytesPerPixel);
        if (subresDesc.dataStride() && bytesPerPixel)
            copyInfo.bufferRowLength = subresDesc.dataStride() / bytesPerPixel;

        size = clampedSubResourceUploadSizeForSourceData(size, subresDesc.dataStride(),
                                                        bytesPerPixel, rawData.size());

        if (!size.isEmpty()) {
            copyInfo.imageOffset.x = dp.x();
            copyInfo.imageOffset.y = dp.y();
            copyInfo.imageExtent.width = uint32_t(size.width());
            copyInfo.imageExtent.height = uint32_t(size.height());
            copyInfos->append(copyInfo);
        }
    } else {
        qWarning("Invalid texture upload for %p layer=%d mip=%d", texD, layer, level);
    }

    if (src) {
        memcpy(reinterpret_cast<char *>(mp) + *curOfs, src, size_t(copySizeBytes));
        *curOfs += aligned(VkDeviceSize(imageSizeBytes), texbufAlign);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5344, as _ZN10QRhiVulkan21trackedRegisterBufferEP23QRhiPassResourceTrackerP9QVkBufferiNS0_12BufferAccessENS0_11BufferStageE
inline void QRhiVulkan::trackedRegisterBuffer(QRhiPassResourceTracker *passResTracker,
                                       QVkBuffer *bufD,
                                       int slot,
                                       QRhiPassResourceTracker::BufferAccess access,
                                       QRhiPassResourceTracker::BufferStage stage)
{
    QVkBuffer::UsageState &u(bufD->usageState[slot]);
    const VkAccessFlags newAccess = toVkAccess(access);
    const VkPipelineStageFlags newStage = toVkPipelineStage(stage);
    if (u.access == newAccess && u.stage == newStage) {
        if (!accessIsWrite(newAccess))
            return;
    }
    passResTracker->registerBuffer(bufD, slot, &access, &stage, toPassTrackerUsageState(u));
    u.access = newAccess;
    u.stage = newStage;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 5362, as _ZN10QRhiVulkan22trackedRegisterTextureEP23QRhiPassResourceTrackerP10QVkTextureNS0_13TextureAccessENS0_12TextureStageE
inline void QRhiVulkan::trackedRegisterTexture(QRhiPassResourceTracker *passResTracker,
                                        QVkTexture *texD,
                                        QRhiPassResourceTracker::TextureAccess access,
                                        QRhiPassResourceTracker::TextureStage stage)
{
    QVkTexture::UsageState &u(texD->usageState);
    const VkAccessFlags newAccess = toVkAccess(access);
    const VkPipelineStageFlags newStage = toVkPipelineStage(stage);
    const VkImageLayout newLayout = toVkLayout(access);
    if (u.access == newAccess && u.stage == newStage && u.layout == newLayout) {
        if (!accessIsWrite(newAccess))
            return;
    }
    passResTracker->registerTexture(texD, &access, &stage, toPassTrackerUsageState(u));
    u.layout = newLayout;
    u.access = newAccess;
    u.stage = newStage;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3242, as _ZN10QRhiVulkan27activateTextureRenderTargetEP16QVkCommandBufferP22QVkTextureRenderTarget
inline void QRhiVulkan::activateTextureRenderTarget(QVkCommandBuffer *cbD, QVkTextureRenderTarget *rtD)
{
    if (!QRhiRenderTargetAttachmentTracker::isUpToDate<QVkTexture, QVkRenderBuffer>(rtD->description(), rtD->d.currentResIdList))
        rtD->create();

    rtD->lastActiveFrameSlot = currentFrameSlot;
    rtD->d.rp->lastActiveFrameSlot = currentFrameSlot;
    QRhiPassResourceTracker &passResTracker(cbD->passResTrackers[cbD->currentPassResTrackerIndex]);
    for (auto it = rtD->m_desc.cbeginColorAttachments(), itEnd = rtD->m_desc.cendColorAttachments(); it != itEnd; ++it) {
        QVkTexture *texD = QRHI_RES(QVkTexture, it->texture());
        QVkTexture *resolveTexD = QRHI_RES(QVkTexture, it->resolveTexture());
        QVkRenderBuffer *rbD = QRHI_RES(QVkRenderBuffer, it->renderBuffer());
        if (texD) {
            trackedRegisterTexture(&passResTracker, texD,
                                   QRhiPassResourceTracker::TexColorOutput,
                                   QRhiPassResourceTracker::TexColorOutputStage);
            texD->lastActiveFrameSlot = currentFrameSlot;
        } else if (rbD) {
            // Won't register rbD->backingTexture because it cannot be used for
            // anything in a renderpass, its use makes only sense in
            // combination with a resolveTexture.
            rbD->lastActiveFrameSlot = currentFrameSlot;
        }
        if (resolveTexD) {
            trackedRegisterTexture(&passResTracker, resolveTexD,
                                   QRhiPassResourceTracker::TexColorOutput,
                                   QRhiPassResourceTracker::TexColorOutputStage);
            resolveTexD->lastActiveFrameSlot = currentFrameSlot;
        }
    }
    if (rtD->m_desc.depthStencilBuffer()) {
        QVkRenderBuffer *rbD = QRHI_RES(QVkRenderBuffer, rtD->m_desc.depthStencilBuffer());
        Q_ASSERT(rbD->m_type == QRhiRenderBuffer::DepthStencil);
        // We specify no explicit VkSubpassDependency for an offscreen render
        // target, meaning we need an explicit barrier for the depth-stencil
        // buffer to avoid a write-after-write hazard (as the implicit one is
        // not sufficient). Textures are taken care of by the resource tracking
        // but that excludes the (content-wise) throwaway depth-stencil buffer.
        depthStencilExplicitBarrier(cbD, rbD);
        rbD->lastActiveFrameSlot = currentFrameSlot;
    }
    if (rtD->m_desc.depthTexture()) {
        QVkTexture *depthTexD = QRHI_RES(QVkTexture, rtD->m_desc.depthTexture());
        trackedRegisterTexture(&passResTracker, depthTexD,
                               QRhiPassResourceTracker::TexDepthOutput,
                               QRhiPassResourceTracker::TexDepthOutputStage);
        depthTexD->lastActiveFrameSlot = currentFrameSlot;
    }
    if (rtD->m_desc.depthResolveTexture()) {
        QVkTexture *depthResolveTexD = QRHI_RES(QVkTexture, rtD->m_desc.depthResolveTexture());
        trackedRegisterTexture(&passResTracker, depthResolveTexD,
                               QRhiPassResourceTracker::TexDepthResolveOutput,
                               QRhiPassResourceTracker::TexColorOutputStage);
        depthResolveTexD->lastActiveFrameSlot = currentFrameSlot;
    }
    if (rtD->m_desc.shadingRateMap()) {
        QVkTexture *texD = QRHI_RES(QVkShadingRateMap, rtD->m_desc.shadingRateMap())->texture;
        trackedRegisterTexture(&passResTracker, texD,
                               QRhiPassResourceTracker::TexShadingRate,
                               QRhiPassResourceTracker::TexColorOutputStage);
        texD->lastActiveFrameSlot = currentFrameSlot;
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 6776, as _ZN10QRhiVulkan13setObjectNameEm12VkObjectTypeRK10QByteArrayi
inline void QRhiVulkan::setObjectName(uint64_t object, VkObjectType type, const QByteArray &name, int slot)
{
#ifdef VK_EXT_debug_utils
    if (!debugMarkers || !caps.debugUtils || name.isEmpty())
        return;

    VkDebugUtilsObjectNameInfoEXT nameInfo = {};
    nameInfo.sType = VK_STRUCTURE_TYPE_DEBUG_UTILS_OBJECT_NAME_INFO_EXT;
    nameInfo.objectType = type;
    nameInfo.objectHandle = object;
    QByteArray decoratedName = name;
    if (slot >= 0) {
        decoratedName += '/';
        decoratedName += QByteArray::number(slot);
    }
    nameInfo.pObjectName = decoratedName.constData();
    vkSetDebugUtilsObjectNameEXT(dev, &nameInfo);
#else
    Q_UNUSED(object);
    Q_UNUSED(type);
    Q_UNUSED(name);
    Q_UNUSED(slot);
#endif
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3916, as _ZN10QRhiVulkan20trackedBufferBarrierEP16QVkCommandBufferP9QVkBufferijj
inline void QRhiVulkan::trackedBufferBarrier(QVkCommandBuffer *cbD, QVkBuffer *bufD, int slot,
                                      VkAccessFlags access, VkPipelineStageFlags stage)
{
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::NoPass);
    Q_ASSERT(access && stage);
    QVkBuffer::UsageState &s(bufD->usageState[slot]);
    if (!s.stage) {
        s.access = access;
        s.stage = stage;
        return;
    }

    if (s.access == access && s.stage == stage) {
        // No need to flood with unnecessary read-after-read barriers.
        // Write-after-write is a different matter, however.
        if (!accessIsWrite(access))
            return;
    }

    VkBufferMemoryBarrier bufMemBarrier = {};
    bufMemBarrier.sType = VK_STRUCTURE_TYPE_BUFFER_MEMORY_BARRIER;
    bufMemBarrier.srcQueueFamilyIndex = VK_QUEUE_FAMILY_IGNORED;
    bufMemBarrier.dstQueueFamilyIndex = VK_QUEUE_FAMILY_IGNORED;
    bufMemBarrier.srcAccessMask = s.access;
    bufMemBarrier.dstAccessMask = access;
    bufMemBarrier.buffer = bufD->buffers[slot];
    bufMemBarrier.size = VK_WHOLE_SIZE;

    QVkCommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QVkCommandBuffer::Command::BufferBarrier;
    cmd.args.bufferBarrier.srcStageMask = s.stage;
    cmd.args.bufferBarrier.dstStageMask = stage;
    cmd.args.bufferBarrier.count = 1;
    cmd.args.bufferBarrier.index = cbD->pools.bufferBarrier.size();
    cbD->pools.bufferBarrier.append(bufMemBarrier);

    s.access = access;
    s.stage = stage;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 3956, as _ZN10QRhiVulkan19trackedImageBarrierEP16QVkCommandBufferP10QVkTexture13VkImageLayoutjj
inline void QRhiVulkan::trackedImageBarrier(QVkCommandBuffer *cbD, QVkTexture *texD,
                                     VkImageLayout layout, VkAccessFlags access, VkPipelineStageFlags stage)
{
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::NoPass);
    Q_ASSERT(layout && access && stage);
    QVkTexture::UsageState &s(texD->usageState);
    if (s.access == access && s.stage == stage && s.layout == layout) {
        if (!accessIsWrite(access))
            return;
    }

    VkImageMemoryBarrier barrier = {};
    barrier.sType = VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER;
    barrier.subresourceRange.aspectMask = aspectMaskForTextureFormat(texD->m_format);
    barrier.subresourceRange.baseMipLevel = 0;
    barrier.subresourceRange.levelCount = VK_REMAINING_MIP_LEVELS;
    barrier.subresourceRange.baseArrayLayer = 0;
    barrier.subresourceRange.layerCount = VK_REMAINING_ARRAY_LAYERS;
    barrier.oldLayout = s.layout; // new textures have this set to PREINITIALIZED
    barrier.newLayout = layout;
    barrier.srcAccessMask = s.access; // may be 0 but that's fine
    barrier.dstAccessMask = access;
    barrier.image = texD->image;

    VkPipelineStageFlags srcStage = s.stage;
    // stage mask cannot be 0
    if (!srcStage)
        srcStage = VK_PIPELINE_STAGE_TOP_OF_PIPE_BIT;

    QVkCommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QVkCommandBuffer::Command::ImageBarrier;
    cmd.args.imageBarrier.srcStageMask = srcStage;
    cmd.args.imageBarrier.dstStageMask = stage;
    cmd.args.imageBarrier.count = 1;
    cmd.args.imageBarrier.index = cbD->pools.imageBarrier.size();
    cbD->pools.imageBarrier.append(barrier);

    s.layout = layout;
    s.access = access;
    s.stage = stage;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 4028, as _ZN10QRhiVulkan18subresourceBarrierEP16QVkCommandBufferP9VkImage_T13VkImageLayoutS4_jjjjiiii
inline void QRhiVulkan::subresourceBarrier(QVkCommandBuffer *cbD, VkImage image,
                                    VkImageLayout oldLayout, VkImageLayout newLayout,
                                    VkAccessFlags srcAccess, VkAccessFlags dstAccess,
                                    VkPipelineStageFlags srcStage, VkPipelineStageFlags dstStage,
                                    int startLayer, int layerCount,
                                    int startLevel, int levelCount)
{
    Q_ASSERT(cbD->recordingPass == QVkCommandBuffer::NoPass);
    VkImageMemoryBarrier barrier = {};
    barrier.sType = VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER;
    barrier.subresourceRange.aspectMask = VK_IMAGE_ASPECT_COLOR_BIT;
    barrier.subresourceRange.baseMipLevel = uint32_t(startLevel);
    barrier.subresourceRange.levelCount = uint32_t(levelCount);
    barrier.subresourceRange.baseArrayLayer = uint32_t(startLayer);
    barrier.subresourceRange.layerCount = uint32_t(layerCount);
    barrier.oldLayout = oldLayout;
    barrier.newLayout = newLayout;
    barrier.srcAccessMask = srcAccess;
    barrier.dstAccessMask = dstAccess;
    barrier.image = image;

    QVkCommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QVkCommandBuffer::Command::ImageBarrier;
    cmd.args.imageBarrier.srcStageMask = srcStage;
    cmd.args.imageBarrier.dstStageMask = dstStage;
    cmd.args.imageBarrier.count = 1;
    cmd.args.imageBarrier.index = cbD->pools.imageBarrier.size();
    cbD->pools.imageBarrier.append(barrier);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 4184, as _ZN10QRhiVulkan19printExtraErrorInfoE8VkResult
inline void QRhiVulkan::printExtraErrorInfo(VkResult err)
{
    if (err == VK_ERROR_DEVICE_LOST)
        printDeviceLossErrorInfo();
    if (err == VK_ERROR_OUT_OF_DEVICE_MEMORY)
        qWarning() << "Out of device memory, current allocator statistics are" << statistics();
}

//  -----------------------------------------------------------------------

//  bool QRhiVulkan::create(QRhi::Flags flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QRhiVulkan6createE6QFlagsIN4QRhi4FlagEE(
    QRhiVulkan *self,
    int flags) {
  return self->create(QFlags<QRhi::Flag>::fromInt(flags));
}

//  void QRhiVulkan::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan7destroyEv(QRhiVulkan *self) {
  self->destroy();
}

//  QRhi::AdapterList
//      QRhiVulkan::enumerateAdaptersBeforeCreate(QRhiNativeHandles
//      *nativeHandles) const
extern "C" Q_DECL_EXPORT
QList<QRhiAdapter *> *ritual_ZNK10QRhiVulkan29enumerateAdaptersBeforeCreateEP17QRhiNativeHandles(
    const QRhiVulkan *self,
    QRhiNativeHandles *nativeHandles) {
  return new QList<QRhiAdapter *>(
      self->enumerateAdaptersBeforeCreate(
          nativeHandles));
}

//  QRhi::FrameOpResult QRhiVulkan::endFrame(QRhiSwapChain *swapChain,
//      QRhi::EndFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN10QRhiVulkan8endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiVulkan *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->endFrame(
      swapChain,
      QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiVulkan::endOffscreenFrame(QRhi::EndFrameFlags
//      flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN10QRhiVulkan17endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiVulkan *self,
    int flags) {
  return self->endOffscreenFrame(QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiVulkan::finish()
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN10QRhiVulkan6finishEv(QRhiVulkan *self) {
  return self->finish();
}

//  void QRhiVulkan::setGraphicsPipeline(QRhiCommandBuffer *cb,
//      QRhiGraphicsPipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan19setGraphicsPipelineEP17QRhiCommandBufferP20QRhiGraphicsPipeline(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiGraphicsPipeline *ps) {
  self->setGraphicsPipeline(cb, ps);
}

//  void QRhiVulkan::setViewport(QRhiCommandBuffer *cb, const QRhiViewport
//      &viewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan11setViewportEP17QRhiCommandBufferRK12QRhiViewport(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    const QRhiViewport *viewport) {
  self->setViewport(cb, *viewport);
}

//  void QRhiVulkan::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
//      &scissor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan10setScissorEP17QRhiCommandBufferRK11QRhiScissor(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    const QRhiScissor *scissor) {
  self->setScissor(cb, *scissor);
}

//  void QRhiVulkan::setBlendConstants(QRhiCommandBuffer *cb, const QColor
//      &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan17setBlendConstantsEP17QRhiCommandBufferRK6QColor(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    const QColor *c) {
  self->setBlendConstants(cb, *c);
}

//  void QRhiVulkan::setStencilRef(QRhiCommandBuffer *cb, quint32 refValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan13setStencilRefEP17QRhiCommandBufferj(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    quint32 refValue) {
  self->setStencilRef(cb, refValue);
}

//  void QRhiVulkan::draw(QRhiCommandBuffer *cb, quint32 vertexCount, quint32
//      instanceCount, quint32 firstVertex, quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan4drawEP17QRhiCommandBufferjjjj(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    quint32 vertexCount,
    quint32 instanceCount,
    quint32 firstVertex,
    quint32 firstInstance) {
  self->draw(cb, vertexCount, instanceCount, firstVertex, firstInstance);
}

//  void QRhiVulkan::drawIndexed(QRhiCommandBuffer *cb, quint32 indexCount,
//      quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset,
//      quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan11drawIndexedEP17QRhiCommandBufferjjjij(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    quint32 indexCount,
    quint32 instanceCount,
    quint32 firstIndex,
    qint32 vertexOffset,
    quint32 firstInstance) {
  self->drawIndexed(
      cb,
      indexCount,
      instanceCount,
      firstIndex,
      vertexOffset,
      firstInstance);
}

//  void QRhiVulkan::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan12drawIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer,
    quint32 indirectBufferOffset,
    quint32 drawCount,
    quint32 stride) {
  self->drawIndirect(
      cb,
      indirectBuffer,
      indirectBufferOffset,
      drawCount,
      stride);
}

//  void QRhiVulkan::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan19drawIndexedIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer,
    quint32 indirectBufferOffset,
    quint32 drawCount,
    quint32 stride) {
  self->drawIndexedIndirect(
      cb,
      indirectBuffer,
      indirectBufferOffset,
      drawCount,
      stride);
}

//  void QRhiVulkan::setComputePipeline(QRhiCommandBuffer *cb,
//      QRhiComputePipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan18setComputePipelineEP17QRhiCommandBufferP19QRhiComputePipeline(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiComputePipeline *ps) {
  self->setComputePipeline(cb, ps);
}

//  void QRhiVulkan::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan8dispatchEP17QRhiCommandBufferiii(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    int x,
    int y,
    int z) {
  self->dispatch(cb, x, y, z);
}

//  void QRhiVulkan::beginExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan13beginExternalEP17QRhiCommandBuffer(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb) {
  self->beginExternal(cb);
}

//  void QRhiVulkan::endExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan11endExternalEP17QRhiCommandBuffer(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb) {
  self->endExternal(cb);
}

//  QList<int> QRhiVulkan::supportedSampleCounts() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK10QRhiVulkan21supportedSampleCountsEv(
    const QRhiVulkan *self) {
  return new QList<int>(self->supportedSampleCounts());
}

//  QList<QSize> QRhiVulkan::supportedShadingRates(int sampleCount) const
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_ZNK10QRhiVulkan21supportedShadingRatesEi(
    const QRhiVulkan *self,
    int sampleCount) {
  return new QList<QSize>(self->supportedShadingRates(sampleCount));
}

//  bool QRhiVulkan::isTextureFormatSupported(QRhiTexture::Format format,
//      QRhiTexture::Flags flags) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QRhiVulkan24isTextureFormatSupportedEN11QRhiTexture6FormatE6QFlagsINS0_4FlagEE(
    const QRhiVulkan *self,
    QRhiTexture::Format format,
    int flags) {
  return self->isTextureFormatSupported(
      format,
      QFlags<QRhiTexture::Flag>::fromInt(flags));
}

//  QRhiStats QRhiVulkan::statistics()
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_ZN10QRhiVulkan10statisticsEv(QRhiVulkan *self) {
  return new QRhiStats(self->statistics());
}

//  QByteArray QRhiVulkan::pipelineCacheData()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QRhiVulkan17pipelineCacheDataEv(QRhiVulkan *self) {
  return new QByteArray(self->pipelineCacheData());
}

//  void QRhiVulkan::setPipelineCacheData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan20setPipelineCacheDataERK10QByteArray(
    QRhiVulkan *self,
    const QByteArray *data) {
  self->setPipelineCacheData(*data);
}

//  void QRhiVulkan::trackedRegisterBuffer(QRhiPassResourceTracker
//      *passResTracker, QVkBuffer *bufD, int slot,
//      QRhiPassResourceTracker::BufferAccess access,
//      QRhiPassResourceTracker::BufferStage stage)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan21trackedRegisterBufferEP23QRhiPassResourceTrackerP9QVkBufferiNS0_12BufferAccessENS0_11BufferStageE(
    QRhiVulkan *self,
    QRhiPassResourceTracker *passResTracker,
    QVkBuffer *bufD,
    int slot,
    QRhiPassResourceTracker::BufferAccess access,
    QRhiPassResourceTracker::BufferStage stage) {
  self->trackedRegisterBuffer(passResTracker, bufD, slot, access, stage);
}

//  void QRhiVulkan::trackedRegisterTexture(QRhiPassResourceTracker
//      *passResTracker, QVkTexture *texD,
//      QRhiPassResourceTracker::TextureAccess access,
//      QRhiPassResourceTracker::TextureStage stage)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan22trackedRegisterTextureEP23QRhiPassResourceTrackerP10QVkTextureNS0_13TextureAccessENS0_12TextureStageE(
    QRhiVulkan *self,
    QRhiPassResourceTracker *passResTracker,
    QVkTexture *texD,
    QRhiPassResourceTracker::TextureAccess access,
    QRhiPassResourceTracker::TextureStage stage) {
  self->trackedRegisterTexture(passResTracker, texD, access, stage);
}

//  void QRhiVulkan::activateTextureRenderTarget(QVkCommandBuffer *cbD,
//      QVkTextureRenderTarget *rtD)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan27activateTextureRenderTargetEP16QVkCommandBufferP22QVkTextureRenderTarget(
    QRhiVulkan *self,
    QVkCommandBuffer *cbD,
    QVkTextureRenderTarget *rtD) {
  self->activateTextureRenderTarget(cbD, rtD);
}

//  void QRhiVulkan::trackedBufferBarrier(QVkCommandBuffer *cbD, QVkBuffer
//      *bufD, int slot, VkAccessFlags access, VkPipelineStageFlags stage)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan20trackedBufferBarrierEP16QVkCommandBufferP9QVkBufferijj(
    QRhiVulkan *self,
    QVkCommandBuffer *cbD,
    QVkBuffer *bufD,
    int slot,
    VkAccessFlags access,
    VkPipelineStageFlags stage) {
  self->trackedBufferBarrier(cbD, bufD, slot, access, stage);
}

//  QRhiShadingRateMap *QRhiVulkan::createShadingRateMap()
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_own_ZN10QRhiVulkan20createShadingRateMapEv(
    QRhiVulkan *self) {
  return self->QRhiVulkan::createShadingRateMap();
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vulkan)

//  QRhi::FrameOpResult QRhiVulkan::beginFrame(QRhiSwapChain *swapChain,
//      QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN10QRhiVulkan10beginFrameEP13QRhiSwapChain6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiVulkan *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->beginFrame(
      swapChain,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiVulkan::beginOffscreenFrame(QRhiCommandBuffer
//      **cb, QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN10QRhiVulkan19beginOffscreenFrameEPP17QRhiCommandBuffer6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiVulkan *self,
    QRhiCommandBuffer **cb,
    int flags) {
  return self->beginOffscreenFrame(
      cb,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}

//  void QRhiVulkan::setShaderResources(QRhiCommandBuffer *cb,
//      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
//      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan18setShaderResourcesEP17QRhiCommandBufferP26QRhiShaderResourceBindingsiPKSt4pairIijE(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    QRhiShaderResourceBindings *srb,
    int dynamicOffsetCount,
    const QRhiCommandBuffer::DynamicOffset *dynamicOffsets) {
  self->setShaderResources(cb, srb, dynamicOffsetCount, dynamicOffsets);
}

//  void QRhiVulkan::setVertexInput(QRhiCommandBuffer *cb, int startBinding,
//      int bindingCount, const QRhiCommandBuffer::VertexInput *bindings,
//      QRhiBuffer *indexBuf, quint32 indexOffset,
//      QRhiCommandBuffer::IndexFormat indexFormat)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan14setVertexInputEP17QRhiCommandBufferiiPKSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE(
    QRhiVulkan *self,
    QRhiCommandBuffer *cb,
    int startBinding,
    int bindingCount,
    const QRhiCommandBuffer::VertexInput *bindings,
    QRhiBuffer *indexBuf,
    quint32 indexOffset,
    QRhiCommandBuffer::IndexFormat indexFormat) {
  self->setVertexInput(
      cb,
      startBinding,
      bindingCount,
      bindings,
      indexBuf,
      indexOffset,
      indexFormat);
}

//  VkDeviceSize QRhiVulkan::subresUploadByteSize(const
//      QRhiTextureSubresourceUploadDescription &subresDesc) const
extern "C" Q_DECL_EXPORT
VkDeviceSize *ritual_ZNK10QRhiVulkan20subresUploadByteSizeERK39QRhiTextureSubresourceUploadDescription(
    const QRhiVulkan *self,
    const QRhiTextureSubresourceUploadDescription *subresDesc) {
  return new VkDeviceSize(self->subresUploadByteSize(*subresDesc));
}

//  void QRhiVulkan::prepareUploadSubres(QVkTexture *texD, int layer, int
//      level, const QRhiTextureSubresourceUploadDescription &subresDesc,
//      size_t *curOfs, void *mp, BufferImageCopyList *copyInfos)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan19prepareUploadSubresEP10QVkTextureiiRK39QRhiTextureSubresourceUploadDescriptionPmPvP15QVarLengthArrayI17VkBufferImageCopyLx16EE(
    QRhiVulkan *self,
    QVkTexture *texD,
    int layer,
    int level,
    const QRhiTextureSubresourceUploadDescription *subresDesc,
    size_t *curOfs,
    void *mp,
    QRhiVulkan::BufferImageCopyList *copyInfos) {
  self->prepareUploadSubres(
      texD,
      layer,
      level,
      *subresDesc,
      curOfs,
      mp,
      copyInfos);
}

//  void QRhiVulkan::setObjectName(uint64_t object, VkObjectType type, const
//      QByteArray &name, int slot)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan13setObjectNameEm12VkObjectTypeRK10QByteArrayi(
    QRhiVulkan *self,
    unsigned long long object,
    const VkObjectType *type,
    const QByteArray *name,
    int slot) {
  self->setObjectName(object, *type, *name, slot);
}

//  void QRhiVulkan::trackedImageBarrier(QVkCommandBuffer *cbD, QVkTexture
//      *texD, VkImageLayout layout, VkAccessFlags access,
//      VkPipelineStageFlags stage)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan19trackedImageBarrierEP16QVkCommandBufferP10QVkTexture13VkImageLayoutjj(
    QRhiVulkan *self,
    QVkCommandBuffer *cbD,
    QVkTexture *texD,
    const VkImageLayout *layout,
    VkAccessFlags access,
    VkPipelineStageFlags stage) {
  self->trackedImageBarrier(cbD, texD, *layout, access, stage);
}

//  void QRhiVulkan::subresourceBarrier(QVkCommandBuffer *cbD, VkImage image,
//      VkImageLayout oldLayout, VkImageLayout newLayout, VkAccessFlags
//      srcAccess, VkAccessFlags dstAccess, VkPipelineStageFlags srcStage,
//      VkPipelineStageFlags dstStage, int startLayer, int layerCount, int
//      startLevel, int levelCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan18subresourceBarrierEP16QVkCommandBufferP9VkImage_T13VkImageLayoutS4_jjjjiiii(
    QRhiVulkan *self,
    QVkCommandBuffer *cbD,
    VkImage image,
    const VkImageLayout *oldLayout,
    const VkImageLayout *newLayout,
    VkAccessFlags srcAccess,
    VkAccessFlags dstAccess,
    VkPipelineStageFlags srcStage,
    VkPipelineStageFlags dstStage,
    int startLayer,
    int layerCount,
    int startLevel,
    int levelCount) {
  self->subresourceBarrier(
      cbD,
      image,
      *oldLayout,
      *newLayout,
      srcAccess,
      dstAccess,
      srcStage,
      dstStage,
      startLayer,
      layerCount,
      startLevel,
      levelCount);
}

//  void QRhiVulkan::printExtraErrorInfo(VkResult err)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan19printExtraErrorInfoE8VkResult(
    QRhiVulkan *self,
    const VkResult *err) {
  self->printExtraErrorInfo(*err);
}

//  reads the data member QSet<QVkSwapChain *> QRhiVulkan::swapchains
extern "C" Q_DECL_EXPORT
QSet<QVkSwapChain *> *ritual_get_10QRhiVulkan10swapchains(QRhiVulkan *self) {
  return &self->swapchains;
}

//  writes the data member QSet<QVkSwapChain *> QRhiVulkan::swapchains
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan10swapchains(
    QRhiVulkan *self,
    const QSet<QVkSwapChain *> *value) {
  self->swapchains = *value;
}

//  a VkResult a ritual of QRhiVulkan gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRhiVulkan__VkResult(VkResult *self) {
  delete self;
}

//  a VkFormat a ritual of QRhiVulkan gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRhiVulkan__VkFormat(VkFormat *self) {
  delete self;
}

//  a VkSampleCountFlagBits a ritual of QRhiVulkan gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRhiVulkan__VkSampleCountFlagBits(
    VkSampleCountFlagBits *self) {
  delete self;
}

//  a VkShaderModule a ritual of QRhiVulkan gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRhiVulkan__VkShaderModule(VkShaderModule *self) {
  delete self;
}

//  a VkCommandBuffer a ritual of QRhiVulkan gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRhiVulkan__VkCommandBuffer(VkCommandBuffer *self) {
  delete self;
}

//  a VkDeviceSize a ritual of QRhiVulkan gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRhiVulkan__VkDeviceSize(VkDeviceSize *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan)
