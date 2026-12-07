//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhinull_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: 'qrhivulkan_p.h' is included only where Vulkan's
//  'vulkan/vulkan.h' is there too, checked by '__has_include' as Qt's
//  'qvulkaninstance.h' checks it, since without it that header fails on
//  'VkBuffer'; nothing else here uses Vulkan. The line pulling in
//  'qrhid3d12_p.h' stands under '__has_include(<D3D12MemAlloc.h>)': that
//  header includes 'D3D12MemAlloc.h', a library Qt keeps in its source and
//  never installs, and no ritual here needs it. Kept as it is when the
//  generator runs again.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhinull_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qmatrix4x4.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhinull_p.h>
#include <QtCore/qmath.h>
#include <QtGui/QPainter>
#include <QtGui/private/qrhi_p.h>
#include <QtCore/qmath.h>
#include <QtCore/QLoggingCategory>
#include <QtCore/private/qloggingregistry_p.h>
#include <QtGui/private/qrhinull_p.h>
#ifndef QT_NO_OPENGL
#include <QtGui/private/qrhigles2_p.h>
#endif
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qrhivulkan_p.h>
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

//  from src/gui/rhi/qrhinull.cpp, line 626, as _ZN11QNullBufferC1EP18QRhiImplementationN10QRhiBuffer4TypeE6QFlagsINS2_9UsageFlagEEj
inline QNullBuffer::QNullBuffer(QRhiImplementation *rhi, Type type, UsageFlags usage, quint32 size)
    : QRhiBuffer(rhi, type, usage, size)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 786, as _ZN12QNullSamplerC1EP18QRhiImplementationN11QRhiSampler6FilterES3_S3_NS2_11AddressModeES4_S4_
inline QNullSampler::QNullSampler(QRhiImplementation *rhi, Filter magFilter, Filter minFilter, Filter mipmapMode,
                           AddressMode u, AddressMode v, AddressMode w)
    : QRhiSampler(rhi, magFilter, minFilter, mipmapMode, u, v, w)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 706, as _ZN12QNullTextureC1EP18QRhiImplementationN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS2_4FlagEE
inline QNullTexture::QNullTexture(QRhiImplementation *rhi, Format format, const QSize &pixelSize, int depth,
                           int arraySize, int sampleCount, Flags flags)
    : QRhiTexture(rhi, format, pixelSize, depth, arraySize, sampleCount, flags)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 1042, as _ZN14QNullSwapChainC1EP18QRhiImplementation
inline QNullSwapChain::QNullSwapChain(QRhiImplementation *rhi)
    : QRhiSwapChain(rhi),
      rt(rhi, this),
      cb(rhi)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 666, as _ZN17QNullRenderBufferC1EP18QRhiImplementationN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS2_4FlagEEN11QRhiTexture6FormatE
inline QNullRenderBuffer::QNullRenderBuffer(QRhiImplementation *rhi, Type type, const QSize &pixelSize,
                                     int sampleCount, QRhiRenderBuffer::Flags flags,
                                     QRhiTexture::Format backingFormatHint)
    : QRhiRenderBuffer(rhi, type, pixelSize, sampleCount, flags, backingFormatHint)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 1027, as _ZN18QNullCommandBufferC1EP18QRhiImplementation
inline QNullCommandBuffer::QNullCommandBuffer(QRhiImplementation *rhi)
    : QRhiCommandBuffer(rhi)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 1032, as _ZN18QNullCommandBufferD1Ev
