//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file also stands under
//  '__has_include(<vulkan/vulkan.h>)', since Qt's 'qrhivulkan_p.h' does
//  not compile on a machine without the headers of Vulkan.
//  Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from src/gui/rhi/qrhivulkan.cpp, line 7482, as _ZN10QVkTextureD1Ev
inline QVkTexture::~QVkTexture()
{
    destroy();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7487, as _ZN10QVkTexture7destroyEv
inline void QVkTexture::destroy()
{
    if (!image)
        return;

    QRhiVulkan::DeferredReleaseEntry e;
    e.type = QRhiVulkan::DeferredReleaseEntry::Texture;
    e.lastActiveFrameSlot = lastActiveFrameSlot;

    e.texture.image = owns ? image : VK_NULL_HANDLE;
    e.texture.imageView = imageView;
    e.texture.allocation = owns ? imageAlloc : nullptr;

    for (int i = 0; i < QVK_FRAMES_IN_FLIGHT; ++i) {
        e.texture.stagingBuffers[i] = stagingBuffers[i];
        e.texture.stagingAllocations[i] = stagingAllocations[i];

        stagingBuffers[i] = VK_NULL_HANDLE;
        stagingAllocations[i] = nullptr;
    }

    for (int i = 0; i < QRhi::MAX_MIP_LEVELS; ++i) {
        e.texture.extraImageViews[i] = perLevelImageViews[i];
        perLevelImageViews[i] = VK_NULL_HANDLE;
    }

    image = VK_NULL_HANDLE;
    imageView = VK_NULL_HANDLE;
    imageAlloc = nullptr;

    QRHI_RES_RHI(QRhiVulkan);
    if (rhiD) {
        rhiD->releaseQueue.append(e);
        rhiD->unregisterResource(this);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7760, as _ZN10QVkTexture10createFromEN11QRhiTexture13NativeTextureE
inline bool QVkTexture::createFrom(QRhiTexture::NativeTexture src)
{
    VkImage img = VkImage(src.object);
    if (img == 0)
        return false;

    if (!prepareCreate())
        return false;

    image = img;

    if (!finishCreate())
        return false;

    usageState.layout = VkImageLayout(src.layout);

    owns = false;
    QRHI_RES_RHI(QRhiVulkan);
    rhiD->registerResource(this);
    return true;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7782, as _ZN10QVkTexture13nativeTextureEv
inline QRhiTexture::NativeTexture QVkTexture::nativeTexture()
{
    return {quint64(image), usageState.layout};
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7787, as _ZN10QVkTexture15setNativeLayoutEi
inline void QVkTexture::setNativeLayout(int layout)
{
    usageState.layout = VkImageLayout(layout);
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
//  -----------------------------------------------------------------------

//  A QVkTexture that Python can take functions over in. Every QVkTexture
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQVkTextureCall0)(const void *, int *);
typedef bool (*CuteQVkTextureCall1)(const void *, int *);
typedef bool (*CuteQVkTextureCall2)(const void *, const QRhiTexture::NativeTexture *, int *);
typedef const QRhiTexture::NativeTexture * (*CuteQVkTextureCall3)(const void *, int *);
typedef void (*CuteQVkTextureCall4)(const void *, int, int *);
typedef int (*CuteQVkTextureCall5)(const void *, int *);
class CuteQVkTexture : public QVkTexture {
public:
  using QVkTexture::QVkTexture;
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
    if (!std::strcmp(key, "_ZN11QRhiTexture15setNativeLayoutEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  void QVkTexture::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQVkTextureCall0 call = reinterpret_cast<CuteQVkTextureCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QVkTexture::destroy();
  }

  //  bool QVkTexture::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQVkTextureCall1 call = reinterpret_cast<CuteQVkTextureCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QVkTexture::create();
  }

  //  bool QVkTexture::createFrom(NativeTexture src)
  bool createFrom(QRhiTexture::NativeTexture src) override {
    if (taken[2]) {
      int handled = 0;
      CuteQVkTextureCall2 call = reinterpret_cast<CuteQVkTextureCall2>(taken[2]);
      bool given = call(this, &src, &handled);
      if (handled) return given;
    }
    return QVkTexture::createFrom(src);
  }

  //  NativeTexture QVkTexture::nativeTexture()
  QRhiTexture::NativeTexture nativeTexture() override {
    if (taken[3]) {
      int handled = 0;
      CuteQVkTextureCall3 call = reinterpret_cast<CuteQVkTextureCall3>(taken[3]);
      const QRhiTexture::NativeTexture * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QVkTexture::nativeTexture();
  }

  //  void QVkTexture::setNativeLayout(int layout)
  void setNativeLayout(int layout) override {
    if (taken[4]) {
      int handled = 0;
      CuteQVkTextureCall4 call = reinterpret_cast<CuteQVkTextureCall4>(taken[4]);
      call(this, layout, &handled);
      if (handled) return;
    }
    QVkTexture::setNativeLayout(layout);
  }

  //  QRhiResource::Type QRhiTexture::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQVkTextureCall5 call = reinterpret_cast<CuteQVkTextureCall5>(taken[5]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiTexture::resourceType();
  }
};

//  QVkTexture::~QVkTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVkTextureD1Ev(QVkTexture *self) {
  delete self;
}

//  void QVkTexture::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVkTexture7destroyEv(QVkTexture *self) {
  self->destroy();
}

//  bool QVkTexture::createFrom(NativeTexture src)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QVkTexture10createFromEN11QRhiTexture13NativeTextureE(
    QVkTexture *self,
    const QRhiTexture::NativeTexture *src) {
  return self->createFrom(*src);
}

//  NativeTexture QVkTexture::nativeTexture()
extern "C" Q_DECL_EXPORT
QRhiTexture::NativeTexture *ritual_ZN10QVkTexture13nativeTextureEv(
    QVkTexture *self) {
  return new QRhiTexture::NativeTexture(self->nativeTexture());
}

//  void QVkTexture::setNativeLayout(int layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVkTexture15setNativeLayoutEi(QVkTexture *self, int layout) {
  self->setNativeLayout(layout);
}

//  a Python function taken by a CuteQVkTexture, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVkTexture(QVkTexture *self, const char *key, void *call) {
  return static_cast<CuteQVkTexture *>(self)->take(key, call);
}

