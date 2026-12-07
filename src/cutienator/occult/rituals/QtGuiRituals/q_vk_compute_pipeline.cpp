//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file now also asks
//  '__has_include(<vulkan/vulkan.h>)', as Qt's 'qvulkaninstance.h'
//  does: 'qrhivulkan_p.h' needs 'vulkan/vulkan.h' of Vulkan, outside
//  Qt, which a machine may lack although its Qt has Vulkan. Kept as it
//  is when the generator runs again.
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

//  from src/gui/rhi/qrhivulkan.cpp, line 8972, as _ZN18QVkComputePipelineD1Ev
inline QVkComputePipeline::~QVkComputePipeline()
{
    destroy();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 8977, as _ZN18QVkComputePipeline7destroyEv
inline void QVkComputePipeline::destroy()
{
    if (!pipeline && !layout)
        return;

    QRhiVulkan::DeferredReleaseEntry e;
    e.type = QRhiVulkan::DeferredReleaseEntry::Pipeline;
    e.lastActiveFrameSlot = lastActiveFrameSlot;

    e.pipelineState.pipeline = pipeline;
    e.pipelineState.layout = layout;

    pipeline = VK_NULL_HANDLE;
    layout = VK_NULL_HANDLE;

    QRHI_RES_RHI(QRhiVulkan);
    if (rhiD) {
        rhiD->releaseQueue.append(e);
        rhiD->unregisterResource(this);
    }
}
//  -----------------------------------------------------------------------

//  A QVkComputePipeline that Python can take functions over in. Every QVkComputePipeline
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQVkComputePipelineCall0)(const void *, int *);
typedef bool (*CuteQVkComputePipelineCall1)(const void *, int *);
typedef int (*CuteQVkComputePipelineCall2)(const void *, int *);
class CuteQVkComputePipeline : public QVkComputePipeline {
public:
  using QVkComputePipeline::QVkComputePipeline;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QRhiComputePipeline6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QVkComputePipeline::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQVkComputePipelineCall0 call = reinterpret_cast<CuteQVkComputePipelineCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QVkComputePipeline::destroy();
  }

  //  bool QVkComputePipeline::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQVkComputePipelineCall1 call = reinterpret_cast<CuteQVkComputePipelineCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QVkComputePipeline::create();
  }

  //  QRhiResource::Type QRhiComputePipeline::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQVkComputePipelineCall2 call = reinterpret_cast<CuteQVkComputePipelineCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiComputePipeline::resourceType();
  }
};

//  QVkComputePipeline::~QVkComputePipeline()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QVkComputePipelineD1Ev(QVkComputePipeline *self) {
  delete self;
}

//  void QVkComputePipeline::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QVkComputePipeline7destroyEv(QVkComputePipeline *self) {
  self->destroy();
}

//  a Python function taken by a CuteQVkComputePipeline, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVkComputePipeline(
    QVkComputePipeline *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVkComputePipeline *>(self)->take(key, call);
}

//  void QVkComputePipeline::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QVkComputePipeline7destroyEv(QVkComputePipeline *self) {
  self->QVkComputePipeline::destroy();
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  reads the data member VkPipelineLayout QVkComputePipeline::layout
extern "C" Q_DECL_EXPORT
VkPipelineLayout ritual_get_18QVkComputePipeline6layout(
    QVkComputePipeline *self) {
  return self->layout;
}

//  writes the data member VkPipelineLayout QVkComputePipeline::layout
extern "C" Q_DECL_EXPORT
void ritual_set_18QVkComputePipeline6layout(
    QVkComputePipeline *self,
    VkPipelineLayout value) {
  self->layout = value;
}

//  reads the data member VkPipeline QVkComputePipeline::pipeline
extern "C" Q_DECL_EXPORT
VkPipeline ritual_get_18QVkComputePipeline8pipeline(
    QVkComputePipeline *self) {
  return self->pipeline;
}

//  writes the data member VkPipeline QVkComputePipeline::pipeline
extern "C" Q_DECL_EXPORT
void ritual_set_18QVkComputePipeline8pipeline(
    QVkComputePipeline *self,
    VkPipeline value) {
  self->pipeline = value;
}

//  reads the data member int QVkComputePipeline::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_18QVkComputePipeline19lastActiveFrameSlot(
    QVkComputePipeline *self) {
  return self->lastActiveFrameSlot;
}

//  writes the data member int QVkComputePipeline::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_18QVkComputePipeline19lastActiveFrameSlot(
    QVkComputePipeline *self,
    int value) {
  self->lastActiveFrameSlot = value;
}

//  reads the data member uint QVkComputePipeline::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_18QVkComputePipeline10generation(QVkComputePipeline *self) {
  return self->generation;
}

//  writes the data member uint QVkComputePipeline::generation
extern "C" Q_DECL_EXPORT
void ritual_set_18QVkComputePipeline10generation(
    QVkComputePipeline *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)

//  bool QVkComputePipeline::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QVkComputePipeline6createEv(QVkComputePipeline *self) {
  return self->create();
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkComputePipeline, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkComputePipeline() {
  return new QMetaType(QMetaType::fromType<QVkComputePipeline>());
}

#endif  // QT_CONFIG(vulkan)