inline QNullCommandBuffer::~QNullCommandBuffer()
{
    destroy();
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

//  from src/gui/rhi/qrhinull.cpp, line 1003, as _ZN20QNullComputePipelineC1EP18QRhiImplementation
inline QNullComputePipeline::QNullComputePipeline(QRhiImplementation *rhi)
    : QRhiComputePipeline(rhi)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 976, as _ZN21QNullGraphicsPipelineC1EP18QRhiImplementation
inline QNullGraphicsPipeline::QNullGraphicsPipeline(QRhiImplementation *rhi)
    : QRhiGraphicsPipeline(rhi)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 877, as _ZN24QNullTextureRenderTargetC1EP18QRhiImplementationRK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE
inline QNullTextureRenderTarget::QNullTextureRenderTarget(QRhiImplementation *rhi,
                                                   const QRhiTextureRenderTargetDescription &desc,
                                                   Flags flags)
    : QRhiTextureRenderTarget(rhi, desc, flags),
      d(rhi)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 942, as _ZN27QNullShaderResourceBindingsC1EP18QRhiImplementation
inline QNullShaderResourceBindings::QNullShaderResourceBindings(QRhiImplementation *rhi)
    : QRhiShaderResourceBindings(rhi)
{
}

//  from src/gui/rhi/qrhi.cpp, line 10208, as _ZN30QRhiResourceUpdateBatchPrivate4freeEv
inline void QRhiResourceUpdateBatchPrivate::free()
{
    Q_ASSERT(poolIndex >= 0 && rhi->resUpdPool[poolIndex] == q);

    quint32 bufferDataTotal = 0;
    quint32 bufferLargeAllocTotal = 0;
    for (const BufferOp &op : std::as_const(bufferOps)) {
        bufferDataTotal += op.data.size();
        bufferLargeAllocTotal += op.data.largeAlloc(); // alloc when > 1 KB
    }

    if (QRHI_LOG_RUB().isDebugEnabled()) {
        qDebug() << "[rub] release to pool upd.batch #" << poolIndex
                << "/ bufferOps active" << activeBufferOpCount
                << "of" << bufferOps.count()
                << "data" << bufferDataTotal
                << "largeAlloc" << bufferLargeAllocTotal
                << "textureOps active" << activeTextureOpCount
                << "of" << textureOps.count();
    }

    activeBufferOpCount = 0;
    activeTextureOpCount = 0;

    const quint64 mask = 1ULL << quint64(poolIndex);
    rhi->resUpdPoolMap &= ~mask;
    poolIndex = -1;

    // textureOps is cleared, to not keep the potentially large image pixel
    // data alive, but it is expected that the container keeps the list alloc
    // at least. Only trimOpList() goes for the more aggressive route with squeeze.
    textureOps.clear();

    // bufferOps is not touched in many cases, to allow reusing allocations
    // (incl. in the elements' QRhiBufferData) as much as possible when this
    // batch is used again in the future, which is important for performance, in
    // particular with Qt Quick where it is easy for scenes to produce lots of,
    // typically small buffer changes on every frame.
    //
    // However, ensure that even in the unlikely case of having the max number
    // of batches (64) created in resUpdPool, no more than 64 MB in total is
    // used up by buffer data just to help future reuse. For simplicity, if
    // there is more than 1 MB data -> clear. Applications with frequent, huge
    // buffer updates probably have other bottlenecks anyway.
    if (bufferLargeAllocTotal > 1024 * 1024)
        bufferOps.clear();
}

//  from src/gui/rhi/qrhinull.cpp, line 269, as _ZN8QRhiNull14setVertexInputEP17QRhiCommandBufferiiPKSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE
inline void QRhiNull::setVertexInput(QRhiCommandBuffer *cb,
                              int startBinding, int bindingCount, const QRhiCommandBuffer::VertexInput *bindings,
                              QRhiBuffer *indexBuf, quint32 indexOffset, QRhiCommandBuffer::IndexFormat indexFormat)
{
    Q_UNUSED(cb);
    Q_UNUSED(startBinding);
    Q_UNUSED(bindingCount);
    Q_UNUSED(bindings);
    Q_UNUSED(indexBuf);
    Q_UNUSED(indexOffset);
    Q_UNUSED(indexFormat);
}

//  from src/gui/rhi/qrhinull.cpp, line 259, as _ZN8QRhiNull18setShaderResourcesEP17QRhiCommandBufferP26QRhiShaderResourceBindingsiPKSt4pairIijE
inline void QRhiNull::setShaderResources(QRhiCommandBuffer *cb, QRhiShaderResourceBindings *srb,
                                  int dynamicOffsetCount,
                                  const QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
{
    Q_UNUSED(cb);
    Q_UNUSED(srb);
    Q_UNUSED(dynamicOffsetCount);
    Q_UNUSED(dynamicOffsets);
}

//  from src/gui/rhi/qrhinull.cpp, line 422, as _ZN8QRhiNull19beginOffscreenFrameEPP17QRhiCommandBuffer6QFlagsIN4QRhi14BeginFrameFlagEE
inline QRhi::FrameOpResult QRhiNull::beginOffscreenFrame(QRhiCommandBuffer **cb, QRhi::BeginFrameFlags flags)
{
    Q_UNUSED(flags);
    *cb = &offscreenCommandBuffer;
    return QRhi::FrameOpSuccess;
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

//  from src/gui/rhi/qrhi.cpp, line 9181, as _ZNK18QRhiImplementation29enumerateAdaptersBeforeCreateEP17QRhiNativeHandles
inline QRhi::AdapterList QRhiImplementation::enumerateAdaptersBeforeCreate(QRhiNativeHandles *) const
{
    return {};
}

//  from src/gui/rhi/qrhinull.cpp, line 61, as _ZNK8QRhiNull21supportedSampleCountsEv
inline QList<int> QRhiNull::supportedSampleCounts() const
{
    return { 1 };
}

//  from src/gui/rhi/qrhinull.cpp, line 1037, as _ZN18QNullCommandBuffer7destroyEv
inline void QNullCommandBuffer::destroy()
{
    // nothing to do here
}

//  from src/gui/rhi/qrhinull.cpp, line 847, as _ZN26QNullSwapChainRenderTargetC1EP18QRhiImplementationP13QRhiSwapChain
inline QNullSwapChainRenderTarget::QNullSwapChainRenderTarget(QRhiImplementation *rhi, QRhiSwapChain *swapchain)
    : QRhiSwapChainRenderTarget(rhi, swapchain),
      d(rhi)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 853, as _ZN26QNullSwapChainRenderTargetD1Ev
inline QNullSwapChainRenderTarget::~QNullSwapChainRenderTarget()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 51, as _ZN8QRhiNull6createE6QFlagsIN4QRhi4FlagEE
inline bool QRhiNull::create(QRhi::Flags flags)
{
    Q_UNUSED(flags);
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 57, as _ZN8QRhiNull7destroyEv
inline void QRhiNull::destroy()
{
}

//  from src/gui/rhi/qrhinull.cpp, line 238, as _ZN8QRhiNull22createGraphicsPipelineEv
inline QRhiGraphicsPipeline *QRhiNull::createGraphicsPipeline()
{
    return new QNullGraphicsPipeline(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 243, as _ZN8QRhiNull21createComputePipelineEv
inline QRhiComputePipeline *QRhiNull::createComputePipeline()
{
    return new QNullComputePipeline(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 248, as _ZN8QRhiNull28createShaderResourceBindingsEv
inline QRhiShaderResourceBindings *QRhiNull::createShaderResourceBindings()
{
    return new QNullShaderResourceBindings(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 77, as _ZN8QRhiNull12createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj
inline QRhiBuffer *QRhiNull::createBuffer(QRhiBuffer::Type type, QRhiBuffer::UsageFlags usage, quint32 size)
{
    return new QNullBuffer(this, type, usage, size);
}

//  from src/gui/rhi/qrhinull.cpp, line 206, as _ZN8QRhiNull18createRenderBufferEN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE
inline QRhiRenderBuffer *QRhiNull::createRenderBuffer(QRhiRenderBuffer::Type type, const QSize &pixelSize,
                                               int sampleCount, QRhiRenderBuffer::Flags flags,
                                               QRhiTexture::Format backingFormatHint)
{
    return new QNullRenderBuffer(this, type, pixelSize, sampleCount, flags, backingFormatHint);
}

//  from src/gui/rhi/qrhinull.cpp, line 213, as _ZN8QRhiNull13createTextureEN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS0_4FlagEE
inline QRhiTexture *QRhiNull::createTexture(QRhiTexture::Format format,
                                     const QSize &pixelSize, int depth, int arraySize,
                                     int sampleCount, QRhiTexture::Flags flags)
{
    return new QNullTexture(this, format, pixelSize, depth, arraySize, sampleCount, flags);
}

//  from src/gui/rhi/qrhinull.cpp, line 220, as _ZN8QRhiNull13createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_
inline QRhiSampler *QRhiNull::createSampler(QRhiSampler::Filter magFilter, QRhiSampler::Filter minFilter,
                                     QRhiSampler::Filter mipmapMode,
                                     QRhiSampler::AddressMode u, QRhiSampler::AddressMode v, QRhiSampler::AddressMode w)
{
    return new QNullSampler(this, magFilter, minFilter, mipmapMode, u, v, w);
}

//  from src/gui/rhi/qrhinull.cpp, line 227, as _ZN8QRhiNull25createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE
inline QRhiTextureRenderTarget *QRhiNull::createTextureRenderTarget(const QRhiTextureRenderTargetDescription &desc,
                                                             QRhiTextureRenderTarget::Flags flags)
{
    return new QNullTextureRenderTarget(this, desc, flags);
}

//  from src/gui/rhi/qrhinull.cpp, line 233, as _ZN8QRhiNull20createShadingRateMapEv
inline QRhiShadingRateMap *QRhiNull::createShadingRateMap()
{
    return nullptr;
}

//  from src/gui/rhi/qrhinull.cpp, line 72, as _ZN8QRhiNull15createSwapChainEv
inline QRhiSwapChain *QRhiNull::createSwapChain()
{
    return new QNullSwapChain(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 406, as _ZN8QRhiNull10beginFrameEP13QRhiSwapChain6QFlagsIN4QRhi14BeginFrameFlagEE
inline QRhi::FrameOpResult QRhiNull::beginFrame(QRhiSwapChain *swapChain, QRhi::BeginFrameFlags flags)
{
    Q_UNUSED(flags);
    currentSwapChain = swapChain;
    return QRhi::FrameOpSuccess;
}

//  from src/gui/rhi/qrhinull.cpp, line 413, as _ZN8QRhiNull8endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFrameFlagEE
inline QRhi::FrameOpResult QRhiNull::endFrame(QRhiSwapChain *swapChain, QRhi::EndFrameFlags flags)
{
    Q_UNUSED(flags);
    QNullSwapChain *swapChainD = QRHI_RES(QNullSwapChain, swapChain);
    swapChainD->frameCount += 1;
    currentSwapChain = nullptr;
    return QRhi::FrameOpSuccess;
}

//  from src/gui/rhi/qrhinull.cpp, line 429, as _ZN8QRhiNull17endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFlagEE
inline QRhi::FrameOpResult QRhiNull::endOffscreenFrame(QRhi::EndFrameFlags flags)
{
    Q_UNUSED(flags);
    return QRhi::FrameOpSuccess;
}

//  from src/gui/rhi/qrhinull.cpp, line 435, as _ZN8QRhiNull6finishEv
inline QRhi::FrameOpResult QRhiNull::finish()
{
    return QRhi::FrameOpSuccess;
}

//  from src/gui/rhi/qrhinull.cpp, line 515, as _ZN8QRhiNull14resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiNull::resourceUpdate(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    Q_UNUSED(cb);
    QRhiResourceUpdateBatchPrivate *ud = QRhiResourceUpdateBatchPrivate::get(resourceUpdates);
    for (int opIdx = 0; opIdx < ud->activeBufferOpCount; ++opIdx) {
        const QRhiResourceUpdateBatchPrivate::BufferOp &u(ud->bufferOps[opIdx]);
        if (u.type == QRhiResourceUpdateBatchPrivate::BufferOp::DynamicUpdate
                || u.type == QRhiResourceUpdateBatchPrivate::BufferOp::StaticUpload)
        {
            QNullBuffer *bufD = QRHI_RES(QNullBuffer, u.buf);
            memcpy(bufD->data + u.offset, u.data.constData(), size_t(u.data.size()));
        } else if (u.type == QRhiResourceUpdateBatchPrivate::BufferOp::Read) {
            QRhiReadbackResult *result = u.result;
            result->data.resize(u.readSize);
            QNullBuffer *bufD = QRHI_RES(QNullBuffer, u.buf);
            memcpy(result->data.data(), bufD->data + u.offset, size_t(u.readSize));
            if (result->completed)
                result->completed();
        }
    }
    for (int opIdx = 0; opIdx < ud->activeTextureOpCount; ++opIdx) {
        const QRhiResourceUpdateBatchPrivate::TextureOp &u(ud->textureOps[opIdx]);
        if (u.type == QRhiResourceUpdateBatchPrivate::TextureOp::Upload) {
            if (u.dst->format() == QRhiTexture::RGBA8)
                simulateTextureUpload(u);
        } else if (u.type == QRhiResourceUpdateBatchPrivate::TextureOp::Copy) {
            if (u.src->format() == QRhiTexture::RGBA8 && u.dst->format() == QRhiTexture::RGBA8)
                simulateTextureCopy(u);
        } else if (u.type == QRhiResourceUpdateBatchPrivate::TextureOp::Read) {
            QRhiReadbackResult *result = u.result;
            QNullTexture *texD = QRHI_RES(QNullTexture, u.rb.texture());
            if (texD) {
                result->format = texD->format();
                if (u.rb.rect().isValid())
                    result->pixelSize = u.rb.rect().size();
                else
                    result->pixelSize = q->sizeForMipLevel(u.rb.level(), texD->pixelSize());
            } else {
                Q_ASSERT(currentSwapChain);
                result->format = QRhiTexture::RGBA8;
                if (u.rb.rect().isValid())
                    result->pixelSize = u.rb.rect().size();
                else
                    result->pixelSize = currentSwapChain->currentPixelSize();
            }
            quint32 bytesPerLine = 0;
            quint32 byteSize = 0;
            textureFormatInfo(result->format, result->pixelSize, &bytesPerLine, &byteSize, nullptr);
            if (texD && texD->format() == QRhiTexture::RGBA8) {
                result->data.resize(int(byteSize));
                const QImage &src(texD->image[u.rb.layer()][u.rb.level()]);
                char *dst = result->data.data();
                for (int y = 0, h = src.height(); y < h; ++y) {
                    memcpy(dst, src.constScanLine(y), bytesPerLine);
                    dst += bytesPerLine;
                }
            } else {
                result->data.fill(0, int(byteSize));
            }
            if (result->completed)
                result->completed();
        } else if (u.type == QRhiResourceUpdateBatchPrivate::TextureOp::GenMips) {
            if (u.dst->format() == QRhiTexture::RGBA8)
                simulateTextureGenMips(u);
        }
    }
    ud->free();
}

//  from src/gui/rhi/qrhinull.cpp, line 584, as _ZN8QRhiNull9beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE
inline void QRhiNull::beginPass(QRhiCommandBuffer *cb,
                         QRhiRenderTarget *rt,
                         const QColor &colorClearValue,
                         const QRhiDepthStencilClearValue &depthStencilClearValue,
                         QRhiResourceUpdateBatch *resourceUpdates,
                         QRhiCommandBuffer::BeginPassFlags flags)
{
    Q_UNUSED(colorClearValue);
    Q_UNUSED(depthStencilClearValue);
    Q_UNUSED(flags);

    if (resourceUpdates)
        resourceUpdate(cb, resourceUpdates);

    if (rt->resourceType() == QRhiRenderTarget::TextureRenderTarget) {
        QNullTextureRenderTarget *rtTex = QRHI_RES(QNullTextureRenderTarget, rt);
        if (!QRhiRenderTargetAttachmentTracker::isUpToDate<QNullTexture, QNullRenderBuffer>(rtTex->description(), rtTex->d.currentResIdList))
            rtTex->create();
    }
}

//  from src/gui/rhi/qrhinull.cpp, line 605, as _ZN8QRhiNull7endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiNull::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    if (resourceUpdates)
        resourceUpdate(cb, resourceUpdates);
}

//  from src/gui/rhi/qrhinull.cpp, line 253, as _ZN8QRhiNull19setGraphicsPipelineEP17QRhiCommandBufferP20QRhiGraphicsPipeline
inline void QRhiNull::setGraphicsPipeline(QRhiCommandBuffer *cb, QRhiGraphicsPipeline *ps)
{
    Q_UNUSED(cb);
    Q_UNUSED(ps);
}

//  from src/gui/rhi/qrhinull.cpp, line 282, as _ZN8QRhiNull11setViewportEP17QRhiCommandBufferRK12QRhiViewport
inline void QRhiNull::setViewport(QRhiCommandBuffer *cb, const QRhiViewport &viewport)
{
    Q_UNUSED(cb);
    Q_UNUSED(viewport);
}

//  from src/gui/rhi/qrhinull.cpp, line 288, as _ZN8QRhiNull10setScissorEP17QRhiCommandBufferRK11QRhiScissor
inline void QRhiNull::setScissor(QRhiCommandBuffer *cb, const QRhiScissor &scissor)
{
    Q_UNUSED(cb);
    Q_UNUSED(scissor);
}

//  from src/gui/rhi/qrhinull.cpp, line 294, as _ZN8QRhiNull17setBlendConstantsEP17QRhiCommandBufferRK6QColor
inline void QRhiNull::setBlendConstants(QRhiCommandBuffer *cb, const QColor &c)
{
    Q_UNUSED(cb);
    Q_UNUSED(c);
}

//  from src/gui/rhi/qrhinull.cpp, line 300, as _ZN8QRhiNull13setStencilRefEP17QRhiCommandBufferj
inline void QRhiNull::setStencilRef(QRhiCommandBuffer *cb, quint32 refValue)
{
    Q_UNUSED(cb);
    Q_UNUSED(refValue);
}

//  from src/gui/rhi/qrhinull.cpp, line 306, as _ZN8QRhiNull14setShadingRateEP17QRhiCommandBufferRK5QSize
inline void QRhiNull::setShadingRate(QRhiCommandBuffer *cb, const QSize &coarsePixelSize)
{
    Q_UNUSED(cb);
    Q_UNUSED(coarsePixelSize);
}

//  from src/gui/rhi/qrhinull.cpp, line 312, as _ZN8QRhiNull4drawEP17QRhiCommandBufferjjjj
inline void QRhiNull::draw(QRhiCommandBuffer *cb, quint32 vertexCount,
                    quint32 instanceCount, quint32 firstVertex, quint32 firstInstance)
{
    Q_UNUSED(cb);
    Q_UNUSED(vertexCount);
    Q_UNUSED(instanceCount);
    Q_UNUSED(firstVertex);
    Q_UNUSED(firstInstance);
}

//  from src/gui/rhi/qrhinull.cpp, line 322, as _ZN8QRhiNull11drawIndexedEP17QRhiCommandBufferjjjij
inline void QRhiNull::drawIndexed(QRhiCommandBuffer *cb, quint32 indexCount,
                           quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset, quint32 firstInstance)
{
    Q_UNUSED(cb);
    Q_UNUSED(indexCount);
    Q_UNUSED(instanceCount);
    Q_UNUSED(firstIndex);
    Q_UNUSED(vertexOffset);
    Q_UNUSED(firstInstance);
}

//  from src/gui/rhi/qrhinull.cpp, line 333, as _ZN8QRhiNull12drawIndirectEP17QRhiCommandBufferP10QRhiBufferjjj
inline void QRhiNull::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer *indirectBuffer,
                            quint32 indirectBufferOffset, quint32 drawCount, quint32 stride)
{
    Q_UNUSED(cb);
    Q_UNUSED(indirectBuffer);
    Q_UNUSED(indirectBufferOffset);
    Q_UNUSED(drawCount);
    Q_UNUSED(stride);
}

//  from src/gui/rhi/qrhinull.cpp, line 343, as _ZN8QRhiNull19drawIndexedIndirectEP17QRhiCommandBufferP10QRhiBufferjjj
inline void QRhiNull::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer *indirectBuffer,
                                   quint32 indirectBufferOffset, quint32 drawCount, quint32 stride)
{
    Q_UNUSED(cb);
    Q_UNUSED(indirectBuffer);
    Q_UNUSED(indirectBufferOffset);
    Q_UNUSED(drawCount);
    Q_UNUSED(stride);
}

//  from src/gui/rhi/qrhinull.cpp, line 353, as _ZN8QRhiNull14debugMarkBeginEP17QRhiCommandBufferRK10QByteArray
inline void QRhiNull::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray &name)
{
    Q_UNUSED(cb);
    Q_UNUSED(name);
}

//  from src/gui/rhi/qrhinull.cpp, line 359, as _ZN8QRhiNull12debugMarkEndEP17QRhiCommandBuffer
inline void QRhiNull::debugMarkEnd(QRhiCommandBuffer *cb)
{
    Q_UNUSED(cb);
}

//  from src/gui/rhi/qrhinull.cpp, line 364, as _ZN8QRhiNull12debugMarkMsgEP17QRhiCommandBufferRK10QByteArray
inline void QRhiNull::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray &msg)
{
    Q_UNUSED(cb);
    Q_UNUSED(msg);
}

//  from src/gui/rhi/qrhinull.cpp, line 611, as _ZN8QRhiNull16beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE
inline void QRhiNull::beginComputePass(QRhiCommandBuffer *cb,
                                QRhiResourceUpdateBatch *resourceUpdates,
                                QRhiCommandBuffer::BeginPassFlags flags)
{
    Q_UNUSED(flags);
    if (resourceUpdates)
        resourceUpdate(cb, resourceUpdates);
}

//  from src/gui/rhi/qrhinull.cpp, line 620, as _ZN8QRhiNull14endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiNull::endComputePass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    if (resourceUpdates)
        resourceUpdate(cb, resourceUpdates);
}

//  from src/gui/rhi/qrhinull.cpp, line 370, as _ZN8QRhiNull18setComputePipelineEP17QRhiCommandBufferP19QRhiComputePipeline
inline void QRhiNull::setComputePipeline(QRhiCommandBuffer *cb, QRhiComputePipeline *ps)
{
    Q_UNUSED(cb);
    Q_UNUSED(ps);
}

//  from src/gui/rhi/qrhinull.cpp, line 376, as _ZN8QRhiNull8dispatchEP17QRhiCommandBufferiii
inline void QRhiNull::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
{
    Q_UNUSED(cb);
    Q_UNUSED(x);
    Q_UNUSED(y);
    Q_UNUSED(z);
}

//  from src/gui/rhi/qrhinull.cpp, line 384, as _ZN8QRhiNull13nativeHandlesEP17QRhiCommandBuffer
inline const QRhiNativeHandles *QRhiNull::nativeHandles(QRhiCommandBuffer *cb)
{
    Q_UNUSED(cb);
    return nullptr;
}

//  from src/gui/rhi/qrhinull.cpp, line 390, as _ZN8QRhiNull13beginExternalEP17QRhiCommandBuffer
inline void QRhiNull::beginExternal(QRhiCommandBuffer *cb)
{
    Q_UNUSED(cb);
}

//  from src/gui/rhi/qrhinull.cpp, line 395, as _ZN8QRhiNull11endExternalEP17QRhiCommandBuffer
inline void QRhiNull::endExternal(QRhiCommandBuffer *cb)
{
    Q_UNUSED(cb);
}

//  from src/gui/rhi/qrhinull.cpp, line 400, as _ZN8QRhiNull20lastCompletedGpuTimeEP17QRhiCommandBuffer
inline double QRhiNull::lastCompletedGpuTime(QRhiCommandBuffer *cb)
{
    Q_UNUSED(cb);
    return 0;
}

//  from src/gui/rhi/qrhinull.cpp, line 66, as _ZNK8QRhiNull21supportedShadingRatesEi
inline QList<QSize> QRhiNull::supportedShadingRates(int sampleCount) const
{
    Q_UNUSED(sampleCount);
    return { QSize(1, 1) };
}

//  from src/gui/rhi/qrhinull.cpp, line 82, as _ZNK8QRhiNull13ubufAlignmentEv
inline int QRhiNull::ubufAlignment() const
{
    return 256;
}

//  from src/gui/rhi/qrhinull.cpp, line 87, as _ZNK8QRhiNull18isYUpInFramebufferEv
inline bool QRhiNull::isYUpInFramebuffer() const
{
    return false;
}

//  from src/gui/rhi/qrhinull.cpp, line 92, as _ZNK8QRhiNull10isYUpInNDCEv
inline bool QRhiNull::isYUpInNDC() const
{
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 97, as _ZNK8QRhiNull20isClipDepthZeroToOneEv
inline bool QRhiNull::isClipDepthZeroToOne() const
{
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 102, as _ZNK8QRhiNull19clipSpaceCorrMatrixEv
inline QMatrix4x4 QRhiNull::clipSpaceCorrMatrix() const
{
    return QMatrix4x4(); // identity
}

//  from src/gui/rhi/qrhinull.cpp, line 107, as _ZNK8QRhiNull24isTextureFormatSupportedEN11QRhiTexture6FormatE6QFlagsINS0_4FlagEE
inline bool QRhiNull::isTextureFormatSupported(QRhiTexture::Format format, QRhiTexture::Flags flags) const
{
    Q_UNUSED(format);
    Q_UNUSED(flags);
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 114, as _ZNK8QRhiNull18isFeatureSupportedEN4QRhi7FeatureE
inline bool QRhiNull::isFeatureSupported(QRhi::Feature feature) const
{
    Q_UNUSED(feature);
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 120, as _ZNK8QRhiNull13resourceLimitEN4QRhi13ResourceLimitE
inline int QRhiNull::resourceLimit(QRhi::ResourceLimit limit) const
{
    switch (limit) {
    case QRhi::TextureSizeMin:
        return 1;
    case QRhi::TextureSizeMax:
        return 16384;
    case QRhi::MaxColorAttachments:
        return 8;
    case QRhi::FramesInFlight:
        return 1;
    case QRhi::MaxAsyncReadbackFrames:
        return 1;
    case QRhi::MaxThreadGroupsPerDimension:
        return 0;
    case QRhi::MaxThreadsPerThreadGroup:
        return 0;
    case QRhi::MaxThreadGroupX:
        return 0;
    case QRhi::MaxThreadGroupY:
        return 0;
    case QRhi::MaxThreadGroupZ:
        return 0;
    case QRhi::TextureArraySizeMax:
        return 2048;
    case QRhi::MaxUniformBufferRange:
        return 65536;
    case QRhi::MaxVertexInputs:
        return 32;
    case QRhi::MaxVertexOutputs:
        return 32;
    case QRhi::ShadingRateImageTileSize:
        return 0;
    }

    Q_UNREACHABLE_RETURN(0);
}

//  from src/gui/rhi/qrhinull.cpp, line 158, as _ZN8QRhiNull13nativeHandlesEv
inline const QRhiNativeHandles *QRhiNull::nativeHandles()
{
    return &nativeHandlesStruct;
}

//  from src/gui/rhi/qrhinull.cpp, line 163, as _ZNK8QRhiNull10driverInfoEv
inline QRhiDriverInfo QRhiNull::driverInfo() const
{
    QRhiDriverInfo info;
    info.deviceName = QByteArrayLiteral("Null");
    return info;
}

//  from src/gui/rhi/qrhinull.cpp, line 170, as _ZN8QRhiNull10statisticsEv
inline QRhiStats QRhiNull::statistics()
{
    return {};
}

//  from src/gui/rhi/qrhinull.cpp, line 175, as _ZN8QRhiNull35makeThreadLocalNativeContextCurrentEv
inline bool QRhiNull::makeThreadLocalNativeContextCurrent()
{
    // not applicable
    return false;
}

//  from src/gui/rhi/qrhinull.cpp, line 181, as _ZN8QRhiNull20setQueueSubmitParamsEP17QRhiNativeHandles
inline void QRhiNull::setQueueSubmitParams(QRhiNativeHandles *)
{
    // not applicable
}

//  from src/gui/rhi/qrhinull.cpp, line 186, as _ZN8QRhiNull22releaseCachedResourcesEv
inline void QRhiNull::releaseCachedResources()
{
    // nothing to do here
}

//  from src/gui/rhi/qrhinull.cpp, line 191, as _ZNK8QRhiNull12isDeviceLostEv
inline bool QRhiNull::isDeviceLost() const
{
    return false;
}

//  from src/gui/rhi/qrhinull.cpp, line 196, as _ZN8QRhiNull17pipelineCacheDataEv
inline QByteArray QRhiNull::pipelineCacheData()
{
    return QByteArray();
}

//  from src/gui/rhi/qrhinull.cpp, line 201, as _ZN8QRhiNull20setPipelineCacheDataERK10QByteArray
inline void QRhiNull::setPipelineCacheData(const QByteArray &data)
{
    Q_UNUSED(data);
}

//  from src/gui/rhi/qrhinull.cpp, line 440, as _ZN8QRhiNull21simulateTextureUploadERKN30QRhiResourceUpdateBatchPrivate9TextureOpE
inline void QRhiNull::simulateTextureUpload(const QRhiResourceUpdateBatchPrivate::TextureOp &u)
{
    QNullTexture *texD = QRHI_RES(QNullTexture, u.dst);
    for (int layer = 0, maxLayer = u.subresDesc.size(); layer < maxLayer; ++layer) {
        for (int level = 0; level < QRhi::MAX_MIP_LEVELS; ++level) {
            for (const QRhiTextureSubresourceUploadDescription &subresDesc : std::as_const(u.subresDesc[layer][level])) {
                if (!subresDesc.image().isNull()) {
                    const QImage src = subresDesc.image();
                    QPainter painter(&texD->image[layer][level]);
                    const QSize srcSize = subresDesc.sourceSize().isEmpty()
                            ? src.size() : subresDesc.sourceSize();
                    painter.setCompositionMode(QPainter::CompositionMode_Source);
                    painter.drawImage(subresDesc.destinationTopLeft(), src,
                                      QRect(subresDesc.sourceTopLeft(), srcSize));
                } else if (!subresDesc.data().isEmpty()) {
                    const QSize subresSize = q->sizeForMipLevel(level, texD->pixelSize());
                    int w = subresSize.width();
                    int h = subresSize.height();
                    if (!subresDesc.sourceSize().isEmpty()) {
                        w = subresDesc.sourceSize().width();
                        h = subresDesc.sourceSize().height();
                    }
                    // sourceTopLeft is not supported on this path as per QRhi docs
                    const QByteArray srcData = subresDesc.data();
                    const QPoint dstOffset = subresDesc.destinationTopLeft();
                    QSize size = clampedSubResourceUploadSize(QSize(w, h), dstOffset, level,
                                                              texD->pixelSize());
                    size = clampedSubResourceUploadSizeForSourceData(size, subresDesc.dataStride(),
                                                                     4, srcData.size());
                    if (size.isEmpty())
                        continue;
                    w = size.width();
                    h = size.height();
                    const char *src = srcData.constData();
                    const int srcBpl = w * 4;
                    int srcStride = srcBpl;
                    if (subresDesc.dataStride())
                        srcStride = subresDesc.dataStride();
                    uchar *dst = texD->image[layer][level].bits();
                    const int dstBpl = texD->image[layer][level].bytesPerLine();
                    for (int y = 0; y < h; ++y) {
                        memcpy(dst + dstOffset.x() * 4 + (y + dstOffset.y()) * dstBpl,
                               src + y * srcStride,
                               size_t(srcBpl));
                    }
                }
            }
        }
    }
}

//  from src/gui/rhi/qrhinull.cpp, line 491, as _ZN8QRhiNull19simulateTextureCopyERKN30QRhiResourceUpdateBatchPrivate9TextureOpE
inline void QRhiNull::simulateTextureCopy(const QRhiResourceUpdateBatchPrivate::TextureOp &u)
{
    QNullTexture *srcD = QRHI_RES(QNullTexture, u.src);
    QNullTexture *dstD = QRHI_RES(QNullTexture, u.dst);
    const QImage &srcImage(srcD->image[u.desc.sourceLayer()][u.desc.sourceLevel()]);
    QImage &dstImage(dstD->image[u.desc.destinationLayer()][u.desc.destinationLevel()]);
    const QPoint dstPos = u.desc.destinationTopLeft();
    const QSize size = u.desc.pixelSize().isEmpty() ? srcD->pixelSize() : u.desc.pixelSize();
    const QPoint srcPos = u.desc.sourceTopLeft();

    QPainter painter(&dstImage);
    painter.setCompositionMode(QPainter::CompositionMode_Source);
    painter.drawImage(QRect(dstPos, size), srcImage, QRect(srcPos, size));
}

//  from src/gui/rhi/qrhinull.cpp, line 506, as _ZN8QRhiNull22simulateTextureGenMipsERKN30QRhiResourceUpdateBatchPrivate9TextureOpE
inline void QRhiNull::simulateTextureGenMips(const QRhiResourceUpdateBatchPrivate::TextureOp &u)
{
    QNullTexture *texD = QRHI_RES(QNullTexture, u.dst);
    const QSize baseSize = texD->pixelSize();
    const int levelCount = q->mipLevelsForSize(baseSize);
    for (int level = 1; level < levelCount; ++level)
        texD->image[0][level] = texD->image[0][0].scaled(q->sizeForMipLevel(level, baseSize));
}
//  -----------------------------------------------------------------------

//  A QRhiNull that Python can take functions over in. Every QRhiNull
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQRhiNullCall0)(const void *, int, int *);
typedef void (*CuteQRhiNullCall1)(const void *, int *);
typedef void * (*CuteQRhiNullCall2)(const void *, int *);
typedef void * (*CuteQRhiNullCall3)(const void *, int *);
typedef void * (*CuteQRhiNullCall4)(const void *, int *);
typedef void * (*CuteQRhiNullCall5)(const void *, int, int, quint32, int *);
typedef void * (*CuteQRhiNullCall6)(const void *, int, const QSize *, int, int, int, int *);
typedef void * (*CuteQRhiNullCall7)(const void *, int, const QSize *, int, int, int, int, int *);
typedef void * (*CuteQRhiNullCall8)(const void *, int, int, int, int, int, int, int *);
typedef void * (*CuteQRhiNullCall9)(const void *, const QRhiTextureRenderTargetDescription *, int, int *);
typedef void * (*CuteQRhiNullCall10)(const void *, int *);
typedef void * (*CuteQRhiNullCall11)(const void *, int *);
typedef int (*CuteQRhiNullCall12)(const void *, QRhiSwapChain *, int, int *);
typedef int (*CuteQRhiNullCall13)(const void *, QRhiSwapChain *, int, int *);
typedef int (*CuteQRhiNullCall14)(const void *, QRhiCommandBuffer **, int, int *);
typedef int (*CuteQRhiNullCall15)(const void *, int, int *);
typedef int (*CuteQRhiNullCall16)(const void *, int *);
typedef void (*CuteQRhiNullCall17)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int *);
typedef void (*CuteQRhiNullCall18)(const void *, QRhiCommandBuffer *, QRhiRenderTarget *, const QColor *, const QRhiDepthStencilClearValue *, QRhiResourceUpdateBatch *, int, int *);
typedef void (*CuteQRhiNullCall19)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int *);
typedef void (*CuteQRhiNullCall20)(const void *, QRhiCommandBuffer *, QRhiGraphicsPipeline *, int *);
typedef void (*CuteQRhiNullCall21)(const void *, QRhiCommandBuffer *, QRhiShaderResourceBindings *, int, const QRhiCommandBuffer::DynamicOffset *, int *);
typedef void (*CuteQRhiNullCall22)(const void *, QRhiCommandBuffer *, int, int, const QRhiCommandBuffer::VertexInput *, QRhiBuffer *, quint32, int, int *);
typedef void (*CuteQRhiNullCall23)(const void *, QRhiCommandBuffer *, const QRhiViewport *, int *);
typedef void (*CuteQRhiNullCall24)(const void *, QRhiCommandBuffer *, const QRhiScissor *, int *);
typedef void (*CuteQRhiNullCall25)(const void *, QRhiCommandBuffer *, const QColor *, int *);
typedef void (*CuteQRhiNullCall26)(const void *, QRhiCommandBuffer *, quint32, int *);
typedef void (*CuteQRhiNullCall27)(const void *, QRhiCommandBuffer *, const QSize *, int *);
typedef void (*CuteQRhiNullCall28)(const void *, QRhiCommandBuffer *, quint32, quint32, quint32, quint32, int *);
typedef void (*CuteQRhiNullCall29)(const void *, QRhiCommandBuffer *, quint32, quint32, quint32, qint32, quint32, int *);
typedef void (*CuteQRhiNullCall30)(const void *, QRhiCommandBuffer *, QRhiBuffer *, quint32, quint32, quint32, int *);
typedef void (*CuteQRhiNullCall31)(const void *, QRhiCommandBuffer *, QRhiBuffer *, quint32, quint32, quint32, int *);
typedef void (*CuteQRhiNullCall32)(const void *, QRhiCommandBuffer *, const QByteArray *, int *);
typedef void (*CuteQRhiNullCall33)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiNullCall34)(const void *, QRhiCommandBuffer *, const QByteArray *, int *);
typedef void (*CuteQRhiNullCall35)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int, int *);
typedef void (*CuteQRhiNullCall36)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int *);
typedef void (*CuteQRhiNullCall37)(const void *, QRhiCommandBuffer *, QRhiComputePipeline *, int *);
typedef void (*CuteQRhiNullCall38)(const void *, QRhiCommandBuffer *, int, int, int, int *);
typedef void * (*CuteQRhiNullCall39)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiNullCall40)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiNullCall41)(const void *, QRhiCommandBuffer *, int *);
typedef double (*CuteQRhiNullCall42)(const void *, QRhiCommandBuffer *, int *);
typedef const QList<int> * (*CuteQRhiNullCall43)(const void *, int *);
typedef const QList<QSize> * (*CuteQRhiNullCall44)(const void *, int, int *);
typedef int (*CuteQRhiNullCall45)(const void *, int *);
typedef bool (*CuteQRhiNullCall46)(const void *, int *);
typedef bool (*CuteQRhiNullCall47)(const void *, int *);
typedef bool (*CuteQRhiNullCall48)(const void *, int *);
typedef const QMatrix4x4 * (*CuteQRhiNullCall49)(const void *, int *);
typedef bool (*CuteQRhiNullCall50)(const void *, int, int, int *);
typedef bool (*CuteQRhiNullCall51)(const void *, int, int *);
typedef int (*CuteQRhiNullCall52)(const void *, int, int *);
typedef void * (*CuteQRhiNullCall53)(const void *, int *);
typedef const QRhiDriverInfo * (*CuteQRhiNullCall54)(const void *, int *);
typedef const QRhiStats * (*CuteQRhiNullCall55)(const void *, int *);
typedef bool (*CuteQRhiNullCall56)(const void *, int *);
typedef void (*CuteQRhiNullCall57)(const void *, QRhiNativeHandles *, int *);
typedef void (*CuteQRhiNullCall58)(const void *, int *);
typedef bool (*CuteQRhiNullCall59)(const void *, int *);
typedef const QByteArray * (*CuteQRhiNullCall60)(const void *, int *);
typedef void (*CuteQRhiNullCall61)(const void *, const QByteArray *, int *);
typedef const QList<QRhiAdapter *> * (*CuteQRhiNullCall62)(const void *, QRhiNativeHandles *, int *);
class CuteQRhiNull : public QRhiNull {
public:
  using QRhiNull::QRhiNull;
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
    if (!std::strcmp(key, "_ZN18QRhiImplementation22createGraphicsPipelineEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation21createComputePipelineEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation28createShaderResourceBindingsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation12createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation18createRenderBufferEN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13createTextureEN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS0_4FlagEE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation25createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation20createShadingRateMapEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation15createSwapChainEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation10beginFrameEP13QRhiSwapChain6QFlagsIN4QRhi14BeginFrameFlagEE")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation8endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFrameFlagEE")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation19beginOffscreenFrameEPP17QRhiCommandBuffer6QFlagsIN4QRhi14BeginFrameFlagEE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation17endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFlagEE")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation6finishEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation9beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation7endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation19setGraphicsPipelineEP17QRhiCommandBufferP20QRhiGraphicsPipeline")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation18setShaderResourcesEP17QRhiCommandBufferP26QRhiShaderResourceBindingsiPKSt4pairIijE")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14setVertexInputEP17QRhiCommandBufferiiPKSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation11setViewportEP17QRhiCommandBufferRK12QRhiViewport")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation10setScissorEP17QRhiCommandBufferRK11QRhiScissor")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation17setBlendConstantsEP17QRhiCommandBufferRK6QColor")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13setStencilRefEP17QRhiCommandBufferj")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14setShadingRateEP17QRhiCommandBufferRK5QSize")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation4drawEP17QRhiCommandBufferjjjj")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation11drawIndexedEP17QRhiCommandBufferjjjij")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation12drawIndirectEP17QRhiCommandBufferP10QRhiBufferjjj")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation19drawIndexedIndirectEP17QRhiCommandBufferP10QRhiBufferjjj")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14debugMarkBeginEP17QRhiCommandBufferRK10QByteArray")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation12debugMarkEndEP17QRhiCommandBuffer")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation12debugMarkMsgEP17QRhiCommandBufferRK10QByteArray")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation16beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation14endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation18setComputePipelineEP17QRhiCommandBufferP19QRhiComputePipeline")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation8dispatchEP17QRhiCommandBufferiii")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13nativeHandlesEP17QRhiCommandBuffer")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13beginExternalEP17QRhiCommandBuffer")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation11endExternalEP17QRhiCommandBuffer")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation20lastCompletedGpuTimeEP17QRhiCommandBuffer")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation21supportedSampleCountsEv")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation21supportedShadingRatesEi")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation13ubufAlignmentEv")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation18isYUpInFramebufferEv")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation10isYUpInNDCEv")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation20isClipDepthZeroToOneEv")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation19clipSpaceCorrMatrixEv")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation24isTextureFormatSupportedEN11QRhiTexture6FormatE6QFlagsINS0_4FlagEE")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation18isFeatureSupportedEN4QRhi7FeatureE")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation13resourceLimitEN4QRhi13ResourceLimitE")) {
      taken[52] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation13nativeHandlesEv")) {
      taken[53] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation10driverInfoEv")) {
      taken[54] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation10statisticsEv")) {
      taken[55] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation35makeThreadLocalNativeContextCurrentEv")) {
      taken[56] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation20setQueueSubmitParamsEP17QRhiNativeHandles")) {
      taken[57] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation22releaseCachedResourcesEv")) {
      taken[58] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation12isDeviceLostEv")) {
      taken[59] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation17pipelineCacheDataEv")) {
      taken[60] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QRhiImplementation20setPipelineCacheDataERK10QByteArray")) {
      taken[61] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QRhiImplementation29enumerateAdaptersBeforeCreateEP17QRhiNativeHandles")) {
      taken[62] = call;
      return true;
    }
    return false;
  }

  //  bool QRhiNull::create(QRhi::Flags flags)
  bool create(QRhi::Flags flags) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRhiNullCall0 cuteCall = reinterpret_cast<CuteQRhiNullCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::create(flags);
  }

  //  void QRhiNull::destroy()
  void destroy() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRhiNullCall1 cuteCall = reinterpret_cast<CuteQRhiNullCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::destroy();
  }

  //  QRhiGraphicsPipeline *QRhiNull::createGraphicsPipeline()
  QRhiGraphicsPipeline *createGraphicsPipeline() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRhiNullCall2 cuteCall = reinterpret_cast<CuteQRhiNullCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiGraphicsPipeline *>(cuteGiven);
    }
    return QRhiNull::createGraphicsPipeline();
  }

  //  QRhiComputePipeline *QRhiNull::createComputePipeline()
  QRhiComputePipeline *createComputePipeline() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRhiNullCall3 cuteCall = reinterpret_cast<CuteQRhiNullCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiComputePipeline *>(cuteGiven);
    }
    return QRhiNull::createComputePipeline();
  }

  //  QRhiShaderResourceBindings *QRhiNull::createShaderResourceBindings()
  QRhiShaderResourceBindings *createShaderResourceBindings() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRhiNullCall4 cuteCall = reinterpret_cast<CuteQRhiNullCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiShaderResourceBindings *>(cuteGiven);
    }
    return QRhiNull::createShaderResourceBindings();
  }

  //  QRhiBuffer *QRhiNull::createBuffer(QRhiBuffer::Type type,
  //      QRhiBuffer::UsageFlags usage, quint32 size)
  QRhiBuffer *createBuffer(
      QRhiBuffer::Type type,
      QRhiBuffer::UsageFlags usage,
      quint32 size) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRhiNullCall5 cuteCall = reinterpret_cast<CuteQRhiNullCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, static_cast<int>(type), static_cast<int>(usage.toInt()), size, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiBuffer *>(cuteGiven);
    }
    return QRhiNull::createBuffer(type, usage, size);
  }

  //  QRhiRenderBuffer *QRhiNull::createRenderBuffer(QRhiRenderBuffer::Type
  //      type, const QSize &pixelSize, int sampleCount,
  //      QRhiRenderBuffer::Flags flags, QRhiTexture::Format
  //      backingFormatHint)
  QRhiRenderBuffer *createRenderBuffer(
      QRhiRenderBuffer::Type type,
      const QSize &pixelSize,
      int sampleCount,
      QRhiRenderBuffer::Flags flags,
      QRhiTexture::Format backingFormatHint) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRhiNullCall6 cuteCall = reinterpret_cast<CuteQRhiNullCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, static_cast<int>(type), &pixelSize, sampleCount, static_cast<int>(flags.toInt()), static_cast<int>(backingFormatHint), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiRenderBuffer *>(cuteGiven);
    }
    return QRhiNull::createRenderBuffer(type, pixelSize, sampleCount, flags, backingFormatHint);
  }

  //  QRhiTexture *QRhiNull::createTexture(QRhiTexture::Format format,
  //      const QSize &pixelSize, int depth, int arraySize, int
  //      sampleCount, QRhiTexture::Flags flags)
  QRhiTexture *createTexture(
      QRhiTexture::Format format,
      const QSize &pixelSize,
      int depth,
      int arraySize,
      int sampleCount,
      QRhiTexture::Flags flags) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRhiNullCall7 cuteCall = reinterpret_cast<CuteQRhiNullCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, static_cast<int>(format), &pixelSize, depth, arraySize, sampleCount, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiTexture *>(cuteGiven);
    }
    return QRhiNull::createTexture(format, pixelSize, depth, arraySize, sampleCount, flags);
  }

  //  QRhiSampler *QRhiNull::createSampler(QRhiSampler::Filter magFilter,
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRhiNullCall8 cuteCall = reinterpret_cast<CuteQRhiNullCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, static_cast<int>(magFilter), static_cast<int>(minFilter), static_cast<int>(mipmapMode), static_cast<int>(u), static_cast<int>(v), static_cast<int>(w), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiSampler *>(cuteGiven);
    }
    return QRhiNull::createSampler(magFilter, minFilter, mipmapMode, u, v, w);
  }

  //  QRhiTextureRenderTarget *QRhiNull::createTextureRenderTarget(const
  //      QRhiTextureRenderTargetDescription &desc,
  //      QRhiTextureRenderTarget::Flags flags)
  QRhiTextureRenderTarget *createTextureRenderTarget(
      const QRhiTextureRenderTargetDescription &desc,
      QRhiTextureRenderTarget::Flags flags) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQRhiNullCall9 cuteCall = reinterpret_cast<CuteQRhiNullCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, &desc, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiTextureRenderTarget *>(cuteGiven);
    }
    return QRhiNull::createTextureRenderTarget(desc, flags);
  }

  //  QRhiShadingRateMap *QRhiNull::createShadingRateMap()
  QRhiShadingRateMap *createShadingRateMap() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQRhiNullCall10 cuteCall = reinterpret_cast<CuteQRhiNullCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiShadingRateMap *>(cuteGiven);
    }
    return QRhiNull::createShadingRateMap();
  }

  //  QRhiSwapChain *QRhiNull::createSwapChain()
  QRhiSwapChain *createSwapChain() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQRhiNullCall11 cuteCall = reinterpret_cast<CuteQRhiNullCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiSwapChain *>(cuteGiven);
    }
    return QRhiNull::createSwapChain();
  }

  //  QRhi::FrameOpResult QRhiNull::beginFrame(QRhiSwapChain *swapChain,
  //      QRhi::BeginFrameFlags flags)
  QRhi::FrameOpResult beginFrame(
      QRhiSwapChain *swapChain,
      QRhi::BeginFrameFlags flags) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQRhiNullCall12 cuteCall = reinterpret_cast<CuteQRhiNullCall12>(taken[12]);
      int cuteGiven = cuteCall(this, swapChain, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiNull::beginFrame(swapChain, flags);
  }

  //  QRhi::FrameOpResult QRhiNull::endFrame(QRhiSwapChain *swapChain,
  //      QRhi::EndFrameFlags flags)
  QRhi::FrameOpResult endFrame(
      QRhiSwapChain *swapChain,
      QRhi::EndFrameFlags flags) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQRhiNullCall13 cuteCall = reinterpret_cast<CuteQRhiNullCall13>(taken[13]);
      int cuteGiven = cuteCall(this, swapChain, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiNull::endFrame(swapChain, flags);
  }

  //  QRhi::FrameOpResult QRhiNull::beginOffscreenFrame(QRhiCommandBuffer
  //      **cb, QRhi::BeginFrameFlags flags)
  QRhi::FrameOpResult beginOffscreenFrame(
      QRhiCommandBuffer **cb,
      QRhi::BeginFrameFlags flags) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQRhiNullCall14 cuteCall = reinterpret_cast<CuteQRhiNullCall14>(taken[14]);
      int cuteGiven = cuteCall(this, cb, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiNull::beginOffscreenFrame(cb, flags);
  }

  //  QRhi::FrameOpResult QRhiNull::endOffscreenFrame(QRhi::EndFrameFlags
  //      flags)
  QRhi::FrameOpResult endOffscreenFrame(QRhi::EndFrameFlags flags) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQRhiNullCall15 cuteCall = reinterpret_cast<CuteQRhiNullCall15>(taken[15]);
      int cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiNull::endOffscreenFrame(flags);
  }

  //  QRhi::FrameOpResult QRhiNull::finish()
  QRhi::FrameOpResult finish() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQRhiNullCall16 cuteCall = reinterpret_cast<CuteQRhiNullCall16>(taken[16]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiNull::finish();
  }

  //  void QRhiNull::resourceUpdate(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates)
  void resourceUpdate(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQRhiNullCall17 cuteCall = reinterpret_cast<CuteQRhiNullCall17>(taken[17]);
      cuteCall(this, cb, resourceUpdates, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::resourceUpdate(cb, resourceUpdates);
  }

  //  void QRhiNull::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget *rt,
  //      const QColor &colorClearValue, const QRhiDepthStencilClearValue
  //      &depthStencilClearValue, QRhiResourceUpdateBatch
  //      *resourceUpdates, QRhiCommandBuffer::BeginPassFlags flags)
  void beginPass(
      QRhiCommandBuffer *cb,
      QRhiRenderTarget *rt,
      const QColor &colorClearValue,
      const QRhiDepthStencilClearValue &depthStencilClearValue,
      QRhiResourceUpdateBatch *resourceUpdates,
      QRhiCommandBuffer::BeginPassFlags flags) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQRhiNullCall18 cuteCall = reinterpret_cast<CuteQRhiNullCall18>(taken[18]);
      cuteCall(this, cb, rt, &colorClearValue, &depthStencilClearValue, resourceUpdates, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::beginPass(cb, rt, colorClearValue, depthStencilClearValue, resourceUpdates, flags);
  }

  //  void QRhiNull::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch
  //      *resourceUpdates)
  void endPass(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQRhiNullCall19 cuteCall = reinterpret_cast<CuteQRhiNullCall19>(taken[19]);
      cuteCall(this, cb, resourceUpdates, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::endPass(cb, resourceUpdates);
  }

  //  void QRhiNull::setGraphicsPipeline(QRhiCommandBuffer *cb,
  //      QRhiGraphicsPipeline *ps)
  void setGraphicsPipeline(
      QRhiCommandBuffer *cb,
      QRhiGraphicsPipeline *ps) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQRhiNullCall20 cuteCall = reinterpret_cast<CuteQRhiNullCall20>(taken[20]);
      cuteCall(this, cb, ps, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setGraphicsPipeline(cb, ps);
  }

  //  void QRhiNull::setShaderResources(QRhiCommandBuffer *cb,
  //      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
  //      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
  void setShaderResources(
      QRhiCommandBuffer *cb,
      QRhiShaderResourceBindings *srb,
      int dynamicOffsetCount,
      const QRhiCommandBuffer::DynamicOffset *dynamicOffsets) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQRhiNullCall21 cuteCall = reinterpret_cast<CuteQRhiNullCall21>(taken[21]);
      cuteCall(this, cb, srb, dynamicOffsetCount, dynamicOffsets, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setShaderResources(cb, srb, dynamicOffsetCount, dynamicOffsets);
  }

  //  void QRhiNull::setVertexInput(QRhiCommandBuffer *cb, int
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQRhiNullCall22 cuteCall = reinterpret_cast<CuteQRhiNullCall22>(taken[22]);
      cuteCall(this, cb, startBinding, bindingCount, bindings, indexBuf, indexOffset, static_cast<int>(indexFormat), &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setVertexInput(cb, startBinding, bindingCount, bindings, indexBuf, indexOffset, indexFormat);
  }

  //  void QRhiNull::setViewport(QRhiCommandBuffer *cb, const QRhiViewport
  //      &viewport)
  void setViewport(
      QRhiCommandBuffer *cb,
      const QRhiViewport &viewport) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQRhiNullCall23 cuteCall = reinterpret_cast<CuteQRhiNullCall23>(taken[23]);
      cuteCall(this, cb, &viewport, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setViewport(cb, viewport);
  }

  //  void QRhiNull::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
  //      &scissor)
  void setScissor(
      QRhiCommandBuffer *cb,
      const QRhiScissor &scissor) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQRhiNullCall24 cuteCall = reinterpret_cast<CuteQRhiNullCall24>(taken[24]);
      cuteCall(this, cb, &scissor, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setScissor(cb, scissor);
  }

  //  void QRhiNull::setBlendConstants(QRhiCommandBuffer *cb, const QColor
  //      &c)
  void setBlendConstants(QRhiCommandBuffer *cb, const QColor &c) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQRhiNullCall25 cuteCall = reinterpret_cast<CuteQRhiNullCall25>(taken[25]);
      cuteCall(this, cb, &c, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setBlendConstants(cb, c);
  }

  //  void QRhiNull::setStencilRef(QRhiCommandBuffer *cb, quint32 refValue)
  void setStencilRef(QRhiCommandBuffer *cb, quint32 refValue) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQRhiNullCall26 cuteCall = reinterpret_cast<CuteQRhiNullCall26>(taken[26]);
      cuteCall(this, cb, refValue, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setStencilRef(cb, refValue);
  }

  //  void QRhiNull::setShadingRate(QRhiCommandBuffer *cb, const QSize
  //      &coarsePixelSize)
  void setShadingRate(
      QRhiCommandBuffer *cb,
      const QSize &coarsePixelSize) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQRhiNullCall27 cuteCall = reinterpret_cast<CuteQRhiNullCall27>(taken[27]);
      cuteCall(this, cb, &coarsePixelSize, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setShadingRate(cb, coarsePixelSize);
  }

  //  void QRhiNull::draw(QRhiCommandBuffer *cb, quint32 vertexCount,
  //      quint32 instanceCount, quint32 firstVertex, quint32
  //      firstInstance)
  void draw(
      QRhiCommandBuffer *cb,
      quint32 vertexCount,
      quint32 instanceCount,
      quint32 firstVertex,
      quint32 firstInstance) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQRhiNullCall28 cuteCall = reinterpret_cast<CuteQRhiNullCall28>(taken[28]);
      cuteCall(this, cb, vertexCount, instanceCount, firstVertex, firstInstance, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::draw(cb, vertexCount, instanceCount, firstVertex, firstInstance);
  }

  //  void QRhiNull::drawIndexed(QRhiCommandBuffer *cb, quint32 indexCount,
  //      quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset,
  //      quint32 firstInstance)
  void drawIndexed(
      QRhiCommandBuffer *cb,
      quint32 indexCount,
      quint32 instanceCount,
      quint32 firstIndex,
      qint32 vertexOffset,
      quint32 firstInstance) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQRhiNullCall29 cuteCall = reinterpret_cast<CuteQRhiNullCall29>(taken[29]);
      cuteCall(this, cb, indexCount, instanceCount, firstIndex, vertexOffset, firstInstance, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::drawIndexed(cb, indexCount, instanceCount, firstIndex, vertexOffset, firstInstance);
  }

  //  void QRhiNull::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
  //      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
  //      quint32 stride)
  void drawIndirect(
      QRhiCommandBuffer *cb,
      QRhiBuffer *indirectBuffer,
      quint32 indirectBufferOffset,
      quint32 drawCount,
      quint32 stride) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQRhiNullCall30 cuteCall = reinterpret_cast<CuteQRhiNullCall30>(taken[30]);
      cuteCall(this, cb, indirectBuffer, indirectBufferOffset, drawCount, stride, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::drawIndirect(cb, indirectBuffer, indirectBufferOffset, drawCount, stride);
  }

  //  void QRhiNull::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer
  //      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
  //      quint32 stride)
  void drawIndexedIndirect(
      QRhiCommandBuffer *cb,
      QRhiBuffer *indirectBuffer,
      quint32 indirectBufferOffset,
      quint32 drawCount,
      quint32 stride) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQRhiNullCall31 cuteCall = reinterpret_cast<CuteQRhiNullCall31>(taken[31]);
      cuteCall(this, cb, indirectBuffer, indirectBufferOffset, drawCount, stride, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::drawIndexedIndirect(cb, indirectBuffer, indirectBufferOffset, drawCount, stride);
  }

  //  void QRhiNull::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray
  //      &name)
  void debugMarkBegin(
      QRhiCommandBuffer *cb,
      const QByteArray &name) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQRhiNullCall32 cuteCall = reinterpret_cast<CuteQRhiNullCall32>(taken[32]);
      cuteCall(this, cb, &name, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::debugMarkBegin(cb, name);
  }

  //  void QRhiNull::debugMarkEnd(QRhiCommandBuffer *cb)
  void debugMarkEnd(QRhiCommandBuffer *cb) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQRhiNullCall33 cuteCall = reinterpret_cast<CuteQRhiNullCall33>(taken[33]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::debugMarkEnd(cb);
  }

  //  void QRhiNull::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray
  //      &msg)
  void debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray &msg) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQRhiNullCall34 cuteCall = reinterpret_cast<CuteQRhiNullCall34>(taken[34]);
      cuteCall(this, cb, &msg, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::debugMarkMsg(cb, msg);
  }

  //  void QRhiNull::beginComputePass(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates,
  //      QRhiCommandBuffer::BeginPassFlags flags)
  void beginComputePass(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates,
      QRhiCommandBuffer::BeginPassFlags flags) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQRhiNullCall35 cuteCall = reinterpret_cast<CuteQRhiNullCall35>(taken[35]);
      cuteCall(this, cb, resourceUpdates, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::beginComputePass(cb, resourceUpdates, flags);
  }

  //  void QRhiNull::endComputePass(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates)
  void endComputePass(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQRhiNullCall36 cuteCall = reinterpret_cast<CuteQRhiNullCall36>(taken[36]);
      cuteCall(this, cb, resourceUpdates, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::endComputePass(cb, resourceUpdates);
  }

  //  void QRhiNull::setComputePipeline(QRhiCommandBuffer *cb,
  //      QRhiComputePipeline *ps)
  void setComputePipeline(
      QRhiCommandBuffer *cb,
      QRhiComputePipeline *ps) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQRhiNullCall37 cuteCall = reinterpret_cast<CuteQRhiNullCall37>(taken[37]);
      cuteCall(this, cb, ps, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setComputePipeline(cb, ps);
  }

  //  void QRhiNull::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
  void dispatch(QRhiCommandBuffer *cb, int x, int y, int z) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQRhiNullCall38 cuteCall = reinterpret_cast<CuteQRhiNullCall38>(taken[38]);
      cuteCall(this, cb, x, y, z, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::dispatch(cb, x, y, z);
  }

  //  const QRhiNativeHandles *QRhiNull::nativeHandles(QRhiCommandBuffer
  //      *cb)
  const QRhiNativeHandles *nativeHandles(QRhiCommandBuffer *cb) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQRhiNullCall39 cuteCall = reinterpret_cast<CuteQRhiNullCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return static_cast<const QRhiNativeHandles *>(cuteGiven);
    }
    return QRhiNull::nativeHandles(cb);
  }

  //  void QRhiNull::beginExternal(QRhiCommandBuffer *cb)
  void beginExternal(QRhiCommandBuffer *cb) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQRhiNullCall40 cuteCall = reinterpret_cast<CuteQRhiNullCall40>(taken[40]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::beginExternal(cb);
  }

  //  void QRhiNull::endExternal(QRhiCommandBuffer *cb)
  void endExternal(QRhiCommandBuffer *cb) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQRhiNullCall41 cuteCall = reinterpret_cast<CuteQRhiNullCall41>(taken[41]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::endExternal(cb);
  }

  //  double QRhiNull::lastCompletedGpuTime(QRhiCommandBuffer *cb)
  double lastCompletedGpuTime(QRhiCommandBuffer *cb) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQRhiNullCall42 cuteCall = reinterpret_cast<CuteQRhiNullCall42>(taken[42]);
      double cuteGiven = cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::lastCompletedGpuTime(cb);
  }

  //  QList<int> QRhiNull::supportedSampleCounts() const
  QList<int> supportedSampleCounts() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQRhiNullCall43 cuteCall = reinterpret_cast<CuteQRhiNullCall43>(taken[43]);
      const QList<int> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiNull::supportedSampleCounts();
  }

  //  QList<QSize> QRhiNull::supportedShadingRates(int sampleCount) const
  QList<QSize> supportedShadingRates(int sampleCount) const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQRhiNullCall44 cuteCall = reinterpret_cast<CuteQRhiNullCall44>(taken[44]);
      const QList<QSize> * cuteGiven = cuteCall(this, sampleCount, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiNull::supportedShadingRates(sampleCount);
  }

  //  int QRhiNull::ubufAlignment() const
  int ubufAlignment() const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQRhiNullCall45 cuteCall = reinterpret_cast<CuteQRhiNullCall45>(taken[45]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::ubufAlignment();
  }

  //  bool QRhiNull::isYUpInFramebuffer() const
  bool isYUpInFramebuffer() const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQRhiNullCall46 cuteCall = reinterpret_cast<CuteQRhiNullCall46>(taken[46]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::isYUpInFramebuffer();
  }

  //  bool QRhiNull::isYUpInNDC() const
  bool isYUpInNDC() const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQRhiNullCall47 cuteCall = reinterpret_cast<CuteQRhiNullCall47>(taken[47]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::isYUpInNDC();
  }

  //  bool QRhiNull::isClipDepthZeroToOne() const
  bool isClipDepthZeroToOne() const override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQRhiNullCall48 cuteCall = reinterpret_cast<CuteQRhiNullCall48>(taken[48]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::isClipDepthZeroToOne();
  }

  //  QMatrix4x4 QRhiNull::clipSpaceCorrMatrix() const
  QMatrix4x4 clipSpaceCorrMatrix() const override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQRhiNullCall49 cuteCall = reinterpret_cast<CuteQRhiNullCall49>(taken[49]);
      const QMatrix4x4 * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiNull::clipSpaceCorrMatrix();
  }

  //  bool QRhiNull::isTextureFormatSupported(QRhiTexture::Format format,
  //      QRhiTexture::Flags flags) const
  bool isTextureFormatSupported(
      QRhiTexture::Format format,
      QRhiTexture::Flags flags) const override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQRhiNullCall50 cuteCall = reinterpret_cast<CuteQRhiNullCall50>(taken[50]);
      bool cuteGiven = cuteCall(this, static_cast<int>(format), static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::isTextureFormatSupported(format, flags);
  }

  //  bool QRhiNull::isFeatureSupported(QRhi::Feature feature) const
  bool isFeatureSupported(QRhi::Feature feature) const override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQRhiNullCall51 cuteCall = reinterpret_cast<CuteQRhiNullCall51>(taken[51]);
      bool cuteGiven = cuteCall(this, static_cast<int>(feature), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::isFeatureSupported(feature);
  }

  //  int QRhiNull::resourceLimit(QRhi::ResourceLimit limit) const
  int resourceLimit(QRhi::ResourceLimit limit) const override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQRhiNullCall52 cuteCall = reinterpret_cast<CuteQRhiNullCall52>(taken[52]);
      int cuteGiven = cuteCall(this, static_cast<int>(limit), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::resourceLimit(limit);
  }

  //  const QRhiNativeHandles *QRhiNull::nativeHandles()
  const QRhiNativeHandles *nativeHandles() override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQRhiNullCall53 cuteCall = reinterpret_cast<CuteQRhiNullCall53>(taken[53]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QRhiNativeHandles *>(cuteGiven);
    }
    return QRhiNull::nativeHandles();
  }

  //  QRhiDriverInfo QRhiNull::driverInfo() const
  QRhiDriverInfo driverInfo() const override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQRhiNullCall54 cuteCall = reinterpret_cast<CuteQRhiNullCall54>(taken[54]);
      const QRhiDriverInfo * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiNull::driverInfo();
  }

  //  QRhiStats QRhiNull::statistics()
  QRhiStats statistics() override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQRhiNullCall55 cuteCall = reinterpret_cast<CuteQRhiNullCall55>(taken[55]);
      const QRhiStats * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiNull::statistics();
  }

  //  bool QRhiNull::makeThreadLocalNativeContextCurrent()
  bool makeThreadLocalNativeContextCurrent() override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQRhiNullCall56 cuteCall = reinterpret_cast<CuteQRhiNullCall56>(taken[56]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::makeThreadLocalNativeContextCurrent();
  }

  //  void QRhiNull::setQueueSubmitParams(QRhiNativeHandles *params)
  void setQueueSubmitParams(QRhiNativeHandles *params) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQRhiNullCall57 cuteCall = reinterpret_cast<CuteQRhiNullCall57>(taken[57]);
      cuteCall(this, params, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setQueueSubmitParams(params);
  }

  //  void QRhiNull::releaseCachedResources()
  void releaseCachedResources() override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQRhiNullCall58 cuteCall = reinterpret_cast<CuteQRhiNullCall58>(taken[58]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::releaseCachedResources();
  }

  //  bool QRhiNull::isDeviceLost() const
  bool isDeviceLost() const override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQRhiNullCall59 cuteCall = reinterpret_cast<CuteQRhiNullCall59>(taken[59]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiNull::isDeviceLost();
  }

  //  QByteArray QRhiNull::pipelineCacheData()
  QByteArray pipelineCacheData() override {
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQRhiNullCall60 cuteCall = reinterpret_cast<CuteQRhiNullCall60>(taken[60]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiNull::pipelineCacheData();
  }

  //  void QRhiNull::setPipelineCacheData(const QByteArray &data)
  void setPipelineCacheData(const QByteArray &data) override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQRhiNullCall61 cuteCall = reinterpret_cast<CuteQRhiNullCall61>(taken[61]);
      cuteCall(this, &data, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiNull::setPipelineCacheData(data);
  }

  //  QRhi::AdapterList
  //      QRhiImplementation::enumerateAdaptersBeforeCreate(QRhiNativeHandl
  //      es *nativeHandles) const
  QRhi::AdapterList enumerateAdaptersBeforeCreate(
      QRhiNativeHandles *nativeHandles) const override {
    if (taken[62]) {
      int cuteHandled = 0;
      CuteQRhiNullCall62 cuteCall = reinterpret_cast<CuteQRhiNullCall62>(taken[62]);
      const QList<QRhiAdapter *> * cuteGiven = cuteCall(this, nativeHandles, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiImplementation::enumerateAdaptersBeforeCreate(nativeHandles);
  }
};

//  bool QRhiNull::create(QRhi::Flags flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QRhiNull6createE6QFlagsIN4QRhi4FlagEE(
    QRhiNull *self,
    int flags) {
  return self->create(QFlags<QRhi::Flag>::fromInt(flags));
}

//  void QRhiNull::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull7destroyEv(QRhiNull *self) {
  self->destroy();
}

