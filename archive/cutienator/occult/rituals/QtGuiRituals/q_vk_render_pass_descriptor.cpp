//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands also under
//  '__has_include(<vulkan/vulkan.h>)', as Qt's 'qvulkaninstance.h' does,
//  because 'qrhivulkan_p.h' cannot compile on a machine without the
//  headers of Vulkan. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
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

//  from src/gui/rhi/qrhivulkan.cpp, line 8130, as _ZNK23QVkRenderPassDescriptor16serializedFormatEv
inline QVector<quint32> QVkRenderPassDescriptor::serializedFormat() const
{
    return serializedFormatData;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7902, as _ZN23QVkRenderPassDescriptorD1Ev
inline QVkRenderPassDescriptor::~QVkRenderPassDescriptor()
{
    destroy();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7907, as _ZN23QVkRenderPassDescriptor7destroyEv
inline void QVkRenderPassDescriptor::destroy()
{
    if (!rp)
        return;

    if (!ownsRp) {
        rp = VK_NULL_HANDLE;
        return;
    }

    QRhiVulkan::DeferredReleaseEntry e;
    e.type = QRhiVulkan::DeferredReleaseEntry::RenderPass;
    e.lastActiveFrameSlot = lastActiveFrameSlot;

    e.renderPass.rp = rp;

    rp = VK_NULL_HANDLE;

    QRHI_RES_RHI(QRhiVulkan);
    if (rhiD) {
        rhiD->releaseQueue.append(e);
        rhiD->unregisterResource(this);
    }
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8135, as _ZN23QVkRenderPassDescriptor13nativeHandlesEv
inline const QRhiNativeHandles *QVkRenderPassDescriptor::nativeHandles()
{
    nativeHandlesStruct.renderPass = rp;
    return &nativeHandlesStruct;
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
//  -----------------------------------------------------------------------

//  A QVkRenderPassDescriptor that Python can take functions over in. Every QVkRenderPassDescriptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQVkRenderPassDescriptorCall0)(const void *, int *);
typedef bool (*CuteQVkRenderPassDescriptorCall1)(const void *, const QRhiRenderPassDescriptor *, int *);
typedef void * (*CuteQVkRenderPassDescriptorCall2)(const void *, int *);
typedef const QList<quint32> * (*CuteQVkRenderPassDescriptorCall3)(const void *, int *);
typedef void * (*CuteQVkRenderPassDescriptorCall4)(const void *, int *);
typedef int (*CuteQVkRenderPassDescriptorCall5)(const void *, int *);
class CuteQVkRenderPassDescriptor : public QVkRenderPassDescriptor {
public:
  using QVkRenderPassDescriptor::QVkRenderPassDescriptor;
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QRhiRenderPassDescriptor12isCompatibleEPKS_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QRhiRenderPassDescriptor33newCompatibleRenderPassDescriptorEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QRhiRenderPassDescriptor16serializedFormatEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QRhiRenderPassDescriptor13nativeHandlesEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  void QVkRenderPassDescriptor::destroy()
  void destroy() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQVkRenderPassDescriptorCall0 cuteCall = reinterpret_cast<CuteQVkRenderPassDescriptorCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QVkRenderPassDescriptor::destroy();
  }

  //  bool QVkRenderPassDescriptor::isCompatible(const
  //      QRhiRenderPassDescriptor *other) const
  bool isCompatible(const QRhiRenderPassDescriptor *other) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQVkRenderPassDescriptorCall1 cuteCall = reinterpret_cast<CuteQVkRenderPassDescriptorCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, other, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVkRenderPassDescriptor::isCompatible(other);
  }

  //  QRhiRenderPassDescriptor
  //      *QVkRenderPassDescriptor::newCompatibleRenderPassDescriptor()
  //      const
  QRhiRenderPassDescriptor *newCompatibleRenderPassDescriptor() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQVkRenderPassDescriptorCall2 cuteCall = reinterpret_cast<CuteQVkRenderPassDescriptorCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiRenderPassDescriptor *>(cuteGiven);
    }
    return QVkRenderPassDescriptor::newCompatibleRenderPassDescriptor();
  }

  //  QVector<quint32> QVkRenderPassDescriptor::serializedFormat() const
  QVector<quint32> serializedFormat() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQVkRenderPassDescriptorCall3 cuteCall = reinterpret_cast<CuteQVkRenderPassDescriptorCall3>(taken[3]);
      const QList<quint32> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVkRenderPassDescriptor::serializedFormat();
  }

  //  const QRhiNativeHandles *QVkRenderPassDescriptor::nativeHandles()
  const QRhiNativeHandles *nativeHandles() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQVkRenderPassDescriptorCall4 cuteCall = reinterpret_cast<CuteQVkRenderPassDescriptorCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QRhiNativeHandles *>(cuteGiven);
    }
    return QVkRenderPassDescriptor::nativeHandles();
  }

  //  QRhiResource::Type QRhiRenderPassDescriptor::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQVkRenderPassDescriptorCall5 cuteCall = reinterpret_cast<CuteQVkRenderPassDescriptorCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiResource::Type>(cuteGiven);
    }
    return QRhiRenderPassDescriptor::resourceType();
  }
};

