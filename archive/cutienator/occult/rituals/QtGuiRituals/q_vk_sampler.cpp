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

//  from src/gui/rhi/qrhivulkan.cpp, line 7841, as _ZN10QVkSamplerD1Ev
inline QVkSampler::~QVkSampler()
{
    destroy();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 7846, as _ZN10QVkSampler7destroyEv
inline void QVkSampler::destroy()
{
    if (!sampler)
        return;

    QRhiVulkan::DeferredReleaseEntry e;
    e.type = QRhiVulkan::DeferredReleaseEntry::Sampler;
    e.lastActiveFrameSlot = lastActiveFrameSlot;

    e.sampler.sampler = sampler;
    sampler = VK_NULL_HANDLE;

    QRHI_RES_RHI(QRhiVulkan);
    if (rhiD) {
        rhiD->releaseQueue.append(e);
        rhiD->unregisterResource(this);
    }
}
//  -----------------------------------------------------------------------

//  A QVkSampler that Python can take functions over in. Every QVkSampler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQVkSamplerCall0)(const void *, int *);
typedef bool (*CuteQVkSamplerCall1)(const void *, int *);
typedef int (*CuteQVkSamplerCall2)(const void *, int *);
class CuteQVkSampler : public QVkSampler {
public:
  using QVkSampler::QVkSampler;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QRhiSampler6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QVkSampler::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQVkSamplerCall0 call = reinterpret_cast<CuteQVkSamplerCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QVkSampler::destroy();
  }

  //  bool QVkSampler::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQVkSamplerCall1 call = reinterpret_cast<CuteQVkSamplerCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QVkSampler::create();
  }

  //  QRhiResource::Type QRhiSampler::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQVkSamplerCall2 call = reinterpret_cast<CuteQVkSamplerCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiSampler::resourceType();
  }
};

//  QVkSampler::~QVkSampler()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVkSamplerD1Ev(QVkSampler *self) {
  delete self;
}

//  void QVkSampler::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVkSampler7destroyEv(QVkSampler *self) {
  self->destroy();
}

//  a Python function taken by a CuteQVkSampler, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVkSampler(QVkSampler *self, const char *key, void *call) {
  return static_cast<CuteQVkSampler *>(self)->take(key, call);
}

//  void QVkSampler::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QVkSampler7destroyEv(QVkSampler *self) {
  self->QVkSampler::destroy();
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  reads the data member VkSampler QVkSampler::sampler
extern "C" Q_DECL_EXPORT
VkSampler ritual_get_10QVkSampler7sampler(QVkSampler *self) {
  return self->sampler;
}

//  writes the data member VkSampler QVkSampler::sampler
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkSampler7sampler(QVkSampler *self, VkSampler value) {
  self->sampler = value;
}

//  reads the data member int QVkSampler::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_10QVkSampler19lastActiveFrameSlot(QVkSampler *self) {
  return self->lastActiveFrameSlot;
}

//  writes the data member int QVkSampler::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkSampler19lastActiveFrameSlot(
    QVkSampler *self,
    int value) {
  self->lastActiveFrameSlot = value;
}

//  reads the data member uint QVkSampler::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_10QVkSampler10generation(QVkSampler *self) {
  return self->generation;
}

//  writes the data member uint QVkSampler::generation
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkSampler10generation(QVkSampler *self, uint value) {
  self->generation = value;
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

//  -----------------------------------------------------------------------

//  bool QVkSampler::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QVkSampler6createEv(QVkSampler *self) {
  return self->create();
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkSampler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkSampler() {
  return new QMetaType(QMetaType::fromType<QVkSampler>());
}

#endif  // QT_CONFIG(vulkan)