//  QRhiGraphicsPipeline *QRhiNull::createGraphicsPipeline()
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_ZN8QRhiNull22createGraphicsPipelineEv(
    QRhiNull *self) {
  return self->createGraphicsPipeline();
}

//  QRhiComputePipeline *QRhiNull::createComputePipeline()
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_ZN8QRhiNull21createComputePipelineEv(
    QRhiNull *self) {
  return self->createComputePipeline();
}

//  QRhiShaderResourceBindings *QRhiNull::createShaderResourceBindings()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_ZN8QRhiNull28createShaderResourceBindingsEv(
    QRhiNull *self) {
  return self->createShaderResourceBindings();
}

//  QRhiBuffer *QRhiNull::createBuffer(QRhiBuffer::Type type,
//      QRhiBuffer::UsageFlags usage, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_ZN8QRhiNull12createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj(
    QRhiNull *self,
    QRhiBuffer::Type type,
    int usage,
    quint32 size) {
  return self->createBuffer(
      type,
      QFlags<QRhiBuffer::UsageFlag>::fromInt(usage),
      size);
}

//  QRhiRenderBuffer *QRhiNull::createRenderBuffer(QRhiRenderBuffer::Type
//      type, const QSize &pixelSize, int sampleCount,
//      QRhiRenderBuffer::Flags flags, QRhiTexture::Format backingFormatHint)
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_ZN8QRhiNull18createRenderBufferEN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE(
    QRhiNull *self,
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

//  QRhiTexture *QRhiNull::createTexture(QRhiTexture::Format format, const
//      QSize &pixelSize, int depth, int arraySize, int sampleCount,
//      QRhiTexture::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZN8QRhiNull13createTextureEN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS0_4FlagEE(
    QRhiNull *self,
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

//  QRhiSampler *QRhiNull::createSampler(QRhiSampler::Filter magFilter,
//      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
//      QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
//      QRhiSampler::AddressMode w)
extern "C" Q_DECL_EXPORT
QRhiSampler *ritual_ZN8QRhiNull13createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_(
    QRhiNull *self,
    QRhiSampler::Filter magFilter,
    QRhiSampler::Filter minFilter,
    QRhiSampler::Filter mipmapMode,
    QRhiSampler::AddressMode u,
    QRhiSampler::AddressMode v,
    QRhiSampler::AddressMode w) {
  return self->createSampler(magFilter, minFilter, mipmapMode, u, v, w);
}

//  QRhiTextureRenderTarget *QRhiNull::createTextureRenderTarget(const
//      QRhiTextureRenderTargetDescription &desc,
//      QRhiTextureRenderTarget::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_ZN8QRhiNull25createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE(
    QRhiNull *self,
    const QRhiTextureRenderTargetDescription *desc,
    int flags) {
  return self->createTextureRenderTarget(
      *desc,
      QFlags<QRhiTextureRenderTarget::Flag>::fromInt(flags));
}

