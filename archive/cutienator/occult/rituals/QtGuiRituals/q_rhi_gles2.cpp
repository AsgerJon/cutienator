//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: the include of Qt's 'qrhivulkan_p.h' also stands under
//  '__has_include(<vulkan/vulkan.h>)', since it does not compile on a
//  machine without the headers of Vulkan. The OpenGL headers of macOS lack
//  'GL_ALL_BARRIER_BITS' and 'GL_SHADER_STORAGE_BUFFER', which Qt's code of
//  'QRhiGles2::beginExternal' uses, so the file defines every constant of
//  the code taken from Qt that Qt's 'qrhigles2.cpp' defines for itself, with
//  Qt's own '#ifndef' lines and values. The line pulling in 'qrhid3d12_p.h'
//  stands under '__has_include(<D3D12MemAlloc.h>)': that header includes
//  'D3D12MemAlloc.h', a library Qt keeps in its source and never installs,
//  and no ritual here needs it. Edited by hand on 2026-11-27: code taken
//  from Qt's source no longer stands under defined(Q_OS_LINUX), which Qt
//  does not write there; its rituals no longer stand under
//  defined(Q_OS_LINUX), as the code taken from Qt they call no longer does.
//  Edited by hand on 2026-11-30: every name of OpenGL that 'qrhigles2.cpp'
//  gives itself where the system's headers lack it, its lines 161 to 603, is
//  taken, after the four above; the Macs lacked GL_COMPUTE_SHADER, GL_BUFFER
//  and three barrier bits, and with them refused barriersForBuffer,
//  barriersForTexture, toGlShaderType and the 8 functions that call them.
//  Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qmatrix4x4.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#include <QtGui/rhi/qshaderdescription.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#include <QtGui/QOffscreenSurface>
#include <QtGui/QOpenGLContext>
#include <QtCore/qmap.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qopenglextensions_p.h>
#include <QtGui/private/qopenglprogrambinarycache_p.h>
#include <QtGui/private/qwindow_p.h>
#include <QtGui/qpa/qplatformopenglcontext.h>
#include <QtCore/qmath.h>
#include <limits>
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

//  The constants Qt defines for itself where the OpenGL headers
//  lack them.
//  from src/gui/rhi/qrhigles2.cpp, line 293
#ifndef GL_DEPTH_STENCIL_ATTACHMENT
#define GL_DEPTH_STENCIL_ATTACHMENT       0x821A
#endif
//  from src/gui/rhi/qrhigles2.cpp, line 337
#ifndef GL_SHADER_STORAGE_BUFFER
#define GL_SHADER_STORAGE_BUFFER          0x90D2
#endif
//  from src/gui/rhi/qrhigles2.cpp, line 401
#ifndef GL_ALL_BARRIER_BITS
#define GL_ALL_BARRIER_BITS               0xFFFFFFFF
#endif
//  from src/gui/rhi/qrhigles2.cpp, line 457
#ifndef GL_PROGRAM_BINARY_LENGTH
#define GL_PROGRAM_BINARY_LENGTH          0x8741
#endif
//  from src/gui/rhi/qrhigles2.cpp, lines 161 to 603: every name of
//  OpenGL the file gives itself where the system's headers lack it,
//  as those of macOS lack GL_COMPUTE_SHADER.
#ifndef GL_BGRA
#define GL_BGRA                           0x80E1
#endif

#ifndef GL_R8
#define GL_R8                             0x8229
#endif

#ifndef GL_R8I
#define GL_R8I                            0x8231
#endif

#ifndef GL_R8UI
#define GL_R8UI                           0x8232
#endif

#ifndef GL_R32I
#define GL_R32I                           0x8235
#endif

#ifndef GL_R32UI
#define GL_R32UI                          0x8236
#endif

#ifndef GL_RG32I
#define GL_RG32I                          0x823B
#endif

#ifndef GL_RG32UI
#define GL_RG32UI                         0x823C
#endif

#ifndef GL_RGBA32I
#define GL_RGBA32I                        0x8D82
#endif

#ifndef GL_RGBA32UI
#define GL_RGBA32UI                       0x8D70
#endif

#ifndef GL_RG8
#define GL_RG8                            0x822B
#endif

#ifndef GL_RG
#define GL_RG                             0x8227
#endif

#ifndef GL_RG_INTEGER
#define GL_RG_INTEGER                     0x8228
#endif

#ifndef GL_R16
#define GL_R16                            0x822A
#endif

#ifndef GL_RG16
#define GL_RG16                           0x822C
#endif

#ifndef GL_RED
#define GL_RED                            0x1903
#endif

#ifndef GL_RED_INTEGER
#define GL_RED_INTEGER                    0x8D94
#endif

#ifndef GL_RGBA_INTEGER
#define GL_RGBA_INTEGER                   0x8D99
#endif

#ifndef GL_RGBA8
#define GL_RGBA8                          0x8058
#endif

#ifndef GL_RGBA32F
#define GL_RGBA32F                        0x8814
#endif

#ifndef GL_RGBA16F
#define GL_RGBA16F                        0x881A
#endif

#ifndef GL_R16F
#define GL_R16F                           0x822D
#endif

#ifndef GL_R32F
#define GL_R32F                           0x822E
#endif

#ifndef GL_HALF_FLOAT
#define GL_HALF_FLOAT                     0x140B
#endif

#ifndef GL_DEPTH_COMPONENT16
#define GL_DEPTH_COMPONENT16              0x81A5
#endif

#ifndef GL_DEPTH_COMPONENT24
#define GL_DEPTH_COMPONENT24              0x81A6
#endif

#ifndef GL_DEPTH_COMPONENT32F
#define GL_DEPTH_COMPONENT32F             0x8CAC
#endif

#ifndef GL_DEPTH32F_STENCIL8
#define GL_DEPTH32F_STENCIL8              0x8CAD
#endif

#ifndef GL_FLOAT_32_UNSIGNED_INT_24_8_REV
#define GL_FLOAT_32_UNSIGNED_INT_24_8_REV 0x8DAD
#endif

#ifndef GL_UNSIGNED_INT_24_8
#define GL_UNSIGNED_INT_24_8              0x84FA
#endif

#ifndef GL_STENCIL_INDEX
#define GL_STENCIL_INDEX                  0x1901
#endif

#ifndef GL_STENCIL_INDEX8
#define GL_STENCIL_INDEX8                 0x8D48
#endif

#ifndef GL_DEPTH24_STENCIL8
#define GL_DEPTH24_STENCIL8               0x88F0
#endif

#ifndef GL_DEPTH_STENCIL_ATTACHMENT
#define GL_DEPTH_STENCIL_ATTACHMENT       0x821A
#endif

#ifndef GL_DEPTH_STENCIL
#define GL_DEPTH_STENCIL                  0x84F9
#endif

#ifndef GL_PRIMITIVE_RESTART_FIXED_INDEX
#define GL_PRIMITIVE_RESTART_FIXED_INDEX  0x8D69
#endif

#ifndef GL_FRAMEBUFFER_SRGB
#define GL_FRAMEBUFFER_SRGB               0x8DB9
#endif

#ifndef GL_READ_FRAMEBUFFER
#define GL_READ_FRAMEBUFFER               0x8CA8
#endif

#ifndef GL_DRAW_FRAMEBUFFER
#define GL_DRAW_FRAMEBUFFER               0x8CA9
#endif

#ifndef GL_MAX_DRAW_BUFFERS
#define GL_MAX_DRAW_BUFFERS               0x8824
#endif

#ifndef GL_TEXTURE_COMPARE_MODE
#define GL_TEXTURE_COMPARE_MODE           0x884C
#endif

#ifndef GL_COMPARE_REF_TO_TEXTURE
#define GL_COMPARE_REF_TO_TEXTURE         0x884E
#endif

#ifndef GL_TEXTURE_COMPARE_FUNC
#define GL_TEXTURE_COMPARE_FUNC           0x884D
#endif

#ifndef GL_MAX_SAMPLES
#define GL_MAX_SAMPLES                    0x8D57
#endif

#ifndef GL_SHADER_STORAGE_BUFFER
#define GL_SHADER_STORAGE_BUFFER          0x90D2
#endif

#ifndef GL_READ_ONLY
#define GL_READ_ONLY                      0x88B8
#endif

#ifndef GL_WRITE_ONLY
#define GL_WRITE_ONLY                     0x88B9
#endif

#ifndef GL_READ_WRITE
#define GL_READ_WRITE                     0x88BA
#endif

#ifndef GL_COMPUTE_SHADER
#define GL_COMPUTE_SHADER                 0x91B9
#endif

#ifndef GL_VERTEX_ATTRIB_ARRAY_BARRIER_BIT
#define GL_VERTEX_ATTRIB_ARRAY_BARRIER_BIT 0x00000001
#endif

#ifndef GL_ELEMENT_ARRAY_BARRIER_BIT
#define GL_ELEMENT_ARRAY_BARRIER_BIT       0x00000002
#endif

#ifndef GL_UNIFORM_BARRIER_BIT
#define GL_UNIFORM_BARRIER_BIT             0x00000004
#endif

#ifndef GL_BUFFER_UPDATE_BARRIER_BIT
#define GL_BUFFER_UPDATE_BARRIER_BIT       0x00000200
#endif

#ifndef GL_SHADER_STORAGE_BARRIER_BIT
#define GL_SHADER_STORAGE_BARRIER_BIT      0x00002000
#endif

#ifndef GL_COMMAND_BARRIER_BIT
#define GL_COMMAND_BARRIER_BIT             0x00000040
#endif

#ifndef GL_TEXTURE_FETCH_BARRIER_BIT
#define GL_TEXTURE_FETCH_BARRIER_BIT       0x00000008
#endif

#ifndef GL_SHADER_IMAGE_ACCESS_BARRIER_BIT
#define GL_SHADER_IMAGE_ACCESS_BARRIER_BIT 0x00000020
#endif

#ifndef GL_PIXEL_BUFFER_BARRIER_BIT
#define GL_PIXEL_BUFFER_BARRIER_BIT        0x00000080
#endif

#ifndef GL_TEXTURE_UPDATE_BARRIER_BIT
#define GL_TEXTURE_UPDATE_BARRIER_BIT      0x00000100
#endif

#ifndef GL_FRAMEBUFFER_BARRIER_BIT
#define GL_FRAMEBUFFER_BARRIER_BIT         0x00000400
#endif

#ifndef GL_ALL_BARRIER_BITS
#define GL_ALL_BARRIER_BITS               0xFFFFFFFF
#endif

#ifndef GL_VERTEX_PROGRAM_POINT_SIZE
#define GL_VERTEX_PROGRAM_POINT_SIZE      0x8642
#endif

#ifndef GL_POINT_SPRITE
#define GL_POINT_SPRITE                   0x8861
#endif

#ifndef GL_MAP_READ_BIT
#define GL_MAP_READ_BIT                   0x0001
#endif

#ifndef GL_MAP_WRITE_BIT
#define GL_MAP_WRITE_BIT                  0x0002
#endif

#ifndef GL_MAP_INVALIDATE_BUFFER_BIT
#define GL_MAP_INVALIDATE_BUFFER_BIT      0x0008
#endif

#ifndef GL_TEXTURE_2D_MULTISAMPLE
#define GL_TEXTURE_2D_MULTISAMPLE         0x9100
#endif

#ifndef GL_TEXTURE_2D_MULTISAMPLE_ARRAY
#define GL_TEXTURE_2D_MULTISAMPLE_ARRAY   0x9102
#endif

#ifndef GL_TEXTURE_EXTERNAL_OES
#define GL_TEXTURE_EXTERNAL_OES           0x8D65
#endif

#ifndef GL_MAX_COMPUTE_WORK_GROUP_INVOCATIONS
#define GL_MAX_COMPUTE_WORK_GROUP_INVOCATIONS 0x90EB
#endif

#ifndef GL_MAX_COMPUTE_WORK_GROUP_COUNT
#define GL_MAX_COMPUTE_WORK_GROUP_COUNT   0x91BE
#endif

#ifndef GL_MAX_COMPUTE_WORK_GROUP_SIZE
#define GL_MAX_COMPUTE_WORK_GROUP_SIZE    0x91BF
#endif

#ifndef GL_TEXTURE_CUBE_MAP_SEAMLESS
#define GL_TEXTURE_CUBE_MAP_SEAMLESS      0x884F
#endif

#ifndef GL_CONTEXT_LOST
#define GL_CONTEXT_LOST                   0x0507
#endif

#ifndef GL_PROGRAM_BINARY_LENGTH
#define GL_PROGRAM_BINARY_LENGTH          0x8741
#endif

#ifndef GL_NUM_PROGRAM_BINARY_FORMATS
#define GL_NUM_PROGRAM_BINARY_FORMATS     0x87FE
#endif

#ifndef GL_UNPACK_ROW_LENGTH
#define GL_UNPACK_ROW_LENGTH              0x0CF2
#endif

#ifndef GL_TEXTURE_3D
#define GL_TEXTURE_3D                     0x806F
#endif

#ifndef GL_TEXTURE_WRAP_R
#define GL_TEXTURE_WRAP_R                 0x8072
#endif

#ifndef GL_TEXTURE_RECTANGLE
#define GL_TEXTURE_RECTANGLE              0x84F5
#endif

#ifndef GL_TEXTURE_2D_ARRAY
#define GL_TEXTURE_2D_ARRAY               0x8C1A
#endif

#ifndef GL_MAX_ARRAY_TEXTURE_LAYERS
#define GL_MAX_ARRAY_TEXTURE_LAYERS       0x88FF
#endif

#ifndef GL_MAX_VERTEX_UNIFORM_COMPONENTS
#define GL_MAX_VERTEX_UNIFORM_COMPONENTS  0x8B4A
#endif

#ifndef GL_MAX_FRAGMENT_UNIFORM_COMPONENTS
#define GL_MAX_FRAGMENT_UNIFORM_COMPONENTS 0x8B49
#endif

#ifndef GL_MAX_VERTEX_UNIFORM_VECTORS
#define GL_MAX_VERTEX_UNIFORM_VECTORS     0x8DFB
#endif

#ifndef GL_MAX_FRAGMENT_UNIFORM_VECTORS
#define GL_MAX_FRAGMENT_UNIFORM_VECTORS   0x8DFD
#endif

#ifndef GL_RGB10_A2
#define GL_RGB10_A2                       0x8059
#endif

#ifndef GL_UNSIGNED_INT_2_10_10_10_REV
#define GL_UNSIGNED_INT_2_10_10_10_REV    0x8368
#endif

#ifndef GL_MAX_VARYING_COMPONENTS
#define GL_MAX_VARYING_COMPONENTS         0x8B4B
#endif

#ifndef GL_MAX_VARYING_FLOATS
#define GL_MAX_VARYING_FLOATS             0x8B4B
#endif

#ifndef GL_MAX_VARYING_VECTORS
#define GL_MAX_VARYING_VECTORS            0x8DFC
#endif

#ifndef GL_TESS_CONTROL_SHADER
#define GL_TESS_CONTROL_SHADER            0x8E88
#endif

#ifndef GL_TESS_EVALUATION_SHADER
#define GL_TESS_EVALUATION_SHADER         0x8E87
#endif

#ifndef GL_PATCH_VERTICES
#define GL_PATCH_VERTICES                 0x8E72
#endif

#ifndef GL_LINE
#define GL_LINE                           0x1B01
#endif

#ifndef GL_FILL
#define GL_FILL                           0x1B02
#endif

#ifndef GL_PATCHES
#define GL_PATCHES                        0x000E
#endif

#ifndef GL_GEOMETRY_SHADER
#define GL_GEOMETRY_SHADER                0x8DD9
#endif

#ifndef GL_BACK_LEFT
#define GL_BACK_LEFT                      0x0402
#endif

#ifndef GL_BACK_RIGHT
#define GL_BACK_RIGHT                     0x0403
#endif

#ifndef GL_TEXTURE_1D
#  define GL_TEXTURE_1D                   0x0DE0
#endif

#ifndef GL_TEXTURE_1D_ARRAY
#  define GL_TEXTURE_1D_ARRAY             0x8C18
#endif

#ifndef GL_HALF_FLOAT
#define GL_HALF_FLOAT                     0x140B
#endif

#ifndef GL_MAX_VERTEX_OUTPUT_COMPONENTS
#define GL_MAX_VERTEX_OUTPUT_COMPONENTS   0x9122
#endif

#ifndef GL_TIMESTAMP
#define GL_TIMESTAMP                      0x8E28
#endif

#ifndef GL_QUERY_RESULT
#define GL_QUERY_RESULT                   0x8866
#endif

#ifndef GL_QUERY_RESULT_AVAILABLE
#define GL_QUERY_RESULT_AVAILABLE         0x8867
#endif

#ifndef GL_BUFFER
#define GL_BUFFER                         0x82E0
#endif

#ifndef GL_PROGRAM
#define GL_PROGRAM                        0x82E2
#endif

#ifndef GL_DEPTH_CLAMP
#define GL_DEPTH_CLAMP                    0x864F
#endif

#ifndef GL_DRAW_INDIRECT_BUFFER
#define GL_DRAW_INDIRECT_BUFFER           0x8F3F
#endif

//  from src/gui/rhi/qrhigles2.cpp, line 5870, as _ZN12QGles2BufferC1EP18QRhiImplementationN10QRhiBuffer4TypeE6QFlagsINS2_9UsageFlagEEj
inline QGles2Buffer::QGles2Buffer(QRhiImplementation *rhi, Type type, UsageFlags usage, quint32 size)
    : QRhiBuffer(rhi, type, usage, size)
{
}

//  from src/gui/rhi/qrhigles2.cpp, line 6428, as _ZN13QGles2SamplerC1EP18QRhiImplementationN11QRhiSampler6FilterES3_S3_NS2_11AddressModeES4_S4_
inline QGles2Sampler::QGles2Sampler(QRhiImplementation *rhi, Filter magFilter, Filter minFilter, Filter mipmapMode,
                             AddressMode u, AddressMode v, AddressMode w)
    : QRhiSampler(rhi, magFilter, minFilter, mipmapMode, u, v, w)
{
}

//  from src/gui/rhi/qrhigles2.cpp, line 6151, as _ZN13QGles2TextureC1EP18QRhiImplementationN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS2_4FlagEE
inline QGles2Texture::QGles2Texture(QRhiImplementation *rhi, Format format, const QSize &pixelSize, int depth,
                             int arraySize, int sampleCount, Flags flags)
    : QRhiTexture(rhi, format, pixelSize, depth, arraySize, sampleCount, flags)
{
}

//  from src/gui/rhi/qrhigles2.cpp, line 7211, as _ZN15QGles2SwapChainC1EP18QRhiImplementation
inline QGles2SwapChain::QGles2SwapChain(QRhiImplementation *rhi)
    : QRhiSwapChain(rhi),
      rt(rhi, this),
      rtLeft(rhi, this),
      rtRight(rhi, this),
      cb(rhi)
{
}

//  from src/gui/rhi/qrhigles2.cpp, line 5991, as _ZN18QGles2RenderBufferC1EP18QRhiImplementationN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS2_4FlagEEN11QRhiTexture6FormatE
inline QGles2RenderBuffer::QGles2RenderBuffer(QRhiImplementation *rhi, Type type, const QSize &pixelSize,
                                       int sampleCount, QRhiRenderBuffer::Flags flags,
                                       QRhiTexture::Format backingFormatHint)
    : QRhiRenderBuffer(rhi, type, pixelSize, sampleCount, flags, backingFormatHint)
{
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

//  from src/gui/rhi/qrhigles2.cpp, line 7195, as _ZN19QGles2CommandBufferC1EP18QRhiImplementation
inline QGles2CommandBuffer::QGles2CommandBuffer(QRhiImplementation *rhi)
    : QRhiCommandBuffer(rhi)
{
    resetState();
}

//  from src/gui/rhi/qrhigles2.cpp, line 7201, as _ZN19QGles2CommandBufferD1Ev
inline QGles2CommandBuffer::~QGles2CommandBuffer()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 7089, as _ZN21QGles2ComputePipelineC1EP18QRhiImplementation
inline QGles2ComputePipeline::QGles2ComputePipeline(QRhiImplementation *rhi)
    : QRhiComputePipeline(rhi)
{
}

//  from src/gui/rhi/qrhigles2.cpp, line 6904, as _ZN22QGles2GraphicsPipelineC1EP18QRhiImplementation
inline QGles2GraphicsPipeline::QGles2GraphicsPipeline(QRhiImplementation *rhi)
    : QRhiGraphicsPipeline(rhi)
{
}

//  from src/gui/rhi/qrhigles2.cpp, line 6529, as _ZN25QGles2TextureRenderTargetC1EP18QRhiImplementationRK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE
inline QGles2TextureRenderTarget::QGles2TextureRenderTarget(QRhiImplementation *rhi,
                                                     const QRhiTextureRenderTargetDescription &desc,
                                                     Flags flags)
    : QRhiTextureRenderTarget(rhi, desc, flags),
      d(rhi)
{
}

//  from src/gui/rhi/qrhigles2.cpp, line 6857, as _ZN28QGles2ShaderResourceBindingsC1EP18QRhiImplementation
inline QGles2ShaderResourceBindings::QGles2ShaderResourceBindings(QRhiImplementation *rhi)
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

//  from src/gui/rhi/qrhigles2.cpp, line 2162, as _ZN9QRhiGles214setVertexInputEP17QRhiCommandBufferiiPKSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE
inline void QRhiGles2::setVertexInput(QRhiCommandBuffer *cb,
                               int startBinding, int bindingCount, const QRhiCommandBuffer::VertexInput *bindings,
                               QRhiBuffer *indexBuf, quint32 indexOffset, QRhiCommandBuffer::IndexFormat indexFormat)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);
    QRhiPassResourceTracker &passResTracker(cbD->passResTrackers[cbD->currentPassResTrackerIndex]);

    for (int i = 0; i < bindingCount; ++i) {
        QRhiBuffer *buf = bindings[i].first;
        quint32 ofs = bindings[i].second;
        QGles2Buffer *bufD = QRHI_RES(QGles2Buffer, buf);
        Q_ASSERT(bufD->m_usage.testFlag(QRhiBuffer::VertexBuffer));

        QGles2CommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QGles2CommandBuffer::Command::BindVertexBuffer;
        cmd.args.bindVertexBuffer.ps = cbD->currentGraphicsPipeline;
        cmd.args.bindVertexBuffer.buffer = bufD->buffer;
        cmd.args.bindVertexBuffer.offset = ofs;
        cmd.args.bindVertexBuffer.binding = startBinding + i;

        if (cbD->passNeedsResourceTracking) {
            trackedRegisterBuffer(&passResTracker, bufD, QRhiPassResourceTracker::BufVertexInput,
                                  QRhiPassResourceTracker::BufVertexInputStage);
        }
    }

    if (indexBuf) {
        QGles2Buffer *ibufD = QRHI_RES(QGles2Buffer, indexBuf);
        Q_ASSERT(ibufD->m_usage.testFlag(QRhiBuffer::IndexBuffer));

        QGles2CommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QGles2CommandBuffer::Command::BindIndexBuffer;
        cmd.args.bindIndexBuffer.buffer = ibufD->buffer;
        cmd.args.bindIndexBuffer.offset = indexOffset;
        cmd.args.bindIndexBuffer.type = indexFormat == QRhiCommandBuffer::IndexUInt16 ? GL_UNSIGNED_SHORT : GL_UNSIGNED_INT;

        if (cbD->passNeedsResourceTracking) {
            trackedRegisterBuffer(&passResTracker, ibufD, QRhiPassResourceTracker::BufIndexRead,
                                  QRhiPassResourceTracker::BufVertexInputStage);
        }
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 2030, as _ZN9QRhiGles218setShaderResourcesEP17QRhiCommandBufferP26QRhiShaderResourceBindingsiPKSt4pairIijE
inline void QRhiGles2::setShaderResources(QRhiCommandBuffer *cb, QRhiShaderResourceBindings *srb,
                                   int dynamicOffsetCount,
                                   const QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass != QGles2CommandBuffer::NoPass);
    QGles2GraphicsPipeline *gfxPsD = QRHI_RES(QGles2GraphicsPipeline, cbD->currentGraphicsPipeline);
    QGles2ComputePipeline *compPsD = QRHI_RES(QGles2ComputePipeline, cbD->currentComputePipeline);

    if (!srb) {
        if (gfxPsD)
            srb = gfxPsD->m_shaderResourceBindings;
        else
            srb = compPsD->m_shaderResourceBindings;
    }

    QGles2ShaderResourceBindings *srbD = QRHI_RES(QGles2ShaderResourceBindings, srb);
    if (cbD->passNeedsResourceTracking) {
        QRhiPassResourceTracker &passResTracker(cbD->passResTrackers[cbD->currentPassResTrackerIndex]);
        for (int i = 0, ie = srbD->m_bindings.size(); i != ie; ++i) {
            const QRhiShaderResourceBinding::Data *b = shaderResourceBindingData(srbD->m_bindings.at(i));
            switch (b->type) {
            case QRhiShaderResourceBinding::UniformBuffer:
                // no BufUniformRead / AccessUniform because no real uniform buffers are used
                break;
            case QRhiShaderResourceBinding::SampledTexture:
            case QRhiShaderResourceBinding::Texture:
                for (int elem = 0; elem < b->u.stex.count; ++elem) {
                    QGles2Texture *texD = QRHI_RES(QGles2Texture, b->u.stex.texSamplers[elem].tex);
                    sanityCheckResourceOwnership(texD);
                    trackedRegisterTexture(&passResTracker,
                                           texD,
                                           QRhiPassResourceTracker::TexSample,
                                           QRhiPassResourceTracker::toPassTrackerTextureStage(b->stage));
                }
                break;
            case QRhiShaderResourceBinding::ImageLoad:
            case QRhiShaderResourceBinding::ImageStore:
            case QRhiShaderResourceBinding::ImageLoadStore:
            {
                QGles2Texture *texD = QRHI_RES(QGles2Texture, b->u.simage.tex);
                sanityCheckResourceOwnership(texD);
                QRhiPassResourceTracker::TextureAccess access;
                if (b->type == QRhiShaderResourceBinding::ImageLoad)
                    access = QRhiPassResourceTracker::TexStorageLoad;
                else if (b->type == QRhiShaderResourceBinding::ImageStore)
                    access = QRhiPassResourceTracker::TexStorageStore;
                else
                    access = QRhiPassResourceTracker::TexStorageLoadStore;
                trackedRegisterTexture(&passResTracker, texD, access,
                                       QRhiPassResourceTracker::toPassTrackerTextureStage(b->stage));
            }
                break;
            case QRhiShaderResourceBinding::BufferLoad:
            case QRhiShaderResourceBinding::BufferStore:
            case QRhiShaderResourceBinding::BufferLoadStore:
            {
                QGles2Buffer *bufD = QRHI_RES(QGles2Buffer, b->u.sbuf.buf);
                sanityCheckResourceOwnership(bufD);
                QRhiPassResourceTracker::BufferAccess access;
                if (b->type == QRhiShaderResourceBinding::BufferLoad)
                    access = QRhiPassResourceTracker::BufStorageLoad;
                else if (b->type == QRhiShaderResourceBinding::BufferStore)
                    access = QRhiPassResourceTracker::BufStorageStore;
                else
                    access = QRhiPassResourceTracker::BufStorageLoadStore;
                trackedRegisterBuffer(&passResTracker, bufD, access,
                                      QRhiPassResourceTracker::toPassTrackerBufferStage(b->stage));
            }
                break;
            default:
                break;
            }
        }
    }

    bool srbChanged = gfxPsD ? (cbD->currentGraphicsSrb != srb) : (cbD->currentComputeSrb != srb);

    // The Command::BindShaderResources command generated below is what will
    // cause uniforms to be set (glUniformNxx). This needs some special
    // handling here in this backend without real uniform buffers, because,
    // like in other backends, we optimize out the setShaderResources when the
    // srb that was set before is attempted to be set again on the command
    // buffer, but that is incorrect if the same srb is now used with another
    // pipeline. (because that could mean a glUseProgram not followed by
    // up-to-date glUniform calls, i.e. with GL we have a strong dependency
    // between the pipeline (== program) and the srb, unlike other APIs) This
    // is the reason there is a second level of srb(+generation) tracking in
    // the pipeline objects.
    if (gfxPsD && (gfxPsD->currentSrb != srb || gfxPsD->currentSrbGeneration != srbD->generation)) {
        srbChanged = true;
        gfxPsD->currentSrb = srb;
        gfxPsD->currentSrbGeneration = srbD->generation;
    } else if (compPsD && (compPsD->currentSrb != srb || compPsD->currentSrbGeneration != srbD->generation)) {
        srbChanged = true;
        compPsD->currentSrb = srb;
        compPsD->currentSrbGeneration = srbD->generation;
    }

    if (srbChanged || cbD->currentSrbGeneration != srbD->generation || srbD->hasDynamicOffset) {
        if (gfxPsD) {
            cbD->currentGraphicsSrb = srb;
            cbD->currentComputeSrb = nullptr;
        } else {
            cbD->currentGraphicsSrb = nullptr;
            cbD->currentComputeSrb = srb;
        }
        cbD->currentSrbGeneration = srbD->generation;

        QGles2CommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QGles2CommandBuffer::Command::BindShaderResources;
        cmd.args.bindShaderResources.maybeGraphicsPs = gfxPsD;
        cmd.args.bindShaderResources.maybeComputePs = compPsD;
        cmd.args.bindShaderResources.srb = srb;
        cmd.args.bindShaderResources.dynamicOffsetCount = 0;
        if (srbD->hasDynamicOffset) {
            if (dynamicOffsetCount < QGles2CommandBuffer::MAX_DYNAMIC_OFFSET_COUNT) {
                cmd.args.bindShaderResources.dynamicOffsetCount = dynamicOffsetCount;
                uint *p = cmd.args.bindShaderResources.dynamicOffsetPairs;
                for (int i = 0; i < dynamicOffsetCount; ++i) {
                    const QRhiCommandBuffer::DynamicOffset &dynOfs(dynamicOffsets[i]);
                    *p++ = uint(dynOfs.first);
                    *p++ = dynOfs.second;
                }
            } else {
                qWarning("Too many dynamic offsets (%d, max is %d)",
                         dynamicOffsetCount, QGles2CommandBuffer::MAX_DYNAMIC_OFFSET_COUNT);
            }
        }
    }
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

//  from src/gui/rhi/qrhi.cpp, line 9181, as _ZNK18QRhiImplementation29enumerateAdaptersBeforeCreateEP17QRhiNativeHandles
inline QRhi::AdapterList QRhiImplementation::enumerateAdaptersBeforeCreate(QRhiNativeHandles *) const
{
    return {};
}

//  from src/gui/rhi/qrhigles2.cpp, line 1351, as _ZNK9QRhiGles221supportedSampleCountsEv
inline QList<int> QRhiGles2::supportedSampleCounts() const
{
    if (supportedSampleCountList.isEmpty()) {
        // 1, 2, 4, 8, ...
        for (int i = 1; i <= caps.maxSamples; i *= 2)
            supportedSampleCountList.append(i);
    }
    return supportedSampleCountList;
}

//  from src/gui/rhi/qrhigles2.cpp, line 7206, as _ZN19QGles2CommandBuffer7destroyEv
inline void QGles2CommandBuffer::destroy()
{
    // nothing to do here
}

//  from src/gui/rhi/qrhigles2.cpp, line 6498, as _ZN27QGles2SwapChainRenderTargetC1EP18QRhiImplementationP13QRhiSwapChain
inline QGles2SwapChainRenderTarget::QGles2SwapChainRenderTarget(QRhiImplementation *rhi, QRhiSwapChain *swapchain)
    : QRhiSwapChainRenderTarget(rhi, swapchain),
      d(rhi)
{
}

//  from src/gui/rhi/qrhigles2.cpp, line 6504, as _ZN27QGles2SwapChainRenderTargetD1Ev
inline QGles2SwapChainRenderTarget::~QGles2SwapChainRenderTarget()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 1290, as _ZN9QRhiGles27destroyEv
inline void QRhiGles2::destroy()
{
    if (!f)
        return;

    if (ensureContext()) {
        executeDeferredReleases();

        if (ofr.tsQueries[0]) {
            f->glDeleteQueries(2, ofr.tsQueries);
            ofr.tsQueries[0] = ofr.tsQueries[1] = 0;
        }

        if (vao) {
            f->glDeleteVertexArrays(1, &vao);
            vao = 0;
        }

        for (uint shader : std::as_const(m_shaderCache))
            f->glDeleteShader(shader);
        m_shaderCache.clear();
    }

    if (!importedContext) {
        delete ctx;
        ctx = nullptr;
    }

    f = nullptr;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1992, as _ZN9QRhiGles222createGraphicsPipelineEv
inline QRhiGraphicsPipeline *QRhiGles2::createGraphicsPipeline()
{
    return new QGles2GraphicsPipeline(this);
}

//  from src/gui/rhi/qrhigles2.cpp, line 2002, as _ZN9QRhiGles221createComputePipelineEv
inline QRhiComputePipeline *QRhiGles2::createComputePipeline()
{
    return new QGles2ComputePipeline(this);
}

//  from src/gui/rhi/qrhigles2.cpp, line 1997, as _ZN9QRhiGles228createShaderResourceBindingsEv
inline QRhiShaderResourceBindings *QRhiGles2::createShaderResourceBindings()
{
    return new QGles2ShaderResourceBindings(this);
}

//  from src/gui/rhi/qrhigles2.cpp, line 1372, as _ZN9QRhiGles212createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj
inline QRhiBuffer *QRhiGles2::createBuffer(QRhiBuffer::Type type, QRhiBuffer::UsageFlags usage, quint32 size)
{
    return new QGles2Buffer(this, type, usage, size);
}

//  from src/gui/rhi/qrhigles2.cpp, line 1960, as _ZN9QRhiGles218createRenderBufferEN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE
inline QRhiRenderBuffer *QRhiGles2::createRenderBuffer(QRhiRenderBuffer::Type type, const QSize &pixelSize,
                                                int sampleCount, QRhiRenderBuffer::Flags flags,
                                                QRhiTexture::Format backingFormatHint)
{
    return new QGles2RenderBuffer(this, type, pixelSize, sampleCount, flags, backingFormatHint);
}

//  from src/gui/rhi/qrhigles2.cpp, line 1967, as _ZN9QRhiGles213createTextureEN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS0_4FlagEE
inline QRhiTexture *QRhiGles2::createTexture(QRhiTexture::Format format,
                                      const QSize &pixelSize, int depth, int arraySize,
                                      int sampleCount, QRhiTexture::Flags flags)
{
    return new QGles2Texture(this, format, pixelSize, depth, arraySize, sampleCount, flags);
}

//  from src/gui/rhi/qrhigles2.cpp, line 1974, as _ZN9QRhiGles213createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_
inline QRhiSampler *QRhiGles2::createSampler(QRhiSampler::Filter magFilter, QRhiSampler::Filter minFilter,
                                      QRhiSampler::Filter mipmapMode,
                                      QRhiSampler::AddressMode u, QRhiSampler::AddressMode v, QRhiSampler::AddressMode w)
{
    return new QGles2Sampler(this, magFilter, minFilter, mipmapMode, u, v, w);
}

//  from src/gui/rhi/qrhigles2.cpp, line 1986, as _ZN9QRhiGles225createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE
inline QRhiTextureRenderTarget *QRhiGles2::createTextureRenderTarget(const QRhiTextureRenderTargetDescription &desc,
                                                              QRhiTextureRenderTarget::Flags flags)
{
    return new QGles2TextureRenderTarget(this, desc, flags);
}

//  from src/gui/rhi/qrhigles2.cpp, line 1981, as _ZN9QRhiGles220createShadingRateMapEv
inline QRhiShadingRateMap *QRhiGles2::createShadingRateMap()
{
    return nullptr;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1367, as _ZN9QRhiGles215createSwapChainEv
inline QRhiSwapChain *QRhiGles2::createSwapChain()
{
    return new QGles2SwapChain(this);
}

//  from src/gui/rhi/qrhigles2.cpp, line 2580, as _ZN9QRhiGles26finishEv
inline QRhi::FrameOpResult QRhiGles2::finish()
{
    if (inFrame) {
        if (ofr.active) {
            Q_ASSERT(!currentSwapChain);
            Q_ASSERT(ofr.cbWrapper.recordingPass == QGles2CommandBuffer::NoPass);
            if (!ensureContext())
                return contextLost ? QRhi::FrameOpDeviceLost : QRhi::FrameOpError;
            executeCommandBuffer(&ofr.cbWrapper);
            ofr.cbWrapper.resetCommands();
        } else {
            Q_ASSERT(currentSwapChain);
            Q_ASSERT(currentSwapChain->cb.recordingPass == QGles2CommandBuffer::NoPass);
            if (!ensureContext(currentSwapChain->surface))
                return contextLost ? QRhi::FrameOpDeviceLost : QRhi::FrameOpError;
            executeCommandBuffer(&currentSwapChain->cb);
            currentSwapChain->cb.resetCommands();
        }
        // Do an actual glFinish(). May seem superfluous, but this is what
        // matches most other backends e.g. Vulkan/Metal that do a heavyweight
        // wait-for-idle blocking in their finish(). More importantly, this
        // allows clients simply call finish() in threaded or shared context
        // situations where one explicitly needs to do a glFlush or Finish.
        f->glFinish();
    }
    return QRhi::FrameOpSuccess;
}

//  from src/gui/rhi/qrhigles2.cpp, line 4958, as _ZN9QRhiGles214resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiGles2::resourceUpdate(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    Q_ASSERT(QRHI_RES(QGles2CommandBuffer, cb)->recordingPass == QGles2CommandBuffer::NoPass);

    enqueueResourceUpdates(cb, resourceUpdates);
}

//  from src/gui/rhi/qrhigles2.cpp, line 5047, as _ZN9QRhiGles29beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE
inline void QRhiGles2::beginPass(QRhiCommandBuffer *cb,
                          QRhiRenderTarget *rt,
                          const QColor &colorClearValue,
                          const QRhiDepthStencilClearValue &depthStencilClearValue,
                          QRhiResourceUpdateBatch *resourceUpdates,
                          QRhiCommandBuffer::BeginPassFlags flags)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::NoPass);

    if (resourceUpdates)
        enqueueResourceUpdates(cb, resourceUpdates);

    // Get a new resource tracker. Then add a command that will generate
    // glMemoryBarrier() calls based on that tracker when submitted.
    enqueueBarriersForPass(cbD);

    if (rt->resourceType() == QRhiRenderTarget::TextureRenderTarget) {
        QGles2TextureRenderTarget *rtTex = QRHI_RES(QGles2TextureRenderTarget, rt);
        if (!QRhiRenderTargetAttachmentTracker::isUpToDate<QGles2Texture, QGles2RenderBuffer>(rtTex->description(), rtTex->d.currentResIdList))
            rtTex->create();
    }

    bool wantsColorClear, wantsDsClear;
    QGles2RenderTargetData *rtD = enqueueBindFramebuffer(rt, cbD, &wantsColorClear, &wantsDsClear);

    QGles2CommandBuffer::Command &clearCmd(cbD->commands.get());
    clearCmd.cmd = QGles2CommandBuffer::Command::Clear;
    clearCmd.args.clear.mask = 0;
    if (rtD->colorAttCount && wantsColorClear)
        clearCmd.args.clear.mask |= GL_COLOR_BUFFER_BIT;
    if (rtD->dsAttCount && wantsDsClear)
        clearCmd.args.clear.mask |= GL_DEPTH_BUFFER_BIT | GL_STENCIL_BUFFER_BIT;
    clearCmd.args.clear.c[0] = colorClearValue.redF();
    clearCmd.args.clear.c[1] = colorClearValue.greenF();
    clearCmd.args.clear.c[2] = colorClearValue.blueF();
    clearCmd.args.clear.c[3] = colorClearValue.alphaF();
    clearCmd.args.clear.d = depthStencilClearValue.depthClearValue();
    clearCmd.args.clear.s = depthStencilClearValue.stencilClearValue();

    cbD->recordingPass = QGles2CommandBuffer::RenderPass;
    cbD->passNeedsResourceTracking = !flags.testFlag(QRhiCommandBuffer::DoNotTrackResourcesForCompute);
    cbD->currentTarget = rt;

    cbD->resetCachedState();
}

//  from src/gui/rhi/qrhigles2.cpp, line 5094, as _ZN9QRhiGles27endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiGles2::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);

    if (cbD->currentTarget->resourceType() == QRhiResource::TextureRenderTarget) {
        QGles2TextureRenderTarget *rtTex = QRHI_RES(QGles2TextureRenderTarget, cbD->currentTarget);
        for (auto it = rtTex->m_desc.cbeginColorAttachments(), itEnd = rtTex->m_desc.cendColorAttachments();
             it != itEnd; ++it)
        {
            const QRhiColorAttachment &colorAtt(*it);
            if (!colorAtt.resolveTexture())
                continue;

            QGles2Texture *resolveTexD = QRHI_RES(QGles2Texture, colorAtt.resolveTexture());
            const QSize size = resolveTexD->pixelSize();
            if (colorAtt.renderBuffer()) {
                QGles2RenderBuffer *rbD = QRHI_RES(QGles2RenderBuffer, colorAtt.renderBuffer());
                if (rbD->pixelSize() != size) {
                    qWarning("Resolve source (%dx%d) and target (%dx%d) size does not match",
                             rbD->pixelSize().width(), rbD->pixelSize().height(), size.width(), size.height());
                }
                if (caps.glesMultisampleRenderToTexture) {
                    // colorAtt.renderBuffer() is not actually used for anything if OpenGL ES'
                    // auto-resolving GL_EXT_multisampled_render_to_texture is used.
                } else {
                    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
                    cmd.cmd = QGles2CommandBuffer::Command::BlitFromRenderbuffer;
                    cmd.args.blitFromRenderbuffer.renderbuffer = rbD->renderbuffer;
                    cmd.args.blitFromRenderbuffer.w = size.width();
                    cmd.args.blitFromRenderbuffer.h = size.height();
                    if (resolveTexD->m_flags.testFlag(QRhiTexture::CubeMap))
                        cmd.args.blitFromRenderbuffer.target = GL_TEXTURE_CUBE_MAP_POSITIVE_X + uint(colorAtt.resolveLayer());
                    else
                        cmd.args.blitFromRenderbuffer.target = resolveTexD->target;
                    cmd.args.blitFromRenderbuffer.dstTexture = resolveTexD->texture;
                    cmd.args.blitFromRenderbuffer.dstLevel = colorAtt.resolveLevel();
                    const bool hasZ = resolveTexD->m_flags.testFlag(QRhiTexture::ThreeDimensional)
                        || resolveTexD->m_flags.testFlag(QRhiTexture::TextureArray);
                    cmd.args.blitFromRenderbuffer.dstLayer = hasZ ? colorAtt.resolveLayer() : 0;
                    cmd.args.blitFromRenderbuffer.isDepthStencil = false;
                }
            } else if (caps.glesMultisampleRenderToTexture) {
                // Nothing to do, resolving into colorAtt.resolveTexture() is automatic,
                // colorAtt.texture() is in fact not used for anything.
            } else {
                Q_ASSERT(colorAtt.texture());
                QGles2Texture *texD = QRHI_RES(QGles2Texture, colorAtt.texture());
                if (texD->pixelSize() != size) {
                    qWarning("Resolve source (%dx%d) and target (%dx%d) size does not match",
                             texD->pixelSize().width(), texD->pixelSize().height(), size.width(), size.height());
                }
                const int resolveCount = colorAtt.multiViewCount() >= 2 ? colorAtt.multiViewCount() : 1;
                for (int resolveIdx = 0; resolveIdx < resolveCount; ++resolveIdx) {
                    const int srcLayer = colorAtt.layer() + resolveIdx;
                    const int dstLayer = colorAtt.resolveLayer() + resolveIdx;
                    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
                    cmd.cmd = QGles2CommandBuffer::Command::BlitFromTexture;
                    if (texD->m_flags.testFlag(QRhiTexture::CubeMap))
                        cmd.args.blitFromTexture.srcTarget = GL_TEXTURE_CUBE_MAP_POSITIVE_X + uint(srcLayer);
                    else
                        cmd.args.blitFromTexture.srcTarget = texD->target;
                    cmd.args.blitFromTexture.srcTexture = texD->texture;
                    cmd.args.blitFromTexture.srcLevel = colorAtt.level();
                    cmd.args.blitFromTexture.srcLayer = 0;
                    if (texD->m_flags.testFlag(QRhiTexture::ThreeDimensional) || texD->m_flags.testFlag(QRhiTexture::TextureArray))
                        cmd.args.blitFromTexture.srcLayer = srcLayer;
                    cmd.args.blitFromTexture.w = size.width();
                    cmd.args.blitFromTexture.h = size.height();
                    if (resolveTexD->m_flags.testFlag(QRhiTexture::CubeMap))
                        cmd.args.blitFromTexture.dstTarget = GL_TEXTURE_CUBE_MAP_POSITIVE_X + uint(dstLayer);
                    else
                        cmd.args.blitFromTexture.dstTarget = resolveTexD->target;
                    cmd.args.blitFromTexture.dstTexture = resolveTexD->texture;
                    cmd.args.blitFromTexture.dstLevel = colorAtt.resolveLevel();
                    cmd.args.blitFromTexture.dstLayer = 0;
                    if (resolveTexD->m_flags.testFlag(QRhiTexture::ThreeDimensional) || resolveTexD->m_flags.testFlag(QRhiTexture::TextureArray))
                        cmd.args.blitFromTexture.dstLayer = dstLayer;
                    cmd.args.blitFromTexture.isDepthStencil = false;
                }
            }
        }

        if (rtTex->m_desc.depthResolveTexture()) {
            QGles2Texture *depthResolveTexD = QRHI_RES(QGles2Texture, rtTex->m_desc.depthResolveTexture());
            const QSize size = depthResolveTexD->pixelSize();
            if (rtTex->m_desc.depthStencilBuffer()) {
                QGles2RenderBuffer *rbD = QRHI_RES(QGles2RenderBuffer, rtTex->m_desc.depthStencilBuffer());
                QGles2CommandBuffer::Command &cmd(cbD->commands.get());
                cmd.cmd = QGles2CommandBuffer::Command::BlitFromRenderbuffer;
                cmd.args.blitFromRenderbuffer.renderbuffer = rbD->renderbuffer;
                cmd.args.blitFromRenderbuffer.w = size.width();
                cmd.args.blitFromRenderbuffer.h = size.height();
                cmd.args.blitFromRenderbuffer.target = depthResolveTexD->target;
                cmd.args.blitFromRenderbuffer.dstTexture = depthResolveTexD->texture;
                cmd.args.blitFromRenderbuffer.dstLevel = 0;
                cmd.args.blitFromRenderbuffer.dstLayer = 0;
                cmd.args.blitFromRenderbuffer.isDepthStencil = true;
            } else if (caps.glesMultisampleRenderToTexture) {
                // Nothing to do, resolving into depthResolveTexture() is automatic.
            } else {
                QGles2Texture *depthTexD = QRHI_RES(QGles2Texture, rtTex->m_desc.depthTexture());
                const int resolveCount = depthTexD->arraySize() >= 2 ? depthTexD->arraySize() : 1;
                for (int resolveIdx = 0; resolveIdx < resolveCount; ++resolveIdx) {
                    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
                    cmd.cmd = QGles2CommandBuffer::Command::BlitFromTexture;
                    cmd.args.blitFromTexture.srcTarget = depthTexD->target;
                    cmd.args.blitFromTexture.srcTexture = depthTexD->texture;
                    cmd.args.blitFromTexture.srcLevel = 0;
                    cmd.args.blitFromTexture.srcLayer = resolveIdx;
                    cmd.args.blitFromTexture.w = size.width();
                    cmd.args.blitFromTexture.h = size.height();
                    cmd.args.blitFromTexture.dstTarget = depthResolveTexD->target;
                    cmd.args.blitFromTexture.dstTexture = depthResolveTexD->texture;
                    cmd.args.blitFromTexture.dstLevel = 0;
                    cmd.args.blitFromTexture.dstLayer = resolveIdx;
                    cmd.args.blitFromTexture.isDepthStencil = true;
                }
            }
        }

        const bool mayDiscardDepthStencil =
            (rtTex->m_desc.depthStencilBuffer()
             || (rtTex->m_desc.depthTexture() && rtTex->m_flags.testFlag(QRhiTextureRenderTarget::DoNotStoreDepthStencilContents)))
            && !rtTex->m_desc.depthResolveTexture();
        if (mayDiscardDepthStencil) {
            QGles2CommandBuffer::Command &cmd(cbD->commands.get());
            cmd.cmd = QGles2CommandBuffer::Command::InvalidateFramebuffer;
            cmd.args.invalidateFramebuffer.fbo = rtTex->framebuffer;
            if (caps.needsDepthStencilCombinedAttach) {
                cmd.args.invalidateFramebuffer.attCount = 1;
                cmd.args.invalidateFramebuffer.att[0] = GL_DEPTH_STENCIL_ATTACHMENT;
            } else {
                cmd.args.invalidateFramebuffer.attCount = 2;
                cmd.args.invalidateFramebuffer.att[0] = GL_DEPTH_ATTACHMENT;
                cmd.args.invalidateFramebuffer.att[1] = GL_STENCIL_ATTACHMENT;
            }
        }
    }

    cbD->recordingPass = QGles2CommandBuffer::NoPass;
    cbD->currentTarget = nullptr;

    if (resourceUpdates)
        enqueueResourceUpdates(cb, resourceUpdates);
}

//  from src/gui/rhi/qrhigles2.cpp, line 2007, as _ZN9QRhiGles219setGraphicsPipelineEP17QRhiCommandBufferP20QRhiGraphicsPipeline
inline void QRhiGles2::setGraphicsPipeline(QRhiCommandBuffer *cb, QRhiGraphicsPipeline *ps)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);
    QGles2GraphicsPipeline *psD = QRHI_RES(QGles2GraphicsPipeline, ps);
    const bool pipelineChanged = cbD->currentGraphicsPipeline != ps || cbD->currentPipelineGeneration != psD->generation;

    if (pipelineChanged) {
        cbD->currentGraphicsPipeline = ps;
        cbD->currentComputePipeline = nullptr;
        cbD->currentPipelineGeneration = psD->generation;
        if (psD->lastUsedInFrameNo != frameNo) {
            psD->lastUsedInFrameNo = frameNo;
            psD->currentSrb = nullptr;
            psD->currentSrbGeneration = 0;
        }

        QGles2CommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QGles2CommandBuffer::Command::BindGraphicsPipeline;
        cmd.args.bindGraphicsPipeline.ps = ps;
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 2206, as _ZN9QRhiGles211setViewportEP17QRhiCommandBufferRK12QRhiViewport
inline void QRhiGles2::setViewport(QRhiCommandBuffer *cb, const QRhiViewport &viewport)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);

    const std::array<float, 4> r = viewport.viewport();
    // A negative width or height is an error. A negative x or y is not.
    if (r[2] < 0.0f || r[3] < 0.0f)
        return;

    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::Viewport;
    cmd.args.viewport.x = r[0];
    cmd.args.viewport.y = r[1];
    cmd.args.viewport.w = r[2];
    cmd.args.viewport.h = r[3];
    cmd.args.viewport.d0 = viewport.minDepth();
    cmd.args.viewport.d1 = viewport.maxDepth();
}

//  from src/gui/rhi/qrhigles2.cpp, line 2226, as _ZN9QRhiGles210setScissorEP17QRhiCommandBufferRK11QRhiScissor
inline void QRhiGles2::setScissor(QRhiCommandBuffer *cb, const QRhiScissor &scissor)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);

    const std::array<int, 4> r = scissor.scissor();
    // A negative width or height is an error. A negative x or y is not.
    if (r[2] < 0 || r[3] < 0)
        return;

    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::Scissor;
    cmd.args.scissor.x = r[0];
    cmd.args.scissor.y = r[1];
    cmd.args.scissor.w = r[2];
    cmd.args.scissor.h = r[3];
}

//  from src/gui/rhi/qrhigles2.cpp, line 2244, as _ZN9QRhiGles217setBlendConstantsEP17QRhiCommandBufferRK6QColor
inline void QRhiGles2::setBlendConstants(QRhiCommandBuffer *cb, const QColor &c)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);

    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::BlendConstants;
    cmd.args.blendConstants.r = c.redF();
    cmd.args.blendConstants.g = c.greenF();
    cmd.args.blendConstants.b = c.blueF();
    cmd.args.blendConstants.a = c.alphaF();
}

//  from src/gui/rhi/qrhigles2.cpp, line 2257, as _ZN9QRhiGles213setStencilRefEP17QRhiCommandBufferj
inline void QRhiGles2::setStencilRef(QRhiCommandBuffer *cb, quint32 refValue)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);

    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::StencilRef;
    cmd.args.stencilRef.ref = refValue;
    cmd.args.stencilRef.ps = cbD->currentGraphicsPipeline;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2268, as _ZN9QRhiGles214setShadingRateEP17QRhiCommandBufferRK5QSize
inline void QRhiGles2::setShadingRate(QRhiCommandBuffer *cb, const QSize &coarsePixelSize)
{
    Q_UNUSED(cb);
    Q_UNUSED(coarsePixelSize);
}

//  from src/gui/rhi/qrhigles2.cpp, line 2274, as _ZN9QRhiGles24drawEP17QRhiCommandBufferjjjj
inline void QRhiGles2::draw(QRhiCommandBuffer *cb, quint32 vertexCount,
                     quint32 instanceCount, quint32 firstVertex, quint32 firstInstance)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);

    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::Draw;
    cmd.args.draw.ps = cbD->currentGraphicsPipeline;
    cmd.args.draw.vertexCount = vertexCount;
    cmd.args.draw.firstVertex = firstVertex;
    cmd.args.draw.instanceCount = instanceCount;
    cmd.args.draw.baseInstance = firstInstance;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2289, as _ZN9QRhiGles211drawIndexedEP17QRhiCommandBufferjjjij
inline void QRhiGles2::drawIndexed(QRhiCommandBuffer *cb, quint32 indexCount,
                            quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset, quint32 firstInstance)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);

    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::DrawIndexed;
    cmd.args.drawIndexed.ps = cbD->currentGraphicsPipeline;
    cmd.args.drawIndexed.indexCount = indexCount;
    cmd.args.drawIndexed.firstIndex = firstIndex;
    cmd.args.drawIndexed.instanceCount = instanceCount;
    cmd.args.drawIndexed.baseInstance = firstInstance;
    cmd.args.drawIndexed.baseVertex = vertexOffset;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2305, as _ZN9QRhiGles212drawIndirectEP17QRhiCommandBufferP10QRhiBufferjjj
inline void QRhiGles2::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer *indirectBuffer,
                             quint32 indirectBufferOffset, quint32 drawCount, quint32 stride)
{
    if (!caps.drawIndirect)
        return;

    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);

    QGles2Buffer *indirectBufD = QRHI_RES(QGles2Buffer, indirectBuffer);

    if (cbD->passNeedsResourceTracking) {
        QRhiPassResourceTracker &passResTracker(cbD->passResTrackers[cbD->currentPassResTrackerIndex]);
        trackedRegisterBuffer(&passResTracker, indirectBufD,
                              QRhiPassResourceTracker::BufIndirectDraw,
                              QRhiPassResourceTracker::BufIndirectDrawStage);
    }

    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::DrawIndirect;
    cmd.args.drawIndirect.ps = cbD->currentGraphicsPipeline;
    cmd.args.drawIndirect.buffer = indirectBufD->buffer;
    cmd.args.drawIndirect.offset = indirectBufferOffset;
    cmd.args.drawIndirect.drawCount = drawCount;
    cmd.args.drawIndirect.stride = stride;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2332, as _ZN9QRhiGles219drawIndexedIndirectEP17QRhiCommandBufferP10QRhiBufferjjj
inline void QRhiGles2::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer *indirectBuffer,
                                    quint32 indirectBufferOffset, quint32 drawCount, quint32 stride)
{
    if (!caps.drawIndirect)
        return;

    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::RenderPass);

    QGles2Buffer *indirectBufD = QRHI_RES(QGles2Buffer, indirectBuffer);

    if (cbD->passNeedsResourceTracking) {
        QRhiPassResourceTracker &passResTracker(cbD->passResTrackers[cbD->currentPassResTrackerIndex]);
        trackedRegisterBuffer(&passResTracker, indirectBufD,
                              QRhiPassResourceTracker::BufIndirectDraw,
                              QRhiPassResourceTracker::BufIndirectDrawStage);
    }

    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::DrawIndexedIndirect;
    cmd.args.drawIndexedIndirect.ps = cbD->currentGraphicsPipeline;
    cmd.args.drawIndexedIndirect.buffer = indirectBufD->buffer;
    cmd.args.drawIndexedIndirect.offset = indirectBufferOffset;
    cmd.args.drawIndexedIndirect.drawCount = drawCount;
    cmd.args.drawIndexedIndirect.stride = stride;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2359, as _ZN9QRhiGles214debugMarkBeginEP17QRhiCommandBufferRK10QByteArray
inline void QRhiGles2::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray &name)
{
    if (!debugMarkers)
        return;

    Q_UNUSED(cb);
    Q_UNUSED(name);
}

//  from src/gui/rhi/qrhigles2.cpp, line 2368, as _ZN9QRhiGles212debugMarkEndEP17QRhiCommandBuffer
inline void QRhiGles2::debugMarkEnd(QRhiCommandBuffer *cb)
{
    if (!debugMarkers)
        return;

    Q_UNUSED(cb);
}

//  from src/gui/rhi/qrhigles2.cpp, line 2376, as _ZN9QRhiGles212debugMarkMsgEP17QRhiCommandBufferRK10QByteArray
inline void QRhiGles2::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray &msg)
{
    if (!debugMarkers)
        return;

    Q_UNUSED(cb);
    Q_UNUSED(msg);
}

//  from src/gui/rhi/qrhigles2.cpp, line 5241, as _ZN9QRhiGles216beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE
inline void QRhiGles2::beginComputePass(QRhiCommandBuffer *cb,
                                 QRhiResourceUpdateBatch *resourceUpdates,
                                 QRhiCommandBuffer::BeginPassFlags)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::NoPass);

    if (resourceUpdates)
        enqueueResourceUpdates(cb, resourceUpdates);

    enqueueBarriersForPass(cbD);

    cbD->recordingPass = QGles2CommandBuffer::ComputePass;

    cbD->resetCachedState();
}

//  from src/gui/rhi/qrhigles2.cpp, line 5258, as _ZN9QRhiGles214endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiGles2::endComputePass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::ComputePass);

    cbD->recordingPass = QGles2CommandBuffer::NoPass;

    if (resourceUpdates)
        enqueueResourceUpdates(cb, resourceUpdates);
}

//  from src/gui/rhi/qrhigles2.cpp, line 5269, as _ZN9QRhiGles218setComputePipelineEP17QRhiCommandBufferP19QRhiComputePipeline
inline void QRhiGles2::setComputePipeline(QRhiCommandBuffer *cb, QRhiComputePipeline *ps)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::ComputePass);
    QGles2ComputePipeline *psD = QRHI_RES(QGles2ComputePipeline, ps);
    const bool pipelineChanged = cbD->currentComputePipeline != ps || cbD->currentPipelineGeneration != psD->generation;

    if (pipelineChanged) {
        cbD->currentGraphicsPipeline = nullptr;
        cbD->currentComputePipeline = ps;
        cbD->currentPipelineGeneration = psD->generation;
        if (psD->lastUsedInFrameNo != frameNo) {
            psD->lastUsedInFrameNo = frameNo;
            psD->currentSrb = nullptr;
            psD->currentSrbGeneration = 0;
        }

        QGles2CommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QGles2CommandBuffer::Command::BindComputePipeline;
        cmd.args.bindComputePipeline.ps = ps;
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 2385, as _ZN9QRhiGles213nativeHandlesEP17QRhiCommandBuffer
inline const QRhiNativeHandles *QRhiGles2::nativeHandles(QRhiCommandBuffer *cb)
{
    Q_UNUSED(cb);
    return nullptr;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2401, as _ZN9QRhiGles213beginExternalEP17QRhiCommandBuffer
inline void QRhiGles2::beginExternal(QRhiCommandBuffer *cb)
{
    if (ofr.active) {
        Q_ASSERT(!currentSwapChain);
        if (!ensureContext())
            return;
    } else {
        Q_ASSERT(currentSwapChain);
        if (!ensureContext(currentSwapChain->surface))
            return;
    }

    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);

    if (cbD->recordingPass == QGles2CommandBuffer::ComputePass
            && !cbD->computePassState.writtenResources.isEmpty())
    {
        QGles2CommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QGles2CommandBuffer::Command::Barrier;
        cmd.args.barrier.barriers = GL_ALL_BARRIER_BITS;
    }

    executeCommandBuffer(cbD);

    cbD->resetCommands();

    // ARRAY_BUFFER and SHADER_STORAGE_BUFFER are context state, not vertex
    // array object state, so going back to object 0 does not clear them.
    if (vao)
        f->glBindVertexArray(0);
    f->glBindBuffer(GL_ARRAY_BUFFER, 0);
    f->glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0);
    if (caps.compute)
        f->glBindBuffer(GL_SHADER_STORAGE_BUFFER, 0);
}

//  from src/gui/rhi/qrhigles2.cpp, line 2458, as _ZN9QRhiGles220lastCompletedGpuTimeEP17QRhiCommandBuffer
inline double QRhiGles2::lastCompletedGpuTime(QRhiCommandBuffer *cb)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    return cbD->lastGpuTime;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1361, as _ZNK9QRhiGles221supportedShadingRatesEi
inline QList<QSize> QRhiGles2::supportedShadingRates(int sampleCount) const
{
    Q_UNUSED(sampleCount);
    return { QSize(1, 1) };
}

//  from src/gui/rhi/qrhigles2.cpp, line 1377, as _ZNK9QRhiGles213ubufAlignmentEv
inline int QRhiGles2::ubufAlignment() const
{
    // No real uniform buffers are used so no need to pretend there is any
    // alignment requirement.
    return 1;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1384, as _ZNK9QRhiGles218isYUpInFramebufferEv
inline bool QRhiGles2::isYUpInFramebuffer() const
{
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1389, as _ZNK9QRhiGles210isYUpInNDCEv
inline bool QRhiGles2::isYUpInNDC() const
{
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1394, as _ZNK9QRhiGles220isClipDepthZeroToOneEv
inline bool QRhiGles2::isClipDepthZeroToOne() const
{
    return false;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1399, as _ZNK9QRhiGles219clipSpaceCorrMatrixEv
inline QMatrix4x4 QRhiGles2::clipSpaceCorrMatrix() const
{
    return QMatrix4x4(); // identity
}

//  from src/gui/rhi/qrhigles2.cpp, line 1632, as _ZNK9QRhiGles218isFeatureSupportedEN4QRhi7FeatureE
inline bool QRhiGles2::isFeatureSupported(QRhi::Feature feature) const
{
    switch (feature) {
    case QRhi::MultisampleTexture:
        return caps.multisampledTexture;
    case QRhi::MultisampleRenderBuffer:
        return caps.msaaRenderBuffer;
    case QRhi::DebugMarkers:
        return false;
    case QRhi::Timestamps:
        return caps.timestamps;
    case QRhi::Instancing:
        return caps.instancing;
    case QRhi::CustomInstanceStepRate:
        return false;
    case QRhi::PrimitiveRestart:
        return caps.fixedIndexPrimitiveRestart;
    case QRhi::NonDynamicUniformBuffers:
        return true;
    case QRhi::NonFourAlignedEffectiveIndexBufferOffset:
        return true;
    case QRhi::NPOTTextureRepeat:
        return caps.npotTextureFull;
    case QRhi::RedOrAlpha8IsRed:
        return caps.coreProfile;
    case QRhi::ElementIndexUint:
        return caps.elementIndexUint;
    case QRhi::Compute:
        return caps.compute;
    case QRhi::WideLines:
        return !caps.coreProfile;
    case QRhi::VertexShaderPointSize:
        return true;
    case QRhi::BaseVertex:
        return caps.baseVertex;
    case QRhi::BaseInstance:
        // The glDraw*BaseInstance variants of draw calls are not in GLES 3.2,
        // so won't bother, even though they would be available in GL 4.2+.
        // Furthermore, not supporting this avoids having to deal with the
        // gl_InstanceID vs gl_InstanceIndex mess in shaders and in the shader
        // transpiling pipeline.
        return false;
    case QRhi::TriangleFanTopology:
        return true;
    case QRhi::ReadBackNonUniformBuffer:
        return !caps.gles || caps.properMapBuffer;
    case QRhi::ReadBackNonBaseMipLevel:
        return caps.nonBaseLevelFramebufferTexture;
    case QRhi::TexelFetch:
        return caps.texelFetch;
    case QRhi::RenderToNonBaseMipLevel:
        return caps.nonBaseLevelFramebufferTexture;
    case QRhi::IntAttributes:
        return caps.intAttributes;
    case QRhi::ScreenSpaceDerivatives:
        return caps.screenSpaceDerivatives;
    case QRhi::ReadBackAnyTextureFormat:
        return false;
    case QRhi::PipelineCacheDataLoadSave:
        return caps.programBinary;
    case QRhi::ImageDataStride:
        return caps.unpackRowLength;
    case QRhi::RenderBufferImport:
        return true;
    case QRhi::ThreeDimensionalTextures:
        return caps.texture3D;
    case QRhi::RenderTo3DTextureSlice:
        return caps.texture3D;
    case QRhi::TextureArrays:
        return caps.maxTextureArraySize > 0;
    case QRhi::Tessellation:
        return caps.tessellation;
    case QRhi::GeometryShader:
        return caps.geometryShader;
    case QRhi::TextureArrayRange:
        return false;
    case QRhi::NonFillPolygonMode:
        return !caps.gles;
    case QRhi::OneDimensionalTextures:
        return caps.texture1D;
    case QRhi::OneDimensionalTextureMipmaps:
        return caps.texture1D;
    case QRhi::HalfAttributes:
        return caps.halfAttributes;
    case QRhi::RenderToOneDimensionalTexture:
        return caps.texture1D;
    case QRhi::ThreeDimensionalTextureMipmaps:
        return caps.texture3D;
    case QRhi::MultiView:
        return caps.multiView && caps.maxTextureArraySize > 0;
    case QRhi::TextureViewFormat:
        return false;
    case QRhi::ResolveDepthStencil:
        return true;
    case QRhi::VariableRateShading:
        return false;
    case QRhi::VariableRateShadingMap:
    case QRhi::VariableRateShadingMapWithTexture:
        return false;
    case QRhi::PerRenderTargetBlending:
        return caps.perRenderTargetBlending;
    case QRhi::SampleVariables:
        return caps.sampleVariables;
    case QRhi::InstanceIndexIncludesBaseInstance:
        return false; // because BaseInstance is always false
    case QRhi::DepthClamp:
        return caps.depthClamp;
    case QRhi::DrawIndirect:
        return caps.drawIndirect;
    case QRhi::DrawIndirectMulti:
        return caps.drawIndirectMulti;
    case QRhi::ShaderDrawParameters:
        return caps.shaderDrawParameters;
    default:
        Q_UNREACHABLE_RETURN(false);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 1750, as _ZNK9QRhiGles213resourceLimitEN4QRhi13ResourceLimitE
inline int QRhiGles2::resourceLimit(QRhi::ResourceLimit limit) const
{
    switch (limit) {
    case QRhi::TextureSizeMin:
        return 1;
    case QRhi::TextureSizeMax:
        return caps.maxTextureSize;
    case QRhi::MaxColorAttachments:
        return caps.maxDrawBuffers;
    case QRhi::FramesInFlight:
        // From our perspective. What the GL impl does internally is another
        // question, but that's out of our hands and does not concern us here.
        return 1;
    case QRhi::MaxAsyncReadbackFrames:
        return 1;
    case QRhi::MaxThreadGroupsPerDimension:
        return caps.maxThreadGroupsPerDimension;
    case QRhi::MaxThreadsPerThreadGroup:
        return caps.maxThreadsPerThreadGroup;
    case QRhi::MaxThreadGroupX:
        return caps.maxThreadGroupsX;
    case QRhi::MaxThreadGroupY:
        return caps.maxThreadGroupsY;
    case QRhi::MaxThreadGroupZ:
        return caps.maxThreadGroupsZ;
    case QRhi::TextureArraySizeMax:
        return 2048;
    case QRhi::MaxUniformBufferRange:
        return int(qMin<qint64>(INT_MAX, caps.maxUniformVectors * qint64(16)));
    case QRhi::MaxVertexInputs:
        return caps.maxVertexInputs;
    case QRhi::MaxVertexOutputs:
        return caps.maxVertexOutputs;
    case QRhi::ShadingRateImageTileSize:
        return 0;
    default:
        Q_UNREACHABLE_RETURN(0);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 1790, as _ZN9QRhiGles213nativeHandlesEv
inline const QRhiNativeHandles *QRhiGles2::nativeHandles()
{
    return &nativeHandlesStruct;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1795, as _ZNK9QRhiGles210driverInfoEv
inline QRhiDriverInfo QRhiGles2::driverInfo() const
{
    return driverInfoStruct;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1800, as _ZN9QRhiGles210statisticsEv
inline QRhiStats QRhiGles2::statistics()
{
    QRhiStats result;
    result.totalPipelineCreationTime = totalPipelineCreationTime();
    return result;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1807, as _ZN9QRhiGles235makeThreadLocalNativeContextCurrentEv
inline bool QRhiGles2::makeThreadLocalNativeContextCurrent()
{
    if (inFrame && !ofr.active)
        return ensureContext(currentSwapChain->surface);
    else
        return ensureContext();
}

//  from src/gui/rhi/qrhigles2.cpp, line 1815, as _ZN9QRhiGles220setQueueSubmitParamsEP17QRhiNativeHandles
inline void QRhiGles2::setQueueSubmitParams(QRhiNativeHandles *)
{
    // not applicable
}

//  from src/gui/rhi/qrhigles2.cpp, line 1820, as _ZN9QRhiGles222releaseCachedResourcesEv
inline void QRhiGles2::releaseCachedResources()
{
    if (!ensureContext())
        return;

    for (uint shader : std::as_const(m_shaderCache))
        f->glDeleteShader(shader);

    m_shaderCache.clear();

    m_pipelineCache.clear();
}

//  from src/gui/rhi/qrhigles2.cpp, line 1833, as _ZNK9QRhiGles212isDeviceLostEv
inline bool QRhiGles2::isDeviceLost() const
{
    return contextLost;
}

//  from src/gui/rhi/qrhigles2.cpp, line 694, as _ZNK9QRhiGles223evaluateFallbackSurfaceEv
inline QSurface *QRhiGles2::evaluateFallbackSurface() const
{
    // With Apple's deprecated OpenGL support we need to minimize the usage of
    // QOffscreenSurface since delicate problems can pop up with
    // NSOpenGLContext and drawables.
#if defined(Q_OS_MACOS)
    return maybeWindow && maybeWindow->handle() ? static_cast<QSurface *>(maybeWindow) : fallbackSurface;
#else
    return fallbackSurface;
#endif
}

//  from src/gui/rhi/qrhigles2.cpp, line 1321, as _ZN9QRhiGles223executeDeferredReleasesEv
inline void QRhiGles2::executeDeferredReleases()
{
    for (int i = releaseQueue.size() - 1; i >= 0; --i) {
        const QRhiGles2::DeferredReleaseEntry &e(releaseQueue[i]);
        switch (e.type) {
        case QRhiGles2::DeferredReleaseEntry::Buffer:
            f->glDeleteBuffers(1, &e.buffer.buffer);
            break;
        case QRhiGles2::DeferredReleaseEntry::Pipeline:
            f->glDeleteProgram(e.pipeline.program);
            break;
        case QRhiGles2::DeferredReleaseEntry::Texture:
            f->glDeleteTextures(1, &e.texture.texture);
            break;
        case QRhiGles2::DeferredReleaseEntry::RenderBuffer:
            f->glDeleteRenderbuffers(1, &e.renderbuffer.renderbuffer);
            f->glDeleteRenderbuffers(1, &e.renderbuffer.renderbuffer2);
            break;
        case QRhiGles2::DeferredReleaseEntry::TextureRenderTarget:
            f->glDeleteFramebuffers(1, &e.textureRenderTarget.framebuffer);
            f->glDeleteTextures(1, &e.textureRenderTarget.nonMsaaThrowawayDepthTexture);
            break;
        default:
            Q_UNREACHABLE();
            break;
        }
        releaseQueue.removeAt(i);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5038, as _ZN9QRhiGles222enqueueBarriersForPassEP19QGles2CommandBuffer
inline void QRhiGles2::enqueueBarriersForPass(QGles2CommandBuffer *cbD)
{
    cbD->passResTrackers.emplace_back();
    cbD->currentPassResTrackerIndex = cbD->passResTrackers.size() - 1;
    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::BarriersForPass;
    cmd.args.barriersForPass.trackerIndex = cbD->currentPassResTrackerIndex;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5418, as _ZNK9QRhiGles217glslVersionsToTryEv
inline QList<QShaderVersion> QRhiGles2::glslVersionsToTry() const
{
    QList<int> versionsToTry;
    if (caps.gles) {
        if (caps.ctxMajor > 3 || (caps.ctxMajor == 3 && caps.ctxMinor >= 2)) {
            versionsToTry << 320 << 310 << 300 << 100;
        } else if (caps.ctxMajor == 3 && caps.ctxMinor == 1) {
            versionsToTry << 310 << 300 << 100;
        } else if (caps.ctxMajor == 3 && caps.ctxMinor == 0) {
            versionsToTry << 300 << 100;
        } else {
            versionsToTry << 100;
        }
    } else {
        if (caps.ctxMajor > 4 || (caps.ctxMajor == 4 && caps.ctxMinor >= 6)) {
            versionsToTry << 460 << 450 << 440 << 430 << 420 << 410 << 400 << 330 << 150 << 140 << 130;
        } else if (caps.ctxMajor == 4 && caps.ctxMinor == 5) {
            versionsToTry << 450 << 440 << 430 << 420 << 410 << 400 << 330 << 150 << 140 << 130;
        } else if (caps.ctxMajor == 4 && caps.ctxMinor == 4) {
            versionsToTry << 440 << 430 << 420 << 410 << 400 << 330 << 150 << 140 << 130;
        } else if (caps.ctxMajor == 4 && caps.ctxMinor == 3) {
            versionsToTry << 430 << 420 << 410 << 400 << 330 << 150 << 140 << 130;
        } else if (caps.ctxMajor == 4 && caps.ctxMinor == 2) {
            versionsToTry << 420 << 410 << 400 << 330 << 150 << 140 << 130;
        } else if (caps.ctxMajor == 4 && caps.ctxMinor == 1) {
            versionsToTry << 410 << 400 << 330 << 150 << 140 << 130;
        } else if (caps.ctxMajor == 4 && caps.ctxMinor == 0) {
            versionsToTry << 400 << 330 << 150 << 140 << 130;
        } else if (caps.ctxMajor == 3 && caps.ctxMinor == 3) {
            versionsToTry << 330 << 150 << 140 << 130;
        } else if (caps.ctxMajor == 3 && caps.ctxMinor == 2) {
            versionsToTry << 150 << 140 << 130;
        } else if (caps.ctxMajor == 3 && caps.ctxMinor == 1) {
            versionsToTry << 140 << 130;
        } else if (caps.ctxMajor == 3 && caps.ctxMinor == 0) {
            versionsToTry << 130;
        }
        if (!caps.coreProfile)
            versionsToTry << 120;
    }

    const QShaderVersion::Flags flags = caps.gles ? QShaderVersion::GlslEs : QShaderVersion::Flags();
    QList<QShaderVersion> versions;
    versions.reserve(versionsToTry.size());
    for (int v : std::as_const(versionsToTry))
        versions.append(QShaderVersion(v, flags));
    return versions;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5569, as _ZN9QRhiGles211linkProgramEj
inline bool QRhiGles2::linkProgram(GLuint program)
{
    f->glLinkProgram(program);
    GLint linked = 0;
    f->glGetProgramiv(program, GL_LINK_STATUS, &linked);
    if (!linked) {
        GLint infoLogLength = 0;
        f->glGetProgramiv(program, GL_INFO_LOG_LENGTH, &infoLogLength);
        QByteArray log;
        if (infoLogLength > 1) {
            GLsizei length = 0;
            log.resize(infoLogLength);
            f->glGetProgramInfoLog(program, infoLogLength, &length, log.data());
        }
        qWarning("Failed to link shader program: %s", log.constData());
        return false;
    }
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5695, as _ZN9QRhiGles234sanityCheckVertexFragmentInterfaceERK18QShaderDescriptionS2_
inline void QRhiGles2::sanityCheckVertexFragmentInterface(const QShaderDescription &vsDesc, const QShaderDescription &fsDesc)
{
    if (!vsDesc.isValid() || !fsDesc.isValid())
        return;

    // Print a warning if the fragment shader input for a given location uses a
    // name that does not match the vertex shader output at the same location.
    // This is not an error with any other API and not with GLSL >= 330 either,
    // but matters for older GLSL code that has no location qualifiers.
    const auto vsOutputs = vsDesc.outputVariables();
    const auto fsInputs = fsDesc.inputVariables();
    for (const QShaderDescription::InOutVariable &outVar : vsOutputs) {
        for (const QShaderDescription::InOutVariable &inVar : fsInputs) {
            if (inVar.location == outVar.location) {
                if (inVar.name != outVar.name) {
                    qWarning("Vertex output name '%s' does not match fragment input '%s'. "
                             "This should be avoided because it causes problems with older GLSL versions.",
                             outVar.name.constData(), inVar.name.constData());
                }
                break;
            }
        }
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5720, as _ZNK9QRhiGles231isProgramBinaryDiskCacheEnabledEv
inline bool QRhiGles2::isProgramBinaryDiskCacheEnabled() const
{
    static QOpenGLProgramBinarySupportCheckWrapper checker;
    return checker.get(ctx)->isSupported();
}

//  from src/gui/rhi/qrhigles2.cpp, line 5853, as _ZN9QRhiGles222trySaveToPipelineCacheEjRK10QByteArrayb
inline void QRhiGles2::trySaveToPipelineCache(GLuint program, const QByteArray &cacheKey, bool force)
{
    // This handles our own simulated "pipeline cache". (specific to QRhi, not
    // shared with legacy QOpenGL* stuff)

    if (caps.programBinary && (force || !m_pipelineCache.contains(cacheKey))) {
        GLint blobSize = 0;
        f->glGetProgramiv(program, GL_PROGRAM_BINARY_LENGTH, &blobSize);
        QByteArray blob(blobSize, Qt::Uninitialized);
        GLint outSize = 0;
        GLenum binaryFormat = 0;
        f->glGetProgramBinary(program, blobSize, &outSize, &binaryFormat, blob.data());
        if (blobSize == outSize)
            m_pipelineCache.insert(cacheKey, { binaryFormat, blob });
    }
}
//  -----------------------------------------------------------------------

//  A QRhiGles2 that Python can take functions over in. Every QRhiGles2
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQRhiGles2Call0)(const void *, int, int *);
typedef void (*CuteQRhiGles2Call1)(const void *, int *);
typedef void * (*CuteQRhiGles2Call2)(const void *, int *);
typedef void * (*CuteQRhiGles2Call3)(const void *, int *);
typedef void * (*CuteQRhiGles2Call4)(const void *, int *);
typedef void * (*CuteQRhiGles2Call5)(const void *, int, int, quint32, int *);
typedef void * (*CuteQRhiGles2Call6)(const void *, int, const QSize *, int, int, int, int *);
typedef void * (*CuteQRhiGles2Call7)(const void *, int, const QSize *, int, int, int, int, int *);
typedef void * (*CuteQRhiGles2Call8)(const void *, int, int, int, int, int, int, int *);
typedef void * (*CuteQRhiGles2Call9)(const void *, const QRhiTextureRenderTargetDescription *, int, int *);
typedef void * (*CuteQRhiGles2Call10)(const void *, int *);
typedef void * (*CuteQRhiGles2Call11)(const void *, int *);
typedef int (*CuteQRhiGles2Call12)(const void *, QRhiSwapChain *, int, int *);
typedef int (*CuteQRhiGles2Call13)(const void *, QRhiSwapChain *, int, int *);
typedef int (*CuteQRhiGles2Call14)(const void *, QRhiCommandBuffer **, int, int *);
typedef int (*CuteQRhiGles2Call15)(const void *, int, int *);
typedef int (*CuteQRhiGles2Call16)(const void *, int *);
typedef void (*CuteQRhiGles2Call17)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int *);
typedef void (*CuteQRhiGles2Call18)(const void *, QRhiCommandBuffer *, QRhiRenderTarget *, const QColor *, const QRhiDepthStencilClearValue *, QRhiResourceUpdateBatch *, int, int *);
typedef void (*CuteQRhiGles2Call19)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int *);
typedef void (*CuteQRhiGles2Call20)(const void *, QRhiCommandBuffer *, QRhiGraphicsPipeline *, int *);
typedef void (*CuteQRhiGles2Call21)(const void *, QRhiCommandBuffer *, QRhiShaderResourceBindings *, int, const QRhiCommandBuffer::DynamicOffset *, int *);
typedef void (*CuteQRhiGles2Call22)(const void *, QRhiCommandBuffer *, int, int, const QRhiCommandBuffer::VertexInput *, QRhiBuffer *, quint32, int, int *);
typedef void (*CuteQRhiGles2Call23)(const void *, QRhiCommandBuffer *, const QRhiViewport *, int *);
typedef void (*CuteQRhiGles2Call24)(const void *, QRhiCommandBuffer *, const QRhiScissor *, int *);
typedef void (*CuteQRhiGles2Call25)(const void *, QRhiCommandBuffer *, const QColor *, int *);
typedef void (*CuteQRhiGles2Call26)(const void *, QRhiCommandBuffer *, quint32, int *);
typedef void (*CuteQRhiGles2Call27)(const void *, QRhiCommandBuffer *, const QSize *, int *);
typedef void (*CuteQRhiGles2Call28)(const void *, QRhiCommandBuffer *, quint32, quint32, quint32, quint32, int *);
typedef void (*CuteQRhiGles2Call29)(const void *, QRhiCommandBuffer *, quint32, quint32, quint32, qint32, quint32, int *);
typedef void (*CuteQRhiGles2Call30)(const void *, QRhiCommandBuffer *, QRhiBuffer *, quint32, quint32, quint32, int *);
typedef void (*CuteQRhiGles2Call31)(const void *, QRhiCommandBuffer *, QRhiBuffer *, quint32, quint32, quint32, int *);
typedef void (*CuteQRhiGles2Call32)(const void *, QRhiCommandBuffer *, const QByteArray *, int *);
typedef void (*CuteQRhiGles2Call33)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiGles2Call34)(const void *, QRhiCommandBuffer *, const QByteArray *, int *);
typedef void (*CuteQRhiGles2Call35)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int, int *);
typedef void (*CuteQRhiGles2Call36)(const void *, QRhiCommandBuffer *, QRhiResourceUpdateBatch *, int *);
typedef void (*CuteQRhiGles2Call37)(const void *, QRhiCommandBuffer *, QRhiComputePipeline *, int *);
typedef void (*CuteQRhiGles2Call38)(const void *, QRhiCommandBuffer *, int, int, int, int *);
typedef void * (*CuteQRhiGles2Call39)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiGles2Call40)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQRhiGles2Call41)(const void *, QRhiCommandBuffer *, int *);
typedef double (*CuteQRhiGles2Call42)(const void *, QRhiCommandBuffer *, int *);
typedef const QList<int> * (*CuteQRhiGles2Call43)(const void *, int *);
typedef const QList<QSize> * (*CuteQRhiGles2Call44)(const void *, int, int *);
typedef int (*CuteQRhiGles2Call45)(const void *, int *);
typedef bool (*CuteQRhiGles2Call46)(const void *, int *);
typedef bool (*CuteQRhiGles2Call47)(const void *, int *);
typedef bool (*CuteQRhiGles2Call48)(const void *, int *);
typedef const QMatrix4x4 * (*CuteQRhiGles2Call49)(const void *, int *);
typedef bool (*CuteQRhiGles2Call50)(const void *, int, int, int *);
typedef bool (*CuteQRhiGles2Call51)(const void *, int, int *);
typedef int (*CuteQRhiGles2Call52)(const void *, int, int *);
typedef void * (*CuteQRhiGles2Call53)(const void *, int *);
typedef const QRhiDriverInfo * (*CuteQRhiGles2Call54)(const void *, int *);
typedef const QRhiStats * (*CuteQRhiGles2Call55)(const void *, int *);
typedef bool (*CuteQRhiGles2Call56)(const void *, int *);
typedef void (*CuteQRhiGles2Call57)(const void *, QRhiNativeHandles *, int *);
typedef void (*CuteQRhiGles2Call58)(const void *, int *);
typedef bool (*CuteQRhiGles2Call59)(const void *, int *);
typedef const QByteArray * (*CuteQRhiGles2Call60)(const void *, int *);
typedef void (*CuteQRhiGles2Call61)(const void *, const QByteArray *, int *);
typedef const QList<QRhiAdapter *> * (*CuteQRhiGles2Call62)(const void *, QRhiNativeHandles *, int *);
class CuteQRhiGles2 : public QRhiGles2 {
public:
  using QRhiGles2::QRhiGles2;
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

  //  bool QRhiGles2::create(QRhi::Flags flags)
  bool create(QRhi::Flags flags) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call0 cuteCall = reinterpret_cast<CuteQRhiGles2Call0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::create(flags);
  }

  //  void QRhiGles2::destroy()
  void destroy() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call1 cuteCall = reinterpret_cast<CuteQRhiGles2Call1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::destroy();
  }

  //  QRhiGraphicsPipeline *QRhiGles2::createGraphicsPipeline()
  QRhiGraphicsPipeline *createGraphicsPipeline() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call2 cuteCall = reinterpret_cast<CuteQRhiGles2Call2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiGraphicsPipeline *>(cuteGiven);
    }
    return QRhiGles2::createGraphicsPipeline();
  }

  //  QRhiComputePipeline *QRhiGles2::createComputePipeline()
  QRhiComputePipeline *createComputePipeline() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call3 cuteCall = reinterpret_cast<CuteQRhiGles2Call3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiComputePipeline *>(cuteGiven);
    }
    return QRhiGles2::createComputePipeline();
  }

  //  QRhiShaderResourceBindings *QRhiGles2::createShaderResourceBindings()
  QRhiShaderResourceBindings *createShaderResourceBindings() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call4 cuteCall = reinterpret_cast<CuteQRhiGles2Call4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiShaderResourceBindings *>(cuteGiven);
    }
    return QRhiGles2::createShaderResourceBindings();
  }

  //  QRhiBuffer *QRhiGles2::createBuffer(QRhiBuffer::Type type,
  //      QRhiBuffer::UsageFlags usage, quint32 size)
  QRhiBuffer *createBuffer(
      QRhiBuffer::Type type,
      QRhiBuffer::UsageFlags usage,
      quint32 size) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call5 cuteCall = reinterpret_cast<CuteQRhiGles2Call5>(taken[5]);
      void * cuteGiven = cuteCall(this, static_cast<int>(type), static_cast<int>(usage.toInt()), size, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiBuffer *>(cuteGiven);
    }
    return QRhiGles2::createBuffer(type, usage, size);
  }

  //  QRhiRenderBuffer
  //      *QRhiGles2::createRenderBuffer(QRhiRenderBuffer::Type type, const
  //      QSize &pixelSize, int sampleCount, QRhiRenderBuffer::Flags flags,
  //      QRhiTexture::Format backingFormatHint)
  QRhiRenderBuffer *createRenderBuffer(
      QRhiRenderBuffer::Type type,
      const QSize &pixelSize,
      int sampleCount,
      QRhiRenderBuffer::Flags flags,
      QRhiTexture::Format backingFormatHint) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call6 cuteCall = reinterpret_cast<CuteQRhiGles2Call6>(taken[6]);
      void * cuteGiven = cuteCall(this, static_cast<int>(type), &pixelSize, sampleCount, static_cast<int>(flags.toInt()), static_cast<int>(backingFormatHint), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiRenderBuffer *>(cuteGiven);
    }
    return QRhiGles2::createRenderBuffer(type, pixelSize, sampleCount, flags, backingFormatHint);
  }

  //  QRhiTexture *QRhiGles2::createTexture(QRhiTexture::Format format,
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
      CuteQRhiGles2Call7 cuteCall = reinterpret_cast<CuteQRhiGles2Call7>(taken[7]);
      void * cuteGiven = cuteCall(this, static_cast<int>(format), &pixelSize, depth, arraySize, sampleCount, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiTexture *>(cuteGiven);
    }
    return QRhiGles2::createTexture(format, pixelSize, depth, arraySize, sampleCount, flags);
  }

  //  QRhiSampler *QRhiGles2::createSampler(QRhiSampler::Filter magFilter,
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
      CuteQRhiGles2Call8 cuteCall = reinterpret_cast<CuteQRhiGles2Call8>(taken[8]);
      void * cuteGiven = cuteCall(this, static_cast<int>(magFilter), static_cast<int>(minFilter), static_cast<int>(mipmapMode), static_cast<int>(u), static_cast<int>(v), static_cast<int>(w), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiSampler *>(cuteGiven);
    }
    return QRhiGles2::createSampler(magFilter, minFilter, mipmapMode, u, v, w);
  }

  //  QRhiTextureRenderTarget *QRhiGles2::createTextureRenderTarget(const
  //      QRhiTextureRenderTargetDescription &desc,
  //      QRhiTextureRenderTarget::Flags flags)
  QRhiTextureRenderTarget *createTextureRenderTarget(
      const QRhiTextureRenderTargetDescription &desc,
      QRhiTextureRenderTarget::Flags flags) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call9 cuteCall = reinterpret_cast<CuteQRhiGles2Call9>(taken[9]);
      void * cuteGiven = cuteCall(this, &desc, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhiTextureRenderTarget *>(cuteGiven);
    }
    return QRhiGles2::createTextureRenderTarget(desc, flags);
  }

  //  QRhiShadingRateMap *QRhiGles2::createShadingRateMap()
  QRhiShadingRateMap *createShadingRateMap() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call10 cuteCall = reinterpret_cast<CuteQRhiGles2Call10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiShadingRateMap *>(cuteGiven);
    }
    return QRhiGles2::createShadingRateMap();
  }

  //  QRhiSwapChain *QRhiGles2::createSwapChain()
  QRhiSwapChain *createSwapChain() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call11 cuteCall = reinterpret_cast<CuteQRhiGles2Call11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiSwapChain *>(cuteGiven);
    }
    return QRhiGles2::createSwapChain();
  }

  //  QRhi::FrameOpResult QRhiGles2::beginFrame(QRhiSwapChain *swapChain,
  //      QRhi::BeginFrameFlags flags)
  QRhi::FrameOpResult beginFrame(
      QRhiSwapChain *swapChain,
      QRhi::BeginFrameFlags flags) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call12 cuteCall = reinterpret_cast<CuteQRhiGles2Call12>(taken[12]);
      int cuteGiven = cuteCall(this, swapChain, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiGles2::beginFrame(swapChain, flags);
  }

  //  QRhi::FrameOpResult QRhiGles2::endFrame(QRhiSwapChain *swapChain,
  //      QRhi::EndFrameFlags flags)
  QRhi::FrameOpResult endFrame(
      QRhiSwapChain *swapChain,
      QRhi::EndFrameFlags flags) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call13 cuteCall = reinterpret_cast<CuteQRhiGles2Call13>(taken[13]);
      int cuteGiven = cuteCall(this, swapChain, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiGles2::endFrame(swapChain, flags);
  }

  //  QRhi::FrameOpResult QRhiGles2::beginOffscreenFrame(QRhiCommandBuffer
  //      **cb, QRhi::BeginFrameFlags flags)
  QRhi::FrameOpResult beginOffscreenFrame(
      QRhiCommandBuffer **cb,
      QRhi::BeginFrameFlags flags) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call14 cuteCall = reinterpret_cast<CuteQRhiGles2Call14>(taken[14]);
      int cuteGiven = cuteCall(this, cb, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiGles2::beginOffscreenFrame(cb, flags);
  }

  //  QRhi::FrameOpResult QRhiGles2::endOffscreenFrame(QRhi::EndFrameFlags
  //      flags)
  QRhi::FrameOpResult endOffscreenFrame(QRhi::EndFrameFlags flags) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call15 cuteCall = reinterpret_cast<CuteQRhiGles2Call15>(taken[15]);
      int cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiGles2::endOffscreenFrame(flags);
  }

  //  QRhi::FrameOpResult QRhiGles2::finish()
  QRhi::FrameOpResult finish() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call16 cuteCall = reinterpret_cast<CuteQRhiGles2Call16>(taken[16]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhi::FrameOpResult>(cuteGiven);
    }
    return QRhiGles2::finish();
  }

  //  void QRhiGles2::resourceUpdate(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates)
  void resourceUpdate(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call17 cuteCall = reinterpret_cast<CuteQRhiGles2Call17>(taken[17]);
      cuteCall(this, cb, resourceUpdates, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::resourceUpdate(cb, resourceUpdates);
  }

  //  void QRhiGles2::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call18 cuteCall = reinterpret_cast<CuteQRhiGles2Call18>(taken[18]);
      cuteCall(this, cb, rt, &colorClearValue, &depthStencilClearValue, resourceUpdates, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::beginPass(cb, rt, colorClearValue, depthStencilClearValue, resourceUpdates, flags);
  }

  //  void QRhiGles2::endPass(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates)
  void endPass(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call19 cuteCall = reinterpret_cast<CuteQRhiGles2Call19>(taken[19]);
      cuteCall(this, cb, resourceUpdates, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::endPass(cb, resourceUpdates);
  }

  //  void QRhiGles2::setGraphicsPipeline(QRhiCommandBuffer *cb,
  //      QRhiGraphicsPipeline *ps)
  void setGraphicsPipeline(
      QRhiCommandBuffer *cb,
      QRhiGraphicsPipeline *ps) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call20 cuteCall = reinterpret_cast<CuteQRhiGles2Call20>(taken[20]);
      cuteCall(this, cb, ps, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setGraphicsPipeline(cb, ps);
  }

  //  void QRhiGles2::setShaderResources(QRhiCommandBuffer *cb,
  //      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
  //      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
  void setShaderResources(
      QRhiCommandBuffer *cb,
      QRhiShaderResourceBindings *srb,
      int dynamicOffsetCount,
      const QRhiCommandBuffer::DynamicOffset *dynamicOffsets) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call21 cuteCall = reinterpret_cast<CuteQRhiGles2Call21>(taken[21]);
      cuteCall(this, cb, srb, dynamicOffsetCount, dynamicOffsets, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setShaderResources(cb, srb, dynamicOffsetCount, dynamicOffsets);
  }

  //  void QRhiGles2::setVertexInput(QRhiCommandBuffer *cb, int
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
      CuteQRhiGles2Call22 cuteCall = reinterpret_cast<CuteQRhiGles2Call22>(taken[22]);
      cuteCall(this, cb, startBinding, bindingCount, bindings, indexBuf, indexOffset, static_cast<int>(indexFormat), &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setVertexInput(cb, startBinding, bindingCount, bindings, indexBuf, indexOffset, indexFormat);
  }

  //  void QRhiGles2::setViewport(QRhiCommandBuffer *cb, const QRhiViewport
  //      &viewport)
  void setViewport(
      QRhiCommandBuffer *cb,
      const QRhiViewport &viewport) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call23 cuteCall = reinterpret_cast<CuteQRhiGles2Call23>(taken[23]);
      cuteCall(this, cb, &viewport, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setViewport(cb, viewport);
  }

  //  void QRhiGles2::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
  //      &scissor)
  void setScissor(
      QRhiCommandBuffer *cb,
      const QRhiScissor &scissor) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call24 cuteCall = reinterpret_cast<CuteQRhiGles2Call24>(taken[24]);
      cuteCall(this, cb, &scissor, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setScissor(cb, scissor);
  }

  //  void QRhiGles2::setBlendConstants(QRhiCommandBuffer *cb, const QColor
  //      &c)
  void setBlendConstants(QRhiCommandBuffer *cb, const QColor &c) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call25 cuteCall = reinterpret_cast<CuteQRhiGles2Call25>(taken[25]);
      cuteCall(this, cb, &c, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setBlendConstants(cb, c);
  }

  //  void QRhiGles2::setStencilRef(QRhiCommandBuffer *cb, quint32
  //      refValue)
  void setStencilRef(QRhiCommandBuffer *cb, quint32 refValue) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call26 cuteCall = reinterpret_cast<CuteQRhiGles2Call26>(taken[26]);
      cuteCall(this, cb, refValue, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setStencilRef(cb, refValue);
  }

  //  void QRhiGles2::setShadingRate(QRhiCommandBuffer *cb, const QSize
  //      &coarsePixelSize)
  void setShadingRate(
      QRhiCommandBuffer *cb,
      const QSize &coarsePixelSize) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call27 cuteCall = reinterpret_cast<CuteQRhiGles2Call27>(taken[27]);
      cuteCall(this, cb, &coarsePixelSize, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setShadingRate(cb, coarsePixelSize);
  }

  //  void QRhiGles2::draw(QRhiCommandBuffer *cb, quint32 vertexCount,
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
      CuteQRhiGles2Call28 cuteCall = reinterpret_cast<CuteQRhiGles2Call28>(taken[28]);
      cuteCall(this, cb, vertexCount, instanceCount, firstVertex, firstInstance, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::draw(cb, vertexCount, instanceCount, firstVertex, firstInstance);
  }

  //  void QRhiGles2::drawIndexed(QRhiCommandBuffer *cb, quint32
  //      indexCount, quint32 instanceCount, quint32 firstIndex, qint32
  //      vertexOffset, quint32 firstInstance)
  void drawIndexed(
      QRhiCommandBuffer *cb,
      quint32 indexCount,
      quint32 instanceCount,
      quint32 firstIndex,
      qint32 vertexOffset,
      quint32 firstInstance) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call29 cuteCall = reinterpret_cast<CuteQRhiGles2Call29>(taken[29]);
      cuteCall(this, cb, indexCount, instanceCount, firstIndex, vertexOffset, firstInstance, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::drawIndexed(cb, indexCount, instanceCount, firstIndex, vertexOffset, firstInstance);
  }

  //  void QRhiGles2::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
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
      CuteQRhiGles2Call30 cuteCall = reinterpret_cast<CuteQRhiGles2Call30>(taken[30]);
      cuteCall(this, cb, indirectBuffer, indirectBufferOffset, drawCount, stride, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::drawIndirect(cb, indirectBuffer, indirectBufferOffset, drawCount, stride);
  }

  //  void QRhiGles2::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer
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
      CuteQRhiGles2Call31 cuteCall = reinterpret_cast<CuteQRhiGles2Call31>(taken[31]);
      cuteCall(this, cb, indirectBuffer, indirectBufferOffset, drawCount, stride, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::drawIndexedIndirect(cb, indirectBuffer, indirectBufferOffset, drawCount, stride);
  }

  //  void QRhiGles2::debugMarkBegin(QRhiCommandBuffer *cb, const
  //      QByteArray &name)
  void debugMarkBegin(
      QRhiCommandBuffer *cb,
      const QByteArray &name) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call32 cuteCall = reinterpret_cast<CuteQRhiGles2Call32>(taken[32]);
      cuteCall(this, cb, &name, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::debugMarkBegin(cb, name);
  }

  //  void QRhiGles2::debugMarkEnd(QRhiCommandBuffer *cb)
  void debugMarkEnd(QRhiCommandBuffer *cb) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call33 cuteCall = reinterpret_cast<CuteQRhiGles2Call33>(taken[33]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::debugMarkEnd(cb);
  }

  //  void QRhiGles2::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray
  //      &msg)
  void debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray &msg) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call34 cuteCall = reinterpret_cast<CuteQRhiGles2Call34>(taken[34]);
      cuteCall(this, cb, &msg, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::debugMarkMsg(cb, msg);
  }

  //  void QRhiGles2::beginComputePass(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates,
  //      QRhiCommandBuffer::BeginPassFlags flags)
  void beginComputePass(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates,
      QRhiCommandBuffer::BeginPassFlags flags) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call35 cuteCall = reinterpret_cast<CuteQRhiGles2Call35>(taken[35]);
      cuteCall(this, cb, resourceUpdates, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::beginComputePass(cb, resourceUpdates, flags);
  }

  //  void QRhiGles2::endComputePass(QRhiCommandBuffer *cb,
  //      QRhiResourceUpdateBatch *resourceUpdates)
  void endComputePass(
      QRhiCommandBuffer *cb,
      QRhiResourceUpdateBatch *resourceUpdates) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call36 cuteCall = reinterpret_cast<CuteQRhiGles2Call36>(taken[36]);
      cuteCall(this, cb, resourceUpdates, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::endComputePass(cb, resourceUpdates);
  }

  //  void QRhiGles2::setComputePipeline(QRhiCommandBuffer *cb,
  //      QRhiComputePipeline *ps)
  void setComputePipeline(
      QRhiCommandBuffer *cb,
      QRhiComputePipeline *ps) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call37 cuteCall = reinterpret_cast<CuteQRhiGles2Call37>(taken[37]);
      cuteCall(this, cb, ps, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setComputePipeline(cb, ps);
  }

  //  void QRhiGles2::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
  void dispatch(QRhiCommandBuffer *cb, int x, int y, int z) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call38 cuteCall = reinterpret_cast<CuteQRhiGles2Call38>(taken[38]);
      cuteCall(this, cb, x, y, z, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::dispatch(cb, x, y, z);
  }

  //  const QRhiNativeHandles *QRhiGles2::nativeHandles(QRhiCommandBuffer
  //      *cb)
  const QRhiNativeHandles *nativeHandles(QRhiCommandBuffer *cb) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call39 cuteCall = reinterpret_cast<CuteQRhiGles2Call39>(taken[39]);
      void * cuteGiven = cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return static_cast<const QRhiNativeHandles *>(cuteGiven);
    }
    return QRhiGles2::nativeHandles(cb);
  }

  //  void QRhiGles2::beginExternal(QRhiCommandBuffer *cb)
  void beginExternal(QRhiCommandBuffer *cb) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call40 cuteCall = reinterpret_cast<CuteQRhiGles2Call40>(taken[40]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::beginExternal(cb);
  }

  //  void QRhiGles2::endExternal(QRhiCommandBuffer *cb)
  void endExternal(QRhiCommandBuffer *cb) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call41 cuteCall = reinterpret_cast<CuteQRhiGles2Call41>(taken[41]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::endExternal(cb);
  }

  //  double QRhiGles2::lastCompletedGpuTime(QRhiCommandBuffer *cb)
  double lastCompletedGpuTime(QRhiCommandBuffer *cb) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call42 cuteCall = reinterpret_cast<CuteQRhiGles2Call42>(taken[42]);
      double cuteGiven = cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::lastCompletedGpuTime(cb);
  }

  //  QList<int> QRhiGles2::supportedSampleCounts() const
  QList<int> supportedSampleCounts() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call43 cuteCall = reinterpret_cast<CuteQRhiGles2Call43>(taken[43]);
      const QList<int> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiGles2::supportedSampleCounts();
  }

  //  QList<QSize> QRhiGles2::supportedShadingRates(int sampleCount) const
  QList<QSize> supportedShadingRates(int sampleCount) const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call44 cuteCall = reinterpret_cast<CuteQRhiGles2Call44>(taken[44]);
      const QList<QSize> * cuteGiven = cuteCall(this, sampleCount, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiGles2::supportedShadingRates(sampleCount);
  }

  //  int QRhiGles2::ubufAlignment() const
  int ubufAlignment() const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call45 cuteCall = reinterpret_cast<CuteQRhiGles2Call45>(taken[45]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::ubufAlignment();
  }

  //  bool QRhiGles2::isYUpInFramebuffer() const
  bool isYUpInFramebuffer() const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call46 cuteCall = reinterpret_cast<CuteQRhiGles2Call46>(taken[46]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::isYUpInFramebuffer();
  }

  //  bool QRhiGles2::isYUpInNDC() const
  bool isYUpInNDC() const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call47 cuteCall = reinterpret_cast<CuteQRhiGles2Call47>(taken[47]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::isYUpInNDC();
  }

  //  bool QRhiGles2::isClipDepthZeroToOne() const
  bool isClipDepthZeroToOne() const override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call48 cuteCall = reinterpret_cast<CuteQRhiGles2Call48>(taken[48]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::isClipDepthZeroToOne();
  }

  //  QMatrix4x4 QRhiGles2::clipSpaceCorrMatrix() const
  QMatrix4x4 clipSpaceCorrMatrix() const override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call49 cuteCall = reinterpret_cast<CuteQRhiGles2Call49>(taken[49]);
      const QMatrix4x4 * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiGles2::clipSpaceCorrMatrix();
  }

  //  bool QRhiGles2::isTextureFormatSupported(QRhiTexture::Format format,
  //      QRhiTexture::Flags flags) const
  bool isTextureFormatSupported(
      QRhiTexture::Format format,
      QRhiTexture::Flags flags) const override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call50 cuteCall = reinterpret_cast<CuteQRhiGles2Call50>(taken[50]);
      bool cuteGiven = cuteCall(this, static_cast<int>(format), static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::isTextureFormatSupported(format, flags);
  }

  //  bool QRhiGles2::isFeatureSupported(QRhi::Feature feature) const
  bool isFeatureSupported(QRhi::Feature feature) const override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call51 cuteCall = reinterpret_cast<CuteQRhiGles2Call51>(taken[51]);
      bool cuteGiven = cuteCall(this, static_cast<int>(feature), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::isFeatureSupported(feature);
  }

  //  int QRhiGles2::resourceLimit(QRhi::ResourceLimit limit) const
  int resourceLimit(QRhi::ResourceLimit limit) const override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call52 cuteCall = reinterpret_cast<CuteQRhiGles2Call52>(taken[52]);
      int cuteGiven = cuteCall(this, static_cast<int>(limit), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::resourceLimit(limit);
  }

  //  const QRhiNativeHandles *QRhiGles2::nativeHandles()
  const QRhiNativeHandles *nativeHandles() override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call53 cuteCall = reinterpret_cast<CuteQRhiGles2Call53>(taken[53]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QRhiNativeHandles *>(cuteGiven);
    }
    return QRhiGles2::nativeHandles();
  }

  //  QRhiDriverInfo QRhiGles2::driverInfo() const
  QRhiDriverInfo driverInfo() const override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call54 cuteCall = reinterpret_cast<CuteQRhiGles2Call54>(taken[54]);
      const QRhiDriverInfo * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiGles2::driverInfo();
  }

  //  QRhiStats QRhiGles2::statistics()
  QRhiStats statistics() override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call55 cuteCall = reinterpret_cast<CuteQRhiGles2Call55>(taken[55]);
      const QRhiStats * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiGles2::statistics();
  }

  //  bool QRhiGles2::makeThreadLocalNativeContextCurrent()
  bool makeThreadLocalNativeContextCurrent() override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call56 cuteCall = reinterpret_cast<CuteQRhiGles2Call56>(taken[56]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::makeThreadLocalNativeContextCurrent();
  }

  //  void QRhiGles2::setQueueSubmitParams(QRhiNativeHandles *params)
  void setQueueSubmitParams(QRhiNativeHandles *params) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call57 cuteCall = reinterpret_cast<CuteQRhiGles2Call57>(taken[57]);
      cuteCall(this, params, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setQueueSubmitParams(params);
  }

  //  void QRhiGles2::releaseCachedResources()
  void releaseCachedResources() override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call58 cuteCall = reinterpret_cast<CuteQRhiGles2Call58>(taken[58]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::releaseCachedResources();
  }

  //  bool QRhiGles2::isDeviceLost() const
  bool isDeviceLost() const override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call59 cuteCall = reinterpret_cast<CuteQRhiGles2Call59>(taken[59]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRhiGles2::isDeviceLost();
  }

  //  QByteArray QRhiGles2::pipelineCacheData()
  QByteArray pipelineCacheData() override {
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call60 cuteCall = reinterpret_cast<CuteQRhiGles2Call60>(taken[60]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiGles2::pipelineCacheData();
  }

  //  void QRhiGles2::setPipelineCacheData(const QByteArray &data)
  void setPipelineCacheData(const QByteArray &data) override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call61 cuteCall = reinterpret_cast<CuteQRhiGles2Call61>(taken[61]);
      cuteCall(this, &data, &cuteHandled);
      if (cuteHandled) return;
    }
    QRhiGles2::setPipelineCacheData(data);
  }

  //  QRhi::AdapterList
  //      QRhiImplementation::enumerateAdaptersBeforeCreate(QRhiNativeHandl
  //      es *nativeHandles) const
  QRhi::AdapterList enumerateAdaptersBeforeCreate(
      QRhiNativeHandles *nativeHandles) const override {
    if (taken[62]) {
      int cuteHandled = 0;
      CuteQRhiGles2Call62 cuteCall = reinterpret_cast<CuteQRhiGles2Call62>(taken[62]);
      const QList<QRhiAdapter *> * cuteGiven = cuteCall(this, nativeHandles, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRhiImplementation::enumerateAdaptersBeforeCreate(nativeHandles);
  }
};

//  void QRhiGles2::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles27destroyEv(QRhiGles2 *self) {
  self->destroy();
}

//  QRhiGraphicsPipeline *QRhiGles2::createGraphicsPipeline()
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_ZN9QRhiGles222createGraphicsPipelineEv(
    QRhiGles2 *self) {
  return self->createGraphicsPipeline();
}

//  QRhiComputePipeline *QRhiGles2::createComputePipeline()
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_ZN9QRhiGles221createComputePipelineEv(
    QRhiGles2 *self) {
  return self->createComputePipeline();
}

//  QRhiShaderResourceBindings *QRhiGles2::createShaderResourceBindings()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_ZN9QRhiGles228createShaderResourceBindingsEv(
    QRhiGles2 *self) {
  return self->createShaderResourceBindings();
}

//  QRhiBuffer *QRhiGles2::createBuffer(QRhiBuffer::Type type,
//      QRhiBuffer::UsageFlags usage, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_ZN9QRhiGles212createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj(
    QRhiGles2 *self,
    QRhiBuffer::Type type,
    int usage,
    quint32 size) {
  return self->createBuffer(
      type,
      QFlags<QRhiBuffer::UsageFlag>::fromInt(usage),
      size);
}

//  QRhiRenderBuffer *QRhiGles2::createRenderBuffer(QRhiRenderBuffer::Type
//      type, const QSize &pixelSize, int sampleCount,
//      QRhiRenderBuffer::Flags flags, QRhiTexture::Format backingFormatHint)
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_ZN9QRhiGles218createRenderBufferEN16QRhiRenderBuffer4TypeERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE(
    QRhiGles2 *self,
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

//  QRhiTexture *QRhiGles2::createTexture(QRhiTexture::Format format, const
//      QSize &pixelSize, int depth, int arraySize, int sampleCount,
//      QRhiTexture::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZN9QRhiGles213createTextureEN11QRhiTexture6FormatERK5QSizeiii6QFlagsINS0_4FlagEE(
    QRhiGles2 *self,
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

//  QRhiSampler *QRhiGles2::createSampler(QRhiSampler::Filter magFilter,
//      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
//      QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
//      QRhiSampler::AddressMode w)
extern "C" Q_DECL_EXPORT
QRhiSampler *ritual_ZN9QRhiGles213createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_(
    QRhiGles2 *self,
    QRhiSampler::Filter magFilter,
    QRhiSampler::Filter minFilter,
    QRhiSampler::Filter mipmapMode,
    QRhiSampler::AddressMode u,
    QRhiSampler::AddressMode v,
    QRhiSampler::AddressMode w) {
  return self->createSampler(magFilter, minFilter, mipmapMode, u, v, w);
}

//  QRhiTextureRenderTarget *QRhiGles2::createTextureRenderTarget(const
//      QRhiTextureRenderTargetDescription &desc,
//      QRhiTextureRenderTarget::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_ZN9QRhiGles225createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE(
    QRhiGles2 *self,
    const QRhiTextureRenderTargetDescription *desc,
    int flags) {
  return self->createTextureRenderTarget(
      *desc,
      QFlags<QRhiTextureRenderTarget::Flag>::fromInt(flags));
}

//  QRhiShadingRateMap *QRhiGles2::createShadingRateMap()
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_ZN9QRhiGles220createShadingRateMapEv(
    QRhiGles2 *self) {
  return self->createShadingRateMap();
}

//  QRhiSwapChain *QRhiGles2::createSwapChain()
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_ZN9QRhiGles215createSwapChainEv(QRhiGles2 *self) {
  return self->createSwapChain();
}

//  QRhi::FrameOpResult QRhiGles2::finish()
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN9QRhiGles26finishEv(QRhiGles2 *self) {
  return self->finish();
}

//  void QRhiGles2::resourceUpdate(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles214resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->resourceUpdate(cb, resourceUpdates);
}

//  void QRhiGles2::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget *rt,
//      const QColor &colorClearValue, const QRhiDepthStencilClearValue
//      &depthStencilClearValue, QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles29beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiGles2 *self,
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

//  void QRhiGles2::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch
//      *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles27endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->endPass(cb, resourceUpdates);
}

//  void QRhiGles2::setGraphicsPipeline(QRhiCommandBuffer *cb,
//      QRhiGraphicsPipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles219setGraphicsPipelineEP17QRhiCommandBufferP20QRhiGraphicsPipeline(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiGraphicsPipeline *ps) {
  self->setGraphicsPipeline(cb, ps);
}

//  void QRhiGles2::setViewport(QRhiCommandBuffer *cb, const QRhiViewport
//      &viewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles211setViewportEP17QRhiCommandBufferRK12QRhiViewport(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QRhiViewport *viewport) {
  self->setViewport(cb, *viewport);
}

//  void QRhiGles2::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
//      &scissor)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles210setScissorEP17QRhiCommandBufferRK11QRhiScissor(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QRhiScissor *scissor) {
  self->setScissor(cb, *scissor);
}

//  void QRhiGles2::setBlendConstants(QRhiCommandBuffer *cb, const QColor &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles217setBlendConstantsEP17QRhiCommandBufferRK6QColor(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QColor *c) {
  self->setBlendConstants(cb, *c);
}

//  void QRhiGles2::setStencilRef(QRhiCommandBuffer *cb, quint32 refValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles213setStencilRefEP17QRhiCommandBufferj(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    quint32 refValue) {
  self->setStencilRef(cb, refValue);
}

//  void QRhiGles2::setShadingRate(QRhiCommandBuffer *cb, const QSize
//      &coarsePixelSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles214setShadingRateEP17QRhiCommandBufferRK5QSize(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QSize *coarsePixelSize) {
  self->setShadingRate(cb, *coarsePixelSize);
}

//  void QRhiGles2::draw(QRhiCommandBuffer *cb, quint32 vertexCount, quint32
//      instanceCount, quint32 firstVertex, quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles24drawEP17QRhiCommandBufferjjjj(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    quint32 vertexCount,
    quint32 instanceCount,
    quint32 firstVertex,
    quint32 firstInstance) {
  self->draw(cb, vertexCount, instanceCount, firstVertex, firstInstance);
}

//  void QRhiGles2::drawIndexed(QRhiCommandBuffer *cb, quint32 indexCount,
//      quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset,
//      quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles211drawIndexedEP17QRhiCommandBufferjjjij(
    QRhiGles2 *self,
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

//  void QRhiGles2::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles212drawIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiGles2 *self,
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

//  void QRhiGles2::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles219drawIndexedIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiGles2 *self,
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

//  void QRhiGles2::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles214debugMarkBeginEP17QRhiCommandBufferRK10QByteArray(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QByteArray *name) {
  self->debugMarkBegin(cb, *name);
}

//  void QRhiGles2::debugMarkEnd(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles212debugMarkEndEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  self->debugMarkEnd(cb);
}

//  void QRhiGles2::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray
//      &msg)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles212debugMarkMsgEP17QRhiCommandBufferRK10QByteArray(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QByteArray *msg) {
  self->debugMarkMsg(cb, *msg);
}

//  void QRhiGles2::beginComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles216beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->beginComputePass(
      cb,
      resourceUpdates,
      QFlags<QRhiCommandBuffer::BeginPassFlag>::fromInt(flags));
}

//  void QRhiGles2::endComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles214endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->endComputePass(cb, resourceUpdates);
}

//  void QRhiGles2::setComputePipeline(QRhiCommandBuffer *cb,
//      QRhiComputePipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles218setComputePipelineEP17QRhiCommandBufferP19QRhiComputePipeline(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiComputePipeline *ps) {
  self->setComputePipeline(cb, ps);
}

//  const QRhiNativeHandles *QRhiGles2::nativeHandles(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_ZN9QRhiGles213nativeHandlesEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  return self->nativeHandles(cb);
}

//  void QRhiGles2::beginExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles213beginExternalEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  self->beginExternal(cb);
}

//  double QRhiGles2::lastCompletedGpuTime(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
double ritual_ZN9QRhiGles220lastCompletedGpuTimeEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  return self->lastCompletedGpuTime(cb);
}

//  QList<QSize> QRhiGles2::supportedShadingRates(int sampleCount) const
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_ZNK9QRhiGles221supportedShadingRatesEi(
    const QRhiGles2 *self,
    int sampleCount) {
  return new QList<QSize>(self->supportedShadingRates(sampleCount));
}

//  int QRhiGles2::ubufAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QRhiGles213ubufAlignmentEv(const QRhiGles2 *self) {
  return self->ubufAlignment();
}

//  bool QRhiGles2::isYUpInFramebuffer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QRhiGles218isYUpInFramebufferEv(const QRhiGles2 *self) {
  return self->isYUpInFramebuffer();
}

//  bool QRhiGles2::isYUpInNDC() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QRhiGles210isYUpInNDCEv(const QRhiGles2 *self) {
  return self->isYUpInNDC();
}

//  bool QRhiGles2::isClipDepthZeroToOne() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QRhiGles220isClipDepthZeroToOneEv(const QRhiGles2 *self) {
  return self->isClipDepthZeroToOne();
}

//  QMatrix4x4 QRhiGles2::clipSpaceCorrMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK9QRhiGles219clipSpaceCorrMatrixEv(
    const QRhiGles2 *self) {
  return new QMatrix4x4(self->clipSpaceCorrMatrix());
}

//  bool QRhiGles2::isFeatureSupported(QRhi::Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QRhiGles218isFeatureSupportedEN4QRhi7FeatureE(
    const QRhiGles2 *self,
    QRhi::Feature feature) {
  return self->isFeatureSupported(feature);
}

//  int QRhiGles2::resourceLimit(QRhi::ResourceLimit limit) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QRhiGles213resourceLimitEN4QRhi13ResourceLimitE(
    const QRhiGles2 *self,
    QRhi::ResourceLimit limit) {
  return self->resourceLimit(limit);
}

//  const QRhiNativeHandles *QRhiGles2::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_ZN9QRhiGles213nativeHandlesEv(
    QRhiGles2 *self) {
  return self->nativeHandles();
}

//  QRhiDriverInfo QRhiGles2::driverInfo() const
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_ZNK9QRhiGles210driverInfoEv(const QRhiGles2 *self) {
  return new QRhiDriverInfo(self->driverInfo());
}

//  QRhiStats QRhiGles2::statistics()
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_ZN9QRhiGles210statisticsEv(QRhiGles2 *self) {
  return new QRhiStats(self->statistics());
}

//  bool QRhiGles2::makeThreadLocalNativeContextCurrent()
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QRhiGles235makeThreadLocalNativeContextCurrentEv(
    QRhiGles2 *self) {
  return self->makeThreadLocalNativeContextCurrent();
}

//  void QRhiGles2::setQueueSubmitParams(QRhiNativeHandles *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles220setQueueSubmitParamsEP17QRhiNativeHandles(
    QRhiGles2 *self,
    QRhiNativeHandles *params) {
  self->setQueueSubmitParams(params);
}

//  void QRhiGles2::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles222releaseCachedResourcesEv(QRhiGles2 *self) {
  self->releaseCachedResources();
}

//  bool QRhiGles2::isDeviceLost() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QRhiGles212isDeviceLostEv(const QRhiGles2 *self) {
  return self->isDeviceLost();
}

//  QSurface *QRhiGles2::evaluateFallbackSurface() const
extern "C" Q_DECL_EXPORT
QSurface *ritual_ZNK9QRhiGles223evaluateFallbackSurfaceEv(
    const QRhiGles2 *self) {
  return self->evaluateFallbackSurface();
}

//  void QRhiGles2::executeDeferredReleases()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles223executeDeferredReleasesEv(QRhiGles2 *self) {
  self->executeDeferredReleases();
}

//  void QRhiGles2::enqueueBarriersForPass(QGles2CommandBuffer *cbD)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles222enqueueBarriersForPassEP19QGles2CommandBuffer(
    QRhiGles2 *self,
    QGles2CommandBuffer *cbD) {
  self->enqueueBarriersForPass(cbD);
}

//  QList<QShaderVersion> QRhiGles2::glslVersionsToTry() const
extern "C" Q_DECL_EXPORT
QList<QShaderVersion> *ritual_ZNK9QRhiGles217glslVersionsToTryEv(
    const QRhiGles2 *self) {
  return new QList<QShaderVersion>(self->glslVersionsToTry());
}

//  bool QRhiGles2::linkProgram(GLuint program)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QRhiGles211linkProgramEj(QRhiGles2 *self, GLuint program) {
  return self->linkProgram(program);
}

//  void QRhiGles2::sanityCheckVertexFragmentInterface(const
//      QShaderDescription &vsDesc, const QShaderDescription &fsDesc)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles234sanityCheckVertexFragmentInterfaceERK18QShaderDescriptionS2_(
    QRhiGles2 *self,
    const QShaderDescription *vsDesc,
    const QShaderDescription *fsDesc) {
  self->sanityCheckVertexFragmentInterface(*vsDesc, *fsDesc);
}

//  bool QRhiGles2::isProgramBinaryDiskCacheEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QRhiGles231isProgramBinaryDiskCacheEnabledEv(
    const QRhiGles2 *self) {
  return self->isProgramBinaryDiskCacheEnabled();
}

//  void QRhiGles2::trySaveToPipelineCache(GLuint program, const QByteArray
//      &cacheKey, bool force)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles222trySaveToPipelineCacheEjRK10QByteArrayb(
    QRhiGles2 *self,
    GLuint program,
    const QByteArray *cacheKey,
    bool force) {
  self->trySaveToPipelineCache(program, *cacheKey, force);
}

//  a Python function taken by a CuteQRhiGles2, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiGles2(QRhiGles2 *self, const char *key, void *call) {
  return static_cast<CuteQRhiGles2 *>(self)->take(key, call);
}

//  QRhiShadingRateMap *QRhiGles2::createShadingRateMap()
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_own_ZN9QRhiGles220createShadingRateMapEv(
    QRhiGles2 *self) {
  return self->QRhiGles2::createShadingRateMap();
}

//  void QRhiGles2::setGraphicsPipeline(QRhiCommandBuffer *cb,
//      QRhiGraphicsPipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles219setGraphicsPipelineEP17QRhiCommandBufferP20QRhiGraphicsPipeline(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiGraphicsPipeline *ps) {
  self->QRhiGles2::setGraphicsPipeline(cb, ps);
}

//  void QRhiGles2::setViewport(QRhiCommandBuffer *cb, const QRhiViewport
//      &viewport)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles211setViewportEP17QRhiCommandBufferRK12QRhiViewport(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QRhiViewport *viewport) {
  self->QRhiGles2::setViewport(cb, *viewport);
}

//  void QRhiGles2::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
//      &scissor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles210setScissorEP17QRhiCommandBufferRK11QRhiScissor(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QRhiScissor *scissor) {
  self->QRhiGles2::setScissor(cb, *scissor);
}

//  void QRhiGles2::setBlendConstants(QRhiCommandBuffer *cb, const QColor &c)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles217setBlendConstantsEP17QRhiCommandBufferRK6QColor(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QColor *c) {
  self->QRhiGles2::setBlendConstants(cb, *c);
}

//  void QRhiGles2::setStencilRef(QRhiCommandBuffer *cb, quint32 refValue)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles213setStencilRefEP17QRhiCommandBufferj(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    quint32 refValue) {
  self->QRhiGles2::setStencilRef(cb, refValue);
}

//  void QRhiGles2::setShadingRate(QRhiCommandBuffer *cb, const QSize
//      &coarsePixelSize)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles214setShadingRateEP17QRhiCommandBufferRK5QSize(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QSize *coarsePixelSize) {
  self->QRhiGles2::setShadingRate(cb, *coarsePixelSize);
}

//  void QRhiGles2::draw(QRhiCommandBuffer *cb, quint32 vertexCount, quint32
//      instanceCount, quint32 firstVertex, quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles24drawEP17QRhiCommandBufferjjjj(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    quint32 vertexCount,
    quint32 instanceCount,
    quint32 firstVertex,
    quint32 firstInstance) {
  self->QRhiGles2::draw(
      cb,
      vertexCount,
      instanceCount,
      firstVertex,
      firstInstance);
}

//  void QRhiGles2::drawIndexed(QRhiCommandBuffer *cb, quint32 indexCount,
//      quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset,
//      quint32 firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles211drawIndexedEP17QRhiCommandBufferjjjij(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    quint32 indexCount,
    quint32 instanceCount,
    quint32 firstIndex,
    qint32 vertexOffset,
    quint32 firstInstance) {
  self->QRhiGles2::drawIndexed(
      cb,
      indexCount,
      instanceCount,
      firstIndex,
      vertexOffset,
      firstInstance);
}

//  void QRhiGles2::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles214debugMarkBeginEP17QRhiCommandBufferRK10QByteArray(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QByteArray *name) {
  self->QRhiGles2::debugMarkBegin(cb, *name);
}

//  void QRhiGles2::debugMarkEnd(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles212debugMarkEndEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  self->QRhiGles2::debugMarkEnd(cb);
}

//  void QRhiGles2::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray
//      &msg)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles212debugMarkMsgEP17QRhiCommandBufferRK10QByteArray(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    const QByteArray *msg) {
  self->QRhiGles2::debugMarkMsg(cb, *msg);
}

//  void QRhiGles2::setComputePipeline(QRhiCommandBuffer *cb,
//      QRhiComputePipeline *ps)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles218setComputePipelineEP17QRhiCommandBufferP19QRhiComputePipeline(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiComputePipeline *ps) {
  self->QRhiGles2::setComputePipeline(cb, ps);
}

//  const QRhiNativeHandles *QRhiGles2::nativeHandles(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_own_ZN9QRhiGles213nativeHandlesEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  return self->QRhiGles2::nativeHandles(cb);
}

//  double QRhiGles2::lastCompletedGpuTime(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
double ritual_own_ZN9QRhiGles220lastCompletedGpuTimeEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  return self->QRhiGles2::lastCompletedGpuTime(cb);
}

//  int QRhiGles2::ubufAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK9QRhiGles213ubufAlignmentEv(const QRhiGles2 *self) {
  return self->QRhiGles2::ubufAlignment();
}

//  bool QRhiGles2::isYUpInFramebuffer() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QRhiGles218isYUpInFramebufferEv(const QRhiGles2 *self) {
  return self->QRhiGles2::isYUpInFramebuffer();
}

//  bool QRhiGles2::isYUpInNDC() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QRhiGles210isYUpInNDCEv(const QRhiGles2 *self) {
  return self->QRhiGles2::isYUpInNDC();
}

//  bool QRhiGles2::isClipDepthZeroToOne() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QRhiGles220isClipDepthZeroToOneEv(
    const QRhiGles2 *self) {
  return self->QRhiGles2::isClipDepthZeroToOne();
}

//  QMatrix4x4 QRhiGles2::clipSpaceCorrMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_own_ZNK9QRhiGles219clipSpaceCorrMatrixEv(
    const QRhiGles2 *self) {
  return new QMatrix4x4(self->QRhiGles2::clipSpaceCorrMatrix());
}

//  bool QRhiGles2::isFeatureSupported(QRhi::Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QRhiGles218isFeatureSupportedEN4QRhi7FeatureE(
    const QRhiGles2 *self,
    QRhi::Feature feature) {
  return self->QRhiGles2::isFeatureSupported(feature);
}

//  int QRhiGles2::resourceLimit(QRhi::ResourceLimit limit) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK9QRhiGles213resourceLimitEN4QRhi13ResourceLimitE(
    const QRhiGles2 *self,
    QRhi::ResourceLimit limit) {
  return self->QRhiGles2::resourceLimit(limit);
}

//  const QRhiNativeHandles *QRhiGles2::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_own_ZN9QRhiGles213nativeHandlesEv(
    QRhiGles2 *self) {
  return self->QRhiGles2::nativeHandles();
}

//  QRhiDriverInfo QRhiGles2::driverInfo() const
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_own_ZNK9QRhiGles210driverInfoEv(
    const QRhiGles2 *self) {
  return new QRhiDriverInfo(self->QRhiGles2::driverInfo());
}

//  QRhiStats QRhiGles2::statistics()
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_own_ZN9QRhiGles210statisticsEv(QRhiGles2 *self) {
  return new QRhiStats(self->QRhiGles2::statistics());
}

//  void QRhiGles2::setQueueSubmitParams(QRhiNativeHandles *params)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles220setQueueSubmitParamsEP17QRhiNativeHandles(
    QRhiGles2 *self,
    QRhiNativeHandles *params) {
  self->QRhiGles2::setQueueSubmitParams(params);
}

//  bool QRhiGles2::isDeviceLost() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QRhiGles212isDeviceLostEv(const QRhiGles2 *self) {
  return self->QRhiGles2::isDeviceLost();
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#include <QtGui/qsurfaceformat.h>
#include <QtGui/rhi/qrhi_platform.h>

//  reads the data member QRhi::Flags QRhiGles2::rhiFlags
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles28rhiFlags(QRhiGles2 *self) {
  return static_cast<int>(self->rhiFlags.toInt());
}

//  writes the data member QRhi::Flags QRhiGles2::rhiFlags
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles28rhiFlags(QRhiGles2 *self, int value) {
  self->rhiFlags = QFlags<QRhi::Flag>::fromInt(value);
}

//  reads the data member QOpenGLContext * QRhiGles2::ctx
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_9QRhiGles23ctx(QRhiGles2 *self) {
  return self->ctx;
}

//  writes the data member QOpenGLContext * QRhiGles2::ctx
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles23ctx(QRhiGles2 *self, QOpenGLContext *value) {
  self->ctx = value;
}

//  reads the data member bool QRhiGles2::importedContext
extern "C" Q_DECL_EXPORT
bool ritual_get_9QRhiGles215importedContext(QRhiGles2 *self) {
  return self->importedContext;
}

//  writes the data member bool QRhiGles2::importedContext
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles215importedContext(QRhiGles2 *self, bool value) {
  self->importedContext = value;
}

//  reads the data member QSurfaceFormat QRhiGles2::requestedFormat
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_get_9QRhiGles215requestedFormat(QRhiGles2 *self) {
  return &self->requestedFormat;
}

//  writes the data member QSurfaceFormat QRhiGles2::requestedFormat
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles215requestedFormat(
    QRhiGles2 *self,
    const QSurfaceFormat *value) {
  self->requestedFormat = *value;
}

//  reads the data member QSurface * QRhiGles2::fallbackSurface
extern "C" Q_DECL_EXPORT
QSurface *ritual_get_9QRhiGles215fallbackSurface(QRhiGles2 *self) {
  return self->fallbackSurface;
}

//  writes the data member QSurface * QRhiGles2::fallbackSurface
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles215fallbackSurface(
    QRhiGles2 *self,
    QSurface *value) {
  self->fallbackSurface = value;
}

//  reads the data member QOpenGLContext * QRhiGles2::maybeShareContext
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_9QRhiGles217maybeShareContext(QRhiGles2 *self) {
  return self->maybeShareContext;
}

//  writes the data member QOpenGLContext * QRhiGles2::maybeShareContext
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles217maybeShareContext(
    QRhiGles2 *self,
    QOpenGLContext *value) {
  self->maybeShareContext = value;
}

//  reads the data member bool QRhiGles2::needsMakeCurrentDueToSwap
extern "C" Q_DECL_EXPORT
bool ritual_get_9QRhiGles225needsMakeCurrentDueToSwap(QRhiGles2 *self) {
  return self->needsMakeCurrentDueToSwap;
}

//  writes the data member bool QRhiGles2::needsMakeCurrentDueToSwap
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles225needsMakeCurrentDueToSwap(
    QRhiGles2 *self,
    bool value) {
  self->needsMakeCurrentDueToSwap = value;
}

//  reads the data member QOpenGLExtensions * QRhiGles2::f
extern "C" Q_DECL_EXPORT
QOpenGLExtensions *ritual_get_9QRhiGles21f(QRhiGles2 *self) {
  return self->f;
}

//  writes the data member QOpenGLExtensions * QRhiGles2::f
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles21f(QRhiGles2 *self, QOpenGLExtensions *value) {
  self->f = value;
}

//  reads the data member void (*)(GLenum, GLenum) QRhiGles2::glPolygonMode
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles213glPolygonMode(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glPolygonMode);
}

//  writes the data member void (*)(GLenum, GLenum) QRhiGles2::glPolygonMode
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles213glPolygonMode(QRhiGles2 *self, void *value) {
  self->glPolygonMode = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLint,
//      GLenum, GLenum, const void *) QRhiGles2::glTexImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles212glTexImage1D(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glTexImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLint,
//      GLenum, GLenum, const void *) QRhiGles2::glTexImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles212glTexImage1D(QRhiGles2 *self, void *value) {
  self->glTexImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLint, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei)
//      QRhiGles2::glTexStorage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles214glTexStorage1D(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glTexStorage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLsizei)
//      QRhiGles2::glTexStorage1D
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles214glTexStorage1D(QRhiGles2 *self, void *value) {
  self->glTexStorage1D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
//      GLenum, const GLvoid *) QRhiGles2::glTexSubImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles215glTexSubImage1D(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glTexSubImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
//      GLenum, const GLvoid *) QRhiGles2::glTexSubImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles215glTexSubImage1D(QRhiGles2 *self, void *value) {
  self->glTexSubImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei) QRhiGles2::glCopyTexSubImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles219glCopyTexSubImage1D(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glCopyTexSubImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei) QRhiGles2::glCopyTexSubImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles219glCopyTexSubImage1D(
    QRhiGles2 *self,
    void *value) {
  self->glCopyTexSubImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLint,
//      GLsizei, const GLvoid *) QRhiGles2::glCompressedTexImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles222glCompressedTexImage1D(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glCompressedTexImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLint,
//      GLsizei, const GLvoid *) QRhiGles2::glCompressedTexImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles222glCompressedTexImage1D(
    QRhiGles2 *self,
    void *value) {
  self->glCompressedTexImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLsizei, GLint, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
//      GLsizei, const GLvoid *) QRhiGles2::glCompressedTexSubImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles225glCompressedTexSubImage1D(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glCompressedTexSubImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
//      GLsizei, const GLvoid *) QRhiGles2::glCompressedTexSubImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles225glCompressedTexSubImage1D(
    QRhiGles2 *self,
    void *value) {
  self->glCompressedTexSubImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
//      QRhiGles2::glFramebufferTexture1D
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles222glFramebufferTexture1D(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glFramebufferTexture1D);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
//      QRhiGles2::glFramebufferTexture1D
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles222glFramebufferTexture1D(
    QRhiGles2 *self,
    void *value) {
  self->glFramebufferTexture1D = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLuint, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLint, GLint,
//      GLsizei) QRhiGles2::glFramebufferTextureMultiviewOVR
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles232glFramebufferTextureMultiviewOVR(
    QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glFramebufferTextureMultiviewOVR);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLint, GLint,
//      GLsizei) QRhiGles2::glFramebufferTextureMultiviewOVR
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles232glFramebufferTextureMultiviewOVR(
    QRhiGles2 *self,
    void *value) {
  self->glFramebufferTextureMultiviewOVR = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLint, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLenum) QRhiGles2::glQueryCounter
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles214glQueryCounter(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glQueryCounter);
}

//  writes the data member void (*)(GLuint, GLenum) QRhiGles2::glQueryCounter
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles214glQueryCounter(QRhiGles2 *self, void *value) {
  self->glQueryCounter = reinterpret_cast<void (*)(GLuint, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, quint64 *)
//      QRhiGles2::glGetQueryObjectui64v
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles221glGetQueryObjectui64v(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glGetQueryObjectui64v);
}

//  writes the data member void (*)(GLuint, GLenum, quint64 *)
//      QRhiGles2::glGetQueryObjectui64v
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles221glGetQueryObjectui64v(
    QRhiGles2 *self,
    void *value) {
  self->glGetQueryObjectui64v = reinterpret_cast<void (*)(GLuint, GLenum, quint64 *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QRhiGles2::glObjectLabel
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles213glObjectLabel(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glObjectLabel);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QRhiGles2::glObjectLabel
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles213glObjectLabel(QRhiGles2 *self, void *value) {
  self->glObjectLabel = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei, const GLchar *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint,
//      GLsizei) QRhiGles2::glFramebufferTexture2DMultisampleEXT
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles236glFramebufferTexture2DMultisampleEXT(
    QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glFramebufferTexture2DMultisampleEXT);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint,
//      GLsizei) QRhiGles2::glFramebufferTexture2DMultisampleEXT
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles236glFramebufferTexture2DMultisampleEXT(
    QRhiGles2 *self,
    void *value) {
  self->glFramebufferTexture2DMultisampleEXT = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLuint, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLint, GLsizei,
//      GLint, GLsizei)
//      QRhiGles2::glFramebufferTextureMultisampleMultiviewOVR
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles243glFramebufferTextureMultisampleMultiviewOVR(
    QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glFramebufferTextureMultisampleMultiviewOVR);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLint, GLsizei,
//      GLint, GLsizei)
//      QRhiGles2::glFramebufferTextureMultisampleMultiviewOVR
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles243glFramebufferTextureMultisampleMultiviewOVR(
    QRhiGles2 *self,
    void *value) {
  self->glFramebufferTextureMultisampleMultiviewOVR = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLint, GLsizei, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)
//      QRhiGles2::glRenderbufferStorageMultisampleEXT
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles235glRenderbufferStorageMultisampleEXT(
    QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glRenderbufferStorageMultisampleEXT);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei) QRhiGles2::glRenderbufferStorageMultisampleEXT
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles235glRenderbufferStorageMultisampleEXT(
    QRhiGles2 *self,
    void *value) {
  self->glRenderbufferStorageMultisampleEXT = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, const void *, GLsizei, GLsizei)
//      QRhiGles2::glMultiDrawArraysIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles225glMultiDrawArraysIndirect(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glMultiDrawArraysIndirect);
}

//  writes the data member void (*)(GLenum, const void *, GLsizei, GLsizei)
//      QRhiGles2::glMultiDrawArraysIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles225glMultiDrawArraysIndirect(
    QRhiGles2 *self,
    void *value) {
  self->glMultiDrawArraysIndirect = reinterpret_cast<void (*)(GLenum, const void *, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const void *, GLsizei,
//      GLsizei) QRhiGles2::glMultiDrawElementsIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiGles227glMultiDrawElementsIndirect(QRhiGles2 *self) {
  return reinterpret_cast<void *>(self->glMultiDrawElementsIndirect);
}

//  writes the data member void (*)(GLenum, GLenum, const void *, GLsizei,
//      GLsizei) QRhiGles2::glMultiDrawElementsIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles227glMultiDrawElementsIndirect(
    QRhiGles2 *self,
    void *value) {
  self->glMultiDrawElementsIndirect = reinterpret_cast<void (*)(GLenum, GLenum, const void *, GLsizei, GLsizei)>(value);
}

//  reads the data member uint QRhiGles2::vao
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles23vao(QRhiGles2 *self) {
  return self->vao;
}

//  writes the data member uint QRhiGles2::vao
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles23vao(QRhiGles2 *self, uint value) {
  self->vao = value;
}

//  reads the data member QGles2SwapChain * QRhiGles2::currentSwapChain
extern "C" Q_DECL_EXPORT
QGles2SwapChain *ritual_get_9QRhiGles216currentSwapChain(QRhiGles2 *self) {
  return self->currentSwapChain;
}

//  writes the data member QGles2SwapChain * QRhiGles2::currentSwapChain
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles216currentSwapChain(
    QRhiGles2 *self,
    QGles2SwapChain *value) {
  self->currentSwapChain = value;
}

//  reads the data member QList<int> QRhiGles2::supportedSampleCountList
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_9QRhiGles224supportedSampleCountList(
    QRhiGles2 *self) {
  return &self->supportedSampleCountList;
}

//  writes the data member QList<int> QRhiGles2::supportedSampleCountList
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles224supportedSampleCountList(
    QRhiGles2 *self,
    const QList<int> *value) {
  self->supportedSampleCountList = *value;
}

//  reads the data member QRhiGles2NativeHandles
//      QRhiGles2::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
QRhiGles2NativeHandles *ritual_get_9QRhiGles219nativeHandlesStruct(
    QRhiGles2 *self) {
  return &self->nativeHandlesStruct;
}

//  writes the data member QRhiGles2NativeHandles
//      QRhiGles2::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles219nativeHandlesStruct(
    QRhiGles2 *self,
    const QRhiGles2NativeHandles *value) {
  self->nativeHandlesStruct = *value;
}

//  reads the data member QRhiDriverInfo QRhiGles2::driverInfoStruct
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_get_9QRhiGles216driverInfoStruct(QRhiGles2 *self) {
  return &self->driverInfoStruct;
}

//  writes the data member QRhiDriverInfo QRhiGles2::driverInfoStruct
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles216driverInfoStruct(
    QRhiGles2 *self,
    const QRhiDriverInfo *value) {
  self->driverInfoStruct = *value;
}

//  reads the data member bool QRhiGles2::contextLost
extern "C" Q_DECL_EXPORT
bool ritual_get_9QRhiGles211contextLost(QRhiGles2 *self) {
  return self->contextLost;
}

//  writes the data member bool QRhiGles2::contextLost
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles211contextLost(QRhiGles2 *self, bool value) {
  self->contextLost = value;
}

//  reads the data member uint QRhiGles2::frameNo
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles27frameNo(QRhiGles2 *self) {
  return self->frameNo;
}

//  writes the data member uint QRhiGles2::frameNo
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles27frameNo(QRhiGles2 *self, uint value) {
  self->frameNo = value;
}

//  reads the data member QList<DeferredReleaseEntry> QRhiGles2::releaseQueue
extern "C" Q_DECL_EXPORT
QList<QRhiGles2::DeferredReleaseEntry> *ritual_get_9QRhiGles212releaseQueue(
    QRhiGles2 *self) {
  return &self->releaseQueue;
}

//  writes the data member QList<DeferredReleaseEntry>
//      QRhiGles2::releaseQueue
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles212releaseQueue(
    QRhiGles2 *self,
    const QList<QRhiGles2::DeferredReleaseEntry> *value) {
  self->releaseQueue = *value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(opengl)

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

//  from src/gui/rhi/qrhigles2.cpp, line 434, as local:qrhigles2.cpp:GL_TEXTURE_EXTERNAL_OES
#define GL_TEXTURE_EXTERNAL_OES           0x8D65

//  from src/gui/rhi/qrhigles2.cpp, line 674, as local:qrhigles2.cpp:currentSurfaceForCurrentContext
static inline QSurface *currentSurfaceForCurrentContext(QOpenGLContext *ctx)
{
    static const bool doNotTrustCurrentContext =
        qEnvironmentVariableIntValue("QT_GL_BROKEN_CONTEXT_TRACKING") != 0;
    if (doNotTrustCurrentContext)
        return nullptr; // -> makeCurrent all the time -> may have perf. implications

    if (QOpenGLContext::currentContext() != ctx)
        return nullptr;

    QSurface *currentSurface = ctx->surface();
    if (!currentSurface)
        return nullptr;

    if (currentSurface->surfaceClass() == QSurface::Window && !currentSurface->surfaceHandle())
        return nullptr;

    return currentSurface;
}

//  from src/gui/rhi/qrhigles2.cpp, line 744, as local:qrhigles2.cpp:toGlCompressedTextureFormat
static inline GLenum toGlCompressedTextureFormat(QRhiTexture::Format format, QRhiTexture::Flags flags)
{
    const bool srgb = flags.testFlag(QRhiTexture::sRGB);
    switch (format) {
    case QRhiTexture::BC1:
        return srgb ? 0x8C4C : 0x83F0;
    case QRhiTexture::BC2:
        return srgb ? 0x8C4E : 0x83F2;
    case QRhiTexture::BC3:
        return srgb ? 0x8C4F : 0x83F3;

    case QRhiTexture::ETC2_RGB8:
        return srgb ? 0x9275 : 0x9274;
    case QRhiTexture::ETC2_RGB8A1:
        return srgb ? 0x9277 : 0x9276;
    case QRhiTexture::ETC2_RGBA8:
        return srgb ? 0x9279 : 0x9278;

    case QRhiTexture::ASTC_4x4:
        return srgb ? 0x93D0 : 0x93B0;
    case QRhiTexture::ASTC_5x4:
        return srgb ? 0x93D1 : 0x93B1;
    case QRhiTexture::ASTC_5x5:
        return srgb ? 0x93D2 : 0x93B2;
    case QRhiTexture::ASTC_6x5:
        return srgb ? 0x93D3 : 0x93B3;
    case QRhiTexture::ASTC_6x6:
        return srgb ? 0x93D4 : 0x93B4;
    case QRhiTexture::ASTC_8x5:
        return srgb ? 0x93D5 : 0x93B5;
    case QRhiTexture::ASTC_8x6:
        return srgb ? 0x93D6 : 0x93B6;
    case QRhiTexture::ASTC_8x8:
        return srgb ? 0x93D7 : 0x93B7;
    case QRhiTexture::ASTC_10x5:
        return srgb ? 0x93D8 : 0x93B8;
    case QRhiTexture::ASTC_10x6:
        return srgb ? 0x93D9 : 0x93B9;
    case QRhiTexture::ASTC_10x8:
        return srgb ? 0x93DA : 0x93BA;
    case QRhiTexture::ASTC_10x10:
        return srgb ? 0x93DB : 0x93BB;
    case QRhiTexture::ASTC_12x10:
        return srgb ? 0x93DC : 0x93BC;
    case QRhiTexture::ASTC_12x12:
        return srgb ? 0x93DD : 0x93BD;

    default:
        return 0; // this is reachable, just return an invalid format
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 1404, as local:qrhigles2.cpp:toGlTextureFormat
static inline void toGlTextureFormat(QRhiTexture::Format format, const QRhiGles2::Caps &caps,
                                     GLenum *glintformat, GLenum *glsizedintformat,
                                     GLenum *glformat, GLenum *gltype)
{
    switch (format) {
    case QRhiTexture::RGBA8:
        *glintformat = GL_RGBA;
        *glsizedintformat = caps.rgba8Format ? GL_RGBA8 : GL_RGBA;
        *glformat = GL_RGBA;
        *gltype = GL_UNSIGNED_BYTE;
        break;
    case QRhiTexture::BGRA8:
        *glintformat = caps.bgraInternalFormat ? GL_BGRA : GL_RGBA;
        *glsizedintformat = caps.rgba8Format ? GL_RGBA8 : GL_RGBA;
        *glformat = GL_BGRA;
        *gltype = GL_UNSIGNED_BYTE;
        break;
    case QRhiTexture::R16:
        *glintformat = GL_R16;
        *glsizedintformat = *glintformat;
        *glformat = GL_RED;
        *gltype = GL_UNSIGNED_SHORT;
        break;
    case QRhiTexture::RG16:
        *glintformat = GL_RG16;
        *glsizedintformat = *glintformat;
        *glformat = GL_RG;
        *gltype = GL_UNSIGNED_SHORT;
        break;
    case QRhiTexture::R8:
        *glintformat = GL_R8;
        *glsizedintformat = *glintformat;
        *glformat = GL_RED;
        *gltype = GL_UNSIGNED_BYTE;
        break;
    case QRhiTexture::R8SI:
        *glintformat = GL_R8I;
        *glsizedintformat = *glintformat;
        *glformat = GL_RED_INTEGER;
        *gltype = GL_BYTE;
        break;
    case QRhiTexture::R8UI:
        *glintformat = GL_R8UI;
        *glsizedintformat = *glintformat;
        *glformat = GL_RED_INTEGER;
        *gltype = GL_UNSIGNED_BYTE;
        break;
    case QRhiTexture::RG8:
        *glintformat = GL_RG8;
        *glsizedintformat = *glintformat;
        *glformat = GL_RG;
        *gltype = GL_UNSIGNED_BYTE;
        break;
    case QRhiTexture::RED_OR_ALPHA8:
        *glintformat = caps.coreProfile ? GL_R8 : GL_ALPHA;
        *glsizedintformat = *glintformat;
        *glformat = caps.coreProfile ? GL_RED : GL_ALPHA;
        *gltype = GL_UNSIGNED_BYTE;
        break;
    case QRhiTexture::RGBA16F:
        *glintformat = GL_RGBA16F;
        *glsizedintformat = *glintformat;
        *glformat = GL_RGBA;
        *gltype = GL_HALF_FLOAT;
        break;
    case QRhiTexture::RGBA32F:
        *glintformat = GL_RGBA32F;
        *glsizedintformat = *glintformat;
        *glformat = GL_RGBA;
        *gltype = GL_FLOAT;
        break;
    case QRhiTexture::R16F:
        *glintformat = GL_R16F;
        *glsizedintformat = *glintformat;
        *glformat = GL_RED;
        *gltype = GL_HALF_FLOAT;
        break;
    case QRhiTexture::R32F:
        *glintformat = GL_R32F;
        *glsizedintformat = *glintformat;
        *glformat = GL_RED;
        *gltype = GL_FLOAT;
        break;
    case QRhiTexture::RGB10A2:
        *glintformat = GL_RGB10_A2;
        *glsizedintformat = *glintformat;
        *glformat = GL_RGBA;
        *gltype = GL_UNSIGNED_INT_2_10_10_10_REV;
        break;
    case QRhiTexture::R32SI:
        *glintformat = GL_R32I;
        *glsizedintformat = *glintformat;
        *glformat = GL_RED_INTEGER;
        *gltype = GL_INT;
        break;
    case QRhiTexture::R32UI:
        *glintformat = GL_R32UI;
        *glsizedintformat = *glintformat;
        *glformat = GL_RED_INTEGER;
        *gltype = GL_UNSIGNED_INT;
        break;
    case QRhiTexture::RG32SI:
        *glintformat = GL_RG32I;
        *glsizedintformat = *glintformat;
        *glformat = GL_RG_INTEGER;
        *gltype = GL_INT;
        break;
    case QRhiTexture::RG32UI:
        *glintformat = GL_RG32UI;
        *glsizedintformat = *glintformat;
        *glformat = GL_RG_INTEGER;
        *gltype = GL_UNSIGNED_INT;
        break;
    case QRhiTexture::RGBA32SI:
        *glintformat = GL_RGBA32I;
        *glsizedintformat = *glintformat;
        *glformat = GL_RGBA_INTEGER;
        *gltype = GL_INT;
        break;
    case QRhiTexture::RGBA32UI:
        *glintformat = GL_RGBA32UI;
        *glsizedintformat = *glintformat;
        *glformat = GL_RGBA_INTEGER;
        *gltype = GL_UNSIGNED_INT;
        break;
    case QRhiTexture::D16:
        *glintformat = GL_DEPTH_COMPONENT16;
        *glsizedintformat = *glintformat;
        *glformat = GL_DEPTH_COMPONENT;
        *gltype = GL_UNSIGNED_SHORT;
        break;
    case QRhiTexture::D24:
        *glintformat = GL_DEPTH_COMPONENT24;
        *glsizedintformat = *glintformat;
        *glformat = GL_DEPTH_COMPONENT;
        *gltype = GL_UNSIGNED_INT;
        break;
    case QRhiTexture::D24S8:
        *glintformat = GL_DEPTH24_STENCIL8;
        *glsizedintformat = *glintformat;
        *glformat = GL_DEPTH_STENCIL;
        *gltype = GL_UNSIGNED_INT_24_8;
        break;
    case QRhiTexture::D32F:
        *glintformat = GL_DEPTH_COMPONENT32F;
        *glsizedintformat = *glintformat;
        *glformat = GL_DEPTH_COMPONENT;
        *gltype = GL_FLOAT;
        break;
    case QRhiTexture::D32FS8:
        *glintformat = GL_DEPTH32F_STENCIL8;
        *glsizedintformat = *glintformat;
        *glformat = GL_DEPTH_STENCIL;
        *gltype = GL_FLOAT_32_UNSIGNED_INT_24_8_REV;
        break;
    default:
        Q_UNREACHABLE();
        *glintformat = GL_RGBA;
        *glsizedintformat = caps.rgba8Format ? GL_RGBA8 : GL_RGBA;
        *glformat = GL_RGBA;
        *gltype = GL_UNSIGNED_BYTE;
        break;
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 1838, as local:qrhigles2.cpp:QGles2PipelineCacheDataHeader
struct QGles2PipelineCacheDataHeader
{
    quint32 rhiId;
    quint32 arch;
    quint32 programBinaryCount;
    quint32 dataSize;
    char driver[240];
};

//  from src/gui/rhi/qrhigles2.cpp, line 2391, as local:qrhigles2.cpp:addBoundaryCommand
static inline void addBoundaryCommand(QGles2CommandBuffer *cbD, QGles2CommandBuffer::Command::Cmd type, GLuint tsQuery = 0)
{
    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = type;
    if (type == QGles2CommandBuffer::Command::BeginFrame)
        cmd.args.beginFrame.timestampQuery = tsQuery;
    else if (type == QGles2CommandBuffer::Command::EndFrame)
        cmd.args.endFrame.timestampQuery = tsQuery;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2608, as local:qrhigles2.cpp:bufferAccessIsWrite
static bool bufferAccessIsWrite(QGles2Buffer::Access access)
{
    return access == QGles2Buffer::AccessStorageWrite
        || access == QGles2Buffer::AccessStorageReadWrite
        || access == QGles2Buffer::AccessUpdate;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2615, as local:qrhigles2.cpp:textureAccessIsWrite
static bool textureAccessIsWrite(QGles2Texture::Access access)
{
    return access == QGles2Texture::AccessStorageWrite
        || access == QGles2Texture::AccessStorageReadWrite
        || access == QGles2Texture::AccessUpdate
        || access == QGles2Texture::AccessFramebuffer;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2623, as local:qrhigles2.cpp:barriersForBuffer
static inline GLbitfield barriersForBuffer()
{
    return GL_VERTEX_ATTRIB_ARRAY_BARRIER_BIT
        | GL_ELEMENT_ARRAY_BARRIER_BIT
        | GL_UNIFORM_BARRIER_BIT
        | GL_BUFFER_UPDATE_BARRIER_BIT
        | GL_SHADER_STORAGE_BARRIER_BIT
        | GL_COMMAND_BARRIER_BIT;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2633, as local:qrhigles2.cpp:barriersForTexture
static inline GLbitfield barriersForTexture()
{
    return GL_TEXTURE_FETCH_BARRIER_BIT
        | GL_SHADER_IMAGE_ACCESS_BARRIER_BIT
        | GL_PIXEL_BUFFER_BARRIER_BIT
        | GL_TEXTURE_UPDATE_BARRIER_BIT
        | GL_FRAMEBUFFER_BARRIER_BIT;
}

//  from src/gui/rhi/qrhigles2.cpp, line 3011, as local:qrhigles2.cpp:toGlTopology
static inline GLenum toGlTopology(QRhiGraphicsPipeline::Topology t)
{
    switch (t) {
    case QRhiGraphicsPipeline::Triangles:
        return GL_TRIANGLES;
    case QRhiGraphicsPipeline::TriangleStrip:
        return GL_TRIANGLE_STRIP;
    case QRhiGraphicsPipeline::TriangleFan:
        return GL_TRIANGLE_FAN;
    case QRhiGraphicsPipeline::Lines:
        return GL_LINES;
    case QRhiGraphicsPipeline::LineStrip:
        return GL_LINE_STRIP;
    case QRhiGraphicsPipeline::Points:
        return GL_POINTS;
    case QRhiGraphicsPipeline::Patches:
        return GL_PATCHES;
    default:
        Q_UNREACHABLE_RETURN(GL_TRIANGLES);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3033, as local:qrhigles2.cpp:toGlCullMode
static inline GLenum toGlCullMode(QRhiGraphicsPipeline::CullMode c)
{
    switch (c) {
    case QRhiGraphicsPipeline::Front:
        return GL_FRONT;
    case QRhiGraphicsPipeline::Back:
        return GL_BACK;
    default:
        Q_UNREACHABLE_RETURN(GL_BACK);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3045, as local:qrhigles2.cpp:toGlFrontFace
static inline GLenum toGlFrontFace(QRhiGraphicsPipeline::FrontFace f)
{
    switch (f) {
    case QRhiGraphicsPipeline::CCW:
        return GL_CCW;
    case QRhiGraphicsPipeline::CW:
        return GL_CW;
    default:
        Q_UNREACHABLE_RETURN(GL_CCW);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3057, as local:qrhigles2.cpp:toGlBlendFactor
static inline GLenum toGlBlendFactor(QRhiGraphicsPipeline::BlendFactor f)
{
    switch (f) {
    case QRhiGraphicsPipeline::Zero:
        return GL_ZERO;
    case QRhiGraphicsPipeline::One:
        return GL_ONE;
    case QRhiGraphicsPipeline::SrcColor:
        return GL_SRC_COLOR;
    case QRhiGraphicsPipeline::OneMinusSrcColor:
        return GL_ONE_MINUS_SRC_COLOR;
    case QRhiGraphicsPipeline::DstColor:
        return GL_DST_COLOR;
    case QRhiGraphicsPipeline::OneMinusDstColor:
        return GL_ONE_MINUS_DST_COLOR;
    case QRhiGraphicsPipeline::SrcAlpha:
        return GL_SRC_ALPHA;
    case QRhiGraphicsPipeline::OneMinusSrcAlpha:
        return GL_ONE_MINUS_SRC_ALPHA;
    case QRhiGraphicsPipeline::DstAlpha:
        return GL_DST_ALPHA;
    case QRhiGraphicsPipeline::OneMinusDstAlpha:
        return GL_ONE_MINUS_DST_ALPHA;
    case QRhiGraphicsPipeline::ConstantColor:
        return GL_CONSTANT_COLOR;
    case QRhiGraphicsPipeline::OneMinusConstantColor:
        return GL_ONE_MINUS_CONSTANT_COLOR;
    case QRhiGraphicsPipeline::ConstantAlpha:
        return GL_CONSTANT_ALPHA;
    case QRhiGraphicsPipeline::OneMinusConstantAlpha:
        return GL_ONE_MINUS_CONSTANT_ALPHA;
    case QRhiGraphicsPipeline::SrcAlphaSaturate:
        return GL_SRC_ALPHA_SATURATE;
    case QRhiGraphicsPipeline::Src1Color:
    case QRhiGraphicsPipeline::OneMinusSrc1Color:
    case QRhiGraphicsPipeline::Src1Alpha:
    case QRhiGraphicsPipeline::OneMinusSrc1Alpha:
        qWarning("Unsupported blend factor %d", f);
        return GL_ZERO;
    default:
        Q_UNREACHABLE_RETURN(GL_ZERO);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3101, as local:qrhigles2.cpp:toGlBlendOp
static inline GLenum toGlBlendOp(QRhiGraphicsPipeline::BlendOp op)
{
    switch (op) {
    case QRhiGraphicsPipeline::Add:
        return GL_FUNC_ADD;
    case QRhiGraphicsPipeline::Subtract:
        return GL_FUNC_SUBTRACT;
    case QRhiGraphicsPipeline::ReverseSubtract:
        return GL_FUNC_REVERSE_SUBTRACT;
    case QRhiGraphicsPipeline::Min:
        return GL_MIN;
    case QRhiGraphicsPipeline::Max:
        return GL_MAX;
    default:
        Q_UNREACHABLE_RETURN(GL_FUNC_ADD);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3119, as local:qrhigles2.cpp:toGlCompareOp
static inline GLenum toGlCompareOp(QRhiGraphicsPipeline::CompareOp op)
{
    switch (op) {
    case QRhiGraphicsPipeline::Never:
        return GL_NEVER;
    case QRhiGraphicsPipeline::Less:
        return GL_LESS;
    case QRhiGraphicsPipeline::Equal:
        return GL_EQUAL;
    case QRhiGraphicsPipeline::LessOrEqual:
        return GL_LEQUAL;
    case QRhiGraphicsPipeline::Greater:
        return GL_GREATER;
    case QRhiGraphicsPipeline::NotEqual:
        return GL_NOTEQUAL;
    case QRhiGraphicsPipeline::GreaterOrEqual:
        return GL_GEQUAL;
    case QRhiGraphicsPipeline::Always:
        return GL_ALWAYS;
    default:
        Q_UNREACHABLE_RETURN(GL_ALWAYS);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3143, as local:qrhigles2.cpp:toGlStencilOp
static inline GLenum toGlStencilOp(QRhiGraphicsPipeline::StencilOp op)
{
    switch (op) {
    case QRhiGraphicsPipeline::StencilZero:
        return GL_ZERO;
    case QRhiGraphicsPipeline::Keep:
        return GL_KEEP;
    case QRhiGraphicsPipeline::Replace:
        return GL_REPLACE;
    case QRhiGraphicsPipeline::IncrementAndClamp:
        return GL_INCR;
    case QRhiGraphicsPipeline::DecrementAndClamp:
        return GL_DECR;
    case QRhiGraphicsPipeline::Invert:
        return GL_INVERT;
    case QRhiGraphicsPipeline::IncrementAndWrap:
        return GL_INCR_WRAP;
    case QRhiGraphicsPipeline::DecrementAndWrap:
        return GL_DECR_WRAP;
    default:
        Q_UNREACHABLE_RETURN(GL_KEEP);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3167, as local:qrhigles2.cpp:toGlPolygonMode
static inline GLenum toGlPolygonMode(QRhiGraphicsPipeline::PolygonMode mode)
{
    switch (mode) {
    case QRhiGraphicsPipeline::PolygonMode::Fill:
        return GL_FILL;
    case QRhiGraphicsPipeline::PolygonMode::Line:
        return GL_LINE;
    default:
        Q_UNREACHABLE_RETURN(GL_FILL);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3179, as local:qrhigles2.cpp:toGlMinFilter
static inline GLenum toGlMinFilter(QRhiSampler::Filter f, QRhiSampler::Filter m)
{
    switch (f) {
    case QRhiSampler::Nearest:
        if (m == QRhiSampler::None)
            return GL_NEAREST;
        else
            return m == QRhiSampler::Nearest ? GL_NEAREST_MIPMAP_NEAREST : GL_NEAREST_MIPMAP_LINEAR;
    case QRhiSampler::Linear:
        if (m == QRhiSampler::None)
            return GL_LINEAR;
        else
            return m == QRhiSampler::Nearest ? GL_LINEAR_MIPMAP_NEAREST : GL_LINEAR_MIPMAP_LINEAR;
    default:
        Q_UNREACHABLE_RETURN(GL_LINEAR);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3197, as local:qrhigles2.cpp:toGlMagFilter
static inline GLenum toGlMagFilter(QRhiSampler::Filter f)
{
    switch (f) {
    case QRhiSampler::Nearest:
        return GL_NEAREST;
    case QRhiSampler::Linear:
        return GL_LINEAR;
    default:
        Q_UNREACHABLE_RETURN(GL_LINEAR);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3209, as local:qrhigles2.cpp:toGlWrapMode
static inline GLenum toGlWrapMode(QRhiSampler::AddressMode m)
{
    switch (m) {
    case QRhiSampler::Repeat:
        return GL_REPEAT;
    case QRhiSampler::ClampToEdge:
        return GL_CLAMP_TO_EDGE;
    case QRhiSampler::Mirror:
        return GL_MIRRORED_REPEAT;
    default:
        Q_UNREACHABLE_RETURN(GL_CLAMP_TO_EDGE);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3223, as local:qrhigles2.cpp:toGlTextureCompareFunc
static inline GLenum toGlTextureCompareFunc(QRhiSampler::CompareOp op)
{
    switch (op) {
    case QRhiSampler::Never:
        return GL_NEVER;
    case QRhiSampler::Less:
        return GL_LESS;
    case QRhiSampler::Equal:
        return GL_EQUAL;
    case QRhiSampler::LessOrEqual:
        return GL_LEQUAL;
    case QRhiSampler::Greater:
        return GL_GREATER;
    case QRhiSampler::NotEqual:
        return GL_NOTEQUAL;
    case QRhiSampler::GreaterOrEqual:
        return GL_GEQUAL;
    case QRhiSampler::Always:
        return GL_ALWAYS;
    default:
        Q_UNREACHABLE_RETURN(GL_NEVER);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3247, as local:qrhigles2.cpp:toGlAccess
static inline QGles2Buffer::Access toGlAccess(QRhiPassResourceTracker::BufferAccess access)
{
    switch (access) {
    case QRhiPassResourceTracker::BufVertexInput:
        return QGles2Buffer::AccessVertex;
    case QRhiPassResourceTracker::BufIndexRead:
        return QGles2Buffer::AccessIndex;
    case QRhiPassResourceTracker::BufUniformRead:
        return QGles2Buffer::AccessUniform;
    case QRhiPassResourceTracker::BufStorageLoad:
        return QGles2Buffer::AccessStorageRead;
    case QRhiPassResourceTracker::BufStorageStore:
        return QGles2Buffer::AccessStorageWrite;
    case QRhiPassResourceTracker::BufStorageLoadStore:
        return QGles2Buffer::AccessStorageReadWrite;
    case QRhiPassResourceTracker::BufIndirectDraw:
        return QGles2Buffer::AccessIndirectDraw;
    default:
        Q_UNREACHABLE();
        break;
    }
    return QGles2Buffer::AccessNone;
}

//  from src/gui/rhi/qrhigles2.cpp, line 3271, as local:qrhigles2.cpp:toPassTrackerUsageState
static inline QRhiPassResourceTracker::UsageState toPassTrackerUsageState(const QGles2Buffer::UsageState &bufUsage)
{
    QRhiPassResourceTracker::UsageState u;
    u.layout = 0; // N/A
    u.access = bufUsage.access;
    u.stage = 0; // N/A
    return u;
}

//  from src/gui/rhi/qrhigles2.cpp, line 3280, as local:qrhigles2.cpp:toGlAccess@3280
static inline QGles2Texture::Access toGlAccess(QRhiPassResourceTracker::TextureAccess access)
{
    switch (access) {
    case QRhiPassResourceTracker::TexSample:
        return QGles2Texture::AccessSample;
    case QRhiPassResourceTracker::TexColorOutput:
        return QGles2Texture::AccessFramebuffer;
    case QRhiPassResourceTracker::TexDepthOutput:
    case QRhiPassResourceTracker::TexDepthResolveOutput:
        return QGles2Texture::AccessFramebuffer;
    case QRhiPassResourceTracker::TexStorageLoad:
        return QGles2Texture::AccessStorageRead;
    case QRhiPassResourceTracker::TexStorageStore:
        return QGles2Texture::AccessStorageWrite;
    case QRhiPassResourceTracker::TexStorageLoadStore:
        return QGles2Texture::AccessStorageReadWrite;
    default:
        Q_UNREACHABLE();
        break;
    }
    return QGles2Texture::AccessNone;
}

//  from src/gui/rhi/qrhigles2.cpp, line 3303, as local:qrhigles2.cpp:toPassTrackerUsageState@3303
static inline QRhiPassResourceTracker::UsageState toPassTrackerUsageState(const QGles2Texture::UsageState &texUsage)
{
    QRhiPassResourceTracker::UsageState u;
    u.layout = 0; // N/A
    u.access = texUsage.access;
    u.stage = 0; // N/A
    return u;
}

//  from src/gui/rhi/qrhigles2.cpp, line 3332, as local:qrhigles2.cpp:CommandBufferExecTrackedState
struct CommandBufferExecTrackedState
{
    GLenum indexType = GL_UNSIGNED_SHORT;
    quint32 indexStride = sizeof(quint16);
    quint32 indexOffset = 0;
    GLuint currentArrayBuffer = 0;
    GLuint currentElementArrayBuffer = 0;
    struct {
        QRhiGraphicsPipeline *ps = nullptr;
        GLuint buffer = 0;
        quint32 offset = 0;
        int binding = 0;
    } lastBindVertexBuffer;
    static const int TRACKED_ATTRIB_COUNT = 16;
    bool enabledAttribArrays[TRACKED_ATTRIB_COUNT] = {};
    bool nonzeroAttribDivisor[TRACKED_ATTRIB_COUNT] = {};
    bool instancedAttributesUsed = false;
    int maxUntrackedInstancedAttribute = 0;
};

//  from src/gui/rhi/qrhigles2.cpp, line 3355, as local:qrhigles2.cpp:bindVertexIndexBufferWithStateReset
static inline void bindVertexIndexBufferWithStateReset(CommandBufferExecTrackedState *state,
                                                       QOpenGLExtensions *f,
                                                       GLenum target,
                                                       GLuint buffer)
{
    state->currentArrayBuffer = 0;
    state->currentElementArrayBuffer = 0;
    state->lastBindVertexBuffer.buffer = 0;
    f->glBindBuffer(target, buffer);
}

//  from src/gui/rhi/qrhigles2.cpp, line 4438, as local:qrhigles2.cpp:qrhi_std140_to_packed
template <typename T>
static inline void qrhi_std140_to_packed(T *dst, int vecSize, int elemCount, const void *src)
{
    const T *p = reinterpret_cast<const T *>(src);
    for (int i = 0; i < elemCount; ++i) {
        for (int j = 0; j < vecSize; ++j)
            dst[vecSize * i + j] = *p++;
        p += 4 - vecSize;
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 4449, as local:qrhigles2.cpp:qrhi_std140_read_size
static inline qint64 qrhi_std140_read_size(QShaderDescription::VariableType type, int arrayDim)
{
    qint64 elemSize;
    qint64 stride = 16;

    switch (type) {
    case QShaderDescription::Float:
    case QShaderDescription::Int:
        elemSize = 4;
        break;
    case QShaderDescription::Vec2:
    case QShaderDescription::Int2:
        elemSize = 8;
        break;
    case QShaderDescription::Vec3:
    case QShaderDescription::Int3:
        elemSize = 12;
        break;
    case QShaderDescription::Vec4:
    case QShaderDescription::Int4:
        elemSize = 16;
        break;
    case QShaderDescription::Mat2:
        // two columns with a 16 byte stride
        elemSize = 24;
        stride = 32;
        break;
    case QShaderDescription::Mat3:
        // three columns with a 16 byte stride
        elemSize = 44;
        stride = 48;
        break;
    case QShaderDescription::Mat4:
        elemSize = 64;
        stride = 64;
        break;
    case QShaderDescription::Uint:
    case QShaderDescription::Bool:
        return 4;
    case QShaderDescription::Uint2:
    case QShaderDescription::Bool2:
        return 8;
    case QShaderDescription::Uint3:
    case QShaderDescription::Bool3:
        return 12;
    case QShaderDescription::Uint4:
    case QShaderDescription::Bool4:
        return 16;
    default:
        return 0;
    }

    return arrayDim < 1 ? elemSize : (arrayDim - 1) * stride + elemSize;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5292, as local:qrhigles2.cpp:qrhigl_accumulateComputeResource
template<typename T>
inline void qrhigl_accumulateComputeResource(T *writtenResources, QRhiResource *resource,
                                             QRhiShaderResourceBinding::Type bindingType,
                                             int loadTypeVal, int storeTypeVal, int loadStoreTypeVal)
{
    int access = 0;
    if (bindingType == loadTypeVal) {
        access = QGles2CommandBuffer::ComputePassState::Read;
    } else {
        access = QGles2CommandBuffer::ComputePassState::Write;
        if (bindingType == loadStoreTypeVal)
            access |= QGles2CommandBuffer::ComputePassState::Read;
    }
    auto it = writtenResources->find(resource);
    if (it != writtenResources->end())
        it->first |= access;
    else if (bindingType == storeTypeVal || bindingType == loadStoreTypeVal)
        writtenResources->insert(resource, { access, true });
}

//  from src/gui/rhi/qrhigles2.cpp, line 5388, as local:qrhigles2.cpp:toGlShaderType
static inline GLenum toGlShaderType(QRhiShaderStage::Type type)
{
    switch (type) {
    case QRhiShaderStage::Vertex:
        return GL_VERTEX_SHADER;
    case QRhiShaderStage::TessellationControl:
        return GL_TESS_CONTROL_SHADER;
    case QRhiShaderStage::TessellationEvaluation:
        return GL_TESS_EVALUATION_SHADER;
    case QRhiShaderStage::Geometry:
        return GL_GEOMETRY_SHADER;
    case QRhiShaderStage::Fragment:
        return GL_FRAGMENT_SHADER;
    case QRhiShaderStage::Compute:
        return GL_COMPUTE_SHADER;
    default:
        Q_UNREACHABLE_RETURN(GL_VERTEX_SHADER);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5408, as local:qrhigles2.cpp:isGraphicsStage
static inline bool isGraphicsStage(const QRhiShaderStage &shaderStage)
{
    const QRhiShaderStage::Type t = shaderStage.type();
    return t == QRhiShaderStage::Vertex
            || t == QRhiShaderStage::TessellationControl
            || t == QRhiShaderStage::TessellationEvaluation
            || t == QRhiShaderStage::Geometry
            || t == QRhiShaderStage::Fragment;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5728, as local:qrhigles2.cpp:toShaderStage
static inline QShader::Stage toShaderStage(QRhiShaderStage::Type type)
{
    switch (type) {
    case QRhiShaderStage::Vertex:
        return QShader::VertexStage;
    case QRhiShaderStage::TessellationControl:
        return QShader::TessellationControlStage;
    case QRhiShaderStage::TessellationEvaluation:
        return QShader::TessellationEvaluationStage;
    case QRhiShaderStage::Geometry:
        return QShader::GeometryStage;
    case QRhiShaderStage::Fragment:
        return QShader::FragmentStage;
    case QRhiShaderStage::Compute:
        return QShader::ComputeStage;
    default:
        Q_UNREACHABLE_RETURN(QShader::VertexStage);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 2464, as _ZN9QRhiGles210beginFrameEP13QRhiSwapChain6QFlagsIN4QRhi14BeginFrameFlagEE
inline QRhi::FrameOpResult QRhiGles2::beginFrame(QRhiSwapChain *swapChain, QRhi::BeginFrameFlags)
{
    QGles2SwapChain *swapChainD = QRHI_RES(QGles2SwapChain, swapChain);
    if (!ensureContext(swapChainD->surface))
        return contextLost ? QRhi::FrameOpDeviceLost : QRhi::FrameOpError;

    ctx->handle()->beginFrame();

    currentSwapChain = swapChainD;

    executeDeferredReleases();
    swapChainD->cb.resetState();
    frameNo += 1;

    if (swapChainD->timestamps.active[swapChainD->currentTimestampPairIndex]) {
        double elapsedSec = 0;
        if (swapChainD->timestamps.tryQueryTimestamps(swapChainD->currentTimestampPairIndex, this, &elapsedSec))
            swapChainD->cb.lastGpuTime = elapsedSec;
    }

    GLuint tsStart = swapChainD->timestamps.query[swapChainD->currentTimestampPairIndex * 2];
    GLuint tsEnd = swapChainD->timestamps.query[swapChainD->currentTimestampPairIndex * 2 + 1];
    const bool recordTimestamps = tsStart && tsEnd && !swapChainD->timestamps.active[swapChainD->currentTimestampPairIndex];

    addBoundaryCommand(&swapChainD->cb, QGles2CommandBuffer::Command::BeginFrame, recordTimestamps ? tsStart : 0);

    return QRhi::FrameOpSuccess;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2437, as _ZN9QRhiGles211endExternalEP17QRhiCommandBuffer
inline void QRhiGles2::endExternal(QRhiCommandBuffer *cb)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->commands.isEmpty() && cbD->currentPassResTrackerIndex == -1);

    cbD->resetCachedState();

    if (cbD->recordingPass != QGles2CommandBuffer::NoPass) {
        // Commands that come after this point need a resource tracker and also
        // a BarriersForPass command enqueued. (the ones we had from
        // beginPass() are now gone since beginExternal() processed all that
        // due to calling executeCommandBuffer()).
        enqueueBarriersForPass(cbD);
    }

    addBoundaryCommand(cbD, QGles2CommandBuffer::Command::ResetFrame);

    if (cbD->currentTarget)
        enqueueBindFramebuffer(cbD->currentTarget, cbD);
}

//  from src/gui/rhi/qrhigles2.cpp, line 2548, as _ZN9QRhiGles217endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFlagEE
inline QRhi::FrameOpResult QRhiGles2::endOffscreenFrame(QRhi::EndFrameFlags flags)
{
    Q_UNUSED(flags);
    Q_ASSERT(ofr.active);
    ofr.active = false;

    addBoundaryCommand(&ofr.cbWrapper, QGles2CommandBuffer::Command::EndFrame, ofr.tsQueries[1]);

    if (!ensureContext())
        return contextLost ? QRhi::FrameOpDeviceLost : QRhi::FrameOpError;

    executeCommandBuffer(&ofr.cbWrapper);

    // Just as endFrame() does a flush when skipping the swapBuffers(), do it
    // here as well. This has the added benefit of playing nice when rendering
    // to a texture from a context and then consuming that texture from
    // another, sharing context.
    f->glFlush();

    if (ofr.tsQueries[0]) {
        quint64 timestamps[2];
        glGetQueryObjectui64v(ofr.tsQueries[1], GL_QUERY_RESULT, &timestamps[1]);
        glGetQueryObjectui64v(ofr.tsQueries[0], GL_QUERY_RESULT, &timestamps[0]);
        if (timestamps[1] >= timestamps[0]) {
            const quint64 nanoseconds = timestamps[1] - timestamps[0];
            ofr.cbWrapper.lastGpuTime = nanoseconds / 1000000000.0; // seconds
        }
    }

    return QRhi::FrameOpSuccess;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1847, as _ZN9QRhiGles217pipelineCacheDataEv
inline QByteArray QRhiGles2::pipelineCacheData()
{
    Q_STATIC_ASSERT(sizeof(QGles2PipelineCacheDataHeader) == 256);

    if (m_pipelineCache.isEmpty())
        return QByteArray();

    QGles2PipelineCacheDataHeader header;
    memset(&header, 0, sizeof(header));
    header.rhiId = pipelineCacheRhiId();
    header.arch = quint32(sizeof(void*));
    header.programBinaryCount = m_pipelineCache.size();
    const size_t driverStrLen = qMin(sizeof(header.driver) - 1, size_t(driverInfoStruct.deviceName.size()));
    if (driverStrLen)
        memcpy(header.driver, driverInfoStruct.deviceName.constData(), driverStrLen);
    header.driver[driverStrLen] = '\0';

    const size_t dataOffset = sizeof(header);
    size_t dataSize = 0;
    for (auto it = m_pipelineCache.cbegin(), end = m_pipelineCache.cend(); it != end; ++it) {
        dataSize += sizeof(quint32) + it.key().size()
                  + sizeof(quint32) + it->data.size()
                  + sizeof(quint32);
    }

    QByteArray buf(dataOffset + dataSize, Qt::Uninitialized);
    char *p = buf.data() + dataOffset;
    for (auto it = m_pipelineCache.cbegin(), end = m_pipelineCache.cend(); it != end; ++it) {
        const QByteArray key = it.key();
        const QByteArray data = it->data;
        const quint32 format = it->format;

        quint32 i = key.size();
        memcpy(p, &i, 4);
        p += 4;
        memcpy(p, key.constData(), key.size());
        p += key.size();

        i = data.size();
        memcpy(p, &i, 4);
        p += 4;
        memcpy(p, data.constData(), data.size());
        p += data.size();

        memcpy(p, &format, 4);
        p += 4;
    }
    Q_ASSERT(p == buf.data() + dataOffset + dataSize);

    header.dataSize = quint32(dataSize);
    memcpy(buf.data(), &header, sizeof(header));

    return buf;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5312, as _ZN9QRhiGles28dispatchEP17QRhiCommandBufferiii
inline void QRhiGles2::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::ComputePass);

    if (cbD->currentComputeSrb) {
        GLbitfield barriers = 0;

        // The key in the writtenResources map indicates that the resource was
        // written in a previous dispatch, whereas the value accumulates the
        // access mask in the current one.
        for (auto &accessAndIsNewFlag : cbD->computePassState.writtenResources)
            accessAndIsNewFlag = { 0, false };

        QGles2ShaderResourceBindings *srbD = QRHI_RES(QGles2ShaderResourceBindings, cbD->currentComputeSrb);
        const int bindingCount = srbD->m_bindings.size();
        for (int i = 0; i < bindingCount; ++i) {
            const QRhiShaderResourceBinding::Data *b = shaderResourceBindingData(srbD->m_bindings.at(i));
            switch (b->type) {
            case QRhiShaderResourceBinding::ImageLoad:
            case QRhiShaderResourceBinding::ImageStore:
            case QRhiShaderResourceBinding::ImageLoadStore:
                qrhigl_accumulateComputeResource(&cbD->computePassState.writtenResources,
                                                 b->u.simage.tex,
                                                 b->type,
                                                 QRhiShaderResourceBinding::ImageLoad,
                                                 QRhiShaderResourceBinding::ImageStore,
                                                 QRhiShaderResourceBinding::ImageLoadStore);
                break;
            case QRhiShaderResourceBinding::BufferLoad:
            case QRhiShaderResourceBinding::BufferStore:
            case QRhiShaderResourceBinding::BufferLoadStore:
                qrhigl_accumulateComputeResource(&cbD->computePassState.writtenResources,
                                                 b->u.sbuf.buf,
                                                 b->type,
                                                 QRhiShaderResourceBinding::BufferLoad,
                                                 QRhiShaderResourceBinding::BufferStore,
                                                 QRhiShaderResourceBinding::BufferLoadStore);
                break;
            default:
                break;
            }
        }

        for (auto it = cbD->computePassState.writtenResources.begin(); it != cbD->computePassState.writtenResources.end(); ) {
            const int accessInThisDispatch = it->first;
            const bool isNewInThisDispatch = it->second;
            if (accessInThisDispatch && !isNewInThisDispatch) {
                if (it.key()->resourceType() == QRhiResource::Texture)
                    barriers |= GL_SHADER_IMAGE_ACCESS_BARRIER_BIT;
                else
                    barriers |= GL_SHADER_STORAGE_BARRIER_BIT;
            }
            // Anything that was previously written, but is only read now, can be
            // removed from the written list (because that previous write got a
            // corresponding barrier now).
            if (accessInThisDispatch == QGles2CommandBuffer::ComputePassState::Read)
                it = cbD->computePassState.writtenResources.erase(it);
            else
                ++it;
        }

        if (barriers) {
            QGles2CommandBuffer::Command &cmd(cbD->commands.get());
            cmd.cmd = QGles2CommandBuffer::Command::Barrier;
            cmd.args.barrier.barriers = barriers;
        }
    }

    QGles2CommandBuffer::Command &cmd(cbD->commands.get());
    cmd.cmd = QGles2CommandBuffer::Command::Dispatch;
    cmd.args.dispatch.x = GLuint(x);
    cmd.args.dispatch.y = GLuint(y);
    cmd.args.dispatch.z = GLuint(z);
}

//  from src/gui/rhi/qrhigles2.cpp, line 2493, as _ZN9QRhiGles28endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFrameFlagEE
inline QRhi::FrameOpResult QRhiGles2::endFrame(QRhiSwapChain *swapChain, QRhi::EndFrameFlags flags)
{
    QGles2SwapChain *swapChainD = QRHI_RES(QGles2SwapChain, swapChain);
    Q_ASSERT(currentSwapChain == swapChainD);

    GLuint tsStart = swapChainD->timestamps.query[swapChainD->currentTimestampPairIndex * 2];
    GLuint tsEnd = swapChainD->timestamps.query[swapChainD->currentTimestampPairIndex * 2 + 1];
    const bool recordTimestamps = tsStart && tsEnd && !swapChainD->timestamps.active[swapChainD->currentTimestampPairIndex];
    if (recordTimestamps) {
        swapChainD->timestamps.active[swapChainD->currentTimestampPairIndex] = true;
        swapChainD->currentTimestampPairIndex = (swapChainD->currentTimestampPairIndex + 1) % QGles2SwapChainTimestamps::TIMESTAMP_PAIRS;
    }

    addBoundaryCommand(&swapChainD->cb, QGles2CommandBuffer::Command::EndFrame, recordTimestamps ? tsEnd : 0);

    if (!ensureContext(swapChainD->surface))
        return contextLost ? QRhi::FrameOpDeviceLost : QRhi::FrameOpError;

    executeCommandBuffer(&swapChainD->cb);

    if (swapChainD->surface && !flags.testFlag(QRhi::SkipPresent)) {
        ctx->swapBuffers(swapChainD->surface);
        needsMakeCurrentDueToSwap = true;
    } else {
        f->glFlush();
    }

    currentSwapChain = nullptr;

    ctx->handle()->endFrame();

    return QRhi::FrameOpSuccess;
}

//  from src/gui/rhi/qrhigles2.cpp, line 1569, as _ZNK9QRhiGles224isTextureFormatSupportedEN11QRhiTexture6FormatE6QFlagsINS0_4FlagEE
inline bool QRhiGles2::isTextureFormatSupported(QRhiTexture::Format format, QRhiTexture::Flags flags) const
{
    if (isCompressedFormat(format))
        return supportedCompressedFormats.contains(GLint(toGlCompressedTextureFormat(format, flags)));

    if ((flags & QRhiTexture::UsedWithLoadStore) && !caps.imageLoadStore)
        return false;

    switch (format) {
    case QRhiTexture::D16:
    case QRhiTexture::D32F:
    case QRhiTexture::D32FS8:
        return caps.depthTexture;

    case QRhiTexture::D24:
        return caps.depth24;

    case QRhiTexture::D24S8:
        return caps.depth24 && caps.packedDepthStencil;

    case QRhiTexture::BGRA8:
        return caps.bgraExternalFormat;

    case QRhiTexture::R8:
    case QRhiTexture::R8SI:
    case QRhiTexture::R8UI:
        return caps.r8Format;

    case QRhiTexture::R32SI:
    case QRhiTexture::R32UI:
    case QRhiTexture::RG32SI:
    case QRhiTexture::RG32UI:
    case QRhiTexture::RGBA32SI:
    case QRhiTexture::RGBA32UI:
        return caps.r32uiFormat;

    case QRhiTexture::RG8:
        return caps.r8Format;

    case QRhiTexture::R16:
        return caps.r16Format;

    case QRhiTexture::RG16:
        return caps.r16Format;

    case QRhiTexture::RGBA16F:
    case QRhiTexture::RGBA32F:
        return caps.floatFormats;

    case QRhiTexture::R16F:
    case QRhiTexture::R32F:
        return caps.floatFormats;

    case QRhiTexture::RGB10A2:
        return caps.rgb10Formats;

    default:
        break;
    }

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

//  from src/gui/rhi/qrhi.cpp, line 35, as _Z12QRHI_LOG_RUBv
inline const QLoggingCategory &QRHI_LOG_RUB()
{
    static const QLoggingCategory category("qt.rhi.rub");
    return category;
}

//  from src/gui/rhi/qrhigles2.cpp, line 7339, as _ZN25QGles2SwapChainTimestamps18tryQueryTimestampsEiP9QRhiGles2Pd
inline bool QGles2SwapChainTimestamps::tryQueryTimestamps(int pairIndex, QRhiGles2 *rhiD, double *elapsedSec)
{
    if (!active[pairIndex])
        return false;

    GLuint tsStart = query[pairIndex * 2];
    GLuint tsEnd = query[pairIndex * 2 + 1];

    GLuint ready = GL_FALSE;
    rhiD->f->glGetQueryObjectuiv(tsEnd, GL_QUERY_RESULT_AVAILABLE, &ready);

    if (!ready)
        return false;

    bool result = false;
    quint64 timestamps[2];
    rhiD->glGetQueryObjectui64v(tsStart, GL_QUERY_RESULT, &timestamps[0]);
    rhiD->glGetQueryObjectui64v(tsEnd, GL_QUERY_RESULT, &timestamps[1]);

    if (timestamps[1] >= timestamps[0]) {
        const quint64 nanoseconds = timestamps[1] - timestamps[0];
        *elapsedSec = nanoseconds / 1000000000.0;
        result = true;
    }

    active[pairIndex] = false;
    return result;
}

//  from src/gui/rhi/qrhi.cpp, line 9025, as _ZN18QRhiImplementation28sanityCheckResourceOwnershipEP12QRhiResource
inline bool QRhiImplementation::sanityCheckResourceOwnership(QRhiResource *maybeResource)
{
    if (maybeResource == nullptr || maybeResource->m_rhi == nullptr)
        return true;

    if (maybeResource->m_rhi->q != q) {
        qWarning("%s %p (%s) belongs to QRhi %p, but client code attempted to use it with QRhi %p. This is wrong.",
                  resourceTypeStr(maybeResource),
                  maybeResource,
                  maybeResource->m_objectName.constData(),
                  maybeResource->m_rhi->q,
                  q);
        return false;
    }

    return true;
}

//  from src/gui/rhi/qrhi.cpp, line 12179, as _ZN23QRhiPassResourceTracker24toPassTrackerBufferStageE6QFlagsIN25QRhiShaderResourceBinding9StageFlagEE
inline QRhiPassResourceTracker::BufferStage QRhiPassResourceTracker::toPassTrackerBufferStage(QRhiShaderResourceBinding::StageFlags stages)
{
    // pick the earlier stage (as this is going to be dstAccessMask)
    if (stages.testFlag(QRhiShaderResourceBinding::VertexStage))
        return QRhiPassResourceTracker::BufVertexStage;
    if (stages.testFlag(QRhiShaderResourceBinding::TessellationControlStage))
        return QRhiPassResourceTracker::BufTCStage;
    if (stages.testFlag(QRhiShaderResourceBinding::TessellationEvaluationStage))
        return QRhiPassResourceTracker::BufTEStage;
    if (stages.testFlag(QRhiShaderResourceBinding::FragmentStage))
        return QRhiPassResourceTracker::BufFragmentStage;
    if (stages.testFlag(QRhiShaderResourceBinding::ComputeStage))
        return QRhiPassResourceTracker::BufComputeStage;
    if (stages.testFlag(QRhiShaderResourceBinding::GeometryStage))
        return QRhiPassResourceTracker::BufGeometryStage;

    Q_UNREACHABLE_RETURN(QRhiPassResourceTracker::BufVertexStage);
}

//  from src/gui/rhi/qrhi.cpp, line 12198, as _ZN23QRhiPassResourceTracker25toPassTrackerTextureStageE6QFlagsIN25QRhiShaderResourceBinding9StageFlagEE
inline QRhiPassResourceTracker::TextureStage QRhiPassResourceTracker::toPassTrackerTextureStage(QRhiShaderResourceBinding::StageFlags stages)
{
    // pick the earlier stage (as this is going to be dstAccessMask)
    if (stages.testFlag(QRhiShaderResourceBinding::VertexStage))
        return QRhiPassResourceTracker::TexVertexStage;
    if (stages.testFlag(QRhiShaderResourceBinding::TessellationControlStage))
        return QRhiPassResourceTracker::TexTCStage;
    if (stages.testFlag(QRhiShaderResourceBinding::TessellationEvaluationStage))
        return QRhiPassResourceTracker::TexTEStage;
    if (stages.testFlag(QRhiShaderResourceBinding::FragmentStage))
        return QRhiPassResourceTracker::TexFragmentStage;
    if (stages.testFlag(QRhiShaderResourceBinding::ComputeStage))
        return QRhiPassResourceTracker::TexComputeStage;
    if (stages.testFlag(QRhiShaderResourceBinding::GeometryStage))
        return QRhiPassResourceTracker::TexGeometryStage;

    Q_UNREACHABLE_RETURN(QRhiPassResourceTracker::TexVertexStage);
}

//  from src/gui/rhi/qrhigles2.cpp, line 6862, as _ZN28QGles2ShaderResourceBindingsD1Ev
inline QGles2ShaderResourceBindings::~QGles2ShaderResourceBindings()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 6867, as _ZN28QGles2ShaderResourceBindings7destroyEv
inline void QGles2ShaderResourceBindings::destroy()
{
    QRHI_RES_RHI(QRhiGles2);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhigles2.cpp, line 6874, as _ZN28QGles2ShaderResourceBindings6createEv
inline bool QGles2ShaderResourceBindings::create()
{
    QRHI_RES_RHI(QRhiGles2);
    if (!rhiD->sanityCheckShaderResourceBindings(this))
        return false;

    hasDynamicOffset = false;
    for (int i = 0, ie = m_bindings.size(); i != ie; ++i) {
        const QRhiShaderResourceBinding::Data *b = QRhiImplementation::shaderResourceBindingData(m_bindings.at(i));
        if (b->type == QRhiShaderResourceBinding::UniformBuffer) {
            if (b->u.ubuf.hasDynamicOffset) {
                hasDynamicOffset = true;
                break;
            }
        }
    }

    rhiD->updateLayoutDesc(this);

    generation += 1;
    rhiD->registerResource(this, false);
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6898, as _ZN28QGles2ShaderResourceBindings15updateResourcesE6QFlagsIN26QRhiShaderResourceBindings10UpdateFlagEE
inline void QGles2ShaderResourceBindings::updateResources(UpdateFlags flags)
{
    Q_UNUSED(flags);
    generation += 1;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5875, as _ZN12QGles2BufferD1Ev
inline QGles2Buffer::~QGles2Buffer()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 5880, as _ZN12QGles2Buffer7destroyEv
inline void QGles2Buffer::destroy()
{
    data.clear();
    if (!buffer)
        return;

    QRhiGles2::DeferredReleaseEntry e;
    e.type = QRhiGles2::DeferredReleaseEntry::Buffer;

    e.buffer.buffer = buffer;
    buffer = 0;

    QRHI_RES_RHI(QRhiGles2);
    if (rhiD) {
        rhiD->releaseQueue.append(e);
        rhiD->unregisterResource(this);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5899, as _ZN12QGles2Buffer6createEv
inline bool QGles2Buffer::create()
{
    if (buffer)
        destroy();

    QRHI_RES_RHI(QRhiGles2);

    nonZeroSize = m_size <= 0 ? 256 : m_size;

    if (m_usage.testFlag(QRhiBuffer::UniformBuffer)) {
        if (int(m_usage) != QRhiBuffer::UniformBuffer) {
            qWarning("Uniform buffer: multiple usages specified, this is not supported by the OpenGL backend");
            return false;
        }
        data.resize(nonZeroSize);
        return true;
    }

    if (!rhiD->ensureContext())
        return false;

    targetForDataOps = GL_ARRAY_BUFFER;
    if (m_usage.testFlag(QRhiBuffer::IndexBuffer))
        targetForDataOps = GL_ELEMENT_ARRAY_BUFFER;
    else if (m_usage.testFlag(QRhiBuffer::StorageBuffer))
        targetForDataOps = GL_SHADER_STORAGE_BUFFER;
    else if (m_usage.testFlag(QRhiBuffer::IndirectBuffer))
        targetForDataOps = GL_DRAW_INDIRECT_BUFFER;

    rhiD->f->glGenBuffers(1, &buffer);
    rhiD->f->glBindBuffer(targetForDataOps, buffer);
    rhiD->f->glBufferData(targetForDataOps, nonZeroSize, nullptr, m_type == Dynamic ? GL_DYNAMIC_DRAW : GL_STATIC_DRAW);

    if (rhiD->glObjectLabel)
        rhiD->glObjectLabel(GL_BUFFER, buffer, -1, m_objectName.constData());

    usageState.access = AccessNone;

    rhiD->registerResource(this);
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5941, as _ZN12QGles2Buffer12nativeBufferEv
inline QRhiBuffer::NativeBuffer QGles2Buffer::nativeBuffer()
{
    if (m_usage.testFlag(QRhiBuffer::UniformBuffer))
        return { {}, 0 };

    return { { &buffer }, 1 };
}

//  from src/gui/rhi/qrhigles2.cpp, line 5949, as _ZN12QGles2Buffer43beginFullDynamicBufferUpdateForCurrentFrameEv
inline char *QGles2Buffer::beginFullDynamicBufferUpdateForCurrentFrame()
{
    Q_ASSERT(m_type == Dynamic);
    if (!m_usage.testFlag(UniformBuffer)) {
        QRHI_RES_RHI(QRhiGles2);
        rhiD->f->glBindBuffer(targetForDataOps, buffer);
        if (rhiD->caps.properMapBuffer) {
            return static_cast<char *>(rhiD->f->glMapBufferRange(targetForDataOps, 0, nonZeroSize,
                                                                 GL_MAP_WRITE_BIT | GL_MAP_INVALIDATE_BUFFER_BIT));
        } else {
            // Need some storage for the data, use the otherwise unused 'data' member.
            if (data.isEmpty())
                data.resize(nonZeroSize);
        }
    }
    return data.data();
}

//  from src/gui/rhi/qrhigles2.cpp, line 5967, as _ZN12QGles2Buffer41endFullDynamicBufferUpdateForCurrentFrameEv
inline void QGles2Buffer::endFullDynamicBufferUpdateForCurrentFrame()
{
    if (!m_usage.testFlag(UniformBuffer)) {
        QRHI_RES_RHI(QRhiGles2);
        rhiD->f->glBindBuffer(targetForDataOps, buffer);
        if (rhiD->caps.properMapBuffer)
            rhiD->f->glUnmapBuffer(targetForDataOps);
        else
            rhiD->f->glBufferSubData(targetForDataOps, 0, nonZeroSize, data.data());
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5979, as _ZN12QGles2Buffer38fullDynamicBufferUpdateForCurrentFrameEPKvj
inline void QGles2Buffer::fullDynamicBufferUpdateForCurrentFrame(const void *bufferData, quint32 size)
{
    const quint32 copySize = size > 0 ? size : m_size;
    if (!m_usage.testFlag(UniformBuffer)) {
        QRHI_RES_RHI(QRhiGles2);
        rhiD->f->glBindBuffer(targetForDataOps, buffer);
        rhiD->f->glBufferSubData(targetForDataOps, 0, copySize, bufferData);
    } else {
        memcpy(data.data(), bufferData, copySize);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 6434, as _ZN13QGles2SamplerD1Ev
inline QGles2Sampler::~QGles2Sampler()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 6439, as _ZN13QGles2Sampler7destroyEv
inline void QGles2Sampler::destroy()
{
    QRHI_RES_RHI(QRhiGles2);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhigles2.cpp, line 6446, as _ZN13QGles2Sampler6createEv
inline bool QGles2Sampler::create()
{
    d.glminfilter = toGlMinFilter(m_minFilter, m_mipmapMode);
    d.glmagfilter = toGlMagFilter(m_magFilter);
    d.glwraps = toGlWrapMode(m_addressU);
    d.glwrapt = toGlWrapMode(m_addressV);
    d.glwrapr = toGlWrapMode(m_addressW);
    d.gltexcomparefunc = toGlTextureCompareFunc(m_compareOp);

    generation += 1;
    QRHI_RES_RHI(QRhiGles2);
    rhiD->registerResource(this, false);
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6537, as _ZN25QGles2TextureRenderTargetD1Ev
inline QGles2TextureRenderTarget::~QGles2TextureRenderTarget()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 6542, as _ZN25QGles2TextureRenderTarget7destroyEv
inline void QGles2TextureRenderTarget::destroy()
{
    if (!framebuffer)
        return;

    QRhiGles2::DeferredReleaseEntry e;
    e.type = QRhiGles2::DeferredReleaseEntry::TextureRenderTarget;

    e.textureRenderTarget.framebuffer = framebuffer;
    e.textureRenderTarget.nonMsaaThrowawayDepthTexture = nonMsaaThrowawayDepthTexture;

    framebuffer = 0;
    nonMsaaThrowawayDepthTexture = 0;

    QRHI_RES_RHI(QRhiGles2);
    if (rhiD) {
        rhiD->releaseQueue.append(e);
        rhiD->unregisterResource(this);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 6839, as _ZNK25QGles2TextureRenderTarget9pixelSizeEv
inline QSize QGles2TextureRenderTarget::pixelSize() const
{
    if (!QRhiRenderTargetAttachmentTracker::isUpToDate<QGles2Texture, QGles2RenderBuffer>(m_desc, d.currentResIdList))
        const_cast<QGles2TextureRenderTarget *>(this)->create();

    return d.pixelSize;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6847, as _ZNK25QGles2TextureRenderTarget16devicePixelRatioEv
inline float QGles2TextureRenderTarget::devicePixelRatio() const
{
    return d.dpr;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6852, as _ZNK25QGles2TextureRenderTarget11sampleCountEv
inline int QGles2TextureRenderTarget::sampleCount() const
{
    return d.sampleCount;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6563, as _ZN25QGles2TextureRenderTarget33newCompatibleRenderPassDescriptorEv
inline QRhiRenderPassDescriptor *QGles2TextureRenderTarget::newCompatibleRenderPassDescriptor()
{
    QGles2RenderPassDescriptor *rpD = new QGles2RenderPassDescriptor(m_rhi);
    QRHI_RES_RHI(QRhiGles2);
    rhiD->registerResource(rpD, false);
    return rpD;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6571, as _ZN25QGles2TextureRenderTarget6createEv
inline bool QGles2TextureRenderTarget::create()
{
    QRHI_RES_RHI(QRhiGles2);

    if (framebuffer)
        destroy();

    const bool hasColorAttachments = m_desc.colorAttachmentCount() > 0;
    Q_ASSERT(hasColorAttachments || m_desc.depthTexture());
    Q_ASSERT(!m_desc.depthStencilBuffer() || !m_desc.depthTexture());
    const bool hasDepthStencil = m_desc.depthStencilBuffer() || m_desc.depthTexture();

    if (hasColorAttachments) {
        const int count = int(m_desc.colorAttachmentCount());
        if (count > rhiD->caps.maxDrawBuffers) {
            qWarning("QGles2TextureRenderTarget: Too many color attachments (%d, max is %d)",
                     count, rhiD->caps.maxDrawBuffers);
        }
    }
    if (m_desc.depthTexture() && !rhiD->caps.depthTexture)
        qWarning("QGles2TextureRenderTarget: Depth texture is not supported and will be ignored");

    if (!rhiD->ensureContext())
        return false;

    rhiD->f->glGenFramebuffers(1, &framebuffer);
    rhiD->f->glBindFramebuffer(GL_FRAMEBUFFER, framebuffer);

    d.colorAttCount = 0;
    int attIndex = 0;
    int multiViewCount = 0;
    for (auto it = m_desc.cbeginColorAttachments(), itEnd = m_desc.cendColorAttachments(); it != itEnd; ++it, ++attIndex) {
        d.colorAttCount += 1;
        const QRhiColorAttachment &colorAtt(*it);
        QRhiTexture *texture = colorAtt.texture();
        QRhiRenderBuffer *renderBuffer = colorAtt.renderBuffer();
        Q_ASSERT(texture || renderBuffer);
        if (texture) {
            QGles2Texture *texD = QRHI_RES(QGles2Texture, texture);
            Q_ASSERT(texD->texture && texD->specified);
            if (texD->flags().testFlag(QRhiTexture::ThreeDimensional) || texD->flags().testFlag(QRhiTexture::TextureArray)) {
                if (colorAtt.multiViewCount() < 2) {
                    rhiD->f->glFramebufferTextureLayer(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0 + uint(attIndex), texD->texture,
                                                       colorAtt.level(), colorAtt.layer());
                } else {
                    multiViewCount = colorAtt.multiViewCount();
                    if (texD->samples > 1 && rhiD->caps.glesMultiviewMultisampleRenderToTexture && colorAtt.resolveTexture()) {
                        // Special path for GLES and GL_OVR_multiview_multisampled_render_to_texture:
                        // ignore the color attachment's (multisample) texture
                        // array and give the resolve texture array to GL. (no
                        // explicit resolving is needed by us later on)
                        QGles2Texture *resolveTexD = QRHI_RES(QGles2Texture, colorAtt.resolveTexture());
                        rhiD->glFramebufferTextureMultisampleMultiviewOVR(GL_FRAMEBUFFER,
                                                                          GL_COLOR_ATTACHMENT0 + uint(attIndex),
                                                                          resolveTexD->texture,
                                                                          colorAtt.resolveLevel(),
                                                                          texD->samples,
                                                                          colorAtt.resolveLayer(),
                                                                          multiViewCount);
                    } else {
                        rhiD->glFramebufferTextureMultiviewOVR(GL_FRAMEBUFFER,
                                                               GL_COLOR_ATTACHMENT0 + uint(attIndex),
                                                               texD->texture,
                                                               colorAtt.level(),
                                                               colorAtt.layer(),
                                                               multiViewCount);
                    }
                }
            } else if (texD->flags().testFlag(QRhiTexture::OneDimensional)) {
                rhiD->glFramebufferTexture1D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0 + uint(attIndex),
                                             texD->target + uint(colorAtt.layer()), texD->texture,
                                             colorAtt.level());
            } else {
                if (texD->samples > 1 && rhiD->caps.glesMultisampleRenderToTexture && colorAtt.resolveTexture()) {
                    // Special path for GLES and GL_EXT_multisampled_render_to_texture:
                    // ignore the color attachment's (multisample) texture and
                    // give the resolve texture to GL. (no explicit resolving is
                    // needed by us later on)
                    QGles2Texture *resolveTexD = QRHI_RES(QGles2Texture, colorAtt.resolveTexture());
                    const GLenum faceTargetBase = resolveTexD->flags().testFlag(QRhiTexture::CubeMap) ? GL_TEXTURE_CUBE_MAP_POSITIVE_X : resolveTexD->target;
                    rhiD->glFramebufferTexture2DMultisampleEXT(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0 + uint(attIndex), faceTargetBase + uint(colorAtt.resolveLayer()),
                                                               resolveTexD->texture, colorAtt.level(), texD->samples);
                } else {
                    const GLenum faceTargetBase = texD->flags().testFlag(QRhiTexture::CubeMap) ? GL_TEXTURE_CUBE_MAP_POSITIVE_X : texD->target;
                    rhiD->f->glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0 + uint(attIndex), faceTargetBase + uint(colorAtt.layer()),
                                                    texD->texture, colorAtt.level());
                }
            }
            if (attIndex == 0) {
                d.pixelSize = rhiD->q->sizeForMipLevel(colorAtt.level(), texD->pixelSize());
                d.sampleCount = texD->samples;
            }
        } else if (renderBuffer) {
            QGles2RenderBuffer *rbD = QRHI_RES(QGles2RenderBuffer, renderBuffer);
            if (rbD->samples > 1 && rhiD->caps.glesMultisampleRenderToTexture && colorAtt.resolveTexture()) {
                // Special path for GLES and GL_EXT_multisampled_render_to_texture: ignore
                // the (multisample) renderbuffer and give the resolve texture to GL. (so
                // no explicit resolve; depending on GL implementation internals, this may
                // play nicer with tiled architectures)
                QGles2Texture *resolveTexD = QRHI_RES(QGles2Texture, colorAtt.resolveTexture());
                const GLenum faceTargetBase = resolveTexD->flags().testFlag(QRhiTexture::CubeMap) ? GL_TEXTURE_CUBE_MAP_POSITIVE_X : resolveTexD->target;
                rhiD->glFramebufferTexture2DMultisampleEXT(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0 + uint(attIndex), faceTargetBase + uint(colorAtt.resolveLayer()),
                                                           resolveTexD->texture, colorAtt.level(), rbD->samples);
            } else {
                rhiD->f->glFramebufferRenderbuffer(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0 + uint(attIndex), GL_RENDERBUFFER, rbD->renderbuffer);
            }
            if (attIndex == 0) {
                d.pixelSize = rbD->pixelSize();
                d.sampleCount = rbD->samples;
            }
        }
    }

    if (hasDepthStencil) {
        if (m_desc.depthStencilBuffer()) {
            QGles2RenderBuffer *depthRbD = QRHI_RES(QGles2RenderBuffer, m_desc.depthStencilBuffer());
            if (rhiD->caps.needsDepthStencilCombinedAttach) {
                rhiD->f->glFramebufferRenderbuffer(GL_FRAMEBUFFER, GL_DEPTH_STENCIL_ATTACHMENT, GL_RENDERBUFFER,
                                                   depthRbD->renderbuffer);
            } else {
                rhiD->f->glFramebufferRenderbuffer(GL_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, GL_RENDERBUFFER,
                                                   depthRbD->renderbuffer);
                if (depthRbD->stencilRenderbuffer) {
                    rhiD->f->glFramebufferRenderbuffer(GL_FRAMEBUFFER, GL_STENCIL_ATTACHMENT, GL_RENDERBUFFER,
                                                       depthRbD->stencilRenderbuffer);
                } else {
                    // packed depth-stencil
                    rhiD->f->glFramebufferRenderbuffer(GL_FRAMEBUFFER, GL_STENCIL_ATTACHMENT, GL_RENDERBUFFER,
                                                       depthRbD->renderbuffer);
                }
            }
            if (d.colorAttCount == 0) {
                d.pixelSize = depthRbD->pixelSize();
                d.sampleCount = depthRbD->samples;
            }
        } else {
            QGles2Texture *depthTexD = QRHI_RES(QGles2Texture, m_desc.depthTexture());
            if (multiViewCount < 2) {
                if (depthTexD->samples > 1 && rhiD->caps.glesMultisampleRenderToTexture && m_desc.depthResolveTexture()) {
                    // Special path for GLES and
                    // GL_EXT_multisampled_render_to_texture, for depth-stencil.
                    // Relevant only when depthResolveTexture is set.
                    QGles2Texture *depthResolveTexD = QRHI_RES(QGles2Texture, m_desc.depthResolveTexture());
                    rhiD->glFramebufferTexture2DMultisampleEXT(GL_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, depthResolveTexD->target,
                                                               depthResolveTexD->texture, 0, depthTexD->samples);
                    if (rhiD->isStencilSupportingFormat(depthResolveTexD->format())) {
                        rhiD->glFramebufferTexture2DMultisampleEXT(GL_FRAMEBUFFER, GL_STENCIL_ATTACHMENT, depthResolveTexD->target,
                                                                   depthResolveTexD->texture, 0, depthTexD->samples);
                    }
                } else if (rhiD->caps.ctxMajor >= 3 && depthTexD->flags().testFlag(QRhiTexture::TextureArray) && m_desc.depthLayer() >= 0) {
                    rhiD->f->glFramebufferTextureLayer(GL_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, depthTexD->texture,
                                                       /*level*/0, m_desc.depthLayer());
                    if (rhiD->isStencilSupportingFormat(depthTexD->format())) {
                        rhiD->f->glFramebufferTextureLayer(GL_FRAMEBUFFER, GL_STENCIL_ATTACHMENT, depthTexD->texture,
                                                           /*level*/0, m_desc.depthLayer());
                    }
                } else {
                    rhiD->f->glFramebufferTexture2D(GL_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, depthTexD->target,
                                                    depthTexD->texture, 0);
                    if (rhiD->isStencilSupportingFormat(depthTexD->format())) {
                        rhiD->f->glFramebufferTexture2D(GL_FRAMEBUFFER, GL_STENCIL_ATTACHMENT, depthTexD->target,
                                                        depthTexD->texture, 0);
                    }
                }
            } else {
                if (depthTexD->samples > 1 && rhiD->caps.glesMultiviewMultisampleRenderToTexture) {
                    // And so it turns out
                    // https://registry.khronos.org/OpenGL/extensions/OVR/OVR_multiview.txt
                    // does not work with multisample 2D texture arrays. (at least
                    // that's what Issue 30 in the extension spec seems to imply)
                    //
                    // There is https://registry.khronos.org/OpenGL/extensions/EXT/EXT_multiview_texture_multisample.txt
                    // that seems to resolve that, but that does not seem to
                    // work (or not available) on GLES devices such as the Quest 3.
                    //
                    // So instead, on GLES we can use the
                    // multisample-multiview-auto-resolving version (which in
                    // turn is not supported on desktop GL e.g. by NVIDIA), too
                    // bad we have a multisample depth texture array here as
                    // every other API out there requires that. So, in absence
                    // of a depthResolveTexture, create a temporary one ignoring
                    // what the user has already created.
                    //
                    if (!m_flags.testFlag(DoNotStoreDepthStencilContents) && !m_desc.depthResolveTexture()) {
                        qWarning("Attempted to create a multiview+multisample QRhiTextureRenderTarget, but DoNotStoreDepthStencilContents was not set."
                                 " This path has no choice but to behave as if DoNotStoreDepthStencilContents was set, because QRhi is forced to create"
                                 " a throwaway non-multisample depth texture here. Set the flag to silence this warning, or set a depthResolveTexture.");
                    }
                    if (m_desc.depthResolveTexture()) {
                        QGles2Texture *depthResolveTexD = QRHI_RES(QGles2Texture, m_desc.depthResolveTexture());
                        rhiD->glFramebufferTextureMultisampleMultiviewOVR(GL_FRAMEBUFFER,
                                                                          GL_DEPTH_ATTACHMENT,
                                                                          depthResolveTexD->texture,
                                                                          0,
                                                                          depthTexD->samples,
                                                                          0,
                                                                          multiViewCount);
                        if (rhiD->isStencilSupportingFormat(depthResolveTexD->format())) {
                            rhiD->glFramebufferTextureMultisampleMultiviewOVR(GL_FRAMEBUFFER,
                                                                              GL_STENCIL_ATTACHMENT,
                                                                              depthResolveTexD->texture,
                                                                              0,
                                                                              depthTexD->samples,
                                                                              0,
                                                                              multiViewCount);
                        }
                    } else {
                        if (!nonMsaaThrowawayDepthTexture) {
                            rhiD->f->glGenTextures(1, &nonMsaaThrowawayDepthTexture);
                            rhiD->f->glBindTexture(GL_TEXTURE_2D_ARRAY, nonMsaaThrowawayDepthTexture);
                            rhiD->f->glTexStorage3D(GL_TEXTURE_2D_ARRAY, 1, GL_DEPTH24_STENCIL8,
                                                    depthTexD->pixelSize().width(), depthTexD->pixelSize().height(), multiViewCount);
                        }
                        rhiD->glFramebufferTextureMultisampleMultiviewOVR(GL_FRAMEBUFFER,
                                                                          GL_DEPTH_ATTACHMENT,
                                                                          nonMsaaThrowawayDepthTexture,
                                                                          0,
                                                                          depthTexD->samples,
                                                                          0,
                                                                          multiViewCount);
                        rhiD->glFramebufferTextureMultisampleMultiviewOVR(GL_FRAMEBUFFER,
                                                                          GL_STENCIL_ATTACHMENT,
                                                                          nonMsaaThrowawayDepthTexture,
                                                                          0,
                                                                          depthTexD->samples,
                                                                          0,
                                                                          multiViewCount);
                    }
                } else {
                    // The depth texture here must be an array with at least
                    // multiViewCount elements, and the format should be D24 or D32F
                    // for depth only, or D24S8 for depth and stencil.
                    rhiD->glFramebufferTextureMultiviewOVR(GL_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, depthTexD->texture,
                                                           0, 0, multiViewCount);
                    if (rhiD->isStencilSupportingFormat(depthTexD->format())) {
                        rhiD->glFramebufferTextureMultiviewOVR(GL_FRAMEBUFFER, GL_STENCIL_ATTACHMENT, depthTexD->texture,
                                                               0, 0, multiViewCount);
                    }
                }
            }
            if (d.colorAttCount == 0) {
                d.pixelSize = depthTexD->pixelSize();
                d.sampleCount = depthTexD->samples;
            }
        }
        d.dsAttCount = 1;
    } else {
        d.dsAttCount = 0;
    }

    d.dpr = 1;
    d.rp = QRHI_RES(QGles2RenderPassDescriptor, m_renderPassDesc);

    GLenum status = rhiD->f->glCheckFramebufferStatus(GL_FRAMEBUFFER);
    if (status != GL_NO_ERROR && status != GL_FRAMEBUFFER_COMPLETE) {
        qWarning("Framebuffer incomplete: 0x%x", status);
        return false;
    }

    if (rhiD->glObjectLabel)
        rhiD->glObjectLabel(GL_FRAMEBUFFER, framebuffer, -1, m_objectName.constData());

    QRhiRenderTargetAttachmentTracker::updateResIdList<QGles2Texture, QGles2RenderBuffer>(m_desc, &d.currentResIdList);

    rhiD->registerResource(this);
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 7220, as _ZN15QGles2SwapChainD1Ev
inline QGles2SwapChain::~QGles2SwapChain()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 7225, as _ZN15QGles2SwapChain7destroyEv
inline void QGles2SwapChain::destroy()
{
    QRHI_RES_RHI(QRhiGles2);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhigles2.cpp, line 7232, as _ZN15QGles2SwapChain25currentFrameCommandBufferEv
inline QRhiCommandBuffer *QGles2SwapChain::currentFrameCommandBuffer()
{
    return &cb;
}

//  from src/gui/rhi/qrhigles2.cpp, line 7237, as _ZN15QGles2SwapChain24currentFrameRenderTargetEv
inline QRhiRenderTarget *QGles2SwapChain::currentFrameRenderTarget()
{
    return &rt;
}

//  from src/gui/rhi/qrhigles2.cpp, line 7242, as _ZN15QGles2SwapChain24currentFrameRenderTargetEN13QRhiSwapChain18StereoTargetBufferE
inline QRhiRenderTarget *QGles2SwapChain::currentFrameRenderTarget(StereoTargetBuffer targetBuffer)
{
    if (targetBuffer == LeftBuffer)
        return rtLeft.d.isValid() ? &rtLeft : &rt;
    else if (targetBuffer == RightBuffer)
        return rtRight.d.isValid() ? &rtRight : &rt;
    else
        Q_UNREACHABLE_RETURN(nullptr);
}

//  from src/gui/rhi/qrhigles2.cpp, line 7252, as _ZN15QGles2SwapChain16surfacePixelSizeEv
inline QSize QGles2SwapChain::surfacePixelSize()
{
    Q_ASSERT(m_window);
    if (QPlatformWindow *platformWindow = m_window->handle())
        // Prefer using QPlatformWindow geometry and DPR in order to avoid
        // errors due to rounded QWindow geometry.
        return platformWindow->geometry().size() * platformWindow->devicePixelRatio();
    else
        return m_window->size() * m_window->devicePixelRatio();
}

//  from src/gui/rhi/qrhigles2.cpp, line 7263, as _ZN15QGles2SwapChain17isFormatSupportedEN13QRhiSwapChain6FormatE
inline bool QGles2SwapChain::isFormatSupported(Format f)
{
    return f == SDR;
}

//  from src/gui/rhi/qrhigles2.cpp, line 7268, as _ZN15QGles2SwapChain33newCompatibleRenderPassDescriptorEv
inline QRhiRenderPassDescriptor *QGles2SwapChain::newCompatibleRenderPassDescriptor()
{
    QGles2RenderPassDescriptor *rpD = new QGles2RenderPassDescriptor(m_rhi);
    QRHI_RES_RHI(QRhiGles2);
    rhiD->registerResource(rpD, false);
    return rpD;
}

//  from src/gui/rhi/qrhigles2.cpp, line 7288, as _ZN15QGles2SwapChain14createOrResizeEv
inline bool QGles2SwapChain::createOrResize()
{
    // can be called multiple times due to window resizes
    if (surface && surface != m_window)
        destroy();

    surface = m_window;
    m_currentPixelSize = surfacePixelSize();
    pixelSize = m_currentPixelSize;

    if (m_depthStencil && m_depthStencil->flags().testFlag(QRhiRenderBuffer::UsedWithSwapChainOnly)
            && m_depthStencil->pixelSize() != pixelSize)
    {
        m_depthStencil->setPixelSize(pixelSize);
        m_depthStencil->create();
    }

    initSwapChainRenderTarget(&rt);

    if (m_window->format().stereo()) {
        initSwapChainRenderTarget(&rtLeft);
        rtLeft.d.stereoTarget = QRhiSwapChain::LeftBuffer;
        initSwapChainRenderTarget(&rtRight);
        rtRight.d.stereoTarget = QRhiSwapChain::RightBuffer;
    }

    QRHI_RES_RHI(QRhiGles2);
    if (rhiD->rhiFlags.testFlag(QRhi::EnableTimestamps) && rhiD->caps.timestamps)
        timestamps.prepare(rhiD);

    // The only reason to register this fairly fake gl swapchain
    // object with no native resources underneath is to be able to
    // implement a safe destroy().
    rhiD->registerResource(this, false);

    return true;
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

//  from src/gui/rhi/qrhigles2.cpp, line 6462, as _ZN26QGles2RenderPassDescriptorC1EP18QRhiImplementation
inline QGles2RenderPassDescriptor::QGles2RenderPassDescriptor(QRhiImplementation *rhi)
    : QRhiRenderPassDescriptor(rhi)
{
}

//  from src/gui/rhi/qrhi.cpp, line 8894, as _ZNK18QRhiImplementation25isStencilSupportingFormatEN11QRhiTexture6FormatE
inline bool QRhiImplementation::isStencilSupportingFormat(QRhiTexture::Format format) const
{
    switch (format) {
    case QRhiTexture::D24S8:
    case QRhiTexture::D32FS8:
        return true;
    default:
        break;
    }
    return false;
}

//  from src/gui/rhi/qrhigles2.cpp, line 7276, as _ZN15QGles2SwapChain25initSwapChainRenderTargetEP27QGles2SwapChainRenderTarget
inline void QGles2SwapChain::initSwapChainRenderTarget(QGles2SwapChainRenderTarget *rt)
{
    rt->setRenderPassDescriptor(m_renderPassDesc); // for the public getter in QRhiRenderTarget
    rt->d.rp = QRHI_RES(QGles2RenderPassDescriptor, m_renderPassDesc);
    rt->d.pixelSize = pixelSize;
    rt->d.dpr = float(m_window->devicePixelRatio());
    rt->d.sampleCount = qBound(1, m_sampleCount, 64);
    rt->d.colorAttCount = 1;
    rt->d.dsAttCount = m_depthStencil ? 1 : 0;
    rt->d.srgbUpdateAndBlend = m_flags.testFlag(QRhiSwapChain::sRGB);
}

//  from src/gui/rhi/qrhigles2.cpp, line 7326, as _ZN25QGles2SwapChainTimestamps7prepareEP9QRhiGles2
inline void QGles2SwapChainTimestamps::prepare(QRhiGles2 *rhiD)
{
    if (!query[0])
        rhiD->f->glGenQueries(TIMESTAMP_PAIRS * 2, query);
}

//  from src/gui/rhi/qrhigles2.cpp, line 6509, as _ZN27QGles2SwapChainRenderTarget7destroyEv
inline void QGles2SwapChainRenderTarget::destroy()
{
    // nothing to do here
}

//  from src/gui/rhi/qrhigles2.cpp, line 6524, as _ZNK27QGles2SwapChainRenderTarget11sampleCountEv
inline int QGles2SwapChainRenderTarget::sampleCount() const
{
    return d.sampleCount;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6519, as _ZNK27QGles2SwapChainRenderTarget16devicePixelRatioEv
inline float QGles2SwapChainRenderTarget::devicePixelRatio() const
{
    return d.dpr;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6514, as _ZNK27QGles2SwapChainRenderTarget9pixelSizeEv
inline QSize QGles2SwapChainRenderTarget::pixelSize() const
{
    return d.pixelSize;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6467, as _ZN26QGles2RenderPassDescriptorD1Ev
inline QGles2RenderPassDescriptor::~QGles2RenderPassDescriptor()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 6472, as _ZN26QGles2RenderPassDescriptor7destroyEv
inline void QGles2RenderPassDescriptor::destroy()
{
    QRHI_RES_RHI(QRhiGles2);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhigles2.cpp, line 6479, as _ZNK26QGles2RenderPassDescriptor12isCompatibleEPK24QRhiRenderPassDescriptor
inline bool QGles2RenderPassDescriptor::isCompatible(const QRhiRenderPassDescriptor *other) const
{
    Q_UNUSED(other);
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6485, as _ZNK26QGles2RenderPassDescriptor33newCompatibleRenderPassDescriptorEv
inline QRhiRenderPassDescriptor *QGles2RenderPassDescriptor::newCompatibleRenderPassDescriptor() const
{
    QGles2RenderPassDescriptor *rpD = new QGles2RenderPassDescriptor(m_rhi);
    QRHI_RES_RHI(QRhiGles2);
    rhiD->registerResource(rpD, false);
    return rpD;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6493, as _ZNK26QGles2RenderPassDescriptor16serializedFormatEv
inline QVector<quint32> QGles2RenderPassDescriptor::serializedFormat() const
{
    return {};
}

//  from src/gui/rhi/qrhigles2.cpp, line 706, as _ZNK9QRhiGles213ensureContextEP8QSurface
inline bool QRhiGles2::ensureContext(QSurface *surface) const
{
    if (!surface) {
        // null means any surface is good because not going to render

        // Bail out if the makeCurrent is not necessary - important, given the
        // frequency this is called at, and the varying implications of ending
        // up in the EGL/GLX/etc. makeCurrent repeatedly (e.g., leading to,
        // depending on the platform, unnecessary command stream flushes,
        // ultimately degrading performance)
        if (currentSurfaceForCurrentContext(ctx))
            return true;

        // if the context is not already current with a valid surface, use our
        // fallback surface, but platform specific quirks may apply
        surface = evaluateFallbackSurface();
    } else if (surface->surfaceClass() == QSurface::Window && !surface->surfaceHandle()) {
        // the window is not usable anymore (no native window underneath), behave as if offscreen
        surface = evaluateFallbackSurface();
    } else if (!needsMakeCurrentDueToSwap && currentSurfaceForCurrentContext(ctx) == surface) {
        // bail out if the makeCurrent is not necessary; same perf. reason as above
        return true;
    }
    needsMakeCurrentDueToSwap = false;

    if (!ctx->makeCurrent(surface)) {
        if (ctx->isValid()) {
            qWarning("QRhiGles2: Failed to make context current. Expect bad things to happen.");
        } else {
            qWarning("QRhiGles2: Context is lost.");
            contextLost = true;
        }
        return false;
    }

    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2642, as _ZN9QRhiGles220trackedBufferBarrierEP19QGles2CommandBufferP12QGles2BufferNS2_6AccessE
inline void QRhiGles2::trackedBufferBarrier(QGles2CommandBuffer *cbD, QGles2Buffer *bufD, QGles2Buffer::Access access)
{
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::NoPass); // this is for resource updates only
    if (!bufD->m_usage.testFlag(QRhiBuffer::StorageBuffer))
        return;

    const QGles2Buffer::Access prevAccess = bufD->usageState.access;
    if (access == prevAccess)
        return;

    if (bufferAccessIsWrite(prevAccess)) {
        // Generating the minimal barrier set is way too complicated to do
        // correctly (prevAccess is overwritten so we won't have proper
        // tracking across multiple passes) so setting all barrier bits will do
        // for now.
        QGles2CommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QGles2CommandBuffer::Command::Barrier;
        cmd.args.barrier.barriers = barriersForBuffer();
    }

    bufD->usageState.access = access;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2665, as _ZN9QRhiGles219trackedImageBarrierEP19QGles2CommandBufferP13QGles2TextureNS2_6AccessE
inline void QRhiGles2::trackedImageBarrier(QGles2CommandBuffer *cbD, QGles2Texture *texD, QGles2Texture::Access access)
{
    Q_ASSERT(cbD->recordingPass == QGles2CommandBuffer::NoPass); // this is for resource updates only
    if (!texD->m_flags.testFlag(QRhiTexture::UsedWithLoadStore))
        return;

    const QGles2Texture::Access prevAccess = texD->usageState.access;
    if (access == prevAccess)
        return;

    if (textureAccessIsWrite(prevAccess)) {
        QGles2CommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QGles2CommandBuffer::Command::Barrier;
        cmd.args.barrier.barriers = barriersForTexture();
    }

    texD->usageState.access = access;
}

//  from src/gui/rhi/qrhigles2.cpp, line 2684, as _ZN9QRhiGles219enqueueSubresUploadEP13QGles2TextureP19QGles2CommandBufferiiRK39QRhiTextureSubresourceUploadDescription
inline void QRhiGles2::enqueueSubresUpload(QGles2Texture *texD, QGles2CommandBuffer *cbD,
                                    int layer, int level, const QRhiTextureSubresourceUploadDescription &subresDesc)
{
    trackedImageBarrier(cbD, texD, QGles2Texture::AccessUpdate);
    const bool isCompressed = isCompressedFormat(texD->m_format);
    const bool isCubeMap = texD->m_flags.testFlag(QRhiTexture::CubeMap);
    const bool is3D = texD->m_flags.testFlag(QRhiTexture::ThreeDimensional);
    const bool is1D = texD->m_flags.testFlag(QRhiTexture::OneDimensional);
    const bool isArray = texD->m_flags.testFlag(QRhiTexture::TextureArray);
    const GLenum faceTargetBase = isCubeMap ? GL_TEXTURE_CUBE_MAP_POSITIVE_X : texD->target;
    const GLenum effectiveTarget = faceTargetBase + (isCubeMap ? uint(layer) : 0u);
    const QPoint dp = subresDesc.destinationTopLeft();
    const QByteArray rawData = subresDesc.data();

    auto setCmdByNotCompressedData = [&](const void* data, QSize size, quint32 dataStride)
    {
        quint32 bytesPerLine = 0;
        quint32 bytesPerPixel = 0;
        textureFormatInfo(texD->m_format, size, &bytesPerLine, nullptr, &bytesPerPixel);

        QGles2CommandBuffer::Command &cmd(cbD->commands.get());
        cmd.cmd = QGles2CommandBuffer::Command::SubImage;
        cmd.args.subImage.target = texD->target;
        cmd.args.subImage.texture = texD->texture;
        cmd.args.subImage.faceTarget = effectiveTarget;
        cmd.args.subImage.level = level;
        cmd.args.subImage.dx = dp.x();
        cmd.args.subImage.dy = is1D && isArray ? layer : dp.y();
        cmd.args.subImage.dz = is3D || isArray ? layer : 0;
        cmd.args.subImage.w = size.width();
        cmd.args.subImage.h = size.height();
        cmd.args.subImage.glformat = texD->glformat;
        cmd.args.subImage.gltype = texD->gltype;

        if (dataStride == 0)
            dataStride = bytesPerLine;

        cmd.args.subImage.rowStartAlign = (dataStride & 3) ? 1 : 4;
        cmd.args.subImage.rowLength = caps.unpackRowLength ? (bytesPerPixel ? dataStride / bytesPerPixel : 0) : 0;

        cmd.args.subImage.data = data;
    };

    if (!subresDesc.image().isNull()) {
        QImage img = subresDesc.image();
        QSize size = img.size();
        if (!subresDesc.sourceSize().isEmpty() || !subresDesc.sourceTopLeft().isNull()) {
            const QPoint sp = subresDesc.sourceTopLeft();
            if (!subresDesc.sourceSize().isEmpty())
                size = subresDesc.sourceSize();
            size = clampedSubResourceUploadSize(size, dp, level, texD->m_pixelSize);
            if (caps.unpackRowLength) {
                cbD->retainImage(img);
                // create a non-owning wrapper for the subimage
                const uchar *data = img.constBits() + sp.y() * img.bytesPerLine() + sp.x() * (qMax(1, img.depth() / 8));
                img = QImage(data, size.width(), size.height(), img.bytesPerLine(), img.format());
            } else {
                img = img.copy(sp.x(), sp.y(), size.width(), size.height());
            }
        } else {
            size = clampedSubResourceUploadSize(size, dp, level, texD->m_pixelSize);
        }

        setCmdByNotCompressedData(cbD->retainImage(img), size, img.bytesPerLine());
    } else if (!rawData.isEmpty() && isCompressed) {
        const int depth = qMax(1, texD->m_depth);
        const int arraySize = qMax(0, texD->m_arraySize);
        if ((texD->flags().testFlag(QRhiTexture::UsedAsCompressedAtlas) || is3D || isArray)
                && !texD->zeroInitialized)
        {
            // Create on first upload since glCompressedTexImage2D cannot take
            // nullptr data. We have a rule in the QRhi docs that the first
            // upload for a compressed texture must cover the entire image, but
            // that is clearly not ideal when building a texture atlas, or when
            // having a 3D texture with per-slice data.
            quint32 levelByteSize = 0;
            compressedFormatInfo(texD->m_format, texD->m_pixelSize, nullptr, &levelByteSize, nullptr);
            quint64 byteSize = levelByteSize;
            if (is3D)
                byteSize *= quint64(depth);
            if (isArray)
                byteSize *= quint64(arraySize);
            if (byteSize > quint64(std::numeric_limits<int>::max())) {
                qWarning("Compressed texture zero-initialization would need %llu bytes "
                         "which is too large; skipping", byteSize);
                return;
            }
            QByteArray zeroBuf(qsizetype(byteSize), 0);
            QGles2CommandBuffer::Command &cmd(cbD->commands.get());
            cmd.cmd = QGles2CommandBuffer::Command::CompressedImage;
            cmd.args.compressedImage.target = texD->target;
            cmd.args.compressedImage.texture = texD->texture;
            cmd.args.compressedImage.faceTarget = effectiveTarget;
            cmd.args.compressedImage.level = level;
            cmd.args.compressedImage.glintformat = texD->glintformat;
            cmd.args.compressedImage.w = texD->m_pixelSize.width();
            cmd.args.compressedImage.h = is1D && isArray ? arraySize : texD->m_pixelSize.height();
            cmd.args.compressedImage.depth = is3D ? depth : (isArray ? arraySize : 0);
            cmd.args.compressedImage.size = int(byteSize);
            cmd.args.compressedImage.data = cbD->retainData(zeroBuf);
            texD->zeroInitialized = true;
        }

        const QSize size = subresDesc.sourceSize().isEmpty() ? q->sizeForMipLevel(level, texD->m_pixelSize)
                                                             : subresDesc.sourceSize();
        if (texD->specified || texD->zeroInitialized) {
            QGles2CommandBuffer::Command &cmd(cbD->commands.get());
            cmd.cmd = QGles2CommandBuffer::Command::CompressedSubImage;
            cmd.args.compressedSubImage.target = texD->target;
            cmd.args.compressedSubImage.texture = texD->texture;
            cmd.args.compressedSubImage.faceTarget = effectiveTarget;
            cmd.args.compressedSubImage.level = level;
            cmd.args.compressedSubImage.dx = dp.x();
            cmd.args.compressedSubImage.dy = is1D && isArray ? layer : dp.y();
            cmd.args.compressedSubImage.dz = is3D || isArray ? layer : 0;
            cmd.args.compressedSubImage.w = size.width();
            cmd.args.compressedSubImage.h = size.height();
            cmd.args.compressedSubImage.glintformat = texD->glintformat;
            cmd.args.compressedSubImage.size = rawData.size();
            cmd.args.compressedSubImage.data = cbD->retainData(rawData);
        } else {
            QGles2CommandBuffer::Command &cmd(cbD->commands.get());
            cmd.cmd = QGles2CommandBuffer::Command::CompressedImage;
            cmd.args.compressedImage.target = texD->target;
            cmd.args.compressedImage.texture = texD->texture;
            cmd.args.compressedImage.faceTarget = effectiveTarget;
            cmd.args.compressedImage.level = level;
            cmd.args.compressedImage.glintformat = texD->glintformat;
            cmd.args.compressedImage.w = size.width();
            cmd.args.compressedImage.h = is1D && isArray ? arraySize : size.height();
            cmd.args.compressedImage.depth = is3D ? depth : (isArray ? arraySize : 0);
            cmd.args.compressedImage.size = rawData.size();
            cmd.args.compressedImage.data = cbD->retainData(rawData);
        }
    } else if (!rawData.isEmpty()) {
        QSize size = subresDesc.sourceSize().isEmpty() ? q->sizeForMipLevel(level, texD->m_pixelSize)
                                                       : subresDesc.sourceSize();
        size = clampedSubResourceUploadSize(size, dp, level, texD->m_pixelSize);
        quint32 bytesPerPixel = 0;
        textureFormatInfo(texD->m_format, size, nullptr, nullptr, &bytesPerPixel);
        size = clampedSubResourceUploadSizeForSourceData(size, subresDesc.dataStride(),
                                                        bytesPerPixel, rawData.size());
        if (size.isEmpty())
            return;

        setCmdByNotCompressedData(cbD->retainData(rawData), size, subresDesc.dataStride());
    } else {
        qWarning("Invalid texture upload for %p layer=%d mip=%d", texD, layer, level);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 2835, as _ZN9QRhiGles222enqueueResourceUpdatesEP17QRhiCommandBufferP23QRhiResourceUpdateBatch
inline void QRhiGles2::enqueueResourceUpdates(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *resourceUpdates)
{
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);
    QRhiResourceUpdateBatchPrivate *ud = QRhiResourceUpdateBatchPrivate::get(resourceUpdates);

    for (int opIdx = 0; opIdx < ud->activeBufferOpCount; ++opIdx) {
        const QRhiResourceUpdateBatchPrivate::BufferOp &u(ud->bufferOps[opIdx]);
        if (u.type == QRhiResourceUpdateBatchPrivate::BufferOp::DynamicUpdate) {
            QGles2Buffer *bufD = QRHI_RES(QGles2Buffer, u.buf);
            Q_ASSERT(bufD->m_type == QRhiBuffer::Dynamic);
            if (bufD->m_usage.testFlag(QRhiBuffer::UniformBuffer)) {
                memcpy(bufD->data.data() + u.offset, u.data.constData(), size_t(u.data.size()));
            } else {
                trackedBufferBarrier(cbD, bufD, QGles2Buffer::AccessUpdate);
                QGles2CommandBuffer::Command &cmd(cbD->commands.get());
                cmd.cmd = QGles2CommandBuffer::Command::BufferSubData;
                cmd.args.bufferSubData.target = bufD->targetForDataOps;
                cmd.args.bufferSubData.buffer = bufD->buffer;
                cmd.args.bufferSubData.offset = u.offset;
                cmd.args.bufferSubData.size = u.data.size();
                cmd.args.bufferSubData.data = cbD->retainBufferData(u.data);
            }
        } else if (u.type == QRhiResourceUpdateBatchPrivate::BufferOp::StaticUpload) {
            QGles2Buffer *bufD = QRHI_RES(QGles2Buffer, u.buf);
            Q_ASSERT(bufD->m_type != QRhiBuffer::Dynamic);
            Q_ASSERT(u.offset + u.data.size() <= bufD->m_size);
            if (bufD->m_usage.testFlag(QRhiBuffer::UniformBuffer)) {
                memcpy(bufD->data.data() + u.offset, u.data.constData(), size_t(u.data.size()));
            } else {
                trackedBufferBarrier(cbD, bufD, QGles2Buffer::AccessUpdate);
                QGles2CommandBuffer::Command &cmd(cbD->commands.get());
                cmd.cmd = QGles2CommandBuffer::Command::BufferSubData;
                cmd.args.bufferSubData.target = bufD->targetForDataOps;
                cmd.args.bufferSubData.buffer = bufD->buffer;
                cmd.args.bufferSubData.offset = u.offset;
                cmd.args.bufferSubData.size = u.data.size();
                cmd.args.bufferSubData.data = cbD->retainBufferData(u.data);
            }
        } else if (u.type == QRhiResourceUpdateBatchPrivate::BufferOp::Read) {
            QGles2Buffer *bufD = QRHI_RES(QGles2Buffer, u.buf);
            if (bufD->m_usage.testFlag(QRhiBuffer::UniformBuffer)) {
                u.result->data.resize(u.readSize);
                memcpy(u.result->data.data(), bufD->data.constData() + u.offset, size_t(u.readSize));
                if (u.result->completed)
                    u.result->completed();
            } else {
                QGles2CommandBuffer::Command &cmd(cbD->commands.get());
                cmd.cmd = QGles2CommandBuffer::Command::GetBufferSubData;
                cmd.args.getBufferSubData.result = u.result;
                cmd.args.getBufferSubData.target = bufD->targetForDataOps;
                cmd.args.getBufferSubData.buffer = bufD->buffer;
                cmd.args.getBufferSubData.offset = u.offset;
                cmd.args.getBufferSubData.size = u.readSize;
            }
        }
    }

    for (int opIdx = 0; opIdx < ud->activeTextureOpCount; ++opIdx) {
        const QRhiResourceUpdateBatchPrivate::TextureOp &u(ud->textureOps[opIdx]);
        if (u.type == QRhiResourceUpdateBatchPrivate::TextureOp::Upload) {
            QGles2Texture *texD = QRHI_RES(QGles2Texture, u.dst);
            for (int layer = 0, maxLayer = u.subresDesc.size(); layer < maxLayer; ++layer) {
                for (int level = 0; level < QRhi::MAX_MIP_LEVELS; ++level) {
                    for (const QRhiTextureSubresourceUploadDescription &subresDesc : std::as_const(u.subresDesc[layer][level]))
                        enqueueSubresUpload(texD, cbD, layer, level, subresDesc);
                }
            }
            texD->specified = true;
        } else if (u.type == QRhiResourceUpdateBatchPrivate::TextureOp::Copy) {
            Q_ASSERT(u.src && u.dst);
            QGles2Texture *srcD = QRHI_RES(QGles2Texture, u.src);
            QGles2Texture *dstD = QRHI_RES(QGles2Texture, u.dst);

            trackedImageBarrier(cbD, srcD, QGles2Texture::AccessRead);
            trackedImageBarrier(cbD, dstD, QGles2Texture::AccessUpdate);

            const QSize mipSize = q->sizeForMipLevel(u.desc.sourceLevel(), srcD->m_pixelSize);
            const QSize copySize = u.desc.pixelSize().isEmpty() ? mipSize : u.desc.pixelSize();
            // do not translate coordinates, even if sp is bottom-left from gl's pov
            const QPoint sp = u.desc.sourceTopLeft();
            const QPoint dp = u.desc.destinationTopLeft();

            const GLenum srcFaceTargetBase = srcD->m_flags.testFlag(QRhiTexture::CubeMap)
                    ? GL_TEXTURE_CUBE_MAP_POSITIVE_X : srcD->target;
            const GLenum dstFaceTargetBase = dstD->m_flags.testFlag(QRhiTexture::CubeMap)
                    ? GL_TEXTURE_CUBE_MAP_POSITIVE_X : dstD->target;

            QGles2CommandBuffer::Command &cmd(cbD->commands.get());
            cmd.cmd = QGles2CommandBuffer::Command::CopyTex;

            const bool srcHasZ = srcD->m_flags.testFlag(QRhiTexture::ThreeDimensional) || srcD->m_flags.testFlag(QRhiTexture::TextureArray);
            const bool dstHasZ = dstD->m_flags.testFlag(QRhiTexture::ThreeDimensional) || dstD->m_flags.testFlag(QRhiTexture::TextureArray);
            const bool dstIs1dArray = dstD->m_flags.testFlag(QRhiTexture::OneDimensional)
                    && dstD->m_flags.testFlag(QRhiTexture::TextureArray);

            cmd.args.copyTex.srcTarget = srcD->target;
            cmd.args.copyTex.srcFaceTarget = srcFaceTargetBase + (srcHasZ ? 0u : uint(u.desc.sourceLayer()));
            cmd.args.copyTex.srcTexture = srcD->texture;
            cmd.args.copyTex.srcLevel = u.desc.sourceLevel();
            cmd.args.copyTex.srcX = sp.x();
            cmd.args.copyTex.srcY = sp.y();
            cmd.args.copyTex.srcZ = srcHasZ ? u.desc.sourceLayer() : 0;

            cmd.args.copyTex.dstTarget = dstD->target;
            cmd.args.copyTex.dstFaceTarget = dstFaceTargetBase + (dstHasZ ? 0u : uint(u.desc.destinationLayer()));
            cmd.args.copyTex.dstTexture = dstD->texture;
            cmd.args.copyTex.dstLevel = u.desc.destinationLevel();
            cmd.args.copyTex.dstX = dp.x();
            cmd.args.copyTex.dstY = dstIs1dArray ? u.desc.destinationLayer() : dp.y();
            cmd.args.copyTex.dstZ = dstHasZ ? u.desc.destinationLayer() : 0;

            cmd.args.copyTex.w = copySize.width();
            cmd.args.copyTex.h = copySize.height();
        } else if (u.type == QRhiResourceUpdateBatchPrivate::TextureOp::Read) {
            QGles2CommandBuffer::Command &cmd(cbD->commands.get());
            cmd.cmd = QGles2CommandBuffer::Command::ReadPixels;
            cmd.args.readPixels.result = u.result;
            QGles2Texture *texD = QRHI_RES(QGles2Texture, u.rb.texture());
            if (texD)
                trackedImageBarrier(cbD, texD, QGles2Texture::AccessRead);
            cmd.args.readPixels.texture = texD ? texD->texture : 0;
            cmd.args.readPixels.slice3D = -1;
            if (texD) {
                if (u.rb.rect().isValid()) {
                    cmd.args.readPixels.x = u.rb.rect().x();
                    cmd.args.readPixels.y = u.rb.rect().y();
                    cmd.args.readPixels.w = u.rb.rect().width();
                    cmd.args.readPixels.h = u.rb.rect().height();
                }
                else {
                    const QSize readImageSize = q->sizeForMipLevel(u.rb.level(), texD->m_pixelSize);
                    cmd.args.readPixels.x = 0;
                    cmd.args.readPixels.y = 0;
                    cmd.args.readPixels.w = readImageSize.width();
                    cmd.args.readPixels.h = readImageSize.height();
                }
                cmd.args.readPixels.format = texD->m_format;
                if (texD->m_flags.testFlag(QRhiTexture::ThreeDimensional)
                    || texD->m_flags.testFlag(QRhiTexture::TextureArray))
                {
                    cmd.args.readPixels.readTarget = texD->target;
                    cmd.args.readPixels.slice3D = u.rb.layer();
                } else {
                    const GLenum faceTargetBase = texD->m_flags.testFlag(QRhiTexture::CubeMap)
                            ? GL_TEXTURE_CUBE_MAP_POSITIVE_X : texD->target;
                    cmd.args.readPixels.readTarget = faceTargetBase + uint(u.rb.layer());
                }
                cmd.args.readPixels.level = u.rb.level();
            }
            else { // swapchain
                if (u.rb.rect().isValid()) {
                    cmd.args.readPixels.x = u.rb.rect().x();
                    cmd.args.readPixels.y = u.rb.rect().y();
                    cmd.args.readPixels.w = u.rb.rect().width();
                    cmd.args.readPixels.h = u.rb.rect().height();
                }
                else {
                    cmd.args.readPixels.x = 0;
                    cmd.args.readPixels.y = 0;
                    cmd.args.readPixels.w = currentSwapChain->pixelSize.width();
                    cmd.args.readPixels.h = currentSwapChain->pixelSize.height();
                }
            }
        } else if (u.type == QRhiResourceUpdateBatchPrivate::TextureOp::GenMips) {
            QGles2Texture *texD = QRHI_RES(QGles2Texture, u.dst);
            trackedImageBarrier(cbD, texD, QGles2Texture::AccessFramebuffer);
            QGles2CommandBuffer::Command &cmd(cbD->commands.get());
            cmd.cmd = QGles2CommandBuffer::Command::GenMip;
            cmd.args.genMip.target = texD->target;
            cmd.args.genMip.texture = texD->texture;
        }
    }

    ud->free();
}

//  from src/gui/rhi/qrhigles2.cpp, line 3312, as _ZN9QRhiGles221trackedRegisterBufferEP23QRhiPassResourceTrackerP12QGles2BufferNS0_12BufferAccessENS0_11BufferStageE
inline void QRhiGles2::trackedRegisterBuffer(QRhiPassResourceTracker *passResTracker,
                                      QGles2Buffer *bufD,
                                      QRhiPassResourceTracker::BufferAccess access,
                                      QRhiPassResourceTracker::BufferStage stage)
{
    QGles2Buffer::UsageState &u(bufD->usageState);
    passResTracker->registerBuffer(bufD, 0, &access, &stage, toPassTrackerUsageState(u));
    u.access = toGlAccess(access);
}

//  from src/gui/rhi/qrhigles2.cpp, line 3322, as _ZN9QRhiGles222trackedRegisterTextureEP23QRhiPassResourceTrackerP13QGles2TextureNS0_13TextureAccessENS0_12TextureStageE
inline void QRhiGles2::trackedRegisterTexture(QRhiPassResourceTracker *passResTracker,
                                       QGles2Texture *texD,
                                       QRhiPassResourceTracker::TextureAccess access,
                                       QRhiPassResourceTracker::TextureStage stage)
{
    QGles2Texture::UsageState &u(texD->usageState);
    passResTracker->registerTexture(texD, &access, &stage, toPassTrackerUsageState(u));
    u.access = toGlAccess(access);
}

//  from src/gui/rhi/qrhigles2.cpp, line 3366, as _ZN9QRhiGles220executeCommandBufferEP17QRhiCommandBuffer
inline void QRhiGles2::executeCommandBuffer(QRhiCommandBuffer *cb)
{
    CommandBufferExecTrackedState state;
    QGles2CommandBuffer *cbD = QRHI_RES(QGles2CommandBuffer, cb);

    for (auto it = cbD->commands.cbegin(), end = cbD->commands.cend(); it != end; ++it) {
        const QGles2CommandBuffer::Command &cmd(*it);
        switch (cmd.cmd) {
        case QGles2CommandBuffer::Command::BeginFrame:
            if (cmd.args.beginFrame.timestampQuery)
                glQueryCounter(cmd.args.beginFrame.timestampQuery, GL_TIMESTAMP);
            if (caps.vertexArrayObject) {
                if (!vao)
                    f->glGenVertexArrays(1, &vao);
                f->glBindVertexArray(vao);
            }
            break;
        case QGles2CommandBuffer::Command::EndFrame:
            if (state.instancedAttributesUsed) {
                for (int i = 0; i < CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT; ++i) {
                    if (state.nonzeroAttribDivisor[i])
                         f->glVertexAttribDivisor(GLuint(i), 0);
                }
                for (int i = CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT; i <= state.maxUntrackedInstancedAttribute; ++i)
                    f->glVertexAttribDivisor(GLuint(i), 0);
                state.instancedAttributesUsed = false;
            }
            // The enables are vertex array object state, so without this they
            // would persist across frames, pointing into deleted buffers.
            for (int i = 0; i < CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT; ++i) {
                if (state.enabledAttribArrays[i]) {
                    f->glDisableVertexAttribArray(GLuint(i));
                    state.enabledAttribArrays[i] = false;
                }
            }
            if (vao)
                f->glBindVertexArray(0);
            if (cmd.args.endFrame.timestampQuery)
                glQueryCounter(cmd.args.endFrame.timestampQuery, GL_TIMESTAMP);
            break;
        case QGles2CommandBuffer::Command::ResetFrame:
            if (vao)
                f->glBindVertexArray(vao);
            break;
        case QGles2CommandBuffer::Command::Viewport:
            f->glViewport(GLint(cmd.args.viewport.x), GLint(cmd.args.viewport.y), GLsizei(cmd.args.viewport.w), GLsizei(cmd.args.viewport.h));
            f->glDepthRangef(cmd.args.viewport.d0, cmd.args.viewport.d1);
            break;
        case QGles2CommandBuffer::Command::Scissor:
            f->glScissor(cmd.args.scissor.x, cmd.args.scissor.y, cmd.args.scissor.w, cmd.args.scissor.h);
            break;
        case QGles2CommandBuffer::Command::BlendConstants:
            f->glBlendColor(cmd.args.blendConstants.r, cmd.args.blendConstants.g, cmd.args.blendConstants.b, cmd.args.blendConstants.a);
            break;
        case QGles2CommandBuffer::Command::StencilRef:
        {
            QGles2GraphicsPipeline *psD = QRHI_RES(QGles2GraphicsPipeline, cmd.args.stencilRef.ps);
            if (psD) {
                const GLint ref = GLint(cmd.args.stencilRef.ref);
                f->glStencilFuncSeparate(GL_FRONT, toGlCompareOp(psD->m_stencilFront.compareOp), ref, psD->m_stencilReadMask);
                f->glStencilFuncSeparate(GL_BACK, toGlCompareOp(psD->m_stencilBack.compareOp), ref, psD->m_stencilReadMask);
                cbD->graphicsPassState.dynamic.stencilRef = ref;
            } else {
                qWarning("No graphics pipeline active for setStencilRef; ignored");
            }
        }
            break;
        case QGles2CommandBuffer::Command::BindVertexBuffer:
        {
            QGles2GraphicsPipeline *psD = QRHI_RES(QGles2GraphicsPipeline, cmd.args.bindVertexBuffer.ps);
            if (psD) {
                if (state.lastBindVertexBuffer.ps == psD
                        && state.lastBindVertexBuffer.buffer == cmd.args.bindVertexBuffer.buffer
                        && state.lastBindVertexBuffer.offset == cmd.args.bindVertexBuffer.offset
                        && state.lastBindVertexBuffer.binding == cmd.args.bindVertexBuffer.binding)
                {
                    // The pipeline and so the vertex input layout is
                    // immutable, no point in issuing the exact same set of
                    // glVertexAttribPointer again and again for the same buffer.
                    break;
                }
                state.lastBindVertexBuffer.ps = psD;
                state.lastBindVertexBuffer.buffer = cmd.args.bindVertexBuffer.buffer;
                state.lastBindVertexBuffer.offset = cmd.args.bindVertexBuffer.offset;
                state.lastBindVertexBuffer.binding = cmd.args.bindVertexBuffer.binding;

                if (cmd.args.bindVertexBuffer.buffer != state.currentArrayBuffer) {
                    state.currentArrayBuffer = cmd.args.bindVertexBuffer.buffer;
                    // we do not support more than one vertex buffer
                    f->glBindBuffer(GL_ARRAY_BUFFER, state.currentArrayBuffer);
                }
                for (auto it = psD->m_vertexInputLayout.cbeginAttributes(), itEnd = psD->m_vertexInputLayout.cendAttributes();
                     it != itEnd; ++it)
                {
                    const int bindingIdx = it->binding();
                    if (bindingIdx != cmd.args.bindVertexBuffer.binding)
                        continue;

                    const QRhiVertexInputBinding *inputBinding = psD->m_vertexInputLayout.bindingAt(bindingIdx);
                    const int stride = int(inputBinding->stride());
                    int size = 1;
                    GLenum type = GL_FLOAT;
                    bool normalize = false;
                    switch (it->format()) {
                    case QRhiVertexInputAttribute::Float4:
                        type = GL_FLOAT;
                        size = 4;
                        break;
                    case QRhiVertexInputAttribute::Float3:
                        type = GL_FLOAT;
                        size = 3;
                        break;
                    case QRhiVertexInputAttribute::Float2:
                        type = GL_FLOAT;
                        size = 2;
                        break;
                    case QRhiVertexInputAttribute::Float:
                        type = GL_FLOAT;
                        size = 1;
                        break;
                    case QRhiVertexInputAttribute::UNormByte4:
                        type = GL_UNSIGNED_BYTE;
                        normalize = true;
                        size = 4;
                        break;
                    case QRhiVertexInputAttribute::UNormByte2:
                        type = GL_UNSIGNED_BYTE;
                        normalize = true;
                        size = 2;
                        break;
                    case QRhiVertexInputAttribute::UNormByte:
                        type = GL_UNSIGNED_BYTE;
                        normalize = true;
                        size = 1;
                        break;
                    case QRhiVertexInputAttribute::UInt4:
                        type = GL_UNSIGNED_INT;
                        size = 4;
                        break;
                    case QRhiVertexInputAttribute::UInt3:
                        type = GL_UNSIGNED_INT;
                        size = 3;
                        break;
                    case QRhiVertexInputAttribute::UInt2:
                        type = GL_UNSIGNED_INT;
                        size = 2;
                        break;
                    case QRhiVertexInputAttribute::UInt:
                        type = GL_UNSIGNED_INT;
                        size = 1;
                        break;
                     case QRhiVertexInputAttribute::SInt4:
                        type = GL_INT;
                        size = 4;
                        break;
                    case QRhiVertexInputAttribute::SInt3:
                        type = GL_INT;
                        size = 3;
                        break;
                    case QRhiVertexInputAttribute::SInt2:
                        type = GL_INT;
                        size = 2;
                        break;
                    case QRhiVertexInputAttribute::SInt:
                        type = GL_INT;
                        size = 1;
                        break;
                    case QRhiVertexInputAttribute::Half4:
                        type = GL_HALF_FLOAT;
                        size = 4;
                        break;
                    case QRhiVertexInputAttribute::Half3:
                        type = GL_HALF_FLOAT;
                        size = 3;
                        break;
                    case QRhiVertexInputAttribute::Half2:
                        type = GL_HALF_FLOAT;
                        size = 2;
                        break;
                    case QRhiVertexInputAttribute::Half:
                        type = GL_HALF_FLOAT;
                        size = 1;
                        break;
                    case QRhiVertexInputAttribute::UShort4:
                        type = GL_UNSIGNED_SHORT;
                        size = 4;
                        break;
                    case QRhiVertexInputAttribute::UShort3:
                        type = GL_UNSIGNED_SHORT;
                        size = 3;
                        break;
                    case QRhiVertexInputAttribute::UShort2:
                        type = GL_UNSIGNED_SHORT;
                        size = 2;
                        break;
                    case QRhiVertexInputAttribute::UShort:
                        type = GL_UNSIGNED_SHORT;
                        size = 1;
                        break;
                    case QRhiVertexInputAttribute::SShort4:
                        type = GL_SHORT;
                        size = 4;
                        break;
                    case QRhiVertexInputAttribute::SShort3:
                        type = GL_SHORT;
                        size = 3;
                        break;
                    case QRhiVertexInputAttribute::SShort2:
                        type = GL_SHORT;
                        size = 2;
                        break;
                    case QRhiVertexInputAttribute::SShort:
                        type = GL_SHORT;
                        size = 1;
                        break;
                    default:
                        break;
                    }

                    const int locationIdx = it->location();
                    quint32 ofs = it->offset() + cmd.args.bindVertexBuffer.offset;
                    if (type == GL_UNSIGNED_INT || type == GL_INT) {
                        if (caps.intAttributes) {
                            f->glVertexAttribIPointer(GLuint(locationIdx), size, type, stride,
                                                      reinterpret_cast<const GLvoid *>(quintptr(ofs)));
                        } else {
                            qWarning("Current RHI backend does not support IntAttributes. Check supported features.");
                            // This is a trick to disable this attribute
                            if (locationIdx < CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT)
                                state.enabledAttribArrays[locationIdx] = true;
                        }
                    } else {
                        f->glVertexAttribPointer(GLuint(locationIdx), size, type, normalize, stride,
                                                 reinterpret_cast<const GLvoid *>(quintptr(ofs)));
                    }
                    if (locationIdx >= CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT || !state.enabledAttribArrays[locationIdx]) {
                        if (locationIdx < CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT)
                            state.enabledAttribArrays[locationIdx] = true;
                        f->glEnableVertexAttribArray(GLuint(locationIdx));
                    }
                    if (inputBinding->classification() == QRhiVertexInputBinding::PerInstance && caps.instancing) {
                        f->glVertexAttribDivisor(GLuint(locationIdx), inputBinding->instanceStepRate());
                        if (Q_LIKELY(locationIdx < CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT))
                            state.nonzeroAttribDivisor[locationIdx] = true;
                        else
                            state.maxUntrackedInstancedAttribute = qMax(state.maxUntrackedInstancedAttribute, locationIdx);
                        state.instancedAttributesUsed = true;
                    } else if ((locationIdx < CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT
                                && state.nonzeroAttribDivisor[locationIdx])
                               || Q_UNLIKELY(locationIdx >= CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT
                                             && locationIdx <= state.maxUntrackedInstancedAttribute))
                    {
                        f->glVertexAttribDivisor(GLuint(locationIdx), 0);
                        if (locationIdx < CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT)
                            state.nonzeroAttribDivisor[locationIdx] = false;
                    }
                }
            } else {
                qWarning("No graphics pipeline active for setVertexInput; ignored");
            }
        }
            break;
        case QGles2CommandBuffer::Command::BindIndexBuffer:
            state.indexType = cmd.args.bindIndexBuffer.type;
            state.indexStride = state.indexType == GL_UNSIGNED_SHORT ? sizeof(quint16) : sizeof(quint32);
            state.indexOffset = cmd.args.bindIndexBuffer.offset;
            if (state.currentElementArrayBuffer != cmd.args.bindIndexBuffer.buffer) {
                state.currentElementArrayBuffer = cmd.args.bindIndexBuffer.buffer;
                f->glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, state.currentElementArrayBuffer);
            }
            break;
        case QGles2CommandBuffer::Command::Draw:
        {
            QGles2GraphicsPipeline *psD = QRHI_RES(QGles2GraphicsPipeline, cmd.args.draw.ps);
            if (psD) {
                if (cmd.args.draw.instanceCount == 1 || !caps.instancing) {
                    f->glDrawArrays(psD->drawMode, GLint(cmd.args.draw.firstVertex), GLsizei(cmd.args.draw.vertexCount));
                } else {
                    f->glDrawArraysInstanced(psD->drawMode, GLint(cmd.args.draw.firstVertex), GLsizei(cmd.args.draw.vertexCount),
                                             GLsizei(cmd.args.draw.instanceCount));
                }
            } else {
                qWarning("No graphics pipeline active for draw; ignored");
            }
        }
            break;
        case QGles2CommandBuffer::Command::DrawIndexed:
        {
            QGles2GraphicsPipeline *psD = QRHI_RES(QGles2GraphicsPipeline, cmd.args.drawIndexed.ps);
            if (psD) {
                const GLvoid *ofs = reinterpret_cast<const GLvoid *>(
                            quintptr(cmd.args.drawIndexed.firstIndex * state.indexStride + state.indexOffset));
                if (cmd.args.drawIndexed.instanceCount == 1 || !caps.instancing) {
                    if (cmd.args.drawIndexed.baseVertex != 0 && caps.baseVertex) {
                        f->glDrawElementsBaseVertex(psD->drawMode,
                                                    GLsizei(cmd.args.drawIndexed.indexCount),
                                                    state.indexType,
                                                    ofs,
                                                    cmd.args.drawIndexed.baseVertex);
                    } else {
                        f->glDrawElements(psD->drawMode,
                                          GLsizei(cmd.args.drawIndexed.indexCount),
                                          state.indexType,
                                          ofs);
                    }
                } else {
                    if (cmd.args.drawIndexed.baseVertex != 0 && caps.baseVertex) {
                        f->glDrawElementsInstancedBaseVertex(psD->drawMode,
                                                             GLsizei(cmd.args.drawIndexed.indexCount),
                                                             state.indexType,
                                                             ofs,
                                                             GLsizei(cmd.args.drawIndexed.instanceCount),
                                                             cmd.args.drawIndexed.baseVertex);
                    } else {
                        f->glDrawElementsInstanced(psD->drawMode,
                                                   GLsizei(cmd.args.drawIndexed.indexCount),
                                                   state.indexType,
                                                   ofs,
                                                   GLsizei(cmd.args.drawIndexed.instanceCount));
                    }
                }
            } else {
                qWarning("No graphics pipeline active for drawIndexed; ignored");
            }
        }
            break;
        case QGles2CommandBuffer::Command::DrawIndirect:
        {
            QGles2GraphicsPipeline *psD = QRHI_RES(QGles2GraphicsPipeline, cmd.args.drawIndirect.ps);
            if (psD) {
                f->glBindBuffer(GL_DRAW_INDIRECT_BUFFER, cmd.args.drawIndirect.buffer);
                if (glMultiDrawArraysIndirect) {
                    const GLvoid *ofs = reinterpret_cast<const GLvoid *>(
                                quintptr(cmd.args.drawIndirect.offset));
                    glMultiDrawArraysIndirect(psD->drawMode,
                                              ofs,
                                              cmd.args.drawIndirect.drawCount,
                                              cmd.args.drawIndirect.stride);
                } else { // Fallback to issuing multiple single indirect draws
                    for (quint32 i = 0; i < cmd.args.drawIndirect.drawCount; ++i) {
                        const quintptr indirectOffset = quintptr(cmd.args.drawIndirect.offset)
                                + quintptr(i) * cmd.args.drawIndirect.stride;
                        const GLvoid *ofs = reinterpret_cast<const GLvoid *>(indirectOffset);
                        f->glDrawArraysIndirect(psD->drawMode,
                                                ofs);
                    }
                }
                f->glBindBuffer(GL_DRAW_INDIRECT_BUFFER, 0);
            } else {
                qWarning("No graphics pipeline active for drawIndirect; ignored");
            }
        }
            break;
        case QGles2CommandBuffer::Command::DrawIndexedIndirect:
        {
            QGles2GraphicsPipeline *psD = QRHI_RES(QGles2GraphicsPipeline, cmd.args.drawIndexedIndirect.ps);
            if (psD) {
                f->glBindBuffer(GL_DRAW_INDIRECT_BUFFER, cmd.args.drawIndexedIndirect.buffer);
                if (glMultiDrawElementsIndirect) {
                    const GLvoid *ofs = reinterpret_cast<const GLvoid *>(
                                quintptr(cmd.args.drawIndexedIndirect.offset));
                    glMultiDrawElementsIndirect(psD->drawMode,
                                                state.indexType,
                                                ofs,
                                                cmd.args.drawIndexedIndirect.drawCount,
                                                cmd.args.drawIndexedIndirect.stride);
                } else { // Fallback to issuing multiple single indirect draws
                    for (quint32 i = 0; i < cmd.args.drawIndexedIndirect.drawCount; ++i) {
                        const quintptr indirectOffset = quintptr(cmd.args.drawIndexedIndirect.offset)
                                + quintptr(i) * cmd.args.drawIndexedIndirect.stride;
                        const GLvoid *ofs = reinterpret_cast<const GLvoid *>(indirectOffset);
                        f->glDrawElementsIndirect(psD->drawMode,
                                                  state.indexType,
                                                  ofs);
                    }
                }
                f->glBindBuffer(GL_DRAW_INDIRECT_BUFFER, 0);
            } else {
                qWarning("No graphics pipeline active for drawIndexedIndirect; ignored");
            }
        }
            break;
        case QGles2CommandBuffer::Command::BindGraphicsPipeline:
            executeBindGraphicsPipeline(cbD, QRHI_RES(QGles2GraphicsPipeline, cmd.args.bindGraphicsPipeline.ps));
            break;
        case QGles2CommandBuffer::Command::BindShaderResources:
            bindShaderResources(cbD,
                                cmd.args.bindShaderResources.maybeGraphicsPs,
                                cmd.args.bindShaderResources.maybeComputePs,
                                cmd.args.bindShaderResources.srb,
                                cmd.args.bindShaderResources.dynamicOffsetPairs,
                                cmd.args.bindShaderResources.dynamicOffsetCount);
            break;
        case QGles2CommandBuffer::Command::BindFramebuffer:
        {
            QVarLengthArray<GLenum, 8> bufs;
            GLuint fbo = cmd.args.bindFramebuffer.fbo;
            if (!fbo)
                fbo = ctx->defaultFramebufferObject();
            f->glBindFramebuffer(GL_FRAMEBUFFER, fbo);
            if (fbo) {
                const int colorAttCount = cmd.args.bindFramebuffer.colorAttCount;
                bufs.append(colorAttCount > 0 ? GL_COLOR_ATTACHMENT0 : GL_NONE);
                if (caps.maxDrawBuffers > 1) {
                    for (int i = 1; i < colorAttCount; ++i)
                        bufs.append(GL_COLOR_ATTACHMENT0 + uint(i));
                }
            } else {
                if (cmd.args.bindFramebuffer.stereo && cmd.args.bindFramebuffer.stereoTarget == QRhiSwapChain::RightBuffer)
                    bufs.append(GL_BACK_RIGHT);
                else
                    bufs.append(caps.gles ? GL_BACK : GL_BACK_LEFT);
            }
            if (caps.hasDrawBuffersFunc)
                f->glDrawBuffers(bufs.count(), bufs.constData());
            if (caps.srgbWriteControl) {
                if (cmd.args.bindFramebuffer.srgb)
                    f->glEnable(GL_FRAMEBUFFER_SRGB);
                else
                    f->glDisable(GL_FRAMEBUFFER_SRGB);
            }
        }
            break;
        case QGles2CommandBuffer::Command::Clear:
            f->glDisable(GL_SCISSOR_TEST);
            if (cmd.args.clear.mask & GL_COLOR_BUFFER_BIT) {
                f->glColorMask(GL_TRUE, GL_TRUE, GL_TRUE, GL_TRUE);
                f->glClearColor(cmd.args.clear.c[0], cmd.args.clear.c[1], cmd.args.clear.c[2], cmd.args.clear.c[3]);
            }
            if (cmd.args.clear.mask & GL_DEPTH_BUFFER_BIT) {
                f->glDepthMask(GL_TRUE);
                f->glClearDepthf(cmd.args.clear.d);
            }
            if (cmd.args.clear.mask & GL_STENCIL_BUFFER_BIT) {
                f->glStencilMask(0xFF);
                f->glClearStencil(GLint(cmd.args.clear.s));
            }
            f->glClear(cmd.args.clear.mask);
            cbD->graphicsPassState.reset(); // altered depth/color write, invalidate in order to avoid confusing the state tracking
            break;
        case QGles2CommandBuffer::Command::BufferSubData:
            bindVertexIndexBufferWithStateReset(&state, f, cmd.args.bufferSubData.target, cmd.args.bufferSubData.buffer);
            f->glBufferSubData(cmd.args.bufferSubData.target, cmd.args.bufferSubData.offset, cmd.args.bufferSubData.size,
                               cmd.args.bufferSubData.data);
            break;
        case QGles2CommandBuffer::Command::GetBufferSubData:
        {
            QRhiReadbackResult *result = cmd.args.getBufferSubData.result;
            bindVertexIndexBufferWithStateReset(&state, f, cmd.args.getBufferSubData.target, cmd.args.getBufferSubData.buffer);
            if (caps.gles) {
                if (caps.properMapBuffer) {
                    void *p = f->glMapBufferRange(cmd.args.getBufferSubData.target,
                                                  cmd.args.getBufferSubData.offset,
                                                  cmd.args.getBufferSubData.size,
                                                  GL_MAP_READ_BIT);
                    if (p) {
                        result->data.resize(cmd.args.getBufferSubData.size);
                        memcpy(result->data.data(), p, size_t(cmd.args.getBufferSubData.size));
                        f->glUnmapBuffer(cmd.args.getBufferSubData.target);
                    }
                }
            } else {
                result->data.resize(cmd.args.getBufferSubData.size);
                f->glGetBufferSubData(cmd.args.getBufferSubData.target,
                                      cmd.args.getBufferSubData.offset,
                                      cmd.args.getBufferSubData.size,
                                      result->data.data());
            }
            if (result->completed)
                result->completed();
        }
            break;
        case QGles2CommandBuffer::Command::CopyTex:
        {
            GLuint fbo;
            f->glGenFramebuffers(1, &fbo);
            f->glBindFramebuffer(GL_FRAMEBUFFER, fbo);
            if (cmd.args.copyTex.srcTarget == GL_TEXTURE_3D
                || cmd.args.copyTex.srcTarget == GL_TEXTURE_2D_ARRAY
                || cmd.args.copyTex.srcTarget == GL_TEXTURE_1D_ARRAY) {
                f->glFramebufferTextureLayer(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, cmd.args.copyTex.srcTexture,
                                             cmd.args.copyTex.srcLevel, cmd.args.copyTex.srcZ);
            } else if (cmd.args.copyTex.srcTarget == GL_TEXTURE_1D) {
                glFramebufferTexture1D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0,
                                       cmd.args.copyTex.srcTarget, cmd.args.copyTex.srcTexture,
                                       cmd.args.copyTex.srcLevel);
            } else {
                f->glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0,
                                          cmd.args.copyTex.srcFaceTarget, cmd.args.copyTex.srcTexture, cmd.args.copyTex.srcLevel);
            }
            f->glBindTexture(cmd.args.copyTex.dstTarget, cmd.args.copyTex.dstTexture);
            if (cmd.args.copyTex.dstTarget == GL_TEXTURE_3D || cmd.args.copyTex.dstTarget == GL_TEXTURE_2D_ARRAY) {
                f->glCopyTexSubImage3D(cmd.args.copyTex.dstTarget, cmd.args.copyTex.dstLevel,
                                       cmd.args.copyTex.dstX, cmd.args.copyTex.dstY, cmd.args.copyTex.dstZ,
                                       cmd.args.copyTex.srcX, cmd.args.copyTex.srcY,
                                       cmd.args.copyTex.w, cmd.args.copyTex.h);
            } else if (cmd.args.copyTex.dstTarget == GL_TEXTURE_1D) {
                glCopyTexSubImage1D(cmd.args.copyTex.dstTarget, cmd.args.copyTex.dstLevel,
                                    cmd.args.copyTex.dstX, cmd.args.copyTex.srcX,
                                    cmd.args.copyTex.srcY, cmd.args.copyTex.w);
            } else {
                f->glCopyTexSubImage2D(cmd.args.copyTex.dstFaceTarget, cmd.args.copyTex.dstLevel,
                                       cmd.args.copyTex.dstX, cmd.args.copyTex.dstY,
                                       cmd.args.copyTex.srcX, cmd.args.copyTex.srcY,
                                       cmd.args.copyTex.w, cmd.args.copyTex.h);
            }
            f->glBindFramebuffer(GL_FRAMEBUFFER, ctx->defaultFramebufferObject());
            f->glDeleteFramebuffers(1, &fbo);
        }
            break;
        case QGles2CommandBuffer::Command::ReadPixels:
        {
            QRhiReadbackResult *result = cmd.args.readPixels.result;
            GLuint tex = cmd.args.readPixels.texture;
            GLuint fbo = 0;
            int mipLevel = 0;
            result->pixelSize = QSize(cmd.args.readPixels.w, cmd.args.readPixels.h);
            if (tex) {
                result->format = cmd.args.readPixels.format;
                mipLevel = cmd.args.readPixels.level;
                if (mipLevel == 0 || caps.nonBaseLevelFramebufferTexture) {
                    f->glGenFramebuffers(1, &fbo);
                    f->glBindFramebuffer(GL_FRAMEBUFFER, fbo);
                    if (cmd.args.readPixels.slice3D >= 0) {
                        f->glFramebufferTextureLayer(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0,
                                                     tex, mipLevel, cmd.args.readPixels.slice3D);
                    } else if (cmd.args.readPixels.readTarget == GL_TEXTURE_1D) {
                        glFramebufferTexture1D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0,
                                               cmd.args.readPixels.readTarget, tex, mipLevel);
                    } else {
                        f->glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0,
                                                  cmd.args.readPixels.readTarget, tex, mipLevel);
                    }
                }
            } else {
                result->format = QRhiTexture::RGBA8;
                // readPixels handles multisample resolving implicitly
            }
            const int x = cmd.args.readPixels.x;
            const int y = cmd.args.readPixels.y;
            const int w = cmd.args.readPixels.w;
            const int h = cmd.args.readPixels.h;
            if (mipLevel == 0 || caps.nonBaseLevelFramebufferTexture) {
                // With GLES, GL_RGBA is the only mandated readback format, so stick with it.
                // (and that's why we return false for the ReadBackAnyTextureFormat feature)
                if (result->format == QRhiTexture::R8 || result->format == QRhiTexture::RED_OR_ALPHA8) {
                    result->data.resizeForOverwrite(w * h);
                    QByteArray tmpBuf;
                    tmpBuf.resizeForOverwrite(w * h * 4);
                    f->glReadPixels(x, y, w, h, GL_RGBA, GL_UNSIGNED_BYTE, tmpBuf.data());
                    const quint8 *srcBase = reinterpret_cast<const quint8 *>(tmpBuf.constData());
                    quint8 *dstBase = reinterpret_cast<quint8 *>(result->data.data());
                    const int componentIndex = isFeatureSupported(QRhi::RedOrAlpha8IsRed) ? 0 : 3;
                    for (int y = 0; y < h; ++y) {
                        const quint8 *src = srcBase + y * w * 4;
                        quint8 *dst = dstBase + y * w;
                        int count = w;
                        while (count-- > 0) {
                            *dst++ = src[componentIndex];
                            src += 4;
                        }
                    }
                } else {
                    // For other formats try it because this can be relevant for some use cases;
                    // if it works, then fine, if not, there's nothing we can do.
                    [[maybe_unused]] GLenum glintformat;
                    [[maybe_unused]] GLenum glsizedintformat;
                    GLenum glformat;
                    GLenum gltype;
                    toGlTextureFormat(result->format, caps, &glintformat, &glsizedintformat, &glformat, &gltype);
                    quint32 byteSize;
                    textureFormatInfo(result->format, result->pixelSize, nullptr, &byteSize, nullptr);
                    result->data.resizeForOverwrite(byteSize);
                    f->glReadPixels(x, y, w, h, glformat, gltype, result->data.data());
                }
            } else {
                result->data.resizeForOverwrite(w * h * 4);
                result->data.fill('\0');
            }
            if (fbo) {
                f->glBindFramebuffer(GL_FRAMEBUFFER, ctx->defaultFramebufferObject());
                f->glDeleteFramebuffers(1, &fbo);
            }
            if (result->completed)
                result->completed();
        }
            break;
        case QGles2CommandBuffer::Command::SubImage:
            f->glBindTexture(cmd.args.subImage.target, cmd.args.subImage.texture);
            if (cmd.args.subImage.rowStartAlign != 4)
                f->glPixelStorei(GL_UNPACK_ALIGNMENT, cmd.args.subImage.rowStartAlign);
            if (cmd.args.subImage.rowLength != 0)
                f->glPixelStorei(GL_UNPACK_ROW_LENGTH, cmd.args.subImage.rowLength);
            if (cmd.args.subImage.target == GL_TEXTURE_3D || cmd.args.subImage.target == GL_TEXTURE_2D_ARRAY) {
                f->glTexSubImage3D(cmd.args.subImage.target, cmd.args.subImage.level,
                                   cmd.args.subImage.dx, cmd.args.subImage.dy, cmd.args.subImage.dz,
                                   cmd.args.subImage.w, cmd.args.subImage.h, 1,
                                   cmd.args.subImage.glformat, cmd.args.subImage.gltype,
                                   cmd.args.subImage.data);
            } else if (cmd.args.subImage.target == GL_TEXTURE_1D) {
                glTexSubImage1D(cmd.args.subImage.target, cmd.args.subImage.level,
                                cmd.args.subImage.dx, cmd.args.subImage.w,
                                cmd.args.subImage.glformat, cmd.args.subImage.gltype,
                                cmd.args.subImage.data);
            } else {
                f->glTexSubImage2D(cmd.args.subImage.faceTarget, cmd.args.subImage.level,
                                   cmd.args.subImage.dx, cmd.args.subImage.dy,
                                   cmd.args.subImage.w, cmd.args.subImage.h,
                                   cmd.args.subImage.glformat, cmd.args.subImage.gltype,
                                   cmd.args.subImage.data);
            }
            if (cmd.args.subImage.rowStartAlign != 4)
                f->glPixelStorei(GL_UNPACK_ALIGNMENT, 4);
            if (cmd.args.subImage.rowLength != 0)
                f->glPixelStorei(GL_UNPACK_ROW_LENGTH, 0);
            break;
        case QGles2CommandBuffer::Command::CompressedImage:
            f->glBindTexture(cmd.args.compressedImage.target, cmd.args.compressedImage.texture);
            if (cmd.args.compressedImage.target == GL_TEXTURE_3D || cmd.args.compressedImage.target == GL_TEXTURE_2D_ARRAY) {
                f->glCompressedTexImage3D(cmd.args.compressedImage.target, cmd.args.compressedImage.level,
                                          cmd.args.compressedImage.glintformat,
                                          cmd.args.compressedImage.w, cmd.args.compressedImage.h, cmd.args.compressedImage.depth,
                                          0, cmd.args.compressedImage.size, cmd.args.compressedImage.data);
            } else if (cmd.args.compressedImage.target == GL_TEXTURE_1D) {
                glCompressedTexImage1D(
                        cmd.args.compressedImage.target, cmd.args.compressedImage.level,
                        cmd.args.compressedImage.glintformat, cmd.args.compressedImage.w, 0,
                        cmd.args.compressedImage.size, cmd.args.compressedImage.data);
            } else {
                f->glCompressedTexImage2D(cmd.args.compressedImage.faceTarget, cmd.args.compressedImage.level,
                                          cmd.args.compressedImage.glintformat,
                                          cmd.args.compressedImage.w, cmd.args.compressedImage.h,
                                          0, cmd.args.compressedImage.size, cmd.args.compressedImage.data);
            }
            break;
        case QGles2CommandBuffer::Command::CompressedSubImage:
            f->glBindTexture(cmd.args.compressedSubImage.target, cmd.args.compressedSubImage.texture);
            if (cmd.args.compressedSubImage.target == GL_TEXTURE_3D || cmd.args.compressedSubImage.target == GL_TEXTURE_2D_ARRAY) {
                f->glCompressedTexSubImage3D(cmd.args.compressedSubImage.target, cmd.args.compressedSubImage.level,
                                             cmd.args.compressedSubImage.dx, cmd.args.compressedSubImage.dy, cmd.args.compressedSubImage.dz,
                                             cmd.args.compressedSubImage.w, cmd.args.compressedSubImage.h, 1,
                                             cmd.args.compressedSubImage.glintformat,
                                             cmd.args.compressedSubImage.size, cmd.args.compressedSubImage.data);
            } else if (cmd.args.compressedImage.target == GL_TEXTURE_1D) {
                glCompressedTexSubImage1D(
                        cmd.args.compressedSubImage.target, cmd.args.compressedSubImage.level,
                        cmd.args.compressedSubImage.dx, cmd.args.compressedSubImage.w,
                        cmd.args.compressedSubImage.glintformat, cmd.args.compressedSubImage.size,
                        cmd.args.compressedSubImage.data);
            } else {
                f->glCompressedTexSubImage2D(cmd.args.compressedSubImage.faceTarget, cmd.args.compressedSubImage.level,
                                             cmd.args.compressedSubImage.dx, cmd.args.compressedSubImage.dy,
                                             cmd.args.compressedSubImage.w, cmd.args.compressedSubImage.h,
                                             cmd.args.compressedSubImage.glintformat,
                                             cmd.args.compressedSubImage.size, cmd.args.compressedSubImage.data);
            }
            break;
        case QGles2CommandBuffer::Command::BlitFromRenderbuffer:
        {
            // Altering the scissor state, so reset the stored state, although
            // not strictly required as long as blit is done in endPass() only.
            cbD->graphicsPassState.reset();
            f->glDisable(GL_SCISSOR_TEST);
            GLuint fbo[2];
            f->glGenFramebuffers(2, fbo);
            f->glBindFramebuffer(GL_READ_FRAMEBUFFER, fbo[0]);
            const bool ds = cmd.args.blitFromRenderbuffer.isDepthStencil;
            if (ds) {
                f->glFramebufferRenderbuffer(GL_READ_FRAMEBUFFER, GL_DEPTH_ATTACHMENT,
                                             GL_RENDERBUFFER, cmd.args.blitFromRenderbuffer.renderbuffer);
                f->glFramebufferRenderbuffer(GL_READ_FRAMEBUFFER, GL_STENCIL_ATTACHMENT,
                                             GL_RENDERBUFFER, cmd.args.blitFromRenderbuffer.renderbuffer);
            } else {
                f->glFramebufferRenderbuffer(GL_READ_FRAMEBUFFER, GL_COLOR_ATTACHMENT0,
                                             GL_RENDERBUFFER, cmd.args.blitFromRenderbuffer.renderbuffer);
            }
            f->glBindFramebuffer(GL_DRAW_FRAMEBUFFER, fbo[1]);
            if (cmd.args.blitFromRenderbuffer.target == GL_TEXTURE_3D || cmd.args.blitFromRenderbuffer.target == GL_TEXTURE_2D_ARRAY) {
                if (ds) {
                    f->glFramebufferTextureLayer(GL_DRAW_FRAMEBUFFER, GL_DEPTH_ATTACHMENT,
                                                cmd.args.blitFromRenderbuffer.dstTexture,
                                                cmd.args.blitFromRenderbuffer.dstLevel,
                                                cmd.args.blitFromRenderbuffer.dstLayer);
                    f->glFramebufferTextureLayer(GL_DRAW_FRAMEBUFFER, GL_STENCIL_ATTACHMENT,
                                                cmd.args.blitFromRenderbuffer.dstTexture,
                                                cmd.args.blitFromRenderbuffer.dstLevel,
                                                cmd.args.blitFromRenderbuffer.dstLayer);
                } else {
                    f->glFramebufferTextureLayer(GL_DRAW_FRAMEBUFFER, GL_COLOR_ATTACHMENT0,
                                                cmd.args.blitFromRenderbuffer.dstTexture,
                                                cmd.args.blitFromRenderbuffer.dstLevel,
                                                cmd.args.blitFromRenderbuffer.dstLayer);
                }
            } else {
                if (ds) {
                    f->glFramebufferTexture2D(GL_DRAW_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, cmd.args.blitFromRenderbuffer.target,
                                            cmd.args.blitFromRenderbuffer.dstTexture, cmd.args.blitFromRenderbuffer.dstLevel);
                    f->glFramebufferTexture2D(GL_DRAW_FRAMEBUFFER, GL_STENCIL_ATTACHMENT, cmd.args.blitFromRenderbuffer.target,
                                            cmd.args.blitFromRenderbuffer.dstTexture, cmd.args.blitFromRenderbuffer.dstLevel);
                } else {
                    f->glFramebufferTexture2D(GL_DRAW_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, cmd.args.blitFromRenderbuffer.target,
                                            cmd.args.blitFromRenderbuffer.dstTexture, cmd.args.blitFromRenderbuffer.dstLevel);
                }
            }
            if (ds && !caps.gles) {
                f->glReadBuffer(GL_NONE);
                const GLenum noBuf = GL_NONE;
                f->glDrawBuffers(1, &noBuf);
            }
            f->glBlitFramebuffer(0, 0, cmd.args.blitFromRenderbuffer.w, cmd.args.blitFromRenderbuffer.h,
                                 0, 0, cmd.args.blitFromRenderbuffer.w, cmd.args.blitFromRenderbuffer.h,
                                 ds ? GL_DEPTH_BUFFER_BIT | GL_STENCIL_BUFFER_BIT : GL_COLOR_BUFFER_BIT,
                                 GL_NEAREST); // Qt 5 used Nearest when resolving samples, stick to that
            f->glBindFramebuffer(GL_FRAMEBUFFER, ctx->defaultFramebufferObject());
            f->glDeleteFramebuffers(2, fbo);
        }
            break;
        case QGles2CommandBuffer::Command::BlitFromTexture:
        {
            // Altering the scissor state, so reset the stored state, although
            // not strictly required as long as blit is done in endPass() only.
            cbD->graphicsPassState.reset();
            f->glDisable(GL_SCISSOR_TEST);
            GLuint fbo[2];
            f->glGenFramebuffers(2, fbo);
            f->glBindFramebuffer(GL_READ_FRAMEBUFFER, fbo[0]);
            const bool ds = cmd.args.blitFromTexture.isDepthStencil;
            if (cmd.args.blitFromTexture.srcTarget == GL_TEXTURE_2D_MULTISAMPLE_ARRAY) {
                if (ds) {
                    f->glFramebufferTextureLayer(GL_READ_FRAMEBUFFER, GL_DEPTH_ATTACHMENT,
                                                 cmd.args.blitFromTexture.srcTexture,
                                                 cmd.args.blitFromTexture.srcLevel,
                                                 cmd.args.blitFromTexture.srcLayer);
                    f->glFramebufferTextureLayer(GL_READ_FRAMEBUFFER, GL_STENCIL_ATTACHMENT,
                                                 cmd.args.blitFromTexture.srcTexture,
                                                 cmd.args.blitFromTexture.srcLevel,
                                                 cmd.args.blitFromTexture.srcLayer);
                } else {
                    f->glFramebufferTextureLayer(GL_READ_FRAMEBUFFER, GL_COLOR_ATTACHMENT0,
                                                 cmd.args.blitFromTexture.srcTexture,
                                                 cmd.args.blitFromTexture.srcLevel,
                                                 cmd.args.blitFromTexture.srcLayer);
                }
            } else {
                if (ds) {
                    f->glFramebufferTexture2D(GL_READ_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, cmd.args.blitFromTexture.srcTarget,
                                              cmd.args.blitFromTexture.srcTexture, cmd.args.blitFromTexture.srcLevel);
                    f->glFramebufferTexture2D(GL_READ_FRAMEBUFFER, GL_STENCIL_ATTACHMENT, cmd.args.blitFromTexture.srcTarget,
                                              cmd.args.blitFromTexture.srcTexture, cmd.args.blitFromTexture.srcLevel);
                } else {
                    f->glFramebufferTexture2D(GL_READ_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, cmd.args.blitFromTexture.srcTarget,
                                              cmd.args.blitFromTexture.srcTexture, cmd.args.blitFromTexture.srcLevel);
                }
            }
            f->glBindFramebuffer(GL_DRAW_FRAMEBUFFER, fbo[1]);
            if (cmd.args.blitFromTexture.dstTarget == GL_TEXTURE_3D || cmd.args.blitFromTexture.dstTarget == GL_TEXTURE_2D_ARRAY) {
                if (ds) {
                    f->glFramebufferTextureLayer(GL_DRAW_FRAMEBUFFER, GL_DEPTH_ATTACHMENT,
                                                 cmd.args.blitFromTexture.dstTexture,
                                                 cmd.args.blitFromTexture.dstLevel,
                                                 cmd.args.blitFromTexture.dstLayer);
                    f->glFramebufferTextureLayer(GL_DRAW_FRAMEBUFFER, GL_STENCIL_ATTACHMENT,
                                                 cmd.args.blitFromTexture.dstTexture,
                                                 cmd.args.blitFromTexture.dstLevel,
                                                 cmd.args.blitFromTexture.dstLayer);
                } else {
                    f->glFramebufferTextureLayer(GL_DRAW_FRAMEBUFFER, GL_COLOR_ATTACHMENT0,
                                                 cmd.args.blitFromTexture.dstTexture,
                                                 cmd.args.blitFromTexture.dstLevel,
                                                 cmd.args.blitFromTexture.dstLayer);
                }
            } else {
                if (ds) {
                    f->glFramebufferTexture2D(GL_DRAW_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, cmd.args.blitFromTexture.dstTarget,
                                              cmd.args.blitFromTexture.dstTexture, cmd.args.blitFromTexture.dstLevel);
                    f->glFramebufferTexture2D(GL_DRAW_FRAMEBUFFER, GL_STENCIL_ATTACHMENT, cmd.args.blitFromTexture.dstTarget,
                                              cmd.args.blitFromTexture.dstTexture, cmd.args.blitFromTexture.dstLevel);
                } else {
                    f->glFramebufferTexture2D(GL_DRAW_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, cmd.args.blitFromTexture.dstTarget,
                                              cmd.args.blitFromTexture.dstTexture, cmd.args.blitFromTexture.dstLevel);
                }
            }
            if (ds && !caps.gles) {
                f->glReadBuffer(GL_NONE);
                const GLenum noBuf = GL_NONE;
                f->glDrawBuffers(1, &noBuf);
            }
            f->glBlitFramebuffer(0, 0, cmd.args.blitFromTexture.w, cmd.args.blitFromTexture.h,
                                 0, 0, cmd.args.blitFromTexture.w, cmd.args.blitFromTexture.h,
                                 ds ? GL_DEPTH_BUFFER_BIT | GL_STENCIL_BUFFER_BIT : GL_COLOR_BUFFER_BIT,
                                 GL_NEAREST); // Qt 5 used Nearest when resolving samples, stick to that
            f->glBindFramebuffer(GL_FRAMEBUFFER, ctx->defaultFramebufferObject());
            f->glDeleteFramebuffers(2, fbo);
        }
            break;
        case QGles2CommandBuffer::Command::GenMip:
            f->glBindTexture(cmd.args.genMip.target, cmd.args.genMip.texture);
            f->glGenerateMipmap(cmd.args.genMip.target);
            break;
        case QGles2CommandBuffer::Command::BindComputePipeline:
        {
            QGles2ComputePipeline *psD = QRHI_RES(QGles2ComputePipeline, cmd.args.bindComputePipeline.ps);
            f->glUseProgram(psD->program);
        }
            break;
        case QGles2CommandBuffer::Command::Dispatch:
            f->glDispatchCompute(cmd.args.dispatch.x, cmd.args.dispatch.y, cmd.args.dispatch.z);
            break;
        case QGles2CommandBuffer::Command::BarriersForPass:
        {
            if (!caps.compute)
                break;
            GLbitfield barriers = 0;
            QRhiPassResourceTracker &tracker(cbD->passResTrackers[cmd.args.barriersForPass.trackerIndex]);
            // we only care about after-write, not any other accesses, and
            // cannot tell if something was written in a shader several passes
            // ago: now the previously written resource may be used with an
            // access that was not in the previous passes, result in a missing
            // barrier in theory. Hence setting all barrier bits whenever
            // something previously written is used for the first time in a
            // subsequent pass.
            for (const auto &[rhiB, trackedB]: tracker.buffers()) {
                Q_UNUSED(rhiB)
                QGles2Buffer::Access accessBeforePass = QGles2Buffer::Access(trackedB.stateAtPassBegin.access);
                if (bufferAccessIsWrite(accessBeforePass))
                    barriers |= barriersForBuffer();
            }
            for (const auto &[rhiT, trackedT]: tracker.textures()) {
                Q_UNUSED(rhiT)
                QGles2Texture::Access accessBeforePass = QGles2Texture::Access(trackedT.stateAtPassBegin.access);
                if (textureAccessIsWrite(accessBeforePass))
                    barriers |= barriersForTexture();
            }
            if (barriers)
                f->glMemoryBarrier(barriers);
        }
            break;
        case QGles2CommandBuffer::Command::Barrier:
            if (caps.compute)
                f->glMemoryBarrier(cmd.args.barrier.barriers);
            break;
        case QGles2CommandBuffer::Command::InvalidateFramebuffer:
            if (caps.gles && caps.ctxMajor >= 3) {
                f->glBindFramebuffer(GL_FRAMEBUFFER, cmd.args.invalidateFramebuffer.fbo);
                f->glInvalidateFramebuffer(GL_DRAW_FRAMEBUFFER,
                                           cmd.args.invalidateFramebuffer.attCount,
                                           cmd.args.invalidateFramebuffer.att);
            }
            break;
        default:
            break;
        }
    }
    if (state.instancedAttributesUsed) {
        for (int i = 0; i < CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT; ++i) {
            if (state.nonzeroAttribDivisor[i])
                 f->glVertexAttribDivisor(GLuint(i), 0);
        }
        for (int i = CommandBufferExecTrackedState::TRACKED_ATTRIB_COUNT; i <= state.maxUntrackedInstancedAttribute; ++i)
            f->glVertexAttribDivisor(GLuint(i), 0);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 4229, as _ZN9QRhiGles227executeBindGraphicsPipelineEP19QGles2CommandBufferP22QGles2GraphicsPipeline
inline void QRhiGles2::executeBindGraphicsPipeline(QGles2CommandBuffer *cbD, QGles2GraphicsPipeline *psD)
{
    QGles2CommandBuffer::GraphicsPassState &state(cbD->graphicsPassState);
    const bool forceUpdate = !state.valid;
    state.valid = true;

    const bool scissor = psD->m_flags.testFlag(QRhiGraphicsPipeline::UsesScissor);
    if (forceUpdate || scissor != state.scissor) {
        state.scissor = scissor;
        if (scissor)
            f->glEnable(GL_SCISSOR_TEST);
        else
            f->glDisable(GL_SCISSOR_TEST);
    }

    const bool cullFace = psD->m_cullMode != QRhiGraphicsPipeline::None;
    const GLenum cullMode = cullFace ? toGlCullMode(psD->m_cullMode) : GL_NONE;
    if (forceUpdate || cullFace != state.cullFace || cullMode != state.cullMode) {
        state.cullFace = cullFace;
        state.cullMode = cullMode;
        if (cullFace) {
            f->glEnable(GL_CULL_FACE);
            f->glCullFace(cullMode);
        } else {
            f->glDisable(GL_CULL_FACE);
        }
    }

    const GLenum frontFace = toGlFrontFace(psD->m_frontFace);
    if (forceUpdate || frontFace != state.frontFace) {
        state.frontFace = frontFace;
        f->glFrontFace(frontFace);
    }

    const GLenum polygonMode = toGlPolygonMode(psD->m_polygonMode);
    if (glPolygonMode && (forceUpdate || polygonMode != state.polygonMode)) {
        state.polygonMode = polygonMode;
        glPolygonMode(GL_FRONT_AND_BACK, polygonMode);
    }

    if (!psD->m_targetBlends.isEmpty()) {
        GLint buffer = 0;
        bool anyBlendEnabled = false;
        for (const auto targetBlend : psD->m_targetBlends) {
            const QGles2CommandBuffer::GraphicsPassState::ColorMask colorMask = {
                targetBlend.colorWrite.testFlag(QRhiGraphicsPipeline::R),
                targetBlend.colorWrite.testFlag(QRhiGraphicsPipeline::G),
                targetBlend.colorWrite.testFlag(QRhiGraphicsPipeline::B),
                targetBlend.colorWrite.testFlag(QRhiGraphicsPipeline::A)
            };
            if (forceUpdate || colorMask != state.colorMask[buffer]) {
                state.colorMask[buffer] = colorMask;
                if (caps.perRenderTargetBlending)
                    f->glColorMaski(buffer, colorMask.r, colorMask.g, colorMask.b, colorMask.a);
                else
                    f->glColorMask(colorMask.r, colorMask.g, colorMask.b, colorMask.a);
            }

            const bool blendEnabled = targetBlend.enable;
            const QGles2CommandBuffer::GraphicsPassState::Blend blend = {
                toGlBlendFactor(targetBlend.srcColor),
                toGlBlendFactor(targetBlend.dstColor),
                toGlBlendFactor(targetBlend.srcAlpha),
                toGlBlendFactor(targetBlend.dstAlpha),
                toGlBlendOp(targetBlend.opColor),
                toGlBlendOp(targetBlend.opAlpha)
            };
            anyBlendEnabled |= blendEnabled;
            if (forceUpdate || blendEnabled != state.blendEnabled[buffer] || (blendEnabled && blend != state.blend[buffer])) {
                state.blendEnabled[buffer] = blendEnabled;
                if (blendEnabled) {
                    state.blend[buffer] = blend;
                    if (caps.perRenderTargetBlending) {
                        f->glBlendFuncSeparatei(buffer, blend.srcColor, blend.dstColor, blend.srcAlpha, blend.dstAlpha);
                        f->glBlendEquationSeparatei(buffer, blend.opColor, blend.opAlpha);
                    } else {
                        f->glBlendFuncSeparate(blend.srcColor, blend.dstColor, blend.srcAlpha, blend.dstAlpha);
                        f->glBlendEquationSeparate(blend.opColor, blend.opAlpha);
                    }
                }
            }
            buffer++;
            if (!caps.perRenderTargetBlending)
                break;
        }
        if (anyBlendEnabled)
            f->glEnable(GL_BLEND);
        else
            f->glDisable(GL_BLEND);
    } else {
        const QGles2CommandBuffer::GraphicsPassState::ColorMask colorMask = { true, true, true, true };
        if (forceUpdate || colorMask != state.colorMask[0]) {
            state.colorMask[0] = colorMask;
            f->glColorMask(GL_TRUE, GL_TRUE, GL_TRUE, GL_TRUE);
        }
        const bool blendEnabled = false;
        if (forceUpdate || blendEnabled != state.blendEnabled[0]) {
            state.blendEnabled[0] = blendEnabled;
            f->glDisable(GL_BLEND);
        }
    }

    const bool depthTest = psD->m_depthTest;
    if (forceUpdate || depthTest != state.depthTest) {
        state.depthTest = depthTest;
        if (depthTest)
            f->glEnable(GL_DEPTH_TEST);
        else
            f->glDisable(GL_DEPTH_TEST);
    }

    const bool depthWrite = psD->m_depthWrite;
    if (forceUpdate || depthWrite != state.depthWrite) {
        state.depthWrite = depthWrite;
        f->glDepthMask(depthWrite);
    }

    const bool depthClamp = psD->m_depthClamp;
    if (caps.depthClamp && (forceUpdate || depthClamp != state.depthClamp)) {
        state.depthClamp = depthClamp;
        if (depthClamp)
            f->glEnable(GL_DEPTH_CLAMP);
        else
            f->glDisable(GL_DEPTH_CLAMP);
    }

    const GLenum depthFunc = toGlCompareOp(psD->m_depthOp);
    if (forceUpdate || depthFunc != state.depthFunc) {
        state.depthFunc = depthFunc;
        f->glDepthFunc(depthFunc);
    }

    const bool stencilTest = psD->m_stencilTest;
    const GLuint stencilReadMask = psD->m_stencilReadMask;
    const GLuint stencilWriteMask = psD->m_stencilWriteMask;
    const QGles2CommandBuffer::GraphicsPassState::StencilFace stencilFront = {
        toGlCompareOp(psD->m_stencilFront.compareOp),
        toGlStencilOp(psD->m_stencilFront.failOp),
        toGlStencilOp(psD->m_stencilFront.depthFailOp),
        toGlStencilOp(psD->m_stencilFront.passOp)
    };
    const QGles2CommandBuffer::GraphicsPassState::StencilFace stencilBack = {
        toGlCompareOp(psD->m_stencilBack.compareOp),
        toGlStencilOp(psD->m_stencilBack.failOp),
        toGlStencilOp(psD->m_stencilBack.depthFailOp),
        toGlStencilOp(psD->m_stencilBack.passOp)
    };
    if (forceUpdate || stencilTest != state.stencilTest
            || (stencilTest
                && (stencilReadMask != state.stencilReadMask || stencilWriteMask != state.stencilWriteMask
                    || stencilFront != state.stencil[0] || stencilBack != state.stencil[1])))
    {
        state.stencilTest = stencilTest;
        if (stencilTest) {
            state.stencilReadMask = stencilReadMask;
            state.stencilWriteMask = stencilWriteMask;
            state.stencil[0] = stencilFront;
            state.stencil[1] = stencilBack;

            f->glEnable(GL_STENCIL_TEST);

            f->glStencilFuncSeparate(GL_FRONT, stencilFront.func, state.dynamic.stencilRef, stencilReadMask);
            f->glStencilOpSeparate(GL_FRONT, stencilFront.failOp, stencilFront.zfailOp, stencilFront.zpassOp);
            f->glStencilMaskSeparate(GL_FRONT, stencilWriteMask);

            f->glStencilFuncSeparate(GL_BACK, stencilBack.func, state.dynamic.stencilRef, stencilReadMask);
            f->glStencilOpSeparate(GL_BACK, stencilBack.failOp, stencilBack.zfailOp, stencilBack.zpassOp);
            f->glStencilMaskSeparate(GL_BACK, stencilWriteMask);
        } else {
            f->glDisable(GL_STENCIL_TEST);
        }
    }

    const bool polyOffsetFill = psD->m_depthBias != 0 || !qFuzzyIsNull(psD->m_slopeScaledDepthBias);
    const float polyOffsetFactor = psD->m_slopeScaledDepthBias;
    const float polyOffsetUnits = psD->m_depthBias;
    if (forceUpdate || state.polyOffsetFill != polyOffsetFill
            || polyOffsetFactor != state.polyOffsetFactor || polyOffsetUnits != state.polyOffsetUnits)
    {
        state.polyOffsetFill = polyOffsetFill;
        state.polyOffsetFactor = polyOffsetFactor;
        state.polyOffsetUnits = polyOffsetUnits;
        if (polyOffsetFill) {
            f->glPolygonOffset(polyOffsetFactor, polyOffsetUnits);
            f->glEnable(GL_POLYGON_OFFSET_FILL);
        } else {
            f->glDisable(GL_POLYGON_OFFSET_FILL);
        }
    }

    if (psD->m_topology == QRhiGraphicsPipeline::Lines || psD->m_topology == QRhiGraphicsPipeline::LineStrip) {
        const float lineWidth = psD->m_lineWidth;
        if (forceUpdate || lineWidth != state.lineWidth) {
            state.lineWidth = lineWidth;
            f->glLineWidth(lineWidth);
        }
    }

    if (psD->m_topology == QRhiGraphicsPipeline::Patches) {
        const int cpCount = psD->m_patchControlPointCount;
        if (forceUpdate || cpCount != state.cpCount) {
            state.cpCount = cpCount;
            f->glPatchParameteri(GL_PATCH_VERTICES, qMax(1, cpCount));
        }
    }

    f->glUseProgram(psD->program);
}

//  from src/gui/rhi/qrhigles2.cpp, line 4504, as _ZN9QRhiGles219bindCombinedSamplerEP19QGles2CommandBufferP13QGles2TextureP13QGles2SamplerPvjiPiPb
inline void QRhiGles2::bindCombinedSampler(QGles2CommandBuffer *cbD, QGles2Texture *texD, QGles2Sampler *samplerD,
                                    void *ps, uint psGeneration, int glslLocation,
                                    int *texUnit, bool *activeTexUnitAltered)
{
    const bool samplerStateValid = texD->samplerState == samplerD->d;
    const bool cachedStateInRange = *texUnit < 16;
    bool updateTextureBinding = true;
    if (samplerStateValid && cachedStateInRange) {
        // If we already encountered the same texture with
        // the same pipeline for this texture unit in the
        // current pass, then the shader program already
        // has the uniform set. As in a 3D scene one model
        // often has more than one associated texture map,
        // the savings here can become significant,
        // depending on the scene.
        if (cbD->textureUnitState[*texUnit].ps == ps
                && cbD->textureUnitState[*texUnit].psGeneration == psGeneration
                && cbD->textureUnitState[*texUnit].texture == texD->texture)
        {
            updateTextureBinding = false;
        }
    }
    if (updateTextureBinding) {
        f->glActiveTexture(GL_TEXTURE0 + uint(*texUnit));
        *activeTexUnitAltered = true;
        f->glBindTexture(texD->target, texD->texture);
        f->glUniform1i(glslLocation, *texUnit);
        if (cachedStateInRange) {
            cbD->textureUnitState[*texUnit].ps = ps;
            cbD->textureUnitState[*texUnit].psGeneration = psGeneration;
            cbD->textureUnitState[*texUnit].texture = texD->texture;
        }
    }
    ++(*texUnit);
    if (!samplerStateValid) {
        f->glTexParameteri(texD->target, GL_TEXTURE_MIN_FILTER, GLint(samplerD->d.glminfilter));
        f->glTexParameteri(texD->target, GL_TEXTURE_MAG_FILTER, GLint(samplerD->d.glmagfilter));
        f->glTexParameteri(texD->target, GL_TEXTURE_WRAP_S, GLint(samplerD->d.glwraps));
        f->glTexParameteri(texD->target, GL_TEXTURE_WRAP_T, GLint(samplerD->d.glwrapt));
        if (caps.texture3D && texD->target == GL_TEXTURE_3D)
            f->glTexParameteri(texD->target, GL_TEXTURE_WRAP_R, GLint(samplerD->d.glwrapr));
        if (caps.textureCompareMode) {
            if (samplerD->d.gltexcomparefunc != GL_NEVER) {
                f->glTexParameteri(texD->target, GL_TEXTURE_COMPARE_MODE, GL_COMPARE_REF_TO_TEXTURE);
                f->glTexParameteri(texD->target, GL_TEXTURE_COMPARE_FUNC, GLint(samplerD->d.gltexcomparefunc));
            } else {
                f->glTexParameteri(texD->target, GL_TEXTURE_COMPARE_MODE, GL_NONE);
            }
        }
        texD->samplerState = samplerD->d;
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 4557, as _ZN9QRhiGles219bindShaderResourcesEP19QGles2CommandBufferP20QRhiGraphicsPipelineP19QRhiComputePipelineP26QRhiShaderResourceBindingsPKji
inline void QRhiGles2::bindShaderResources(QGles2CommandBuffer *cbD,
                                    QRhiGraphicsPipeline *maybeGraphicsPs, QRhiComputePipeline *maybeComputePs,
                                    QRhiShaderResourceBindings *srb,
                                    const uint *dynOfsPairs, int dynOfsCount)
{
    QGles2ShaderResourceBindings *srbD = QRHI_RES(QGles2ShaderResourceBindings, srb);
    int texUnit = 1; // start from unit 1, keep 0 for resource mgmt stuff to avoid clashes
    bool activeTexUnitAltered = false;
    QGles2UniformDescriptionVector &uniforms(maybeGraphicsPs ? QRHI_RES(QGles2GraphicsPipeline, maybeGraphicsPs)->uniforms
                                                             : QRHI_RES(QGles2ComputePipeline, maybeComputePs)->uniforms);
    QGles2UniformState *uniformState = maybeGraphicsPs ? QRHI_RES(QGles2GraphicsPipeline, maybeGraphicsPs)->uniformState
                                                       : QRHI_RES(QGles2ComputePipeline, maybeComputePs)->uniformState;
    m_scratch.separateTextureBindings.clear();
    m_scratch.separateSamplerBindings.clear();

    for (int i = 0, ie = srbD->m_bindings.size(); i != ie; ++i) {
        const QRhiShaderResourceBinding::Data *b = shaderResourceBindingData(srbD->m_bindings.at(i));

        switch (b->type) {
        case QRhiShaderResourceBinding::UniformBuffer:
        {
            int viewOffset = b->u.ubuf.offset;
            for (int j = 0; j < dynOfsCount; ++j) {
                if (dynOfsPairs[2 * j] == uint(b->binding)) {
                    viewOffset = int(dynOfsPairs[2 * j + 1]);
                    break;
                }
            }
            QGles2Buffer *bufD = QRHI_RES(QGles2Buffer, b->u.ubuf.buf);
            const char *bufView = bufD->data.constData() + viewOffset;
            for (const QGles2UniformDescription &uniform : std::as_const(uniforms)) {
                if (uniform.binding == b->binding) {
                    const qint64 readOffset = qint64(viewOffset) + uniform.offset;
                    const qint64 readSize = qrhi_std140_read_size(uniform.type, uniform.arrayDim);
                    if (readOffset < 0 || readOffset + readSize > bufD->data.size()) {
                        qWarning("Uniform with buffer binding %d, buffer offset %u, type %d, array "
                                 "dimension %d would read outside of the uniform buffer of size %lld. "
                                 "Skipping.",
                                 uniform.binding, uniform.offset, uniform.type, uniform.arrayDim,
                                 qint64(bufD->data.size()));
                        continue;
                    }

                    // in a uniform buffer everything is at least 4 byte aligned
                    // so this should not cause unaligned reads
                    const void *src = bufView + uniform.offset;

#ifndef QT_NO_DEBUG
                    if (uniform.arrayDim > 0
                            && uniform.type != QShaderDescription::Float
                            && uniform.type != QShaderDescription::Vec2
                            && uniform.type != QShaderDescription::Vec3
                            && uniform.type != QShaderDescription::Vec4
                            && uniform.type != QShaderDescription::Int
                            && uniform.type != QShaderDescription::Int2
                            && uniform.type != QShaderDescription::Int3
                            && uniform.type != QShaderDescription::Int4
                            && uniform.type != QShaderDescription::Mat2
                            && uniform.type != QShaderDescription::Mat3
                            && uniform.type != QShaderDescription::Mat4)
                    {
                        qWarning("Uniform with buffer binding %d, buffer offset %d, type %d is an array, "
                                 "but arrays are only supported for float, vec2, vec3, vec4, int, "
                                 "ivec2, ivec3, ivec4, mat2, mat3 and mat4. "
                                 "Only the first element will be set.",
                                 uniform.binding, uniform.offset, uniform.type);
                    }
#endif

                    // Our input is an std140 layout uniform block. See
                    // "Standard Uniform Block Layout" in section 7.6.2.2 of
                    // the OpenGL spec. This has some peculiar alignment
                    // requirements, which is not what glUniform* wants. Hence
                    // the unpacking/repacking for arrays and certain types.

                    switch (uniform.type) {
                    case QShaderDescription::Float:
                    {
                        const int elemCount = uniform.arrayDim;
                        if (elemCount < 1) {
                            const float v = *reinterpret_cast<const float *>(src);
                            if (uniform.glslLocation <= QGles2UniformState::MAX_TRACKED_LOCATION) {
                                QGles2UniformState &thisUniformState(uniformState[uniform.glslLocation]);
                                if (thisUniformState.componentCount != 1 || thisUniformState.v[0] != v) {
                                    thisUniformState.componentCount = 1;
                                    thisUniformState.v[0] = v;
                                    f->glUniform1f(uniform.glslLocation, v);
                                }
                            } else {
                                f->glUniform1f(uniform.glslLocation, v);
                            }
                        } else {
                            // input is 16 bytes per element as per std140, have to convert to packed
                            m_scratch.packedArray.resize(elemCount);
                            qrhi_std140_to_packed(&m_scratch.packedArray.data()->f, 1, elemCount, src);
                            f->glUniform1fv(uniform.glslLocation, elemCount, &m_scratch.packedArray.constData()->f);
                        }
                    }
                        break;
                    case QShaderDescription::Vec2:
                    {
                        const int elemCount = uniform.arrayDim;
                        if (elemCount < 1) {
                            const float *v = reinterpret_cast<const float *>(src);
                            if (uniform.glslLocation <= QGles2UniformState::MAX_TRACKED_LOCATION) {
                                QGles2UniformState &thisUniformState(uniformState[uniform.glslLocation]);
                                if (thisUniformState.componentCount != 2
                                        || thisUniformState.v[0] != v[0]
                                        || thisUniformState.v[1] != v[1])
                                {
                                    thisUniformState.componentCount = 2;
                                    thisUniformState.v[0] = v[0];
                                    thisUniformState.v[1] = v[1];
                                    f->glUniform2fv(uniform.glslLocation, 1, v);
                                }
                            } else {
                                f->glUniform2fv(uniform.glslLocation, 1, v);
                            }
                        } else {
                            m_scratch.packedArray.resize(elemCount * 2);
                            qrhi_std140_to_packed(&m_scratch.packedArray.data()->f, 2, elemCount, src);
                            f->glUniform2fv(uniform.glslLocation, elemCount, &m_scratch.packedArray.constData()->f);
                        }
                    }
                        break;
                    case QShaderDescription::Vec3:
                    {
                        const int elemCount = uniform.arrayDim;
                        if (elemCount < 1) {
                            const float *v = reinterpret_cast<const float *>(src);
                            if (uniform.glslLocation <= QGles2UniformState::MAX_TRACKED_LOCATION) {
                                QGles2UniformState &thisUniformState(uniformState[uniform.glslLocation]);
                                if (thisUniformState.componentCount != 3
                                        || thisUniformState.v[0] != v[0]
                                        || thisUniformState.v[1] != v[1]
                                        || thisUniformState.v[2] != v[2])
                                {
                                    thisUniformState.componentCount = 3;
                                    thisUniformState.v[0] = v[0];
                                    thisUniformState.v[1] = v[1];
                                    thisUniformState.v[2] = v[2];
                                    f->glUniform3fv(uniform.glslLocation, 1, v);
                                }
                            } else {
                                f->glUniform3fv(uniform.glslLocation, 1, v);
                            }
                        } else {
                            m_scratch.packedArray.resize(elemCount * 3);
                            qrhi_std140_to_packed(&m_scratch.packedArray.data()->f, 3, elemCount, src);
                            f->glUniform3fv(uniform.glslLocation, elemCount, &m_scratch.packedArray.constData()->f);
                        }
                    }
                        break;
                    case QShaderDescription::Vec4:
                    {
                        const int elemCount = uniform.arrayDim;
                        if (elemCount < 1) {
                            const float *v = reinterpret_cast<const float *>(src);
                            if (uniform.glslLocation <= QGles2UniformState::MAX_TRACKED_LOCATION) {
                                QGles2UniformState &thisUniformState(uniformState[uniform.glslLocation]);
                                if (thisUniformState.componentCount != 4
                                        || thisUniformState.v[0] != v[0]
                                        || thisUniformState.v[1] != v[1]
                                        || thisUniformState.v[2] != v[2]
                                        || thisUniformState.v[3] != v[3])
                                {
                                    thisUniformState.componentCount = 4;
                                    thisUniformState.v[0] = v[0];
                                    thisUniformState.v[1] = v[1];
                                    thisUniformState.v[2] = v[2];
                                    thisUniformState.v[3] = v[3];
                                    f->glUniform4fv(uniform.glslLocation, 1, v);
                                }
                            } else {
                                f->glUniform4fv(uniform.glslLocation, 1, v);
                            }
                        } else {
                            f->glUniform4fv(uniform.glslLocation, elemCount, reinterpret_cast<const float *>(src));
                        }
                    }
                        break;
                    case QShaderDescription::Mat2:
                    {
                        const int elemCount = uniform.arrayDim;
                        if (elemCount < 1) {
                            // 4 floats per column (or row, if row-major)
                            float mat[4];
                            const float *srcMat = reinterpret_cast<const float *>(src);
                            memcpy(mat, srcMat, 2 * sizeof(float));
                            memcpy(mat + 2, srcMat + 4, 2 * sizeof(float));
                            f->glUniformMatrix2fv(uniform.glslLocation, 1, GL_FALSE, mat);
                        } else {
                            m_scratch.packedArray.resize(elemCount * 4);
                            qrhi_std140_to_packed(&m_scratch.packedArray.data()->f, 2, elemCount * 2, src);
                            f->glUniformMatrix2fv(uniform.glslLocation, elemCount, GL_FALSE, &m_scratch.packedArray.constData()->f);
                        }
                    }
                        break;
                    case QShaderDescription::Mat3:
                    {
                        const int elemCount = uniform.arrayDim;
                        if (elemCount < 1) {
                            // 4 floats per column (or row, if row-major)
                            float mat[9];
                            const float *srcMat = reinterpret_cast<const float *>(src);
                            memcpy(mat, srcMat, 3 * sizeof(float));
                            memcpy(mat + 3, srcMat + 4, 3 * sizeof(float));
                            memcpy(mat + 6, srcMat + 8, 3 * sizeof(float));
                            f->glUniformMatrix3fv(uniform.glslLocation, 1, GL_FALSE, mat);
                        } else {
                            m_scratch.packedArray.resize(elemCount * 9);
                            qrhi_std140_to_packed(&m_scratch.packedArray.data()->f, 3, elemCount * 3, src);
                            f->glUniformMatrix3fv(uniform.glslLocation, elemCount, GL_FALSE, &m_scratch.packedArray.constData()->f);
                        }
                    }
                        break;
                    case QShaderDescription::Mat4:
                        f->glUniformMatrix4fv(uniform.glslLocation, qMax(1, uniform.arrayDim), GL_FALSE, reinterpret_cast<const float *>(src));
                        break;
                    case QShaderDescription::Int:
                    {
                        const int elemCount = uniform.arrayDim;
                        if (elemCount < 1) {
                            f->glUniform1i(uniform.glslLocation, *reinterpret_cast<const qint32 *>(src));
                        } else {
                            m_scratch.packedArray.resize(elemCount);
                            qrhi_std140_to_packed(&m_scratch.packedArray.data()->i, 1, elemCount, src);
                            f->glUniform1iv(uniform.glslLocation, elemCount, &m_scratch.packedArray.constData()->i);
                        }
                    }
                        break;
                    case QShaderDescription::Int2:
                    {
                        const int elemCount = uniform.arrayDim;
                        if (elemCount < 1) {
                            f->glUniform2iv(uniform.glslLocation, 1, reinterpret_cast<const qint32 *>(src));
                        } else {
                            m_scratch.packedArray.resize(elemCount * 2);
                            qrhi_std140_to_packed(&m_scratch.packedArray.data()->i, 2, elemCount, src);
                            f->glUniform2iv(uniform.glslLocation, elemCount, &m_scratch.packedArray.constData()->i);
                        }
                    }
                        break;
                    case QShaderDescription::Int3:
                    {
                        const int elemCount = uniform.arrayDim;
                        if (elemCount < 1) {
                            f->glUniform3iv(uniform.glslLocation, 1, reinterpret_cast<const qint32 *>(src));
                        } else {
                            m_scratch.packedArray.resize(elemCount * 3);
                            qrhi_std140_to_packed(&m_scratch.packedArray.data()->i, 3, elemCount, src);
                            f->glUniform3iv(uniform.glslLocation, elemCount, &m_scratch.packedArray.constData()->i);
                        }
                    }
                        break;
                    case QShaderDescription::Int4:
                        f->glUniform4iv(uniform.glslLocation, qMax(1, uniform.arrayDim), reinterpret_cast<const qint32 *>(src));
                        break;
                    case QShaderDescription::Uint:
                        f->glUniform1ui(uniform.glslLocation, *reinterpret_cast<const quint32 *>(src));
                        break;
                    case QShaderDescription::Uint2:
                        f->glUniform2uiv(uniform.glslLocation, 1, reinterpret_cast<const quint32 *>(src));
                        break;
                    case QShaderDescription::Uint3:
                        f->glUniform3uiv(uniform.glslLocation, 1, reinterpret_cast<const quint32 *>(src));
                        break;
                    case QShaderDescription::Uint4:
                        f->glUniform4uiv(uniform.glslLocation, 1, reinterpret_cast<const quint32 *>(src));
                        break;
                    case QShaderDescription::Bool: // a glsl bool is 4 bytes, like (u)int
                        f->glUniform1i(uniform.glslLocation, *reinterpret_cast<const qint32 *>(src));
                        break;
                    case QShaderDescription::Bool2:
                        f->glUniform2iv(uniform.glslLocation, 1, reinterpret_cast<const qint32 *>(src));
                        break;
                    case QShaderDescription::Bool3:
                        f->glUniform3iv(uniform.glslLocation, 1, reinterpret_cast<const qint32 *>(src));
                        break;
                    case QShaderDescription::Bool4:
                        f->glUniform4iv(uniform.glslLocation, 1, reinterpret_cast<const qint32 *>(src));
                        break;
                    default:
                        qWarning("Uniform with buffer binding %d, buffer offset %d has unsupported type %d",
                                 uniform.binding, uniform.offset, uniform.type);
                        break;
                    }
                }
            }
        }
            break;
        case QRhiShaderResourceBinding::SampledTexture:
        {
            const QGles2SamplerDescriptionVector &samplers(maybeGraphicsPs ? QRHI_RES(QGles2GraphicsPipeline, maybeGraphicsPs)->samplers
                                                                           : QRHI_RES(QGles2ComputePipeline, maybeComputePs)->samplers);
            void *ps;
            uint psGeneration;
            if (maybeGraphicsPs) {
                ps = maybeGraphicsPs;
                psGeneration = QRHI_RES(QGles2GraphicsPipeline, maybeGraphicsPs)->generation;
            } else {
                ps = maybeComputePs;
                psGeneration = QRHI_RES(QGles2ComputePipeline, maybeComputePs)->generation;
            }
            for (int elem = 0; elem < b->u.stex.count; ++elem) {
                QGles2Texture *texD = QRHI_RES(QGles2Texture, b->u.stex.texSamplers[elem].tex);
                QGles2Sampler *samplerD = QRHI_RES(QGles2Sampler, b->u.stex.texSamplers[elem].sampler);
                for (const QGles2SamplerDescription &shaderSampler : samplers) {
                    if (shaderSampler.combinedBinding == b->binding) {
                        const int loc = shaderSampler.glslLocation + elem;
                        bindCombinedSampler(cbD, texD, samplerD, ps, psGeneration, loc, &texUnit, &activeTexUnitAltered);
                        break;
                    }
                }
            }
        }
            break;
        case QRhiShaderResourceBinding::Texture:
            for (int elem = 0; elem < b->u.stex.count; ++elem) {
                QGles2Texture *texD = QRHI_RES(QGles2Texture, b->u.stex.texSamplers[elem].tex);
                m_scratch.separateTextureBindings.append({ texD, b->binding, elem });
            }
            break;
        case QRhiShaderResourceBinding::Sampler:
        {
            QGles2Sampler *samplerD = QRHI_RES(QGles2Sampler, b->u.stex.texSamplers[0].sampler);
            m_scratch.separateSamplerBindings.append({ samplerD, b->binding });
        }
            break;
        case QRhiShaderResourceBinding::ImageLoad:
        case QRhiShaderResourceBinding::ImageStore:
        case QRhiShaderResourceBinding::ImageLoadStore:
        {
            QGles2Texture *texD = QRHI_RES(QGles2Texture, b->u.simage.tex);
            Q_ASSERT(texD->m_flags.testFlag(QRhiTexture::UsedWithLoadStore));
            // arrays, cubemaps, and 3D textures expose the whole texture with all layers/slices
            const bool layered = texD->m_flags.testFlag(QRhiTexture::CubeMap)
                                 || texD->m_flags.testFlag(QRhiTexture::ThreeDimensional)
                                 || texD->m_flags.testFlag(QRhiTexture::TextureArray);
            GLenum access = GL_READ_WRITE;
            if (b->type == QRhiShaderResourceBinding::ImageLoad)
                access = GL_READ_ONLY;
            else if (b->type == QRhiShaderResourceBinding::ImageStore)
                access = GL_WRITE_ONLY;
            f->glBindImageTexture(GLuint(b->binding), texD->texture,
                                  b->u.simage.level, layered, 0,
                                  access, texD->glsizedintformat);
        }
            break;
        case QRhiShaderResourceBinding::BufferLoad:
        case QRhiShaderResourceBinding::BufferStore:
        case QRhiShaderResourceBinding::BufferLoadStore:
        {
            QGles2Buffer *bufD = QRHI_RES(QGles2Buffer, b->u.sbuf.buf);
            Q_ASSERT(bufD->m_usage.testFlag(QRhiBuffer::StorageBuffer));
            if (b->u.sbuf.offset == 0 && b->u.sbuf.maybeSize == 0)
                f->glBindBufferBase(GL_SHADER_STORAGE_BUFFER, GLuint(b->binding), bufD->buffer);
            else
                f->glBindBufferRange(GL_SHADER_STORAGE_BUFFER, GLuint(b->binding), bufD->buffer,
                                     b->u.sbuf.offset, b->u.sbuf.maybeSize ? b->u.sbuf.maybeSize : bufD->m_size);
        }
            break;
        default:
            Q_UNREACHABLE();
            break;
        }
    }

    if (!m_scratch.separateTextureBindings.isEmpty() || !m_scratch.separateSamplerBindings.isEmpty()) {
        const QGles2SamplerDescriptionVector &samplers(maybeGraphicsPs ? QRHI_RES(QGles2GraphicsPipeline, maybeGraphicsPs)->samplers
                                                                       : QRHI_RES(QGles2ComputePipeline, maybeComputePs)->samplers);
        void *ps;
        uint psGeneration;
        if (maybeGraphicsPs) {
            ps = maybeGraphicsPs;
            psGeneration = QRHI_RES(QGles2GraphicsPipeline, maybeGraphicsPs)->generation;
        } else {
            ps = maybeComputePs;
            psGeneration = QRHI_RES(QGles2ComputePipeline, maybeComputePs)->generation;
        }
        for (const QGles2SamplerDescription &shaderSampler : samplers) {
            if (shaderSampler.combinedBinding >= 0)
                continue;
            for (const Scratch::SeparateSampler &sepSampler : std::as_const(m_scratch.separateSamplerBindings)) {
                if (sepSampler.binding != shaderSampler.sbinding)
                    continue;
                for (const Scratch::SeparateTexture &sepTex : std::as_const(m_scratch.separateTextureBindings)) {
                    if (sepTex.binding != shaderSampler.tbinding)
                        continue;
                    const int loc = shaderSampler.glslLocation + sepTex.elem;
                    bindCombinedSampler(cbD, sepTex.texture, sepSampler.sampler, ps, psGeneration,
                                        loc, &texUnit, &activeTexUnitAltered);
                }
            }
        }
    }

    if (activeTexUnitAltered)
        f->glActiveTexture(GL_TEXTURE0);
}

//  from src/gui/rhi/qrhigles2.cpp, line 4965, as _ZN9QRhiGles222enqueueBindFramebufferEP16QRhiRenderTargetP19QGles2CommandBufferPbS4_
inline QGles2RenderTargetData *QRhiGles2::enqueueBindFramebuffer(QRhiRenderTarget *rt, QGles2CommandBuffer *cbD,
                                                          bool *wantsColorClear, bool *wantsDsClear)
{
    QGles2RenderTargetData *rtD = nullptr;
    QRhiPassResourceTracker &passResTracker(cbD->passResTrackers[cbD->currentPassResTrackerIndex]);

    QGles2CommandBuffer::Command &fbCmd(cbD->commands.get());
    fbCmd.cmd = QGles2CommandBuffer::Command::BindFramebuffer;

    static const bool doClearBuffers = qEnvironmentVariableIntValue("QT_GL_NO_CLEAR_BUFFERS") == 0;
    static const bool doClearColorBuffer = qEnvironmentVariableIntValue("QT_GL_NO_CLEAR_COLOR_BUFFER") == 0;

    switch (rt->resourceType()) {
    case QRhiResource::SwapChainRenderTarget:
        rtD = &QRHI_RES(QGles2SwapChainRenderTarget, rt)->d;
        if (wantsColorClear)
            *wantsColorClear = doClearBuffers && doClearColorBuffer;
        if (wantsDsClear)
            *wantsDsClear = doClearBuffers;
        fbCmd.args.bindFramebuffer.fbo = 0;
        fbCmd.args.bindFramebuffer.colorAttCount = 1;
        fbCmd.args.bindFramebuffer.stereo = rtD->stereoTarget.has_value();
        if (fbCmd.args.bindFramebuffer.stereo)
            fbCmd.args.bindFramebuffer.stereoTarget = rtD->stereoTarget.value();
        break;
    case QRhiResource::TextureRenderTarget:
    {
        QGles2TextureRenderTarget *rtTex = QRHI_RES(QGles2TextureRenderTarget, rt);
        rtD = &rtTex->d;
        if (wantsColorClear)
            *wantsColorClear = !rtTex->m_flags.testFlag(QRhiTextureRenderTarget::PreserveColorContents);
        if (wantsDsClear)
            *wantsDsClear = !rtTex->m_flags.testFlag(QRhiTextureRenderTarget::PreserveDepthStencilContents);
        fbCmd.args.bindFramebuffer.fbo = rtTex->framebuffer;
        fbCmd.args.bindFramebuffer.colorAttCount = rtD->colorAttCount;
        fbCmd.args.bindFramebuffer.stereo = false;

        for (auto it = rtTex->m_desc.cbeginColorAttachments(), itEnd = rtTex->m_desc.cendColorAttachments();
             it != itEnd; ++it)
        {
            const QRhiColorAttachment &colorAtt(*it);
            QGles2Texture *texD = QRHI_RES(QGles2Texture, colorAtt.texture());
            QGles2Texture *resolveTexD = QRHI_RES(QGles2Texture, colorAtt.resolveTexture());
            if (texD && cbD->passNeedsResourceTracking) {
                trackedRegisterTexture(&passResTracker, texD,
                                       QRhiPassResourceTracker::TexColorOutput,
                                       QRhiPassResourceTracker::TexColorOutputStage);
            }
            if (resolveTexD && cbD->passNeedsResourceTracking) {
                trackedRegisterTexture(&passResTracker, resolveTexD,
                                       QRhiPassResourceTracker::TexColorOutput,
                                       QRhiPassResourceTracker::TexColorOutputStage);
            }
            // renderbuffers cannot be written in shaders (no image store) so
            // they do not matter here
        }
        if (rtTex->m_desc.depthTexture() && cbD->passNeedsResourceTracking) {
            trackedRegisterTexture(&passResTracker, QRHI_RES(QGles2Texture, rtTex->m_desc.depthTexture()),
                                   QRhiPassResourceTracker::TexDepthOutput,
                                   QRhiPassResourceTracker::TexDepthOutputStage);
        }
    }
        break;
    default:
        Q_UNREACHABLE();
        break;
    }

    fbCmd.args.bindFramebuffer.srgb = rtD->srgbUpdateAndBlend;

    return rtD;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5472, as _ZNK9QRhiGles219commonGlslEsVersionEPK15QRhiShaderStagei
inline std::optional<QShaderVersion> QRhiGles2::commonGlslEsVersion(const QRhiShaderStage *stages,
                                                             int stageCount) const
{
    if (!caps.gles)
        return std::nullopt;

    for (const QShaderVersion &ver : glslVersionsToTry()) {
        bool allStagesHaveIt = true;
        for (int i = 0; i < stageCount; ++i) {
            const QRhiShaderStage &stage(stages[i]);
            if (!isGraphicsStage(stage))
                continue;
            const QShaderKey key(QShader::GlslShader, ver, stage.shaderVariant());
            if (stage.shader().shader(key).shader().isEmpty()) {
                allStagesHaveIt = false;
                break;
            }
        }
        if (allStagesHaveIt)
            return ver;
    }
    return std::nullopt;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5496, as _ZN9QRhiGles212shaderSourceERK15QRhiShaderStageP14QShaderVersionSt8optionalIS3_E
inline QByteArray QRhiGles2::shaderSource(const QRhiShaderStage &shaderStage, QShaderVersion *shaderVersion,
                                   std::optional<QShaderVersion> commonVersion)
{
    const QShader bakedShader = shaderStage.shader();
    const QList<QShaderVersion> versionsToTry = commonVersion
            ? QList<QShaderVersion>{ *commonVersion }
            : glslVersionsToTry();

    QByteArray source;
    for (const QShaderVersion &ver : versionsToTry) {
        source = bakedShader.shader({ QShader::GlslShader, ver, shaderStage.shaderVariant() }).shader();
        if (!source.isEmpty()) {
            if (shaderVersion)
                *shaderVersion = ver;
            break;
        }
    }
    if (source.isEmpty()) {
        qWarning() << "No GLSL shader code found (versions tried: " << versionsToTry
                   << ") in baked shader" << bakedShader;
    }
    return source;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5520, as _ZN9QRhiGles213compileShaderEjRK15QRhiShaderStageP14QShaderVersionSt8optionalIS3_E
inline bool QRhiGles2::compileShader(GLuint program, const QRhiShaderStage &shaderStage, QShaderVersion *shaderVersion,
                              std::optional<QShaderVersion> commonVersion)
{
    QShaderVersion actualVersion;
    const QByteArray source = shaderSource(shaderStage, &actualVersion, commonVersion);
    if (source.isEmpty())
        return false;
    if (shaderVersion)
        *shaderVersion = actualVersion;

    GLuint shader;
    const auto cacheKey = std::make_pair(shaderStage, actualVersion);
    auto cacheIt = m_shaderCache.constFind(cacheKey);
    if (cacheIt != m_shaderCache.constEnd()) {
        shader = *cacheIt;
    } else {
        shader = f->glCreateShader(toGlShaderType(shaderStage.type()));
        const char *srcStr = source.constData();
        const GLint srcLength = source.size();
        f->glShaderSource(shader, 1, &srcStr, &srcLength);
        f->glCompileShader(shader);
        GLint compiled = 0;
        f->glGetShaderiv(shader, GL_COMPILE_STATUS, &compiled);
        if (!compiled) {
            GLint infoLogLength = 0;
            f->glGetShaderiv(shader, GL_INFO_LOG_LENGTH, &infoLogLength);
            QByteArray log;
            if (infoLogLength > 1) {
                GLsizei length = 0;
                log.resize(infoLogLength);
                f->glGetShaderInfoLog(shader, infoLogLength, &length, log.data());
            }
            qWarning("Failed to compile shader: %s\nSource was:\n%s", log.constData(), source.constData());
            return false;
        }
        if (m_shaderCache.size() >= MAX_SHADER_CACHE_ENTRIES) {
            // Use the simplest strategy: too many cached shaders -> drop them all.
            for (uint shader : std::as_const(m_shaderCache))
                f->glDeleteShader(shader); // does not actually get released yet when attached to a not-yet-released program
            m_shaderCache.clear();
        }
        m_shaderCache.insert(cacheKey, shader);
    }

    f->glAttachShader(program, shader);

    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5589, as _ZN9QRhiGles223registerUniformIfActiveERKN18QShaderDescription13BlockVariableERK10QByteArrayiijP17QDuplicateTrackerIiLm32EEP15QVarLengthArrayI24QGles2UniformDescriptionLx8EE
inline void QRhiGles2::registerUniformIfActive(const QShaderDescription::BlockVariable &var,
                                        const QByteArray &namePrefix,
                                        int binding,
                                        int baseOffset,
                                        GLuint program,
                                        ActiveUniformLocationTracker *activeUniformLocations,
                                        QGles2UniformDescriptionVector *dst)
{
    if (var.type == QShaderDescription::Struct) {
        qWarning("Nested structs are not supported at the moment. '%s' ignored.",
                 var.name.constData());
        return;
    }
    QGles2UniformDescription uniform;
    uniform.type = var.type;
    const QByteArray name = namePrefix + var.name;
    // Here we expect that the OpenGL implementation has proper active uniform
    // handling, meaning that a uniform that is declared but not accessed
    // elsewhere in the code is reported as -1 when querying the location. If
    // that is not the case, it won't break anything, but we'll generate
    // unnecessary glUniform* calls then.
    uniform.glslLocation = f->glGetUniformLocation(program, name.constData());
    if (uniform.glslLocation >= 0 && !activeUniformLocations->hasSeen(uniform.glslLocation)) {
        if (var.arrayDims.size() > 1) {
            qWarning("Array '%s' has more than one dimension. This is not supported.",
                     var.name.constData());
            return;
        }
        uniform.binding = binding;
        uniform.offset = uint(baseOffset + var.offset);
        uniform.size = var.size;
        uniform.arrayDim = var.arrayDims.isEmpty() ? 0 : var.arrayDims.first();
        dst->append(uniform);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5625, as _ZN9QRhiGles214gatherUniformsEjRKN18QShaderDescription12UniformBlockEP17QDuplicateTrackerIiLm32EEP15QVarLengthArrayI24QGles2UniformDescriptionLx8EE
inline void QRhiGles2::gatherUniforms(GLuint program,
                               const QShaderDescription::UniformBlock &ub,
                               ActiveUniformLocationTracker *activeUniformLocations,
                               QGles2UniformDescriptionVector *dst)
{
    QByteArray prefix = ub.structName + '.';
    for (const QShaderDescription::BlockVariable &blockMember : ub.members) {
        if (blockMember.type == QShaderDescription::Struct) {
            QByteArray structPrefix = prefix + blockMember.name;

            const int baseOffset = blockMember.offset;
            if (blockMember.arrayDims.isEmpty()) {
                for (const QShaderDescription::BlockVariable &structMember : blockMember.structMembers)
                    registerUniformIfActive(structMember, structPrefix + ".", ub.binding,
                                            baseOffset, program, activeUniformLocations, dst);
            } else {
                if (blockMember.arrayDims.size() > 1) {
                    qWarning("Array of struct '%s' has more than one dimension. Only the first "
                             "dimension is used.",
                             blockMember.name.constData());
                }
                const int dim = blockMember.arrayDims.first();
                if (dim < 1) {
                    qWarning("Array of struct '%s' has an invalid first dimension (%d). Ignored.",
                             blockMember.name.constData(), dim);
                    continue;
                }
                const int elemSize = blockMember.size / dim;
                int elemOffset = baseOffset;
                for (int di = 0; di < dim; ++di) {
                    const QByteArray arrayPrefix = structPrefix + '[' + QByteArray::number(di) + ']' + '.';
                    for (const QShaderDescription::BlockVariable &structMember : blockMember.structMembers)
                        registerUniformIfActive(structMember, arrayPrefix, ub.binding, elemOffset, program, activeUniformLocations, dst);
                    elemOffset += elemSize;
                }
            }
        } else {
            registerUniformIfActive(blockMember, prefix, ub.binding, 0, program, activeUniformLocations, dst);
        }
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5667, as _ZN9QRhiGles214gatherSamplersEjRKN18QShaderDescription13InOutVariableEP15QVarLengthArrayI24QGles2SamplerDescriptionLx4EE
inline void QRhiGles2::gatherSamplers(GLuint program,
                               const QShaderDescription::InOutVariable &v,
                               QGles2SamplerDescriptionVector *dst)
{
    QGles2SamplerDescription sampler;
    sampler.glslLocation = f->glGetUniformLocation(program, v.name.constData());
    if (sampler.glslLocation >= 0) {
        sampler.combinedBinding = v.binding;
        sampler.tbinding = -1;
        sampler.sbinding = -1;
        dst->append(sampler);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5681, as _ZN9QRhiGles223gatherGeneratedSamplersEjRKN7QShader37SeparateToCombinedImageSamplerMappingEP15QVarLengthArrayI24QGles2SamplerDescriptionLx4EE
inline void QRhiGles2::gatherGeneratedSamplers(GLuint program,
                                        const QShader::SeparateToCombinedImageSamplerMapping &mapping,
                                        QGles2SamplerDescriptionVector *dst)
{
    QGles2SamplerDescription sampler;
    sampler.glslLocation = f->glGetUniformLocation(program, mapping.combinedSamplerName.constData());
    if (sampler.glslLocation >= 0) {
        sampler.combinedBinding = -1;
        sampler.tbinding = mapping.textureBinding;
        sampler.sbinding = mapping.samplerBinding;
        dst->append(sampler);
    }
}

//  -----------------------------------------------------------------------

//  bool QRhiGles2::create(QRhi::Flags flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QRhiGles26createE6QFlagsIN4QRhi4FlagEE(
    QRhiGles2 *self,
    int flags) {
  return self->create(QFlags<QRhi::Flag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiGles2::endFrame(QRhiSwapChain *swapChain,
//      QRhi::EndFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN9QRhiGles28endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiGles2 *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->endFrame(
      swapChain,
      QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiGles2::endOffscreenFrame(QRhi::EndFrameFlags
//      flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN9QRhiGles217endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiGles2 *self,
    int flags) {
  return self->endOffscreenFrame(QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}

//  void QRhiGles2::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles28dispatchEP17QRhiCommandBufferiii(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    int x,
    int y,
    int z) {
  self->dispatch(cb, x, y, z);
}

//  void QRhiGles2::endExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles211endExternalEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  self->endExternal(cb);
}

//  QList<int> QRhiGles2::supportedSampleCounts() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK9QRhiGles221supportedSampleCountsEv(
    const QRhiGles2 *self) {
  return new QList<int>(self->supportedSampleCounts());
}

//  bool QRhiGles2::isTextureFormatSupported(QRhiTexture::Format format,
//      QRhiTexture::Flags flags) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QRhiGles224isTextureFormatSupportedEN11QRhiTexture6FormatE6QFlagsINS0_4FlagEE(
    const QRhiGles2 *self,
    QRhiTexture::Format format,
    int flags) {
  return self->isTextureFormatSupported(
      format,
      QFlags<QRhiTexture::Flag>::fromInt(flags));
}

//  QByteArray QRhiGles2::pipelineCacheData()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN9QRhiGles217pipelineCacheDataEv(QRhiGles2 *self) {
  return new QByteArray(self->pipelineCacheData());
}

//  void QRhiGles2::setPipelineCacheData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles220setPipelineCacheDataERK10QByteArray(
    QRhiGles2 *self,
    const QByteArray *data) {
  self->setPipelineCacheData(*data);
}

#if defined(Q_OS_LINUX)
//  bool QRhiGles2::ensureContext(QSurface *surface) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QRhiGles213ensureContextEP8QSurface(
    const QRhiGles2 *self,
    QSurface *surface) {
  return self->ensureContext(surface);
}
#endif  // defined(Q_OS_LINUX)

//  void QRhiGles2::trackedBufferBarrier(QGles2CommandBuffer *cbD,
//      QGles2Buffer *bufD, QGles2Buffer::Access access)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles220trackedBufferBarrierEP19QGles2CommandBufferP12QGles2BufferNS2_6AccessE(
    QRhiGles2 *self,
    QGles2CommandBuffer *cbD,
    QGles2Buffer *bufD,
    QGles2Buffer::Access access) {
  self->trackedBufferBarrier(cbD, bufD, access);
}

//  void QRhiGles2::trackedImageBarrier(QGles2CommandBuffer *cbD,
//      QGles2Texture *texD, QGles2Texture::Access access)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles219trackedImageBarrierEP19QGles2CommandBufferP13QGles2TextureNS2_6AccessE(
    QRhiGles2 *self,
    QGles2CommandBuffer *cbD,
    QGles2Texture *texD,
    QGles2Texture::Access access) {
  self->trackedImageBarrier(cbD, texD, access);
}

//  void QRhiGles2::enqueueSubresUpload(QGles2Texture *texD,
//      QGles2CommandBuffer *cbD, int layer, int level, const
//      QRhiTextureSubresourceUploadDescription &subresDesc)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles219enqueueSubresUploadEP13QGles2TextureP19QGles2CommandBufferiiRK39QRhiTextureSubresourceUploadDescription(
    QRhiGles2 *self,
    QGles2Texture *texD,
    QGles2CommandBuffer *cbD,
    int layer,
    int level,
    const QRhiTextureSubresourceUploadDescription *subresDesc) {
  self->enqueueSubresUpload(texD, cbD, layer, level, *subresDesc);
}

//  void QRhiGles2::enqueueResourceUpdates(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles222enqueueResourceUpdatesEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->enqueueResourceUpdates(cb, resourceUpdates);
}

//  void QRhiGles2::trackedRegisterBuffer(QRhiPassResourceTracker
//      *passResTracker, QGles2Buffer *bufD,
//      QRhiPassResourceTracker::BufferAccess access,
//      QRhiPassResourceTracker::BufferStage stage)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles221trackedRegisterBufferEP23QRhiPassResourceTrackerP12QGles2BufferNS0_12BufferAccessENS0_11BufferStageE(
    QRhiGles2 *self,
    QRhiPassResourceTracker *passResTracker,
    QGles2Buffer *bufD,
    QRhiPassResourceTracker::BufferAccess access,
    QRhiPassResourceTracker::BufferStage stage) {
  self->trackedRegisterBuffer(passResTracker, bufD, access, stage);
}

//  void QRhiGles2::trackedRegisterTexture(QRhiPassResourceTracker
//      *passResTracker, QGles2Texture *texD,
//      QRhiPassResourceTracker::TextureAccess access,
//      QRhiPassResourceTracker::TextureStage stage)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles222trackedRegisterTextureEP23QRhiPassResourceTrackerP13QGles2TextureNS0_13TextureAccessENS0_12TextureStageE(
    QRhiGles2 *self,
    QRhiPassResourceTracker *passResTracker,
    QGles2Texture *texD,
    QRhiPassResourceTracker::TextureAccess access,
    QRhiPassResourceTracker::TextureStage stage) {
  self->trackedRegisterTexture(passResTracker, texD, access, stage);
}

//  void QRhiGles2::executeCommandBuffer(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles220executeCommandBufferEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  self->executeCommandBuffer(cb);
}

//  void QRhiGles2::executeBindGraphicsPipeline(QGles2CommandBuffer *cbD,
//      QGles2GraphicsPipeline *psD)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles227executeBindGraphicsPipelineEP19QGles2CommandBufferP22QGles2GraphicsPipeline(
    QRhiGles2 *self,
    QGles2CommandBuffer *cbD,
    QGles2GraphicsPipeline *psD) {
  self->executeBindGraphicsPipeline(cbD, psD);
}

//  void QRhiGles2::bindShaderResources(QGles2CommandBuffer *cbD,
//      QRhiGraphicsPipeline *maybeGraphicsPs, QRhiComputePipeline
//      *maybeComputePs, QRhiShaderResourceBindings *srb, const uint
//      *dynOfsPairs, int dynOfsCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles219bindShaderResourcesEP19QGles2CommandBufferP20QRhiGraphicsPipelineP19QRhiComputePipelineP26QRhiShaderResourceBindingsPKji(
    QRhiGles2 *self,
    QGles2CommandBuffer *cbD,
    QRhiGraphicsPipeline *maybeGraphicsPs,
    QRhiComputePipeline *maybeComputePs,
    QRhiShaderResourceBindings *srb,
    const uint *dynOfsPairs,
    int dynOfsCount) {
  self->bindShaderResources(
      cbD,
      maybeGraphicsPs,
      maybeComputePs,
      srb,
      dynOfsPairs,
      dynOfsCount);
}

//  QGles2RenderTargetData
//      *QRhiGles2::enqueueBindFramebuffer(QRhiRenderTarget *rt,
//      QGles2CommandBuffer *cbD, bool *wantsColorClear, bool *wantsDsClear)
extern "C" Q_DECL_EXPORT
QGles2RenderTargetData *ritual_ZN9QRhiGles222enqueueBindFramebufferEP16QRhiRenderTargetP19QGles2CommandBufferPbS4_(
    QRhiGles2 *self,
    QRhiRenderTarget *rt,
    QGles2CommandBuffer *cbD,
    bool *wantsColorClear,
    bool *wantsDsClear) {
  return self->enqueueBindFramebuffer(
      rt,
      cbD,
      wantsColorClear,
      wantsDsClear);
}

#if defined(Q_OS_LINUX)
//  void QRhiGles2::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles27destroyEv(QRhiGles2 *self) {
  self->QRhiGles2::destroy();
}
#endif  // defined(Q_OS_LINUX)

//  QRhiShaderResourceBindings *QRhiGles2::createShaderResourceBindings()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_own_ZN9QRhiGles228createShaderResourceBindingsEv(
    QRhiGles2 *self) {
  return self->QRhiGles2::createShaderResourceBindings();
}

#if defined(Q_OS_LINUX)
//  QRhiBuffer *QRhiGles2::createBuffer(QRhiBuffer::Type type,
//      QRhiBuffer::UsageFlags usage, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_own_ZN9QRhiGles212createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9UsageFlagEEj(
    QRhiGles2 *self,
    QRhiBuffer::Type type,
    int usage,
    quint32 size) {
  return self->QRhiGles2::createBuffer(
      type,
      QFlags<QRhiBuffer::UsageFlag>::fromInt(usage),
      size);
}
#endif  // defined(Q_OS_LINUX)

//  QRhiSampler *QRhiGles2::createSampler(QRhiSampler::Filter magFilter,
//      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
//      QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
//      QRhiSampler::AddressMode w)
extern "C" Q_DECL_EXPORT
QRhiSampler *ritual_own_ZN9QRhiGles213createSamplerEN11QRhiSampler6FilterES1_S1_NS0_11AddressModeES2_S2_(
    QRhiGles2 *self,
    QRhiSampler::Filter magFilter,
    QRhiSampler::Filter minFilter,
    QRhiSampler::Filter mipmapMode,
    QRhiSampler::AddressMode u,
    QRhiSampler::AddressMode v,
    QRhiSampler::AddressMode w) {
  return self->QRhiGles2::createSampler(
      magFilter,
      minFilter,
      mipmapMode,
      u,
      v,
      w);
}

#if defined(Q_OS_LINUX)
//  QRhiTextureRenderTarget *QRhiGles2::createTextureRenderTarget(const
//      QRhiTextureRenderTargetDescription &desc,
//      QRhiTextureRenderTarget::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_own_ZN9QRhiGles225createTextureRenderTargetERK34QRhiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE(
    QRhiGles2 *self,
    const QRhiTextureRenderTargetDescription *desc,
    int flags) {
  return self->QRhiGles2::createTextureRenderTarget(
      *desc,
      QFlags<QRhiTextureRenderTarget::Flag>::fromInt(flags));
}
#endif  // defined(Q_OS_LINUX)

//  QRhiSwapChain *QRhiGles2::createSwapChain()
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_own_ZN9QRhiGles215createSwapChainEv(QRhiGles2 *self) {
  return self->QRhiGles2::createSwapChain();
}

#if defined(Q_OS_LINUX)
//  QRhi::FrameOpResult QRhiGles2::endFrame(QRhiSwapChain *swapChain,
//      QRhi::EndFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN9QRhiGles28endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiGles2 *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->QRhiGles2::endFrame(
      swapChain,
      QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  QRhi::FrameOpResult QRhiGles2::endOffscreenFrame(QRhi::EndFrameFlags
//      flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN9QRhiGles217endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFlagEE(
    QRhiGles2 *self,
    int flags) {
  return self->QRhiGles2::endOffscreenFrame(
      QFlags<QRhi::EndFrameFlag>::fromInt(flags));
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  QRhi::FrameOpResult QRhiGles2::finish()
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN9QRhiGles26finishEv(QRhiGles2 *self) {
  return self->QRhiGles2::finish();
}
#endif  // defined(Q_OS_LINUX)

//  void QRhiGles2::resourceUpdate(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles214resourceUpdateEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->QRhiGles2::resourceUpdate(cb, resourceUpdates);
}

//  void QRhiGles2::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget *rt,
//      const QColor &colorClearValue, const QRhiDepthStencilClearValue
//      &depthStencilClearValue, QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles29beginPassEP17QRhiCommandBufferP16QRhiRenderTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt,
    const QColor *colorClearValue,
    const QRhiDepthStencilClearValue *depthStencilClearValue,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->QRhiGles2::beginPass(
      cb,
      rt,
      *colorClearValue,
      *depthStencilClearValue,
      resourceUpdates,
      QFlags<QRhiCommandBuffer::BeginPassFlag>::fromInt(flags));
}

//  void QRhiGles2::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch
//      *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles27endPassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->QRhiGles2::endPass(cb, resourceUpdates);
}

//  void QRhiGles2::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles212drawIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer,
    quint32 indirectBufferOffset,
    quint32 drawCount,
    quint32 stride) {
  self->QRhiGles2::drawIndirect(
      cb,
      indirectBuffer,
      indirectBufferOffset,
      drawCount,
      stride);
}

//  void QRhiGles2::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer
//      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
//      quint32 stride)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles219drawIndexedIndirectEP17QRhiCommandBufferP10QRhiBufferjjj(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer,
    quint32 indirectBufferOffset,
    quint32 drawCount,
    quint32 stride) {
  self->QRhiGles2::drawIndexedIndirect(
      cb,
      indirectBuffer,
      indirectBufferOffset,
      drawCount,
      stride);
}

//  void QRhiGles2::beginComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates,
//      QRhiCommandBuffer::BeginPassFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles216beginComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates,
    int flags) {
  self->QRhiGles2::beginComputePass(
      cb,
      resourceUpdates,
      QFlags<QRhiCommandBuffer::BeginPassFlag>::fromInt(flags));
}

//  void QRhiGles2::endComputePass(QRhiCommandBuffer *cb,
//      QRhiResourceUpdateBatch *resourceUpdates)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles214endComputePassEP17QRhiCommandBufferP23QRhiResourceUpdateBatch(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates) {
  self->QRhiGles2::endComputePass(cb, resourceUpdates);
}

//  void QRhiGles2::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles28dispatchEP17QRhiCommandBufferiii(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    int x,
    int y,
    int z) {
  self->QRhiGles2::dispatch(cb, x, y, z);
}

#if defined(Q_OS_LINUX)
//  void QRhiGles2::beginExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles213beginExternalEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  self->QRhiGles2::beginExternal(cb);
}
#endif  // defined(Q_OS_LINUX)

//  void QRhiGles2::endExternal(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles211endExternalEP17QRhiCommandBuffer(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb) {
  self->QRhiGles2::endExternal(cb);
}

//  bool QRhiGles2::isTextureFormatSupported(QRhiTexture::Format format,
//      QRhiTexture::Flags flags) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QRhiGles224isTextureFormatSupportedEN11QRhiTexture6FormatE6QFlagsINS0_4FlagEE(
    const QRhiGles2 *self,
    QRhiTexture::Format format,
    int flags) {
  return self->QRhiGles2::isTextureFormatSupported(
      format,
      QFlags<QRhiTexture::Flag>::fromInt(flags));
}

#if defined(Q_OS_LINUX)
//  bool QRhiGles2::makeThreadLocalNativeContextCurrent()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QRhiGles235makeThreadLocalNativeContextCurrentEv(
    QRhiGles2 *self) {
  return self->QRhiGles2::makeThreadLocalNativeContextCurrent();
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  void QRhiGles2::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles222releaseCachedResourcesEv(QRhiGles2 *self) {
  self->QRhiGles2::releaseCachedResources();
}
#endif  // defined(Q_OS_LINUX)

//  QByteArray QRhiGles2::pipelineCacheData()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZN9QRhiGles217pipelineCacheDataEv(QRhiGles2 *self) {
  return new QByteArray(self->QRhiGles2::pipelineCacheData());
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(opengl)

#if defined(Q_OS_LINUX)
//  QRhi::FrameOpResult QRhiGles2::beginFrame(QRhiSwapChain *swapChain,
//      QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN9QRhiGles210beginFrameEP13QRhiSwapChain6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiGles2 *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->QRhiGles2::beginFrame(
      swapChain,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}
#endif  // defined(Q_OS_LINUX)

//  void QRhiGles2::setShaderResources(QRhiCommandBuffer *cb,
//      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
//      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles218setShaderResourcesEP17QRhiCommandBufferP26QRhiShaderResourceBindingsiPKSt4pairIijE(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiShaderResourceBindings *srb,
    int dynamicOffsetCount,
    const QRhiCommandBuffer::DynamicOffset *dynamicOffsets) {
  self->QRhiGles2::setShaderResources(
      cb,
      srb,
      dynamicOffsetCount,
      dynamicOffsets);
}

//  void QRhiGles2::setVertexInput(QRhiCommandBuffer *cb, int startBinding,
//      int bindingCount, const QRhiCommandBuffer::VertexInput *bindings,
//      QRhiBuffer *indexBuf, quint32 indexOffset,
//      QRhiCommandBuffer::IndexFormat indexFormat)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRhiGles214setVertexInputEP17QRhiCommandBufferiiPKSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    int startBinding,
    int bindingCount,
    const QRhiCommandBuffer::VertexInput *bindings,
    QRhiBuffer *indexBuf,
    quint32 indexOffset,
    QRhiCommandBuffer::IndexFormat indexFormat) {
  self->QRhiGles2::setVertexInput(
      cb,
      startBinding,
      bindingCount,
      bindings,
      indexBuf,
      indexOffset,
      indexFormat);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)

//  QList<int> QRhiGles2::supportedSampleCounts() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_own_ZNK9QRhiGles221supportedSampleCountsEv(
    const QRhiGles2 *self) {
  return new QList<int>(self->QRhiGles2::supportedSampleCounts());
}

//  QList<QSize> QRhiGles2::supportedShadingRates(int sampleCount) const
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_own_ZNK9QRhiGles221supportedShadingRatesEi(
    const QRhiGles2 *self,
    int sampleCount) {
  return new QList<QSize>(
      self->QRhiGles2::supportedShadingRates(
          sampleCount));
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)

//  QRhi::FrameOpResult QRhiGles2::beginFrame(QRhiSwapChain *swapChain,
//      QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN9QRhiGles210beginFrameEP13QRhiSwapChain6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiGles2 *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return self->beginFrame(
      swapChain,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}

//  QRhi::FrameOpResult QRhiGles2::beginOffscreenFrame(QRhiCommandBuffer
//      **cb, QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_ZN9QRhiGles219beginOffscreenFrameEPP17QRhiCommandBuffer6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiGles2 *self,
    QRhiCommandBuffer **cb,
    int flags) {
  return self->beginOffscreenFrame(
      cb,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}

//  void QRhiGles2::setShaderResources(QRhiCommandBuffer *cb,
//      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
//      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles218setShaderResourcesEP17QRhiCommandBufferP26QRhiShaderResourceBindingsiPKSt4pairIijE(
    QRhiGles2 *self,
    QRhiCommandBuffer *cb,
    QRhiShaderResourceBindings *srb,
    int dynamicOffsetCount,
    const QRhiCommandBuffer::DynamicOffset *dynamicOffsets) {
  self->setShaderResources(cb, srb, dynamicOffsetCount, dynamicOffsets);
}

//  void QRhiGles2::setVertexInput(QRhiCommandBuffer *cb, int startBinding,
//      int bindingCount, const QRhiCommandBuffer::VertexInput *bindings,
//      QRhiBuffer *indexBuf, quint32 indexOffset,
//      QRhiCommandBuffer::IndexFormat indexFormat)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles214setVertexInputEP17QRhiCommandBufferiiPKSt4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE(
    QRhiGles2 *self,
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

//  void QRhiGles2::bindCombinedSampler(QGles2CommandBuffer *cbD,
//      QGles2Texture *texD, QGles2Sampler *samplerD, void *ps, uint
//      psGeneration, int glslLocation, int *texUnit, bool
//      *activeTexUnitAltered)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles219bindCombinedSamplerEP19QGles2CommandBufferP13QGles2TextureP13QGles2SamplerPvjiPiPb(
    QRhiGles2 *self,
    QGles2CommandBuffer *cbD,
    QGles2Texture *texD,
    QGles2Sampler *samplerD,
    void *ps,
    uint psGeneration,
    int glslLocation,
    int *texUnit,
    bool *activeTexUnitAltered) {
  self->bindCombinedSampler(
      cbD,
      texD,
      samplerD,
      ps,
      psGeneration,
      glslLocation,
      texUnit,
      activeTexUnitAltered);
}

//  std::optional<QShaderVersion> QRhiGles2::commonGlslEsVersion(const
//      QRhiShaderStage *stages, int stageCount) const
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_ZNK9QRhiGles219commonGlslEsVersionEPK15QRhiShaderStagei(
    const QRhiGles2 *self,
    const QRhiShaderStage *stages,
    int stageCount) {
  return [](std::optional<QShaderVersion> given) -> QShaderVersion * {
    return given ? new QShaderVersion(std::move(*given)) : nullptr;
  }(
      self->commonGlslEsVersion(
          stages,
          stageCount));
}

//  QByteArray QRhiGles2::shaderSource(const QRhiShaderStage &shaderStage,
//      QShaderVersion *shaderVersion, std::optional<QShaderVersion>
//      commonVersion)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN9QRhiGles212shaderSourceERK15QRhiShaderStageP14QShaderVersionSt8optionalIS3_E(
    QRhiGles2 *self,
    const QRhiShaderStage *shaderStage,
    QShaderVersion *shaderVersion,
    const QShaderVersion *commonVersion) {
  return new QByteArray(
      self->shaderSource(
          *shaderStage,
          shaderVersion,
          commonVersion ? std::optional<QShaderVersion>(*commonVersion) : std::optional<QShaderVersion>()));
}

//  bool QRhiGles2::compileShader(GLuint program, const QRhiShaderStage
//      &shaderStage, QShaderVersion *shaderVersion,
//      std::optional<QShaderVersion> commonVersion)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QRhiGles213compileShaderEjRK15QRhiShaderStageP14QShaderVersionSt8optionalIS3_E(
    QRhiGles2 *self,
    GLuint program,
    const QRhiShaderStage *shaderStage,
    QShaderVersion *shaderVersion,
    const QShaderVersion *commonVersion) {
  return self->compileShader(
      program,
      *shaderStage,
      shaderVersion,
      commonVersion ? std::optional<QShaderVersion>(*commonVersion) : std::optional<QShaderVersion>());
}

//  void QRhiGles2::registerUniformIfActive(const
//      QShaderDescription::BlockVariable &var, const QByteArray &namePrefix,
//      int binding, int baseOffset, GLuint program,
//      ActiveUniformLocationTracker *activeUniformLocations,
//      QGles2UniformDescriptionVector *dst)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles223registerUniformIfActiveERKN18QShaderDescription13BlockVariableERK10QByteArrayiijP17QDuplicateTrackerIiLm32EEP15QVarLengthArrayI24QGles2UniformDescriptionLx8EE(
    QRhiGles2 *self,
    const QShaderDescription::BlockVariable *var,
    const QByteArray *namePrefix,
    int binding,
    int baseOffset,
    GLuint program,
    QRhiGles2::ActiveUniformLocationTracker *activeUniformLocations,
    QGles2UniformDescriptionVector *dst) {
  self->registerUniformIfActive(
      *var,
      *namePrefix,
      binding,
      baseOffset,
      program,
      activeUniformLocations,
      dst);
}

//  void QRhiGles2::gatherUniforms(GLuint program, const
//      QShaderDescription::UniformBlock &ub, ActiveUniformLocationTracker
//      *activeUniformLocations, QGles2UniformDescriptionVector *dst)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles214gatherUniformsEjRKN18QShaderDescription12UniformBlockEP17QDuplicateTrackerIiLm32EEP15QVarLengthArrayI24QGles2UniformDescriptionLx8EE(
    QRhiGles2 *self,
    GLuint program,
    const QShaderDescription::UniformBlock *ub,
    QRhiGles2::ActiveUniformLocationTracker *activeUniformLocations,
    QGles2UniformDescriptionVector *dst) {
  self->gatherUniforms(program, *ub, activeUniformLocations, dst);
}

//  void QRhiGles2::gatherSamplers(GLuint program, const
//      QShaderDescription::InOutVariable &v, QGles2SamplerDescriptionVector
//      *dst)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles214gatherSamplersEjRKN18QShaderDescription13InOutVariableEP15QVarLengthArrayI24QGles2SamplerDescriptionLx4EE(
    QRhiGles2 *self,
    GLuint program,
    const QShaderDescription::InOutVariable *v,
    QGles2SamplerDescriptionVector *dst) {
  self->gatherSamplers(program, *v, dst);
}

//  void QRhiGles2::gatherGeneratedSamplers(GLuint program, const
//      QShader::SeparateToCombinedImageSamplerMapping &mapping,
//      QGles2SamplerDescriptionVector *dst)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles223gatherGeneratedSamplersEjRKN7QShader37SeparateToCombinedImageSamplerMappingEP15QVarLengthArrayI24QGles2SamplerDescriptionLx4EE(
    QRhiGles2 *self,
    GLuint program,
    const QShader::SeparateToCombinedImageSamplerMapping *mapping,
    QGles2SamplerDescriptionVector *dst) {
  self->gatherGeneratedSamplers(program, *mapping, dst);
}

//  reads the data member QSet<GLint> QRhiGles2::supportedCompressedFormats
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_get_9QRhiGles226supportedCompressedFormats(
    QRhiGles2 *self) {
  return &self->supportedCompressedFormats;
}

//  writes the data member QSet<GLint> QRhiGles2::supportedCompressedFormats
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles226supportedCompressedFormats(
    QRhiGles2 *self,
    const QSet<int> *value) {
  self->supportedCompressedFormats = *value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

#if defined(Q_OS_LINUX)
//  QRhi::FrameOpResult QRhiGles2::beginOffscreenFrame(QRhiCommandBuffer
//      **cb, QRhi::BeginFrameFlags flags)
extern "C" Q_DECL_EXPORT
QRhi::FrameOpResult ritual_own_ZN9QRhiGles219beginOffscreenFrameEPP17QRhiCommandBuffer6QFlagsIN4QRhi14BeginFrameFlagEE(
    QRhiGles2 *self,
    QRhiCommandBuffer **cb,
    int flags) {
  return self->QRhiGles2::beginOffscreenFrame(
      cb,
      QFlags<QRhi::BeginFrameFlag>::fromInt(flags));
}
#endif  // defined(Q_OS_LINUX)

//  the QMetaType of QRhiGles2, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiGles2() {
  return new QMetaType(QMetaType::fromType<QRhiGles2>());
}

#endif  // QT_CONFIG(opengl)