//  void QVkTexture::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QVkTexture7destroyEv(QVkTexture *self) {
  self->QVkTexture::destroy();
}

//  NativeTexture QVkTexture::nativeTexture()
extern "C" Q_DECL_EXPORT
QRhiTexture::NativeTexture *ritual_own_ZN10QVkTexture13nativeTextureEv(
    QVkTexture *self) {
  return new QRhiTexture::NativeTexture(self->QVkTexture::nativeTexture());
}

//  void QVkTexture::setNativeLayout(int layout)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QVkTexture15setNativeLayoutEi(
    QVkTexture *self,
    int layout) {
  self->QVkTexture::setNativeLayout(layout);
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)

//  reads the data member VkImage QVkTexture::image
extern "C" Q_DECL_EXPORT
VkImage ritual_get_10QVkTexture5image(QVkTexture *self) {
  return self->image;
}

//  writes the data member VkImage QVkTexture::image
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture5image(QVkTexture *self, VkImage value) {
  self->image = value;
}

//  reads the data member VkImageView QVkTexture::imageView
extern "C" Q_DECL_EXPORT
VkImageView ritual_get_10QVkTexture9imageView(QVkTexture *self) {
  return self->imageView;
}

//  writes the data member VkImageView QVkTexture::imageView
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture9imageView(QVkTexture *self, VkImageView value) {
  self->imageView = value;
}

//  reads the data member QVkAlloc QVkTexture::imageAlloc
extern "C" Q_DECL_EXPORT
QVkAlloc ritual_get_10QVkTexture10imageAlloc(QVkTexture *self) {
  return self->imageAlloc;
}

//  writes the data member QVkAlloc QVkTexture::imageAlloc
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture10imageAlloc(QVkTexture *self, QVkAlloc value) {
  self->imageAlloc = value;
}

//  reads the data member bool QVkTexture::owns
extern "C" Q_DECL_EXPORT
bool ritual_get_10QVkTexture4owns(QVkTexture *self) {
  return self->owns;
}

//  writes the data member bool QVkTexture::owns
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture4owns(QVkTexture *self, bool value) {
  self->owns = value;
}

//  reads the data member UsageState QVkTexture::usageState
extern "C" Q_DECL_EXPORT
QVkTexture::UsageState *ritual_get_10QVkTexture10usageState(
    QVkTexture *self) {
  return &self->usageState;
}

//  writes the data member UsageState QVkTexture::usageState
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture10usageState(
    QVkTexture *self,
    const QVkTexture::UsageState *value) {
  self->usageState = *value;
}

//  reads the data member uint QVkTexture::mipLevelCount
extern "C" Q_DECL_EXPORT
uint ritual_get_10QVkTexture13mipLevelCount(QVkTexture *self) {
  return self->mipLevelCount;
}

//  writes the data member uint QVkTexture::mipLevelCount
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture13mipLevelCount(QVkTexture *self, uint value) {
  self->mipLevelCount = value;
}

//  reads the data member int QVkTexture::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_10QVkTexture19lastActiveFrameSlot(QVkTexture *self) {
  return self->lastActiveFrameSlot;
}

//  writes the data member int QVkTexture::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture19lastActiveFrameSlot(
    QVkTexture *self,
    int value) {
  self->lastActiveFrameSlot = value;
}

//  reads the data member uint QVkTexture::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_10QVkTexture10generation(QVkTexture *self) {
  return self->generation;
}

//  writes the data member uint QVkTexture::generation
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture10generation(QVkTexture *self, uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)

//  bool QVkTexture::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QVkTexture6createEv(QVkTexture *self) {
  return self->create();
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vulkan)

//  a VkImageView a ritual of QVkTexture gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVkTexture__VkImageView(VkImageView *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkTexture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkTexture() {
  return new QMetaType(QMetaType::fromType<QVkTexture>());
}

#endif  // QT_CONFIG(vulkan)