//  QRhiShadingRateMap *QRhiNull::createShadingRateMap()
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_ZN8QRhiNull20createShadingRateMapEv(
    QRhiNull *self) {
  return self->createShadingRateMap();
}

//  QRhiSwapChain *QRhiNull::createSwapChain()
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_ZN8QRhiNull15createSwapChainEv(QRhiNull *self) {
  return self->createSwapChain();
}

//  QRhi::FrameOpResult QRhiNull::beginFrame(QRhiSwapChain *swapChain,
//      QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN8QRhiNull10beginFrameEP13QRhiSwapChain6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiNull *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->beginFrame(
      swapChain,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiNull::endFrame(QRhiSwapChain *swapChain,
//      QRhi::EndFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN8QRhiNull8endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiNull *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->endFrame(
      swapChain,
      QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiNull::endOffscreenFrame(QRhi::EndFrameFlags
//      flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN8QRhiNull17endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiNull *self,
    int flags) {
  return self->endOffscreenFrame(QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiNull::finish()
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN8QRhiNull6finishEv(QRhiNull *self) {
  return self->finish();
}

//  void QRhiNull::resourceUpdate(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull14resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->resourceUpdate(cb, resourceUpdates);
}

//  void QRhiNull::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget *rt,
//      const QColor &colorClearValue, const QRhiDepthStencilClearValue
//      &depthStencilClearValue, QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull9beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiNull *self,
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

//  void QRhiNull::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch
//      *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull7endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->endPass(cb, resourceUpdates);
}

//  void QRhiNull::setGraphicsPipeline(QRhiCommandBuffer *cb,
//      QRhiGraphicsPipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull19setGraphicsPipelineEP17QRhiCommandBufferP20QRhiGraphicsPipeline(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiGraphicsPipeline *ps) {
  self->setGraphicsPipeline(cb, ps);
}

