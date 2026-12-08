//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: the line pulling in 'qrhivulkan_p.h', taken from Qt's
//  'qrhi.cpp' with the rest, stands under '__has_include(<vulkan/vulkan.h>)'
//  as well, because that header names Vulkan's types ('VkBuffer') and a
//  machine with Qt built for Vulkan may lack Vulkan's headers; no ritual
//  here needs it. The line pulling in 'qrhid3d12_p.h' stands under
//  '__has_include(<D3D12MemAlloc.h>)': that header includes
//  'D3D12MemAlloc.h', a library Qt keeps in its source and never installs,
//  and no ritual here needs it. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/rhi/qrhi.cpp, line 8635, as _ZNK18QRhiImplementation18isCompressedFormatEN11QRhiTexture6FormatE
inline bool QRhiImplementation::isCompressedFormat(QRhiTexture::Format format) const
{
    return (format >= QRhiTexture::BC1 && format <= QRhiTexture::BC7)
            || (format >= QRhiTexture::ETC2_RGB8 && format <= QRhiTexture::ETC2_RGBA8)
            || (format >= QRhiTexture::ASTC_4x4 && format <= QRhiTexture::ASTC_12x12);
}

//  from src/gui/rhi/qrhigles2.cpp, line 6157, as _ZN13QGles2TextureD1Ev
inline QGles2Texture::~QGles2Texture()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 6162, as _ZN13QGles2Texture7destroyEv
inline void QGles2Texture::destroy()
{
    if (!texture)
        return;

    QRhiGles2::DeferredReleaseEntry e;
    e.type = QRhiGles2::DeferredReleaseEntry::Texture;

    e.texture.texture = texture;

    texture = 0;
    specified = false;
    zeroInitialized = false;

    QRHI_RES_RHI(QRhiGles2);
    if (rhiD) {
        if (owns)
            rhiD->releaseQueue.append(e);
        rhiD->unregisterResource(this);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 6287, as _ZN13QGles2Texture6createEv
inline bool QGles2Texture::create()
{
    QSize size;
    if (!prepareCreate(&size))
        return false;

    QRHI_RES_RHI(QRhiGles2);
    rhiD->f->glGenTextures(1, &texture);

    const bool isCube = m_flags.testFlag(CubeMap);
    const bool isArray = m_flags.testFlag(QRhiTexture::TextureArray);
    const bool is3D = m_flags.testFlag(ThreeDimensional);
    const bool hasMipMaps = m_flags.testFlag(MipMapped);
    const bool isCompressed = rhiD->isCompressedFormat(m_format);
    const bool is1D = m_flags.testFlag(OneDimensional);

    if (!isCompressed) {
        rhiD->f->glBindTexture(target, texture);
        if (!m_flags.testFlag(UsedWithLoadStore)) {
            if (is1D) {
                for (int level = 0; level < mipLevelCount; ++level) {
                    const QSize mipSize = rhiD->q->sizeForMipLevel(level, size);
                    if (isArray)
                        rhiD->f->glTexImage2D(target, level, GLint(glintformat), mipSize.width(),
                                              qMax(0, m_arraySize), 0, glformat, gltype, nullptr);
                    else
                        rhiD->glTexImage1D(target, level, GLint(glintformat), mipSize.width(), 0,
                                           glformat, gltype, nullptr);
                }
            } else if (isArray) {
                const int layerCount = qMax(0, m_arraySize);
                if (hasMipMaps) {
                    for (int level = 0; level != mipLevelCount; ++level) {
                        const QSize mipSize = rhiD->q->sizeForMipLevel(level, size);
                        rhiD->f->glTexImage3D(target, level, GLint(glintformat), mipSize.width(), mipSize.height(), layerCount,
                                              0, glformat, gltype, nullptr);
                    }
                } else {
                    rhiD->f->glTexImage3D(target, 0, GLint(glintformat), size.width(), size.height(), layerCount,
                                          0, glformat, gltype, nullptr);
                }
            } else if (is3D) {
                if (hasMipMaps) {
                    const int depth = qMax(1, m_depth);
                    for (int level = 0; level != mipLevelCount; ++level) {
                        const QSize mipSize = rhiD->q->sizeForMipLevel(level, size);
                        const int mipDepth = rhiD->q->sizeForMipLevel(level, QSize(depth, depth)).width();
                        rhiD->f->glTexImage3D(target, level, GLint(glintformat), mipSize.width(), mipSize.height(), mipDepth,
                                              0, glformat, gltype, nullptr);
                    }
                } else {
                    rhiD->f->glTexImage3D(target, 0, GLint(glintformat), size.width(), size.height(), qMax(1, m_depth),
                                          0, glformat, gltype, nullptr);
                }
            } else if (hasMipMaps || isCube) {
                const GLenum faceTargetBase = isCube ? GL_TEXTURE_CUBE_MAP_POSITIVE_X : target;
                for (int layer = 0, layerCount = isCube ? 6 : 1; layer != layerCount; ++layer) {
                    for (int level = 0; level != mipLevelCount; ++level) {
                        const QSize mipSize = rhiD->q->sizeForMipLevel(level, size);
                        rhiD->f->glTexImage2D(faceTargetBase + uint(layer), level, GLint(glintformat),
                                              mipSize.width(), mipSize.height(), 0,
                                              glformat, gltype, nullptr);
                    }
                }
            } else {
                // 2D texture. For multisample textures the GLES 3.1
                // glStorage2DMultisample must be used for portability.
                if (samples > 1 && rhiD->caps.multisampledTexture) {
                    // internal format must be sized
                    rhiD->f->glTexStorage2DMultisample(target, samples, glsizedintformat,
                                                       size.width(), size.height(), GL_TRUE);
                } else {
                    rhiD->f->glTexImage2D(target, 0, GLint(glintformat), size.width(), size.height(),
                                          0, glformat, gltype, nullptr);
                }
            }
        } else {
            // Must be specified with immutable storage functions otherwise
            // bindImageTexture may fail. Also, the internal format must be a
            // sized format here.
            if (is1D && !isArray)
                rhiD->glTexStorage1D(target, mipLevelCount, glsizedintformat, size.width());
            else if (!is1D && (is3D || isArray))
                rhiD->f->glTexStorage3D(target, mipLevelCount, glsizedintformat, size.width(), size.height(),
                                        is3D ? qMax(1, m_depth) : qMax(0, m_arraySize));
            else if (samples > 1)
                rhiD->f->glTexStorage2DMultisample(target, samples, glsizedintformat,
                                                   size.width(), size.height(), GL_TRUE);
            else
                rhiD->f->glTexStorage2D(target, mipLevelCount, glsizedintformat, size.width(),
                                        is1D ? qMax(0, m_arraySize) : size.height());
        }
        // Make sure the min filter is set to something non-mipmap-based already
        // here, given the ridiculous default of GL. It is changed based on
        // the sampler later, but there could be cases when one pulls the native
        // object out via nativeTexture() right away.
        rhiD->f->glTexParameteri(target, GL_TEXTURE_MIN_FILTER, GL_LINEAR);
        specified = true;
    } else {
        // Cannot use glCompressedTexImage2D without valid data, so defer.
        // Compressed textures will not be used as render targets so this is
        // not an issue.
        specified = false;
    }

    if (rhiD->glObjectLabel)
        rhiD->glObjectLabel(GL_TEXTURE, texture, -1, m_objectName.constData());

    owns = true;

    generation += 1;
    rhiD->registerResource(this);
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6402, as _ZN13QGles2Texture10createFromEN11QRhiTexture13NativeTextureE
inline bool QGles2Texture::createFrom(QRhiTexture::NativeTexture src)
{
    const uint textureId = uint(src.object);
    if (textureId == 0)
        return false;

    if (!prepareCreate())
        return false;

    texture = textureId;
    specified = true;
    zeroInitialized = true;

    owns = false;

    generation += 1;
    QRHI_RES_RHI(QRhiGles2);
    rhiD->registerResource(this);
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6423, as _ZN13QGles2Texture13nativeTextureEv
inline QRhiTexture::NativeTexture QGles2Texture::nativeTexture()
{
    return {texture, 0};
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
//  -----------------------------------------------------------------------

//  A QGles2Texture that Python can take functions over in. Every QGles2Texture
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGles2TextureCall0)(const void *, int *);
typedef bool (*CuteQGles2TextureCall1)(const void *, int *);
typedef bool (*CuteQGles2TextureCall2)(const void *, const QRhiTexture::NativeTexture *, int *);
typedef const QRhiTexture::NativeTexture * (*CuteQGles2TextureCall3)(const void *, int *);
typedef int (*CuteQGles2TextureCall4)(const void *, int *);
typedef void (*CuteQGles2TextureCall5)(const void *, int, int *);
class CuteQGles2Texture : public QGles2Texture {
public:
  using QGles2Texture::QGles2Texture;
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QRhiTexture6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QRhiTexture10createFromENS_13NativeTextureE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QRhiTexture13nativeTextureEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QRhiTexture15setNativeLayoutEi")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  void QGles2Texture::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQGles2TextureCall0 call = reinterpret_cast<CuteQGles2TextureCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QGles2Texture::destroy();
  }

  //  bool QGles2Texture::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQGles2TextureCall1 call = reinterpret_cast<CuteQGles2TextureCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QGles2Texture::create();
  }

  //  bool QGles2Texture::createFrom(NativeTexture src)
  bool createFrom(QRhiTexture::NativeTexture src) override {
    if (taken[2]) {
      int handled = 0;
      CuteQGles2TextureCall2 call = reinterpret_cast<CuteQGles2TextureCall2>(taken[2]);
      bool given = call(this, &src, &handled);
      if (handled) return given;
    }
    return QGles2Texture::createFrom(src);
  }

  //  NativeTexture QGles2Texture::nativeTexture()
  QRhiTexture::NativeTexture nativeTexture() override {
    if (taken[3]) {
      int handled = 0;
      CuteQGles2TextureCall3 call = reinterpret_cast<CuteQGles2TextureCall3>(taken[3]);
      const QRhiTexture::NativeTexture * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGles2Texture::nativeTexture();
  }

  //  QRhiResource::Type QRhiTexture::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQGles2TextureCall4 call = reinterpret_cast<CuteQGles2TextureCall4>(taken[4]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiTexture::resourceType();
  }

  //  void QRhiTexture::setNativeLayout(int layout)
  void setNativeLayout(int layout) override {
    if (taken[5]) {
      int handled = 0;
      CuteQGles2TextureCall5 call = reinterpret_cast<CuteQGles2TextureCall5>(taken[5]);
      call(this, layout, &handled);
      if (handled) return;
    }
    QRhiTexture::setNativeLayout(layout);
  }
};

//  QGles2Texture::~QGles2Texture()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGles2TextureD1Ev(QGles2Texture *self) {
  delete self;
}

//  void QGles2Texture::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGles2Texture7destroyEv(QGles2Texture *self) {
  self->destroy();
}

