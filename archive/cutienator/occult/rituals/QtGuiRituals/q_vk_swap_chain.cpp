//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: the whole file stands under
//  '__has_include(<vulkan/vulkan.h>)' as well, as Qt's 'qvulkaninstance.h'
//  checks it: 'qrhivulkan_p.h' needs the headers of Vulkan, outside Qt,
//  which a machine may lack. Edited by hand on 2026-11-27: code taken from
//  Qt's source no longer stands under defined(Q_OS_LINUX), which Qt does not
//  write there; its rituals no longer stand under defined(Q_OS_LINUX), as
//  the code taken from Qt they call no longer does. Kept as it is when the
//  generator runs again.
#include <QtCore/qset.h>
#include <iterator>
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

//  from src/gui/rhi/qrhivulkan.cpp, line 9073, as _ZN16QVkCommandBufferC1EP18QRhiImplementation
inline QVkCommandBuffer::QVkCommandBuffer(QRhiImplementation *rhi)
    : QRhiCommandBuffer(rhi)
{
    resetState();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9079, as _ZN16QVkCommandBufferD1Ev
inline QVkCommandBuffer::~QVkCommandBuffer()
{
    destroy();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8014, as _ZN23QVkRenderPassDescriptor22updateSerializedFormatEv
inline void QVkRenderPassDescriptor::updateSerializedFormat()
{
    serializedFormatData.clear();
    auto p = std::back_inserter(serializedFormatData);

    *p++ = attDescs.size();
    *p++ = colorRefs.size();
    *p++ = resolveRefs.size();
    *p++ = hasDepthStencil;
    *p++ = hasDepthStencilResolve;
    *p++ = hasShadingRateMap;
    *p++ = multiViewCount;

    auto serializeAttachmentData = [this, &p](uint32_t attIdx) {
        const bool used = attIdx != VK_ATTACHMENT_UNUSED;
        const VkAttachmentDescription *a = used ? &attDescs[attIdx] : nullptr;
        *p++ = used ? a->format : 0;
        *p++ = used ? a->samples : 0;
        *p++ = used ? a->loadOp : 0;
        *p++ = used ? a->storeOp : 0;
        *p++ = used ? a->stencilLoadOp : 0;
        *p++ = used ? a->stencilStoreOp : 0;
        *p++ = used ? a->initialLayout : 0;
        *p++ = used ? a->finalLayout : 0;
    };

    for (int i = 0, ie = colorRefs.size(); i != ie; ++i) {
        const uint32_t attIdx = colorRefs[i].attachment;
        *p++ = attIdx;
        serializeAttachmentData(attIdx);
    }

    if (hasDepthStencil) {
        const uint32_t attIdx = dsRef.attachment;
        *p++ = attIdx;
        serializeAttachmentData(attIdx);
    }

    for (int i = 0, ie = resolveRefs.size(); i != ie; ++i) {
        const uint32_t attIdx = resolveRefs[i].attachment;
        *p++ = attIdx;
        serializeAttachmentData(attIdx);
    }

    if (hasDepthStencilResolve) {
        const uint32_t attIdx = dsResolveRef.attachment;
        *p++ = attIdx;
        serializeAttachmentData(attIdx);
    }

    if (hasShadingRateMap) {
        const uint32_t attIdx = shadingRateRef.attachment;
        *p++ = attIdx;
        serializeAttachmentData(attIdx);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7896, as _ZN23QVkRenderPassDescriptorC1EP18QRhiImplementation
inline QVkRenderPassDescriptor::QVkRenderPassDescriptor(QRhiImplementation *rhi)
    : QRhiRenderPassDescriptor(rhi)
{
    serializedFormatData.reserve(64);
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

//  from src/gui/rhi/qrhivulkan.cpp, line 9117, as _ZN12QVkSwapChainD1Ev
inline QVkSwapChain::~QVkSwapChain()
{
    destroy();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9122, as _ZN12QVkSwapChain7destroyEv
inline void QVkSwapChain::destroy()
{
    if (sc == VK_NULL_HANDLE)
        return;

    QRHI_RES_RHI(QRhiVulkan);
    if (rhiD) {
        rhiD->swapchains.remove(this);
        rhiD->releaseSwapChainResources(this);
    }

    for (int i = 0; i < QVK_FRAMES_IN_FLIGHT; ++i) {
        QVkSwapChain::FrameResources &frame(frameRes[i]);
        frame.cmdBuf = VK_NULL_HANDLE;
        frame.timestampQueryIndex = -1;
    }

    surface = lastConnectedSurface = VK_NULL_HANDLE;

    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9145, as _ZN12QVkSwapChain25currentFrameCommandBufferEv
inline QRhiCommandBuffer *QVkSwapChain::currentFrameCommandBuffer()
{
    return &cbWrapper;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9150, as _ZN12QVkSwapChain24currentFrameRenderTargetEv
inline QRhiRenderTarget *QVkSwapChain::currentFrameRenderTarget()
{
    return &rtWrapper;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9155, as _ZN12QVkSwapChain24currentFrameRenderTargetEN13QRhiSwapChain18StereoTargetBufferE
inline QRhiRenderTarget *QVkSwapChain::currentFrameRenderTarget(StereoTargetBuffer targetBuffer)
{
    return !stereo || targetBuffer == StereoTargetBuffer::LeftBuffer ? &rtWrapper : &rtWrapperRight;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9160, as _ZN12QVkSwapChain16surfacePixelSizeEv
inline QSize QVkSwapChain::surfacePixelSize()
{
    if (!ensureSurface())
        return QSize();

    // The size from the QWindow may not exactly match the surface... so if a
    // size is reported from the surface, use that.
    VkSurfaceCapabilitiesKHR surfaceCaps = {};
    QRHI_RES_RHI(QRhiVulkan);
    rhiD->vkGetPhysicalDeviceSurfaceCapabilitiesKHR(rhiD->physDev, surface, &surfaceCaps);
    VkExtent2D bufferSize = surfaceCaps.currentExtent;
    if (bufferSize.width == uint32_t(-1)) {
        Q_ASSERT(bufferSize.height == uint32_t(-1));
        return m_window->size() * m_window->devicePixelRatio();
    }
    return QSize(int(bufferSize.width), int(bufferSize.height));
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9224, as _ZN12QVkSwapChain7hdrInfoEv
inline QRhiSwapChainHdrInfo QVkSwapChain::hdrInfo()
{
    QRhiSwapChainHdrInfo info = QRhiSwapChain::hdrInfo();
#ifdef Q_OS_WIN
    QRHI_RES_RHI(QRhiVulkan);
    // Must use m_window, not window, given this may be called before createOrResize().
    if (m_window && rhiD->adapterLuidValid)
        info = rhiD->dxgiHdrInfo->queryHdrInfo(m_window);
#endif
    return info;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9236, as _ZN12QVkSwapChain33newCompatibleRenderPassDescriptorEv
inline QRhiRenderPassDescriptor *QVkSwapChain::newCompatibleRenderPassDescriptor()
{
    // not yet built so cannot rely on data computed in createOrResize()

    if (!ensureSurface()) // make sure sampleCount and colorFormat reflect what was requested
        return nullptr;

    QRHI_RES_RHI(QRhiVulkan);
    QVkRenderPassDescriptor *rp = new QVkRenderPassDescriptor(m_rhi);
    if (!rhiD->createDefaultRenderPass(rp,
                                       m_depthStencil != nullptr,
                                       samples,
                                       colorFormat,
                                       m_shadingRateMap))
    {
        delete rp;
        return nullptr;
    }

    rp->ownsRp = true;
    rp->updateSerializedFormat();
    rhiD->registerResource(rp);
    return rp;
}
//  -----------------------------------------------------------------------

//  A QVkSwapChain that Python can take functions over in. Every QVkSwapChain
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQVkSwapChainCall0)(const void *, int *);
typedef void * (*CuteQVkSwapChainCall1)(const void *, int *);
typedef void * (*CuteQVkSwapChainCall2)(const void *, int *);
typedef void * (*CuteQVkSwapChainCall3)(const void *, int, int *);
typedef const QSize * (*CuteQVkSwapChainCall4)(const void *, int *);
typedef bool (*CuteQVkSwapChainCall5)(const void *, int, int *);
typedef const QRhiSwapChainHdrInfo * (*CuteQVkSwapChainCall6)(const void *, int *);
typedef void * (*CuteQVkSwapChainCall7)(const void *, int *);
typedef bool (*CuteQVkSwapChainCall8)(const void *, int *);
typedef int (*CuteQVkSwapChainCall9)(const void *, int *);
class CuteQVkSwapChain : public QVkSwapChain {
public:
  using QVkSwapChain::QVkSwapChain;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain25currentFrameCommandBufferEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain24currentFrameRenderTargetEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain24currentFrameRenderTargetENS_18StereoTargetBufferE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain16surfacePixelSizeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain17isFormatSupportedENS_6FormatE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain7hdrInfoEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain33newCompatibleRenderPassDescriptorEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain14createOrResizeEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[9] = call;
      return true;
    }
    return false;
  }

  //  void QVkSwapChain::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQVkSwapChainCall0 call = reinterpret_cast<CuteQVkSwapChainCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QVkSwapChain::destroy();
  }

  //  QRhiCommandBuffer *QVkSwapChain::currentFrameCommandBuffer()
  QRhiCommandBuffer *currentFrameCommandBuffer() override {
    if (taken[1]) {
      int handled = 0;
      CuteQVkSwapChainCall1 call = reinterpret_cast<CuteQVkSwapChainCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QRhiCommandBuffer *>(given);
    }
    return QVkSwapChain::currentFrameCommandBuffer();
  }

  //  QRhiRenderTarget *QVkSwapChain::currentFrameRenderTarget()
  QRhiRenderTarget *currentFrameRenderTarget() override {
    if (taken[2]) {
      int handled = 0;
      CuteQVkSwapChainCall2 call = reinterpret_cast<CuteQVkSwapChainCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QRhiRenderTarget *>(given);
    }
    return QVkSwapChain::currentFrameRenderTarget();
  }

  //  QRhiRenderTarget
  //      *QVkSwapChain::currentFrameRenderTarget(StereoTargetBuffer
  //      targetBuffer)
  QRhiRenderTarget *currentFrameRenderTarget(
      QRhiSwapChain::StereoTargetBuffer targetBuffer) override {
    if (taken[3]) {
      int handled = 0;
      CuteQVkSwapChainCall3 call = reinterpret_cast<CuteQVkSwapChainCall3>(taken[3]);
      void * given = call(this, static_cast<int>(targetBuffer), &handled);
      if (handled) return static_cast<QRhiRenderTarget *>(given);
    }
    return QVkSwapChain::currentFrameRenderTarget(targetBuffer);
  }

  //  QSize QVkSwapChain::surfacePixelSize()
  QSize surfacePixelSize() override {
    if (taken[4]) {
      int handled = 0;
      CuteQVkSwapChainCall4 call = reinterpret_cast<CuteQVkSwapChainCall4>(taken[4]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QVkSwapChain::surfacePixelSize();
  }

  //  bool QVkSwapChain::isFormatSupported(Format f)
  bool isFormatSupported(QRhiSwapChain::Format f) override {
    if (taken[5]) {
      int handled = 0;
      CuteQVkSwapChainCall5 call = reinterpret_cast<CuteQVkSwapChainCall5>(taken[5]);
      bool given = call(this, static_cast<int>(f), &handled);
      if (handled) return given;
    }
    return QVkSwapChain::isFormatSupported(f);
  }

  //  QRhiSwapChainHdrInfo QVkSwapChain::hdrInfo()
  QRhiSwapChainHdrInfo hdrInfo() override {
    if (taken[6]) {
      int handled = 0;
      CuteQVkSwapChainCall6 call = reinterpret_cast<CuteQVkSwapChainCall6>(taken[6]);
      const QRhiSwapChainHdrInfo * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QVkSwapChain::hdrInfo();
  }

  //  QRhiRenderPassDescriptor
  //      *QVkSwapChain::newCompatibleRenderPassDescriptor()
  QRhiRenderPassDescriptor *newCompatibleRenderPassDescriptor() override {
    if (taken[7]) {
      int handled = 0;
      CuteQVkSwapChainCall7 call = reinterpret_cast<CuteQVkSwapChainCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QRhiRenderPassDescriptor *>(given);
    }
    return QVkSwapChain::newCompatibleRenderPassDescriptor();
  }

  //  bool QVkSwapChain::createOrResize()
  bool createOrResize() override {
    if (taken[8]) {
      int handled = 0;
      CuteQVkSwapChainCall8 call = reinterpret_cast<CuteQVkSwapChainCall8>(taken[8]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QVkSwapChain::createOrResize();
  }

  //  QRhiResource::Type QRhiSwapChain::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQVkSwapChainCall9 call = reinterpret_cast<CuteQVkSwapChainCall9>(taken[9]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiSwapChain::resourceType();
  }
};

//  QVkSwapChain::~QVkSwapChain()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVkSwapChainD1Ev(QVkSwapChain *self) {
  delete self;
}

//  void QVkSwapChain::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVkSwapChain7destroyEv(QVkSwapChain *self) {
  self->destroy();
}

//  QRhiCommandBuffer *QVkSwapChain::currentFrameCommandBuffer()
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_ZN12QVkSwapChain25currentFrameCommandBufferEv(
    QVkSwapChain *self) {
  return self->currentFrameCommandBuffer();
}

//  QRhiRenderTarget *QVkSwapChain::currentFrameRenderTarget()
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_ZN12QVkSwapChain24currentFrameRenderTargetEv(
    QVkSwapChain *self) {
  return self->currentFrameRenderTarget();
}

//  QRhiRenderTarget
//      *QVkSwapChain::currentFrameRenderTarget(StereoTargetBuffer
//      targetBuffer)
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_ZN12QVkSwapChain24currentFrameRenderTargetEN13QRhiSwapChain18StereoTargetBufferE(
    QVkSwapChain *self,
    QRhiSwapChain::StereoTargetBuffer targetBuffer) {
  return self->currentFrameRenderTarget(targetBuffer);
}

//  QSize QVkSwapChain::surfacePixelSize()
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN12QVkSwapChain16surfacePixelSizeEv(QVkSwapChain *self) {
  return new QSize(self->surfacePixelSize());
}

//  QRhiSwapChainHdrInfo QVkSwapChain::hdrInfo()
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo *ritual_ZN12QVkSwapChain7hdrInfoEv(QVkSwapChain *self) {
  return new QRhiSwapChainHdrInfo(self->hdrInfo());
}

//  QRhiRenderPassDescriptor
//      *QVkSwapChain::newCompatibleRenderPassDescriptor()
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_ZN12QVkSwapChain33newCompatibleRenderPassDescriptorEv(
    QVkSwapChain *self) {
  return self->newCompatibleRenderPassDescriptor();
}

//  a Python function taken by a CuteQVkSwapChain, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVkSwapChain(
    QVkSwapChain *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVkSwapChain *>(self)->take(key, call);
}

//  QRhiCommandBuffer *QVkSwapChain::currentFrameCommandBuffer()
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_own_ZN12QVkSwapChain25currentFrameCommandBufferEv(
    QVkSwapChain *self) {
  return self->QVkSwapChain::currentFrameCommandBuffer();
}

//  QRhiRenderTarget *QVkSwapChain::currentFrameRenderTarget()
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_own_ZN12QVkSwapChain24currentFrameRenderTargetEv(
    QVkSwapChain *self) {
  return self->QVkSwapChain::currentFrameRenderTarget();
}

//  QRhiRenderTarget
//      *QVkSwapChain::currentFrameRenderTarget(StereoTargetBuffer
//      targetBuffer)
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_own_ZN12QVkSwapChain24currentFrameRenderTargetEN13QRhiSwapChain18StereoTargetBufferE(
    QVkSwapChain *self,
    QRhiSwapChain::StereoTargetBuffer targetBuffer) {
  return self->QVkSwapChain::currentFrameRenderTarget(targetBuffer);
}

//  QRhiSwapChainHdrInfo QVkSwapChain::hdrInfo()
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo *ritual_own_ZN12QVkSwapChain7hdrInfoEv(
    QVkSwapChain *self) {
  return new QRhiSwapChainHdrInfo(self->QVkSwapChain::hdrInfo());
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  reads the data member QWindow * QVkSwapChain::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_12QVkSwapChain6window(QVkSwapChain *self) {
  return self->window;
}

//  writes the data member QWindow * QVkSwapChain::window
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain6window(QVkSwapChain *self, QWindow *value) {
  self->window = value;
}

//  reads the data member QSize QVkSwapChain::pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_12QVkSwapChain9pixelSize(QVkSwapChain *self) {
  return &self->pixelSize;
}

//  writes the data member QSize QVkSwapChain::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain9pixelSize(
    QVkSwapChain *self,
    const QSize *value) {
  self->pixelSize = *value;
}

//  reads the data member bool QVkSwapChain::supportsReadback
extern "C" Q_DECL_EXPORT
bool ritual_get_12QVkSwapChain16supportsReadback(QVkSwapChain *self) {
  return self->supportsReadback;
}

//  writes the data member bool QVkSwapChain::supportsReadback
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain16supportsReadback(
    QVkSwapChain *self,
    bool value) {
  self->supportsReadback = value;
}

//  reads the data member bool QVkSwapChain::stereo
extern "C" Q_DECL_EXPORT
bool ritual_get_12QVkSwapChain6stereo(QVkSwapChain *self) {
  return self->stereo;
}

//  writes the data member bool QVkSwapChain::stereo
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain6stereo(QVkSwapChain *self, bool value) {
  self->stereo = value;
}

//  reads the data member VkSwapchainKHR QVkSwapChain::sc
extern "C" Q_DECL_EXPORT
VkSwapchainKHR ritual_get_12QVkSwapChain2sc(QVkSwapChain *self) {
  return self->sc;
}

//  writes the data member VkSwapchainKHR QVkSwapChain::sc
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain2sc(QVkSwapChain *self, VkSwapchainKHR value) {
  self->sc = value;
}

//  reads the data member int QVkSwapChain::bufferCount
extern "C" Q_DECL_EXPORT
int ritual_get_12QVkSwapChain11bufferCount(QVkSwapChain *self) {
  return self->bufferCount;
}

//  writes the data member int QVkSwapChain::bufferCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain11bufferCount(QVkSwapChain *self, int value) {
  self->bufferCount = value;
}

//  reads the data member VkSurfaceKHR QVkSwapChain::surface
extern "C" Q_DECL_EXPORT
VkSurfaceKHR ritual_get_12QVkSwapChain7surface(QVkSwapChain *self) {
  return self->surface;
}

//  writes the data member VkSurfaceKHR QVkSwapChain::surface
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain7surface(
    QVkSwapChain *self,
    VkSurfaceKHR value) {
  self->surface = value;
}

//  reads the data member VkSurfaceKHR QVkSwapChain::lastConnectedSurface
extern "C" Q_DECL_EXPORT
VkSurfaceKHR ritual_get_12QVkSwapChain20lastConnectedSurface(
    QVkSwapChain *self) {
  return self->lastConnectedSurface;
}

//  writes the data member VkSurfaceKHR QVkSwapChain::lastConnectedSurface
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain20lastConnectedSurface(
    QVkSwapChain *self,
    VkSurfaceKHR value) {
  self->lastConnectedSurface = value;
}

//  reads the data member QVkRenderBuffer * QVkSwapChain::ds
extern "C" Q_DECL_EXPORT
QVkRenderBuffer *ritual_get_12QVkSwapChain2ds(QVkSwapChain *self) {
  return self->ds;
}

//  writes the data member QVkRenderBuffer * QVkSwapChain::ds
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain2ds(
    QVkSwapChain *self,
    QVkRenderBuffer *value) {
  self->ds = value;
}

//  reads the data member VkDeviceMemory QVkSwapChain::msaaImageMem
extern "C" Q_DECL_EXPORT
VkDeviceMemory ritual_get_12QVkSwapChain12msaaImageMem(QVkSwapChain *self) {
  return self->msaaImageMem;
}

//  writes the data member VkDeviceMemory QVkSwapChain::msaaImageMem
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain12msaaImageMem(
    QVkSwapChain *self,
    VkDeviceMemory value) {
  self->msaaImageMem = value;
}

//  reads the data member VkImageView QVkSwapChain::shadingRateMapView
extern "C" Q_DECL_EXPORT
VkImageView ritual_get_12QVkSwapChain18shadingRateMapView(
    QVkSwapChain *self) {
  return self->shadingRateMapView;
}

//  writes the data member VkImageView QVkSwapChain::shadingRateMapView
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain18shadingRateMapView(
    QVkSwapChain *self,
    VkImageView value) {
  self->shadingRateMapView = value;
}

//  reads the data member quint32 QVkSwapChain::currentImageIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12QVkSwapChain17currentImageIndex(QVkSwapChain *self) {
  return self->currentImageIndex;
}

//  writes the data member quint32 QVkSwapChain::currentImageIndex
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain17currentImageIndex(
    QVkSwapChain *self,
    quint32 value) {
  self->currentImageIndex = value;
}

//  reads the data member int QVkSwapChain::frameCount
extern "C" Q_DECL_EXPORT
int ritual_get_12QVkSwapChain10frameCount(QVkSwapChain *self) {
  return self->frameCount;
}

//  writes the data member int QVkSwapChain::frameCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain10frameCount(QVkSwapChain *self, int value) {
  self->frameCount = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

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

//  from src/gui/rhi/qrhivulkan.cpp, line 9196, as _ZN12QVkSwapChain17isFormatSupportedEN13QRhiSwapChain6FormatE
inline bool QVkSwapChain::isFormatSupported(Format f)
{
    if (f == SDR)
        return true;

    if (!m_window) {
        qWarning("Attempted to call isFormatSupported() without a window set");
        return false;
    }

    // we may be called before create so query the surface
    VkSurfaceKHR surf = QVulkanInstance::surfaceForWindow(m_window);

    QRHI_RES_RHI(QRhiVulkan);
    uint32_t formatCount = 0;
    rhiD->vkGetPhysicalDeviceSurfaceFormatsKHR(rhiD->physDev, surf, &formatCount, nullptr);
    QVarLengthArray<VkSurfaceFormatKHR, 8> formats(formatCount);
    if (formatCount) {
        rhiD->vkGetPhysicalDeviceSurfaceFormatsKHR(rhiD->physDev, surf, &formatCount, formats.data());
        for (uint32_t i = 0; i < formatCount; ++i) {
            if (hdrFormatMatchesVkSurfaceFormat(f, formats[i]))
                return true;
        }
    }

    return false;
}

//  -----------------------------------------------------------------------

//  bool QVkSwapChain::isFormatSupported(Format f)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QVkSwapChain17isFormatSupportedEN13QRhiSwapChain6FormatE(
    QVkSwapChain *self,
    QRhiSwapChain::Format f) {
  return self->isFormatSupported(f);
}

//  bool QVkSwapChain::createOrResize()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QVkSwapChain14createOrResizeEv(QVkSwapChain *self) {
  return self->createOrResize();
}

//  bool QVkSwapChain::isFormatSupported(Format f)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QVkSwapChain17isFormatSupportedEN13QRhiSwapChain6FormatE(
    QVkSwapChain *self,
    QRhiSwapChain::Format f) {
  return self->QVkSwapChain::isFormatSupported(f);
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vulkan)

//  QSet<QVkSwapChain *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QVkSwapChain *> *ritual_qset_make_QVkSwapChain_ptr() {
  return new QSet<QVkSwapChain *>();
}

//  void QSet<QVkSwapChain *>::insert(const QVkSwapChain * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QVkSwapChain_ptr(
    QSet<QVkSwapChain *> *self,
    QVkSwapChain *element) {
  self->insert(element);
}

//  qsizetype QSet<QVkSwapChain *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QVkSwapChain_ptr(
    const QSet<QVkSwapChain *> *self) {
  return self->size();
}

//  const QVkSwapChain * &QSet<QVkSwapChain *>::const_iterator::operator*()
//      const
extern "C" Q_DECL_EXPORT
QVkSwapChain *ritual_qset_at_QVkSwapChain_ptr(
    const QSet<QVkSwapChain *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QVkSwapChain *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QVkSwapChain_ptr(QSet<QVkSwapChain *> *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkSwapChain, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkSwapChain() {
  return new QMetaType(QMetaType::fromType<QVkSwapChain>());
}

//  the QMetaType of QSet<QVkSwapChain *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QVkSwapChain_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QVkSwapChain *>>());
}

//  the QMetaSequence of QSet<QVkSwapChain *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QVkSwapChain_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QVkSwapChain *>>());
}

#endif  // QT_CONFIG(vulkan)