//  void QRhiNull::setViewport(QRhiCommandBuffer *cb, const QRhiViewport
//      &viewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull11setViewportEP17QRhiCommandBufferRK12QRhiViewport(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QRhiViewport *viewport) {
  self->setViewport(cb, *viewport);
}

//  void QRhiNull::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
//      &scissor)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull10setScissorEP17QRhiCommandBufferRK11QRhiScissor(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QRhiScissor *scissor) {
  self->setScissor(cb, *scissor);
}

//  void QRhiNull::setBlendConstants(QRhiCommandBuffer *cb, const QColor &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull17setBlendConstantsEP17QRhiCommandBufferRK6QColor(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QColor *c) {
  self->setBlendConstants(cb, *c);
}

//  void QRhiNull::setStencilRef(QRhiCommandBuffer *cb, quint32 refValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull13setStencilRefEP17QRhiCommandBufferj(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    quint32 refValue) {
  self->setStencilRef(cb, refValue);
}

//  void QRhiNull::setShadingRate(QRhiCommandBuffer *cb, const QSize
//      &coarsePixelSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull14setShadingRateEP17QRhiCommandBufferRK5QSize(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QSize *coarsePixelSize) {
  self->setShadingRate(cb, *coarsePixelSize);
}

//  void QRhiNull::draw(QRhiCommandBuffer *cb, quint32 vertexCount, quint32
//      instanceCount, quint32 firstVertex, quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull4drawEP17QRhiCommandBufferjjjj(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    quint32 vertexCount,
    quint32 instanceCount,
    quint32 firstVertex,
    quint32 firstInstance) {
  self->draw(cb, vertexCount, instanceCount, firstVertex, firstInstance);
}

//  void QRhiNull::drawIndexed(QRhiCommandBuffer *cb, quint32 indexCount,
//      quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset,
//      quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull11drawIndexedEP17QRhiCommandBufferjjjij(
    QRhiNull *self,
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

//  void QRhiNull::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull12drawIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiNull *self,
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

//  void QRhiNull::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull19drawIndexedIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiNull *self,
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

//  void QRhiNull::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull14debugMarkBeginEP17QRhiCommandBufferRK10QByteArray(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QByteArray *name) {
  self->debugMarkBegin(cb, *name);
}

//  void QRhiNull::debugMarkEnd(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull12debugMarkEndEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  self->debugMarkEnd(cb);
}

//  void QRhiNull::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray &msg)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull12debugMarkMsgEP17QRhiCommandBufferRK10QByteArray(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QByteArray *msg) {
  self->debugMarkMsg(cb, *msg);
}

//  void QRhiNull::beginComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull16beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->beginComputePass(
      cb,
      resourceUpdates,
      QFlags<QRhiCommandBuffer::BeginPassFlag>::fromInt(flags));
}