//  QVkRenderPassDescriptor::~QVkRenderPassDescriptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QVkRenderPassDescriptorD1Ev(QVkRenderPassDescriptor *self) {
  delete self;
}

//  void QVkRenderPassDescriptor::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QVkRenderPassDescriptor7destroyEv(
    QVkRenderPassDescriptor *self) {
  self->destroy();
}

//  const QRhiNativeHandles *QVkRenderPassDescriptor::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_ZN23QVkRenderPassDescriptor13nativeHandlesEv(
    QVkRenderPassDescriptor *self) {
  return self->nativeHandles();
}

//  void QVkRenderPassDescriptor::updateSerializedFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QVkRenderPassDescriptor22updateSerializedFormatEv(
    QVkRenderPassDescriptor *self) {
  self->updateSerializedFormat();
}

//  a Python function taken by a CuteQVkRenderPassDescriptor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVkRenderPassDescriptor(
    QVkRenderPassDescriptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVkRenderPassDescriptor *>(self)->take(key, call);
}

//  void QVkRenderPassDescriptor::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QVkRenderPassDescriptor7destroyEv(
    QVkRenderPassDescriptor *self) {
  self->QVkRenderPassDescriptor::destroy();
}

//  const QRhiNativeHandles *QVkRenderPassDescriptor::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_own_ZN23QVkRenderPassDescriptor13nativeHandlesEv(
    QVkRenderPassDescriptor *self) {
  return self->QVkRenderPassDescriptor::nativeHandles();
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)
#include <QtGui/rhi/qrhi_platform.h>
#include <QtCore/qlist.h>

//  reads the data member VkRenderPass QVkRenderPassDescriptor::rp
extern "C" Q_DECL_EXPORT
VkRenderPass ritual_get_23QVkRenderPassDescriptor2rp(
    QVkRenderPassDescriptor *self) {
  return self->rp;
}

//  writes the data member VkRenderPass QVkRenderPassDescriptor::rp
extern "C" Q_DECL_EXPORT
void ritual_set_23QVkRenderPassDescriptor2rp(
    QVkRenderPassDescriptor *self,
    VkRenderPass value) {
  self->rp = value;
}

//  reads the data member bool QVkRenderPassDescriptor::ownsRp
extern "C" Q_DECL_EXPORT
bool ritual_get_23QVkRenderPassDescriptor6ownsRp(
    QVkRenderPassDescriptor *self) {
  return self->ownsRp;
}

//  writes the data member bool QVkRenderPassDescriptor::ownsRp
extern "C" Q_DECL_EXPORT
void ritual_set_23QVkRenderPassDescriptor6ownsRp(
    QVkRenderPassDescriptor *self,
    bool value) {
  self->ownsRp = value;
}

//  reads the data member bool QVkRenderPassDescriptor::hasDepthStencil
extern "C" Q_DECL_EXPORT
bool ritual_get_23QVkRenderPassDescriptor15hasDepthStencil(
    QVkRenderPassDescriptor *self) {
  return self->hasDepthStencil;
}

//  writes the data member bool QVkRenderPassDescriptor::hasDepthStencil
extern "C" Q_DECL_EXPORT
void ritual_set_23QVkRenderPassDescriptor15hasDepthStencil(
    QVkRenderPassDescriptor *self,
    bool value) {
  self->hasDepthStencil = value;
}

//  reads the data member bool
//      QVkRenderPassDescriptor::hasDepthStencilResolve
extern "C" Q_DECL_EXPORT
bool ritual_get_23QVkRenderPassDescriptor22hasDepthStencilResolve(
    QVkRenderPassDescriptor *self) {
  return self->hasDepthStencilResolve;
}