//  bool QGles2Texture::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QGles2Texture6createEv(QGles2Texture *self) {
  return self->create();
}

//  bool QGles2Texture::createFrom(NativeTexture src)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QGles2Texture10createFromEN11QRhiTexture13NativeTextureE(
    QGles2Texture *self,
    const QRhiTexture::NativeTexture *src) {
  return self->createFrom(*src);
}

//  NativeTexture QGles2Texture::nativeTexture()
extern "C" Q_DECL_EXPORT
QRhiTexture::NativeTexture *ritual_ZN13QGles2Texture13nativeTextureEv(
    QGles2Texture *self) {
  return new QRhiTexture::NativeTexture(self->nativeTexture());
}

//  a Python function taken by a CuteQGles2Texture, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGles2Texture(
    QGles2Texture *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGles2Texture *>(self)->take(key, call);
}

//  void QGles2Texture::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGles2Texture7destroyEv(QGles2Texture *self) {
  self->QGles2Texture::destroy();
}

//  NativeTexture QGles2Texture::nativeTexture()
extern "C" Q_DECL_EXPORT
QRhiTexture::NativeTexture *ritual_own_ZN13QGles2Texture13nativeTextureEv(
    QGles2Texture *self) {
  return new QRhiTexture::NativeTexture(
      self->QGles2Texture::nativeTexture());
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  reads the data member GLuint QGles2Texture::texture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_13QGles2Texture7texture(QGles2Texture *self) {
  return self->texture;
}

//  writes the data member GLuint QGles2Texture::texture
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture7texture(QGles2Texture *self, GLuint value) {
  self->texture = value;
}

//  reads the data member bool QGles2Texture::owns
extern "C" Q_DECL_EXPORT
bool ritual_get_13QGles2Texture4owns(QGles2Texture *self) {
  return self->owns;
}

//  writes the data member bool QGles2Texture::owns
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture4owns(QGles2Texture *self, bool value) {
  self->owns = value;
}

//  reads the data member GLenum QGles2Texture::target
extern "C" Q_DECL_EXPORT
GLenum ritual_get_13QGles2Texture6target(QGles2Texture *self) {
  return self->target;
}

//  writes the data member GLenum QGles2Texture::target
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture6target(QGles2Texture *self, GLenum value) {
  self->target = value;
}

//  reads the data member GLenum QGles2Texture::glintformat
extern "C" Q_DECL_EXPORT
GLenum ritual_get_13QGles2Texture11glintformat(QGles2Texture *self) {
  return self->glintformat;
}

//  writes the data member GLenum QGles2Texture::glintformat
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture11glintformat(
    QGles2Texture *self,
    GLenum value) {
  self->glintformat = value;
}

//  reads the data member GLenum QGles2Texture::glsizedintformat
extern "C" Q_DECL_EXPORT
GLenum ritual_get_13QGles2Texture16glsizedintformat(QGles2Texture *self) {
  return self->glsizedintformat;
}

//  writes the data member GLenum QGles2Texture::glsizedintformat
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture16glsizedintformat(
    QGles2Texture *self,
    GLenum value) {
  self->glsizedintformat = value;
}

//  reads the data member GLenum QGles2Texture::glformat
extern "C" Q_DECL_EXPORT
GLenum ritual_get_13QGles2Texture8glformat(QGles2Texture *self) {
  return self->glformat;
}

//  writes the data member GLenum QGles2Texture::glformat
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture8glformat(QGles2Texture *self, GLenum value) {
  self->glformat = value;
}

//  reads the data member GLenum QGles2Texture::gltype
extern "C" Q_DECL_EXPORT
GLenum ritual_get_13QGles2Texture6gltype(QGles2Texture *self) {
  return self->gltype;
}

//  writes the data member GLenum QGles2Texture::gltype
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture6gltype(QGles2Texture *self, GLenum value) {
  self->gltype = value;
}

//  reads the data member QGles2SamplerData QGles2Texture::samplerState
extern "C" Q_DECL_EXPORT
QGles2SamplerData *ritual_get_13QGles2Texture12samplerState(
    QGles2Texture *self) {
  return &self->samplerState;
}

//  writes the data member QGles2SamplerData QGles2Texture::samplerState
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture12samplerState(
    QGles2Texture *self,
    const QGles2SamplerData *value) {
  self->samplerState = *value;
}

//  reads the data member bool QGles2Texture::specified
extern "C" Q_DECL_EXPORT
bool ritual_get_13QGles2Texture9specified(QGles2Texture *self) {
  return self->specified;
}

//  writes the data member bool QGles2Texture::specified
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture9specified(QGles2Texture *self, bool value) {
  self->specified = value;
}

//  reads the data member bool QGles2Texture::zeroInitialized
extern "C" Q_DECL_EXPORT
bool ritual_get_13QGles2Texture15zeroInitialized(QGles2Texture *self) {
  return self->zeroInitialized;
}

//  writes the data member bool QGles2Texture::zeroInitialized
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture15zeroInitialized(
    QGles2Texture *self,
    bool value) {
  self->zeroInitialized = value;
}

//  reads the data member int QGles2Texture::mipLevelCount
extern "C" Q_DECL_EXPORT
int ritual_get_13QGles2Texture13mipLevelCount(QGles2Texture *self) {
  return self->mipLevelCount;
}

//  writes the data member int QGles2Texture::mipLevelCount
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture13mipLevelCount(
    QGles2Texture *self,
    int value) {
  self->mipLevelCount = value;
}

//  reads the data member int QGles2Texture::samples
extern "C" Q_DECL_EXPORT
int ritual_get_13QGles2Texture7samples(QGles2Texture *self) {
  return self->samples;
}

//  writes the data member int QGles2Texture::samples
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture7samples(QGles2Texture *self, int value) {
  self->samples = value;
}

//  reads the data member UsageState QGles2Texture::usageState
extern "C" Q_DECL_EXPORT
QGles2Texture::UsageState *ritual_get_13QGles2Texture10usageState(
    QGles2Texture *self) {
  return &self->usageState;
}

//  writes the data member UsageState QGles2Texture::usageState
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture10usageState(
    QGles2Texture *self,
    const QGles2Texture::UsageState *value) {
  self->usageState = *value;
}

//  reads the data member uint QGles2Texture::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_13QGles2Texture10generation(QGles2Texture *self) {
  return self->generation;
}

//  writes the data member uint QGles2Texture::generation
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Texture10generation(
    QGles2Texture *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2Texture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2Texture() {
  return new QMetaType(QMetaType::fromType<QGles2Texture>());
}

#endif  // QT_CONFIG(opengl)