//  void QRhiNull::endComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull14endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->endComputePass(cb, resourceUpdates);
}

//  void QRhiNull::setComputePipeline(QRhiCommandBuffer *cb,
//      QRhiComputePipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull18setComputePipelineEP17QRhiCommandBufferP19QRhiComputePipeline(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiComputePipeline *ps) {
  self->setComputePipeline(cb, ps);
}

//  void QRhiNull::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull8dispatchEP17QRhiCommandBufferiii(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    int x,
    int y,
    int z) {
  self->dispatch(cb, x, y, z);
}

//  const QRhiNativeHandles *QRhiNull::nativeHandles(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_ZN8QRhiNull13nativeHandlesEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  return self->nativeHandles(cb);
}

//  void QRhiNull::beginExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull13beginExternalEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  self->beginExternal(cb);
}

//  void QRhiNull::endExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull11endExternalEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  self->endExternal(cb);
}

//  double QRhiNull::lastCompletedGpuTime(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
double ritual_ZN8QRhiNull20lastCompletedGpuTimeEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  return self->lastCompletedGpuTime(cb);
}

//  QList<QSize> QRhiNull::supportedShadingRates(int sampleCount) const
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_ZNK8QRhiNull21supportedShadingRatesEi(
    const QRhiNull *self,
    int sampleCount) {
  return new QList<QSize>(self->supportedShadingRates(sampleCount));
}

//  int QRhiNull::ubufAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QRhiNull13ubufAlignmentEv(const QRhiNull *self) {
  return self->ubufAlignment();
}

//  bool QRhiNull::isYUpInFramebuffer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QRhiNull18isYUpInFramebufferEv(const QRhiNull *self) {
  return self->isYUpInFramebuffer();
}

//  bool QRhiNull::isYUpInNDC() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QRhiNull10isYUpInNDCEv(const QRhiNull *self) {
  return self->isYUpInNDC();
}

//  bool QRhiNull::isClipDepthZeroToOne() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QRhiNull20isClipDepthZeroToOneEv(const QRhiNull *self) {
  return self->isClipDepthZeroToOne();
}

//  QMatrix4x4 QRhiNull::clipSpaceCorrMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK8QRhiNull19clipSpaceCorrMatrixEv(
    const QRhiNull *self) {
  return new QMatrix4x4(self->clipSpaceCorrMatrix());
}

//  bool QRhiNull::isTextureFormatSupported(QRhiTexture::Format format,
//      QRhiTexture::Flags flags) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QRhiNull24isTextureFormatSupportedEN11QRhiTexture6FormatE6QFlagsINS0_4FlagEE(
    const QRhiNull *self,
    QRhiTexture::Format format,
    int flags) {
  return self->isTextureFormatSupported(
      format,
      QFlags<QRhiTexture::Flag>::fromInt(flags));
}

//  bool QRhiNull::isFeatureSupported(QRhi::Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QRhiNull18isFeatureSupportedEN4QRhi7FeatureE(
    const QRhiNull *self,
    QRhi::Feature feature) {
  return self->isFeatureSupported(feature);
}

//  int QRhiNull::resourceLimit(QRhi::ResourceLimit limit) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QRhiNull13resourceLimitEN4QRhi13ResourceLimitE(
    const QRhiNull *self,
    QRhi::ResourceLimit limit) {
  return self->resourceLimit(limit);
}

//  const QRhiNativeHandles *QRhiNull::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_ZN8QRhiNull13nativeHandlesEv(
    QRhiNull *self) {
  return self->nativeHandles();
}

//  QRhiDriverInfo QRhiNull::driverInfo() const
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_ZNK8QRhiNull10driverInfoEv(const QRhiNull *self) {
  return new QRhiDriverInfo(self->driverInfo());
}

//  QRhiStats QRhiNull::statistics()
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_ZN8QRhiNull10statisticsEv(QRhiNull *self) {
  return new QRhiStats(self->statistics());
}

//  bool QRhiNull::makeThreadLocalNativeContextCurrent()
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QRhiNull35makeThreadLocalNativeContextCurrentEv(
    QRhiNull *self) {
  return self->makeThreadLocalNativeContextCurrent();
}

//  void QRhiNull::setQueueSubmitParams(QRhiNativeHandles *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull20setQueueSubmitParamsEP17QRhiNativeHandles(
    QRhiNull *self,
    QRhiNativeHandles *params) {
  self->setQueueSubmitParams(params);
}

//  void QRhiNull::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull22releaseCachedResourcesEv(QRhiNull *self) {
  self->releaseCachedResources();
}

//  bool QRhiNull::isDeviceLost() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QRhiNull12isDeviceLostEv(const QRhiNull *self) {
  return self->isDeviceLost();
}

//  QByteArray QRhiNull::pipelineCacheData()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN8QRhiNull17pipelineCacheDataEv(QRhiNull *self) {
  return new QByteArray(self->pipelineCacheData());
}

//  void QRhiNull::setPipelineCacheData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull20setPipelineCacheDataERK10QByteArray(
    QRhiNull *self,
    const QByteArray *data) {
  self->setPipelineCacheData(*data);
}

//  void QRhiNull::simulateTextureUpload(const
//      QRhiResourceUpdateBatchPrivate::TextureOp &u)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull21simulateTextureUploadERKN30QRhiResourceUpdateBatchPrivate9TextureOpE(
    QRhiNull *self,
    const QRhiResourceUpdateBatchPrivate::TextureOp *u) {
  self->simulateTextureUpload(*u);
}

//  void QRhiNull::simulateTextureCopy(const
//      QRhiResourceUpdateBatchPrivate::TextureOp &u)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull19simulateTextureCopyERKN30QRhiResourceUpdateBatchPrivate9TextureOpE(
    QRhiNull *self,
    const QRhiResourceUpdateBatchPrivate::TextureOp *u) {
  self->simulateTextureCopy(*u);
}

//  void QRhiNull::simulateTextureGenMips(const
//      QRhiResourceUpdateBatchPrivate::TextureOp &u)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull22simulateTextureGenMipsERKN30QRhiResourceUpdateBatchPrivate9TextureOpE(
    QRhiNull *self,
    const QRhiResourceUpdateBatchPrivate::TextureOp *u) {
  self->simulateTextureGenMips(*u);
}

//  a Python function taken by a CuteQRhiNull, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiNull(QRhiNull *self, const char *key, void *call) {
  return static_cast<CuteQRhiNull *>(self)->take(key, call);
}

//  bool QRhiNull::create(QRhi::Flags flags)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN8QRhiNull6createE6QFlagsIN4QRhi4FlagEE(
    QRhiNull *self,
    int flags) {
  return self->QRhiNull::create(QFlags<QRhi::Flag>::fromInt(flags));
}

//  void QRhiNull::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull7destroyEv(QRhiNull *self) {
  self->QRhiNull::destroy();
}

//  QRhiShadingRateMap *QRhiNull::createShadingRateMap()
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_own_ZN8QRhiNull20createShadingRateMapEv(
    QRhiNull *self) {
  return self->QRhiNull::createShadingRateMap();
}

//  QRhi::FrameOpResult QRhiNull::beginFrame(QRhiSwapChain *swapChain,
//      QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN8QRhiNull10beginFrameEP13QRhiSwapChain6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiNull *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->QRhiNull::beginFrame(
      swapChain,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiNull::endFrame(QRhiSwapChain *swapChain,
//      QRhi::EndFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN8QRhiNull8endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiNull *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->QRhiNull::endFrame(
      swapChain,
      QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiNull::endOffscreenFrame(QRhi::EndFrameFlags
//      flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN8QRhiNull17endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiNull *self,
    int flags) {
  return self->QRhiNull::endOffscreenFrame(
      QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiNull::finish()
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN8QRhiNull6finishEv(QRhiNull *self) {
  return self->QRhiNull::finish();
}

//  void QRhiNull::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget *rt,
//      const QColor &colorClearValue, const QRhiDepthStencilClearValue
//      &depthStencilClearValue, QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull9beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt,
    const QColor *colorClearValue,
    const QRhiDepthStencilClearValue *depthStencilClearValue,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->QRhiNull::beginPass(
      cb,
      rt,
      *colorClearValue,
      *depthStencilClearValue,
      resourceUpdates,
      QFlags<QRhiCommandBuffer::BeginPassFlag>::fromInt(flags));
}

//  void QRhiNull::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch
//      *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull7endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->QRhiNull::endPass(cb, resourceUpdates);
}

//  void QRhiNull::setGraphicsPipeline(QRhiCommandBuffer *cb,
//      QRhiGraphicsPipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull19setGraphicsPipelineEP17QRhiCommandBufferP20QRhiGraphicsPipeline(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiGraphicsPipeline *ps) {
  self->QRhiNull::setGraphicsPipeline(cb, ps);
}

//  void QRhiNull::setViewport(QRhiCommandBuffer *cb, const QRhiViewport
//      &viewport)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull11setViewportEP17QRhiCommandBufferRK12QRhiViewport(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QRhiViewport *viewport) {
  self->QRhiNull::setViewport(cb, *viewport);
}

//  void QRhiNull::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
//      &scissor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull10setScissorEP17QRhiCommandBufferRK11QRhiScissor(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QRhiScissor *scissor) {
  self->QRhiNull::setScissor(cb, *scissor);
}

//  void QRhiNull::setBlendConstants(QRhiCommandBuffer *cb, const QColor &c)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull17setBlendConstantsEP17QRhiCommandBufferRK6QColor(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QColor *c) {
  self->QRhiNull::setBlendConstants(cb, *c);
}

//  void QRhiNull::setStencilRef(QRhiCommandBuffer *cb, quint32 refValue)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull13setStencilRefEP17QRhiCommandBufferj(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    quint32 refValue) {
  self->QRhiNull::setStencilRef(cb, refValue);
}

//  void QRhiNull::setShadingRate(QRhiCommandBuffer *cb, const QSize
//      &coarsePixelSize)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull14setShadingRateEP17QRhiCommandBufferRK5QSize(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QSize *coarsePixelSize) {
  self->QRhiNull::setShadingRate(cb, *coarsePixelSize);
}

//  void QRhiNull::draw(QRhiCommandBuffer *cb, quint32 vertexCount, quint32
//      instanceCount, quint32 firstVertex, quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull4drawEP17QRhiCommandBufferjjjj(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    quint32 vertexCount,
    quint32 instanceCount,
    quint32 firstVertex,
    quint32 firstInstance) {
  self->QRhiNull::draw(
      cb,
      vertexCount,
      instanceCount,
      firstVertex,
      firstInstance);
}

//  void QRhiNull::drawIndexed(QRhiCommandBuffer *cb, quint32 indexCount,
//      quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset,
//      quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull11drawIndexedEP17QRhiCommandBufferjjjij(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    quint32 indexCount,
    quint32 instanceCount,
    quint32 firstIndex,
    qint32 vertexOffset,
    quint32 firstInstance) {
  self->QRhiNull::drawIndexed(
      cb,
      indexCount,
      instanceCount,
      firstIndex,
      vertexOffset,
      firstInstance);
}

//  void QRhiNull::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull12drawIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer,
    quint32 indirectBufferOffset,
    quint32 drawCount,
    quint32 stride) {
  self->QRhiNull::drawIndirect(
      cb,
      indirectBuffer,
      indirectBufferOffset,
      drawCount,
      stride);
}

//  void QRhiNull::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull19drawIndexedIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer,
    quint32 indirectBufferOffset,
    quint32 drawCount,
    quint32 stride) {
  self->QRhiNull::drawIndexedIndirect(
      cb,
      indirectBuffer,
      indirectBufferOffset,
      drawCount,
      stride);
}

//  void QRhiNull::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull14debugMarkBeginEP17QRhiCommandBufferRK10QByteArray(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QByteArray *name) {
  self->QRhiNull::debugMarkBegin(cb, *name);
}

//  void QRhiNull::debugMarkEnd(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull12debugMarkEndEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  self->QRhiNull::debugMarkEnd(cb);
}

//  void QRhiNull::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray &msg)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull12debugMarkMsgEP17QRhiCommandBufferRK10QByteArray(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    const QByteArray *msg) {
  self->QRhiNull::debugMarkMsg(cb, *msg);
}

//  void QRhiNull::beginComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull16beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->QRhiNull::beginComputePass(
      cb,
      resourceUpdates,
      QFlags<QRhiCommandBuffer::BeginPassFlag>::fromInt(flags));
}

//  void QRhiNull::endComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull14endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->QRhiNull::endComputePass(cb, resourceUpdates);
}

//  void QRhiNull::setComputePipeline(QRhiCommandBuffer *cb,
//      QRhiComputePipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull18setComputePipelineEP17QRhiCommandBufferP19QRhiComputePipeline(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiComputePipeline *ps) {
  self->QRhiNull::setComputePipeline(cb, ps);
}

//  void QRhiNull::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull8dispatchEP17QRhiCommandBufferiii(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    int x,
    int y,
    int z) {
  self->QRhiNull::dispatch(cb, x, y, z);
}

//  const QRhiNativeHandles *QRhiNull::nativeHandles(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_own_ZN8QRhiNull13nativeHandlesEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  return self->QRhiNull::nativeHandles(cb);
}

//  void QRhiNull::beginExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull13beginExternalEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  self->QRhiNull::beginExternal(cb);
}

//  void QRhiNull::endExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull11endExternalEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  self->QRhiNull::endExternal(cb);
}

//  double QRhiNull::lastCompletedGpuTime(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
double ritual_own_ZN8QRhiNull20lastCompletedGpuTimeEP17QRhiCommandBuffer(
    QRhiNull *self,
    QRhiCommandBuffer *cb) {
  return self->QRhiNull::lastCompletedGpuTime(cb);
}

//  int QRhiNull::ubufAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK8QRhiNull13ubufAlignmentEv(const QRhiNull *self) {
  return self->QRhiNull::ubufAlignment();
}

//  bool QRhiNull::isYUpInFramebuffer() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QRhiNull18isYUpInFramebufferEv(const QRhiNull *self) {
  return self->QRhiNull::isYUpInFramebuffer();
}

//  bool QRhiNull::isYUpInNDC() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QRhiNull10isYUpInNDCEv(const QRhiNull *self) {
  return self->QRhiNull::isYUpInNDC();
}

//  bool QRhiNull::isClipDepthZeroToOne() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QRhiNull20isClipDepthZeroToOneEv(const QRhiNull *self) {
  return self->QRhiNull::isClipDepthZeroToOne();
}

//  QMatrix4x4 QRhiNull::clipSpaceCorrMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_own_ZNK8QRhiNull19clipSpaceCorrMatrixEv(
    const QRhiNull *self) {
  return new QMatrix4x4(self->QRhiNull::clipSpaceCorrMatrix());
}

//  bool QRhiNull::isTextureFormatSupported(QRhiTexture::Format format,
//      QRhiTexture::Flags flags) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QRhiNull24isTextureFormatSupportedEN11QRhiTexture6FormatE6QFlagsINS0_4FlagEE(
    const QRhiNull *self,
    QRhiTexture::Format format,
    int flags) {
  return self->QRhiNull::isTextureFormatSupported(
      format,
      QFlags<QRhiTexture::Flag>::fromInt(flags));
}

//  bool QRhiNull::isFeatureSupported(QRhi::Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QRhiNull18isFeatureSupportedEN4QRhi7FeatureE(
    const QRhiNull *self,
    QRhi::Feature feature) {
  return self->QRhiNull::isFeatureSupported(feature);
}

//  int QRhiNull::resourceLimit(QRhi::ResourceLimit limit) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK8QRhiNull13resourceLimitEN4QRhi13ResourceLimitE(
    const QRhiNull *self,
    QRhi::ResourceLimit limit) {
  return self->QRhiNull::resourceLimit(limit);
}

//  const QRhiNativeHandles *QRhiNull::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_own_ZN8QRhiNull13nativeHandlesEv(
    QRhiNull *self) {
  return self->QRhiNull::nativeHandles();
}