//  writes the data member bool
//      QVkRenderPassDescriptor::hasDepthStencilResolve
extern "C" Q_DECL_EXPORT
void ritual_set_23QVkRenderPassDescriptor22hasDepthStencilResolve(
    QVkRenderPassDescriptor *self,
    bool value) {
  self->hasDepthStencilResolve = value;
}

//  reads the data member bool QVkRenderPassDescriptor::hasShadingRateMap
extern "C" Q_DECL_EXPORT
bool ritual_get_23QVkRenderPassDescriptor17hasShadingRateMap(
    QVkRenderPassDescriptor *self) {
  return self->hasShadingRateMap;
}

//  writes the data member bool QVkRenderPassDescriptor::hasShadingRateMap
extern "C" Q_DECL_EXPORT
void ritual_set_23QVkRenderPassDescriptor17hasShadingRateMap(
    QVkRenderPassDescriptor *self,
    bool value) {
  self->hasShadingRateMap = value;
}

//  reads the data member uint32_t QVkRenderPassDescriptor::multiViewCount
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_23QVkRenderPassDescriptor14multiViewCount(
    QVkRenderPassDescriptor *self) {
  return self->multiViewCount;
}

//  writes the data member uint32_t QVkRenderPassDescriptor::multiViewCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QVkRenderPassDescriptor14multiViewCount(
    QVkRenderPassDescriptor *self,
    uint32_t value) {
  self->multiViewCount = value;
}

//  reads the data member QVector<quint32>
//      QVkRenderPassDescriptor::serializedFormatData
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_23QVkRenderPassDescriptor20serializedFormatData(
    QVkRenderPassDescriptor *self) {
  return &self->serializedFormatData;
}

//  writes the data member QVector<quint32>
//      QVkRenderPassDescriptor::serializedFormatData
extern "C" Q_DECL_EXPORT
void ritual_set_23QVkRenderPassDescriptor20serializedFormatData(
    QVkRenderPassDescriptor *self,
    const QList<unsigned int> *value) {
  self->serializedFormatData = *value;
}

//  reads the data member QRhiVulkanRenderPassNativeHandles
//      QVkRenderPassDescriptor::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
QRhiVulkanRenderPassNativeHandles *ritual_get_23QVkRenderPassDescriptor19nativeHandlesStruct(
    QVkRenderPassDescriptor *self) {
  return &self->nativeHandlesStruct;
}

//  writes the data member QRhiVulkanRenderPassNativeHandles
//      QVkRenderPassDescriptor::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
void ritual_set_23QVkRenderPassDescriptor19nativeHandlesStruct(
    QVkRenderPassDescriptor *self,
    const QRhiVulkanRenderPassNativeHandles *value) {
  self->nativeHandlesStruct = *value;
}

//  reads the data member int QVkRenderPassDescriptor::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_23QVkRenderPassDescriptor19lastActiveFrameSlot(
    QVkRenderPassDescriptor *self) {
  return self->lastActiveFrameSlot;
}

//  writes the data member int QVkRenderPassDescriptor::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_23QVkRenderPassDescriptor19lastActiveFrameSlot(
    QVkRenderPassDescriptor *self,
    int value) {
  self->lastActiveFrameSlot = value;
}

#endif  // QT_CONFIG(vulkan)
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