//  QRhiDriverInfo QRhiNull::driverInfo() const
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_own_ZNK8QRhiNull10driverInfoEv(const QRhiNull *self) {
  return new QRhiDriverInfo(self->QRhiNull::driverInfo());
}

//  QRhiStats QRhiNull::statistics()
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_own_ZN8QRhiNull10statisticsEv(QRhiNull *self) {
  return new QRhiStats(self->QRhiNull::statistics());
}

//  bool QRhiNull::makeThreadLocalNativeContextCurrent()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN8QRhiNull35makeThreadLocalNativeContextCurrentEv(
    QRhiNull *self) {
  return self->QRhiNull::makeThreadLocalNativeContextCurrent();
}

//  void QRhiNull::setQueueSubmitParams(QRhiNativeHandles *params)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull20setQueueSubmitParamsEP17QRhiNativeHandles(
    QRhiNull *self,
    QRhiNativeHandles *params) {
  self->QRhiNull::setQueueSubmitParams(params);
}

//  void QRhiNull::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull22releaseCachedResourcesEv(QRhiNull *self) {
  self->QRhiNull::releaseCachedResources();
}

//  bool QRhiNull::isDeviceLost() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QRhiNull12isDeviceLostEv(const QRhiNull *self) {
  return self->QRhiNull::isDeviceLost();
}

//  QByteArray QRhiNull::pipelineCacheData()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZN8QRhiNull17pipelineCacheDataEv(QRhiNull *self) {
  return new QByteArray(self->QRhiNull::pipelineCacheData());
}

//  void QRhiNull::setPipelineCacheData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull20setPipelineCacheDataERK10QByteArray(
    QRhiNull *self,
    const QByteArray *data) {
  self->QRhiNull::setPipelineCacheData(*data);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/rhi/qrhi_platform.h>

//  reads the data member QRhiNullNativeHandles QRhiNull::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
QRhiNullNativeHandles *ritual_get_8QRhiNull19nativeHandlesStruct(
    QRhiNull *self) {
  return &self->nativeHandlesStruct;
}

//  writes the data member QRhiNullNativeHandles
//      QRhiNull::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
void ritual_set_8QRhiNull19nativeHandlesStruct(
    QRhiNull *self,
    const QRhiNullNativeHandles *value) {
  self->nativeHandlesStruct = *value;
}

//  reads the data member QRhiSwapChain * QRhiNull::currentSwapChain
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_get_8QRhiNull16currentSwapChain(QRhiNull *self) {
  return self->currentSwapChain;
}

//  writes the data member QRhiSwapChain * QRhiNull::currentSwapChain
extern "C" Q_DECL_EXPORT
void ritual_set_8QRhiNull16currentSwapChain(
    QRhiNull *self,
    QRhiSwapChain *value) {
  self->currentSwapChain = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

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

//  from src/gui/rhi/qrhi.cpp, line 8601, as _ZN18QRhiImplementationD2Ev
inline QRhiImplementation::~QRhiImplementation()
{
    qDeleteAll(resUpdPool);

    // Be nice and show something about leaked stuff. Though we may not get
    // this far with some backends where the allocator or the api may check
    // and freak out for unfreed graphics objects in the derived dtor already.
#ifndef QT_NO_DEBUG
    // debug builds: just do it always
    static bool leakCheck = true;
#else
    // release builds: opt-in
    static bool leakCheck = qEnvironmentVariableIntValue("QT_RHI_LEAK_CHECK");
#endif
    if (!resources.isEmpty()) {
        if (leakCheck) {
            qWarning("QRhi %p going down with %d unreleased resources that own native graphics objects. This is not nice.",
                     q, int(resources.size()));
        }
        for (auto it = resources.cbegin(), end = resources.cend(); it != end; ++it) {
            QRhiResource *res = it.key();
            const bool ownsNativeResources = it.value();
            if (leakCheck && ownsNativeResources)
                qWarning("  %s resource %p (%s)", resourceTypeStr(res), res, res->m_objectName.constData());

            // Null out the resource's rhi pointer. This is why it makes sense to do null
            // checks in the destroy() implementations of the various resource types. It
            // allows to survive in bad applications that somehow manage to destroy a
            // resource of a QRhi after the QRhi itself.
            res->m_rhi = nullptr;
        }
    }
}

//  from src/gui/rhi/qrhi.cpp, line 35, as _Z12QRHI_LOG_RUBv
inline const QLoggingCategory &QRHI_LOG_RUB()
{
    static const QLoggingCategory category("qt.rhi.rub");
    return category;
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

//  from src/gui/rhi/qrhinull.cpp, line 631, as _ZN11QNullBufferD1Ev
inline QNullBuffer::~QNullBuffer()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 636, as _ZN11QNullBuffer7destroyEv
inline void QNullBuffer::destroy()
{
    delete[] data;
    data = nullptr;

    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 646, as _ZN11QNullBuffer6createEv
inline bool QNullBuffer::create()
{
    if (data)
        destroy();

    data = new char[m_size];
    memset(data, 0, m_size);

    QRHI_RES_RHI(QRhiNull);
    rhiD->registerResource(this);

    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 660, as _ZN11QNullBuffer43beginFullDynamicBufferUpdateForCurrentFrameEv
inline char *QNullBuffer::beginFullDynamicBufferUpdateForCurrentFrame()
{
    Q_ASSERT(m_type == Dynamic);
    return data;
}

//  from src/gui/rhi/qrhinull.cpp, line 792, as _ZN12QNullSamplerD1Ev
inline QNullSampler::~QNullSampler()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 797, as _ZN12QNullSampler7destroyEv
inline void QNullSampler::destroy()
{
    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 804, as _ZN12QNullSampler6createEv
inline bool QNullSampler::create()
{
    QRHI_RES_RHI(QRhiNull);
    rhiD->registerResource(this);
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 712, as _ZN12QNullTextureD1Ev
inline QNullTexture::~QNullTexture()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 717, as _ZN12QNullTexture7destroyEv
inline void QNullTexture::destroy()
{
    valid = false;

    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 726, as _ZN12QNullTexture6createEv
inline bool QNullTexture::create()
{
    if (valid)
        destroy();

    valid = true;

    QRHI_RES_RHI(QRhiNull);
    const bool isCube = m_flags.testFlag(CubeMap);
    const bool is3D = m_flags.testFlag(ThreeDimensional);
    const bool isArray = m_flags.testFlag(TextureArray);
    const bool hasMipMaps = m_flags.testFlag(MipMapped);
    const bool is1D = m_flags.testFlags(OneDimensional);
    QSize size = is1D ? QSize(qMax(1, m_pixelSize.width()), 1)
                      : (m_pixelSize.isEmpty() ? QSize(1, 1) : m_pixelSize);
    const int mipLevelCount = hasMipMaps ? rhiD->q->mipLevelsForSize(size) : 1;
    const int layerCount = is3D ? qMax(1, m_depth)
                                : (isCube ? 6
                                          : (isArray ? qMax(0, m_arraySize)
                                                     : 1));

    if (!rhiD->textureFormatInfo(m_format, size, nullptr, nullptr, nullptr)) {
        valid = false;
        return false;
    }

    if (m_format == RGBA8) {
        image.resize(layerCount);
        for (int layer = 0; layer < layerCount; ++layer) {
            for (int level = 0; level < mipLevelCount; ++level) {
                image[layer][level] = QImage(rhiD->q->sizeForMipLevel(level, size),
                                             QImage::Format_RGBA8888_Premultiplied);
                image[layer][level].fill(Qt::yellow);
            }
        }
    }

    generation += 1;

    rhiD->registerResource(this);

    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 770, as _ZN12QNullTexture10createFromEN11QRhiTexture13NativeTextureE
inline bool QNullTexture::createFrom(QRhiTexture::NativeTexture src)
{
    Q_UNUSED(src);
    if (valid)
        destroy();

    valid = true;

    generation += 1;

    QRHI_RES_RHI(QRhiNull);
    rhiD->registerResource(this);

    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 1049, as _ZN14QNullSwapChainD1Ev
inline QNullSwapChain::~QNullSwapChain()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 1054, as _ZN14QNullSwapChain7destroyEv
inline void QNullSwapChain::destroy()
{
    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 1061, as _ZN14QNullSwapChain25currentFrameCommandBufferEv
inline QRhiCommandBuffer *QNullSwapChain::currentFrameCommandBuffer()
{
    return &cb;
}

//  from src/gui/rhi/qrhinull.cpp, line 1066, as _ZN14QNullSwapChain24currentFrameRenderTargetEv
inline QRhiRenderTarget *QNullSwapChain::currentFrameRenderTarget()
{
    return &rt;
}

//  from src/gui/rhi/qrhinull.cpp, line 1071, as _ZN14QNullSwapChain16surfacePixelSizeEv
inline QSize QNullSwapChain::surfacePixelSize()
{
    return QSize(1280, 720);
}

//  from src/gui/rhi/qrhinull.cpp, line 1076, as _ZN14QNullSwapChain17isFormatSupportedEN13QRhiSwapChain6FormatE
inline bool QNullSwapChain::isFormatSupported(Format f)
{
    return f == SDR;
}

//  from src/gui/rhi/qrhinull.cpp, line 1081, as _ZN14QNullSwapChain33newCompatibleRenderPassDescriptorEv
inline QRhiRenderPassDescriptor *QNullSwapChain::newCompatibleRenderPassDescriptor()
{
    QNullRenderPassDescriptor *rpD = new QNullRenderPassDescriptor(m_rhi);
    QRHI_RES_RHI(QRhiNull);
    rhiD->registerResource(rpD, false);
    return rpD;
}

//  from src/gui/rhi/qrhinull.cpp, line 1089, as _ZN14QNullSwapChain14createOrResizeEv
inline bool QNullSwapChain::createOrResize()
{
    const bool needsRegistration = !window || window != m_window;
    if (window && window != m_window)
        destroy();

    window = m_window;
    m_currentPixelSize = surfacePixelSize();
    rt.setRenderPassDescriptor(m_renderPassDesc); // for the public getter in QRhiRenderTarget
    rt.d.rp = QRHI_RES(QNullRenderPassDescriptor, m_renderPassDesc);
    rt.d.pixelSize = m_currentPixelSize;
    frameCount = 0;

    if (needsRegistration) {
        QRHI_RES_RHI(QRhiNull);
        rhiD->registerResource(this);
    }

    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 673, as _ZN17QNullRenderBufferD1Ev
inline QNullRenderBuffer::~QNullRenderBuffer()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 678, as _ZN17QNullRenderBuffer7destroyEv
inline void QNullRenderBuffer::destroy()
{
    valid = false;

    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 687, as _ZN17QNullRenderBuffer6createEv
inline bool QNullRenderBuffer::create()
{
    if (valid)
        destroy();

    valid = true;
    generation += 1;

    QRHI_RES_RHI(QRhiNull);
    rhiD->registerResource(this);

    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 701, as _ZNK17QNullRenderBuffer13backingFormatEv
inline QRhiTexture::Format QNullRenderBuffer::backingFormat() const
{
    return m_type == Color ? QRhiTexture::RGBA8 : QRhiTexture::UnknownFormat;
}

//  from src/gui/rhi/qrhinull.cpp, line 1008, as _ZN20QNullComputePipelineD1Ev
inline QNullComputePipeline::~QNullComputePipeline()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 1013, as _ZN20QNullComputePipeline7destroyEv
inline void QNullComputePipeline::destroy()
{
    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 1020, as _ZN20QNullComputePipeline6createEv
inline bool QNullComputePipeline::create()
{
    QRHI_RES_RHI(QRhiNull);
    rhiD->registerResource(this);
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 981, as _ZN21QNullGraphicsPipelineD1Ev
inline QNullGraphicsPipeline::~QNullGraphicsPipeline()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 986, as _ZN21QNullGraphicsPipeline7destroyEv
inline void QNullGraphicsPipeline::destroy()
{
    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 993, as _ZN21QNullGraphicsPipeline6createEv
inline bool QNullGraphicsPipeline::create()
{
    QRHI_RES_RHI(QRhiNull);
    if (!rhiD->sanityCheckGraphicsPipeline(this))
        return false;

    rhiD->registerResource(this);
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 885, as _ZN24QNullTextureRenderTargetD1Ev
inline QNullTextureRenderTarget::~QNullTextureRenderTarget()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 890, as _ZN24QNullTextureRenderTarget7destroyEv
inline void QNullTextureRenderTarget::destroy()
{
    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 924, as _ZNK24QNullTextureRenderTarget9pixelSizeEv
inline QSize QNullTextureRenderTarget::pixelSize() const
{
    if (!QRhiRenderTargetAttachmentTracker::isUpToDate<QNullTexture, QNullRenderBuffer>(m_desc, d.currentResIdList))
        const_cast<QNullTextureRenderTarget *>(this)->create();

    return d.pixelSize;
}

//  from src/gui/rhi/qrhinull.cpp, line 932, as _ZNK24QNullTextureRenderTarget16devicePixelRatioEv
inline float QNullTextureRenderTarget::devicePixelRatio() const
{
    return d.dpr;
}

//  from src/gui/rhi/qrhinull.cpp, line 937, as _ZNK24QNullTextureRenderTarget11sampleCountEv
inline int QNullTextureRenderTarget::sampleCount() const
{
    return 1;
}

//  from src/gui/rhi/qrhinull.cpp, line 897, as _ZN24QNullTextureRenderTarget33newCompatibleRenderPassDescriptorEv
inline QRhiRenderPassDescriptor *QNullTextureRenderTarget::newCompatibleRenderPassDescriptor()
{
    QNullRenderPassDescriptor *rpD = new QNullRenderPassDescriptor(m_rhi);
    QRHI_RES_RHI(QRhiNull);
    rhiD->registerResource(rpD, false);
    return rpD;
}

//  from src/gui/rhi/qrhinull.cpp, line 905, as _ZN24QNullTextureRenderTarget6createEv
inline bool QNullTextureRenderTarget::create()
{
    QRHI_RES_RHI(QRhiNull);
    d.rp = QRHI_RES(QNullRenderPassDescriptor, m_renderPassDesc);
    if (m_desc.cbeginColorAttachments() != m_desc.cendColorAttachments()) {
        const QRhiColorAttachment *colorAtt = m_desc.cbeginColorAttachments();
        QRhiTexture *tex = colorAtt->texture();
        QRhiRenderBuffer *rb = colorAtt->renderBuffer();
        d.pixelSize = tex ? rhiD->q->sizeForMipLevel(colorAtt->level(), tex->pixelSize()) : rb->pixelSize();
    } else if (m_desc.depthStencilBuffer()) {
        d.pixelSize = m_desc.depthStencilBuffer()->pixelSize();
    } else if (m_desc.depthTexture()) {
        d.pixelSize = m_desc.depthTexture()->pixelSize();
    }
    QRhiRenderTargetAttachmentTracker::updateResIdList<QNullTexture, QNullRenderBuffer>(m_desc, &d.currentResIdList);
    rhiD->registerResource(this);
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 947, as _ZN27QNullShaderResourceBindingsD1Ev
inline QNullShaderResourceBindings::~QNullShaderResourceBindings()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 952, as _ZN27QNullShaderResourceBindings7destroyEv
inline void QNullShaderResourceBindings::destroy()
{
    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 959, as _ZN27QNullShaderResourceBindings6createEv
inline bool QNullShaderResourceBindings::create()
{
    QRHI_RES_RHI(QRhiNull);
    if (!rhiD->sanityCheckShaderResourceBindings(this))
        return false;

    rhiD->updateLayoutDesc(this);

    rhiD->registerResource(this, false);
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 971, as _ZN27QNullShaderResourceBindings15updateResourcesE6QFlagsIN26QRhiShaderResourceBindings10UpdateFlagEE
inline void QNullShaderResourceBindings::updateResources(UpdateFlags flags)
{
    Q_UNUSED(flags);
}

//  from src/gui/rhi/qrhi.cpp, line 5819, as _ZN18QRhiImplementation16updateLayoutDescEP26QRhiShaderResourceBindings
inline void QRhiImplementation::updateLayoutDesc(QRhiShaderResourceBindings *srb)
{
    srb->m_layoutDescHash = 0;
    srb->m_layoutDesc.clear();
    auto layoutDescAppender = std::back_inserter(srb->m_layoutDesc);
    for (const QRhiShaderResourceBinding &b : std::as_const(srb->m_bindings)) {
        const QRhiShaderResourceBinding::Data *d = &b.d;
        srb->m_layoutDescHash ^= uint(d->binding) ^ uint(d->stage) ^ uint(d->type)
            ^ uint(d->arraySize());
        layoutDescAppender = d->serialize(layoutDescAppender);
    }
}

//  from src/gui/rhi/qrhi.cpp, line 8906, as _ZN18QRhiImplementation27sanityCheckGraphicsPipelineEP20QRhiGraphicsPipeline
inline bool QRhiImplementation::sanityCheckGraphicsPipeline(QRhiGraphicsPipeline *ps)
{
    if (ps->cbeginShaderStages() == ps->cendShaderStages()) {
        qWarning("Cannot build a graphics pipeline without any stages");
        return false;
    }

    bool hasVertexStage = false;
    for (auto it = ps->cbeginShaderStages(), itEnd = ps->cendShaderStages(); it != itEnd; ++it) {
        if (!it->shader().isValid()) {
            qWarning("Empty shader passed to graphics pipeline");
            return false;
        }
        if (it->type() == QRhiShaderStage::Vertex)
            hasVertexStage = true;
    }
    if (!hasVertexStage) {
        qWarning("Cannot build a graphics pipeline without a vertex stage");
        return false;
    }

    if (!ps->renderPassDescriptor()) {
        qWarning("Cannot build a graphics pipeline without a QRhiRenderPassDescriptor");
        return false;
    }

    if (!ps->shaderResourceBindings()) {
        qWarning("Cannot build a graphics pipeline without QRhiShaderResourceBindings");
        return false;
    }

    return true;
}

//  from src/gui/rhi/qrhi.cpp, line 8940, as _ZN18QRhiImplementation33sanityCheckShaderResourceBindingsEP26QRhiShaderResourceBindings
inline bool QRhiImplementation::sanityCheckShaderResourceBindings(QRhiShaderResourceBindings *srb)
{
#ifndef QT_NO_DEBUG
    bool bindingsOk = true;
    const int CHECKED_BINDINGS_COUNT = 64;
    bool bindingSeen[CHECKED_BINDINGS_COUNT] = {};
    for (auto it = srb->cbeginBindings(), end = srb->cendBindings(); it != end; ++it) {
        const int binding = shaderResourceBindingData(*it)->binding;
        if (binding >= CHECKED_BINDINGS_COUNT)
            continue;
        if (binding < 0) {
            qWarning("Invalid binding number %d", binding);
            bindingsOk = false;
            continue;
        }
        switch (shaderResourceBindingData(*it)->type) {
        case QRhiShaderResourceBinding::UniformBuffer:
            if (!bindingSeen[binding]) {
                bindingSeen[binding] = true;
            } else {
                qWarning("Uniform buffer duplicates an existing binding number %d", binding);
                bindingsOk = false;
            }
            break;
        case QRhiShaderResourceBinding::SampledTexture:
            if (!bindingSeen[binding]) {
                bindingSeen[binding] = true;
            } else {
                qWarning("Combined image sampler duplicates an existing binding number %d", binding);
                bindingsOk = false;
            }
            break;
        case QRhiShaderResourceBinding::Texture:
            if (!bindingSeen[binding]) {
                bindingSeen[binding] = true;
            } else {
                qWarning("Texture duplicates an existing binding number %d", binding);
                bindingsOk = false;
            }
            break;
        case QRhiShaderResourceBinding::Sampler:
            if (!bindingSeen[binding]) {
                bindingSeen[binding] = true;
            } else {
                qWarning("Sampler duplicates an existing binding number %d", binding);
                bindingsOk = false;
            }
            break;
        case QRhiShaderResourceBinding::ImageLoad:
        case QRhiShaderResourceBinding::ImageStore:
        case QRhiShaderResourceBinding::ImageLoadStore:
            if (!bindingSeen[binding]) {
                bindingSeen[binding] = true;
            } else {
                qWarning("Image duplicates an existing binding number %d", binding);
                bindingsOk = false;
            }
            break;
        case QRhiShaderResourceBinding::BufferLoad:
        case QRhiShaderResourceBinding::BufferStore:
        case QRhiShaderResourceBinding::BufferLoadStore:
            if (!bindingSeen[binding]) {
                bindingSeen[binding] = true;
            } else {
                qWarning("Buffer duplicates an existing binding number %d", binding);
                bindingsOk = false;
            }
            break;
        default:
            qWarning("Unknown binding type %d", int(shaderResourceBindingData(*it)->type));
            bindingsOk = false;
            break;
        }
    }

    if (!bindingsOk) {
        qWarning() << *srb;
        return false;
    }
#else
    Q_UNUSED(srb);
#endif
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 811, as _ZN25QNullRenderPassDescriptorC1EP18QRhiImplementation
inline QNullRenderPassDescriptor::QNullRenderPassDescriptor(QRhiImplementation *rhi)
    : QRhiRenderPassDescriptor(rhi)
{
}

//  from src/gui/rhi/qrhinull.cpp, line 858, as _ZN26QNullSwapChainRenderTarget7destroyEv
inline void QNullSwapChainRenderTarget::destroy()
{
}

//  from src/gui/rhi/qrhinull.cpp, line 872, as _ZNK26QNullSwapChainRenderTarget11sampleCountEv
inline int QNullSwapChainRenderTarget::sampleCount() const
{
    return 1;
}

//  from src/gui/rhi/qrhinull.cpp, line 867, as _ZNK26QNullSwapChainRenderTarget16devicePixelRatioEv
inline float QNullSwapChainRenderTarget::devicePixelRatio() const
{
    return d.dpr;
}

//  from src/gui/rhi/qrhinull.cpp, line 862, as _ZNK26QNullSwapChainRenderTarget9pixelSizeEv
inline QSize QNullSwapChainRenderTarget::pixelSize() const
{
    return d.pixelSize;
}

//  from src/gui/rhi/qrhinull.cpp, line 816, as _ZN25QNullRenderPassDescriptorD1Ev
inline QNullRenderPassDescriptor::~QNullRenderPassDescriptor()
{
    destroy();
}

//  from src/gui/rhi/qrhinull.cpp, line 821, as _ZN25QNullRenderPassDescriptor7destroyEv
inline void QNullRenderPassDescriptor::destroy()
{
    QRHI_RES_RHI(QRhiNull);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhinull.cpp, line 828, as _ZNK25QNullRenderPassDescriptor12isCompatibleEPK24QRhiRenderPassDescriptor
inline bool QNullRenderPassDescriptor::isCompatible(const QRhiRenderPassDescriptor *other) const
{
    Q_UNUSED(other);
    return true;
}

//  from src/gui/rhi/qrhinull.cpp, line 834, as _ZNK25QNullRenderPassDescriptor33newCompatibleRenderPassDescriptorEv
inline QRhiRenderPassDescriptor *QNullRenderPassDescriptor::newCompatibleRenderPassDescriptor() const
{
    QNullRenderPassDescriptor *rpD = new QNullRenderPassDescriptor(m_rhi);
    QRHI_RES_RHI(QRhiNull);
    rhiD->registerResource(rpD, false);
    return rpD;
}

//  from src/gui/rhi/qrhinull.cpp, line 842, as _ZNK25QNullRenderPassDescriptor16serializedFormatEv
inline QVector<quint32> QNullRenderPassDescriptor::serializedFormat() const
{
    return {};
}

//  from src/gui/rhi/qrhinull.cpp, line 45, as _ZN8QRhiNullC1EP18QRhiNullInitParams
inline QRhiNull::QRhiNull(QRhiNullInitParams *params)
    : offscreenCommandBuffer(this)
{
    Q_UNUSED(params);
}

//  -----------------------------------------------------------------------

//  QRhiNull::QRhiNull(QRhiNullInitParams *params)
extern "C" Q_DECL_EXPORT
QRhiNull *ritual_ZN8QRhiNullC1EP18QRhiNullInitParams(
    QRhiNullInitParams *params) {
  return new CuteQRhiNull(params);
}

//  QList<int> QRhiNull::supportedSampleCounts() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK8QRhiNull21supportedSampleCountsEv(
    const QRhiNull *self) {
  return new QList<int>(self->supportedSampleCounts());
}

//  QRhiGraphicsPipeline *QRhiNull::createGraphicsPipeline()
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_own_ZN8QRhiNull22createGraphicsPipelineEv(
    QRhiNull *self) {
  return self->QRhiNull::createGraphicsPipeline();
}

//  QRhiComputePipeline *QRhiNull::createComputePipeline()
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_own_ZN8QRhiNull21createComputePipelineEv(
    QRhiNull *self) {
  return self->QRhiNull::createComputePipeline();
}

//  QRhiShaderResourceBindings *QRhiNull::createShaderResourceBindings()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_own_ZN8QRhiNull28createShaderResourceBindingsEv(
    QRhiNull *self) {
  return self->QRhiNull::createShaderResourceBindings();
}

//  QRhiBuffer *QRhiNull::createBuffer(QRhiBuffer::Type type,
//      QRhiBuffer::UsageFlags usage, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_own_ZN8QRhiNull12createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj(
    QRhiNull *self,
    QRhiBuffer::Type type,
    int usage,
    quint32 size) {
  return self->QRhiNull::createBuffer(
      type,
      QFlags<QRhiBuffer::UsageFlag>::fromInt(usage),
      size);
}

//  QRhiRenderBuffer *QRhiNull::createRenderBuffer(QRhiRenderBuffer::Type
//      type, const QSize &pixelSize, int sampleCount,
//      QRhiRenderBuffer::Flags flags, QRhiTexture::Format backingFormatHint)
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_own_ZN8QRhiNull18createRenderBufferEN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE(
    QRhiNull *self,
    QRhiRenderBuffer::Type type,
    const QSize *pixelSize,
    int sampleCount,
    int flags,
    QRhiTexture::Format backingFormatHint) {
  return self->QRhiNull::createRenderBuffer(
      type,
      *pixelSize,
      sampleCount,
      QFlags<QRhiRenderBuffer::Flag>::fromInt(flags),
      backingFormatHint);
}

//  QRhiTexture *QRhiNull::createTexture(QRhiTexture::Format format, const
//      QSize &pixelSize, int depth, int arraySize, int sampleCount,
//      QRhiTexture::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_own_ZN8QRhiNull13createTextureEN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS0_4FlagEE(
    QRhiNull *self,
    QRhiTexture::Format format,
    const QSize *pixelSize,
    int depth,
    int arraySize,
    int sampleCount,
    int flags) {
  return self->QRhiNull::createTexture(
      format,
      *pixelSize,
      depth,
      arraySize,
      sampleCount,
      QFlags<QRhiTexture::Flag>::fromInt(flags));
}

//  QRhiSampler *QRhiNull::createSampler(QRhiSampler::Filter magFilter,
//      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
//      QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
//      QRhiSampler::AddressMode w)
extern "C" Q_DECL_EXPORT
QRhiSampler *ritual_own_ZN8QRhiNull13createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_(
    QRhiNull *self,
    QRhiSampler::Filter magFilter,
    QRhiSampler::Filter minFilter,
    QRhiSampler::Filter mipmapMode,
    QRhiSampler::AddressMode u,
    QRhiSampler::AddressMode v,
    QRhiSampler::AddressMode w) {
  return self->QRhiNull::createSampler(
      magFilter,
      minFilter,
      mipmapMode,
      u,
      v,
      w);
}

//  QRhiTextureRenderTarget *QRhiNull::createTextureRenderTarget(const
//      QRhiTextureRenderTargetDescription &desc,
//      QRhiTextureRenderTarget::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_own_ZN8QRhiNull25createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE(
    QRhiNull *self,
    const QRhiTextureRenderTargetDescription *desc,
    int flags) {
  return self->QRhiNull::createTextureRenderTarget(
      *desc,
      QFlags<QRhiTextureRenderTarget::Flag>::fromInt(flags));
}

//  QRhiSwapChain *QRhiNull::createSwapChain()
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_own_ZN8QRhiNull15createSwapChainEv(QRhiNull *self) {
  return self->QRhiNull::createSwapChain();
}

//  void QRhiNull::resourceUpdate(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull14resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->QRhiNull::resourceUpdate(cb, resourceUpdates);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

//  void QRhiNull::setShaderResources(QRhiCommandBuffer *cb,
//      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
//      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull18setShaderResourcesEP17QRhiCommandBufferP26QRhiShaderResourceBindingsiPKSt4pairIijE(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiShaderResourceBindings *srb,
    int dynamicOffsetCount,
    const QRhiCommandBuffer::DynamicOffset *dynamicOffsets) {
  self->QRhiNull::setShaderResources(
      cb,
      srb,
      dynamicOffsetCount,
      dynamicOffsets);
}

//  void QRhiNull::setVertexInput(QRhiCommandBuffer *cb, int startBinding,
//      int bindingCount, const QRhiCommandBuffer::VertexInput *bindings,
//      QRhiBuffer *indexBuf, quint32 indexOffset,
//      QRhiCommandBuffer::IndexFormat indexFormat)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QRhiNull14setVertexInputEP17QRhiCommandBufferiiPKSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    int startBinding,
    int bindingCount,
    const QRhiCommandBuffer::VertexInput *bindings,
    QRhiBuffer *indexBuf,
    quint32 indexOffset,
    QRhiCommandBuffer::IndexFormat indexFormat) {
  self->QRhiNull::setVertexInput(
      cb,
      startBinding,
      bindingCount,
      bindings,
      indexBuf,
      indexOffset,
      indexFormat);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<int> QRhiNull::supportedSampleCounts() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_own_ZNK8QRhiNull21supportedSampleCountsEv(
    const QRhiNull *self) {
  return new QList<int>(self->QRhiNull::supportedSampleCounts());
}

//  QList<QSize> QRhiNull::supportedShadingRates(int sampleCount) const
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_own_ZNK8QRhiNull21supportedShadingRatesEi(
    const QRhiNull *self,
    int sampleCount) {
  return new QList<QSize>(
      self->QRhiNull::supportedShadingRates(
          sampleCount));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QRhi::FrameOpResult QRhiNull::beginOffscreenFrame(QRhiCommandBuffer **cb,
//      QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN8QRhiNull19beginOffscreenFrameEPP17QRhiCommandBuffer6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiNull *self,
    QRhiCommandBuffer **cb,
    int flags) {
  return self->beginOffscreenFrame(
      cb,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}

//  void QRhiNull::setShaderResources(QRhiCommandBuffer *cb,
//      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
//      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull18setShaderResourcesEP17QRhiCommandBufferP26QRhiShaderResourceBindingsiPKSt4pairIijE(
    QRhiNull *self,
    QRhiCommandBuffer *cb,
    QRhiShaderResourceBindings *srb,
    int dynamicOffsetCount,
    const QRhiCommandBuffer::DynamicOffset *dynamicOffsets) {
  self->setShaderResources(cb, srb, dynamicOffsetCount, dynamicOffsets);
}

//  void QRhiNull::setVertexInput(QRhiCommandBuffer *cb, int startBinding,
//      int bindingCount, const QRhiCommandBuffer::VertexInput *bindings,
//      QRhiBuffer *indexBuf, quint32 indexOffset,
//      QRhiCommandBuffer::IndexFormat indexFormat)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QRhiNull14setVertexInputEP17QRhiCommandBufferiiPKSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE(
    QRhiNull *self,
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QRhi::FrameOpResult QRhiNull::beginOffscreenFrame(QRhiCommandBuffer **cb,
//      QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN8QRhiNull19beginOffscreenFrameEPP17QRhiCommandBuffer6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiNull *self,
    QRhiCommandBuffer **cb,
    int flags) {
  return self->QRhiNull::beginOffscreenFrame(
      cb,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}

//  the QMetaType of QRhiNull, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiNull() {
  return new QMetaType(QMetaType::fromType<QRhiNull>());
}