//  from src/gui/rhi/qrhivulkan.cpp, line 7932, as local:qrhivulkan.cpp:attachmentDescriptionEquals
static inline bool attachmentDescriptionEquals(const VkAttachmentDescription &a, const VkAttachmentDescription &b)
{
    return a.format == b.format
            && a.samples == b.samples
            && a.loadOp == b.loadOp
            && a.storeOp == b.storeOp
            && a.stencilLoadOp == b.stencilLoadOp
            && a.stencilStoreOp == b.stencilStoreOp
            && a.initialLayout == b.initialLayout
            && a.finalLayout == b.finalLayout;
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7944, as _ZNK23QVkRenderPassDescriptor12isCompatibleEPK24QRhiRenderPassDescriptor
inline bool QVkRenderPassDescriptor::isCompatible(const QRhiRenderPassDescriptor *other) const
{
    if (other == this)
        return true;

    if (!other)
        return false;

    const QVkRenderPassDescriptor *o = QRHI_RES(const QVkRenderPassDescriptor, other);

    if (attDescs.size() != o->attDescs.size())
        return false;
    if (colorRefs.size() != o->colorRefs.size())
        return false;
    if (resolveRefs.size() != o->resolveRefs.size())
        return false;
    if (hasDepthStencil != o->hasDepthStencil)
        return false;
    if (hasDepthStencilResolve != o->hasDepthStencilResolve)
        return false;
    if (multiViewCount != o->multiViewCount)
        return false;
    if (hasShadingRateMap != o->hasShadingRateMap)
        return false;

    for (int i = 0, ie = colorRefs.size(); i != ie; ++i) {
        const uint32_t attIdx = colorRefs[i].attachment;
        if (attIdx != o->colorRefs[i].attachment)
            return false;
        if (attIdx != VK_ATTACHMENT_UNUSED && !attachmentDescriptionEquals(attDescs[attIdx], o->attDescs[attIdx]))
            return false;
    }

    if (hasDepthStencil) {
        const uint32_t attIdx = dsRef.attachment;
        if (attIdx != o->dsRef.attachment)
            return false;
        if (attIdx != VK_ATTACHMENT_UNUSED && !attachmentDescriptionEquals(attDescs[attIdx], o->attDescs[attIdx]))
            return false;
    }

    for (int i = 0, ie = resolveRefs.size(); i != ie; ++i) {
        const uint32_t attIdx = resolveRefs[i].attachment;
        if (attIdx != o->resolveRefs[i].attachment)
            return false;
        if (attIdx != VK_ATTACHMENT_UNUSED && !attachmentDescriptionEquals(attDescs[attIdx], o->attDescs[attIdx]))
            return false;
    }

    if (hasDepthStencilResolve) {
        const uint32_t attIdx = dsResolveRef.attachment;
        if (attIdx != o->dsResolveRef.attachment)
            return false;
        if (attIdx != VK_ATTACHMENT_UNUSED && !attachmentDescriptionEquals(attDescs[attIdx], o->attDescs[attIdx]))
            return false;
    }

    if (hasShadingRateMap) {
        const uint32_t attIdx = shadingRateRef.attachment;
        if (attIdx != o->shadingRateRef.attachment)
            return false;
        if (attIdx != VK_ATTACHMENT_UNUSED && !attachmentDescriptionEquals(attDescs[attIdx], o->attDescs[attIdx]))
            return false;
    }

    // subpassDeps is not included

    return true;
}

//  -----------------------------------------------------------------------

//  bool QVkRenderPassDescriptor::isCompatible(const QRhiRenderPassDescriptor
//      *other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QVkRenderPassDescriptor12isCompatibleEPK24QRhiRenderPassDescriptor(
    const QVkRenderPassDescriptor *self,
    const QRhiRenderPassDescriptor *other) {
  return self->isCompatible(other);
}

//  QRhiRenderPassDescriptor
//      *QVkRenderPassDescriptor::newCompatibleRenderPassDescriptor() const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_ZNK23QVkRenderPassDescriptor33newCompatibleRenderPassDescriptorEv(
    const QVkRenderPassDescriptor *self) {
  return self->newCompatibleRenderPassDescriptor();
}

//  bool QVkRenderPassDescriptor::isCompatible(const QRhiRenderPassDescriptor
//      *other) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK23QVkRenderPassDescriptor12isCompatibleEPK24QRhiRenderPassDescriptor(
    const QVkRenderPassDescriptor *self,
    const QRhiRenderPassDescriptor *other) {
  return self->QVkRenderPassDescriptor::isCompatible(other);
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vulkan)

//  QVector<quint32> QVkRenderPassDescriptor::serializedFormat() const
extern "C" Q_DECL_EXPORT
QList<quint32> *ritual_own_ZNK23QVkRenderPassDescriptor16serializedFormatEv(
    const QVkRenderPassDescriptor *self) {
  return new QList<quint32>(
      self->QVkRenderPassDescriptor::serializedFormat());
}

//  QVector<quint32> QVkRenderPassDescriptor::serializedFormat() const
extern "C" Q_DECL_EXPORT
QList<quint32> *ritual_ZNK23QVkRenderPassDescriptor16serializedFormatEv(
    const QVkRenderPassDescriptor *self) {
  return new QList<quint32>(self->serializedFormat());
}

#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkRenderPassDescriptor, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkRenderPassDescriptor() {
  return new QMetaType(QMetaType::fromType<QVkRenderPassDescriptor>());
}

#endif  // QT_CONFIG(vulkan)
