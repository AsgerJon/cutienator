//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands under
//  '__has_include(<vulkan/vulkan.h>)' beside 'QT_CONFIG(vulkan)', as
//  Qt's 'qvulkaninstance.h' checks it, since without Vulkan's headers
//  'qrhivulkan_p.h' fails on 'VkBuffer'. Kept as it is when the
//  generator runs again.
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

//  from src/gui/rhi/qrhivulkan.cpp, line 9084, as _ZN16QVkCommandBuffer7destroyEv
inline void QVkCommandBuffer::destroy()
{
    // nothing to do here, cb is not owned by us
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
//  -----------------------------------------------------------------------

//  A QVkCommandBuffer that Python can take functions over in. Every QVkCommandBuffer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQVkCommandBufferCall0)(const void *, int *);
typedef int (*CuteQVkCommandBufferCall1)(const void *, int *);
class CuteQVkCommandBuffer : public QVkCommandBuffer {
public:
  using QVkCommandBuffer::QVkCommandBuffer;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QVkCommandBuffer::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQVkCommandBufferCall0 call = reinterpret_cast<CuteQVkCommandBufferCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QVkCommandBuffer::destroy();
  }

  //  QRhiResource::Type QRhiCommandBuffer::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQVkCommandBufferCall1 call = reinterpret_cast<CuteQVkCommandBufferCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiCommandBuffer::resourceType();
  }
};

//  QVkCommandBuffer::QVkCommandBuffer(QRhiImplementation *rhi)
extern "C" Q_DECL_EXPORT
QVkCommandBuffer *ritual_ZN16QVkCommandBufferC1EP18QRhiImplementation(
    QRhiImplementation *rhi) {
  return new CuteQVkCommandBuffer(rhi);
}

//  QVkCommandBuffer::~QVkCommandBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBufferD1Ev(QVkCommandBuffer *self) {
  delete self;
}

//  void QVkCommandBuffer::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBuffer7destroyEv(QVkCommandBuffer *self) {
  self->destroy();
}

//  const QRhiNativeHandles *QVkCommandBuffer::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_ZN16QVkCommandBuffer13nativeHandlesEv(
    QVkCommandBuffer *self) {
  return self->nativeHandles();
}

//  void QVkCommandBuffer::resetState()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBuffer10resetStateEv(QVkCommandBuffer *self) {
  self->resetState();
}

//  void QVkCommandBuffer::resetPerPassState()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBuffer17resetPerPassStateEv(
    QVkCommandBuffer *self) {
  self->resetPerPassState();
}

//  void QVkCommandBuffer::resetCommands()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBuffer13resetCommandsEv(QVkCommandBuffer *self) {
  self->resetCommands();
}

//  void QVkCommandBuffer::resetPools()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBuffer10resetPoolsEv(QVkCommandBuffer *self) {
  self->resetPools();
}

//  a Python function taken by a CuteQVkCommandBuffer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVkCommandBuffer(
    QVkCommandBuffer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVkCommandBuffer *>(self)->take(key, call);
}

//  void QVkCommandBuffer::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QVkCommandBuffer7destroyEv(QVkCommandBuffer *self) {
  self->QVkCommandBuffer::destroy();
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/rhi/qrhi_platform.h>
#include <QtGui/rhi/qrhi.h>
#include <QtGui/private/qrhi_p.h>
#include <QtCore/qlist.h>

//  reads the data member VkCommandBuffer QVkCommandBuffer::cb
extern "C" Q_DECL_EXPORT
VkCommandBuffer ritual_get_16QVkCommandBuffer2cb(QVkCommandBuffer *self) {
  return self->cb;
}

//  writes the data member VkCommandBuffer QVkCommandBuffer::cb
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer2cb(
    QVkCommandBuffer *self,
    VkCommandBuffer value) {
  self->cb = value;
}

//  reads the data member QRhiVulkanCommandBufferNativeHandles
//      QVkCommandBuffer::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
QRhiVulkanCommandBufferNativeHandles *ritual_get_16QVkCommandBuffer19nativeHandlesStruct(
    QVkCommandBuffer *self) {
  return &self->nativeHandlesStruct;
}

//  writes the data member QRhiVulkanCommandBufferNativeHandles
//      QVkCommandBuffer::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer19nativeHandlesStruct(
    QVkCommandBuffer *self,
    const QRhiVulkanCommandBufferNativeHandles *value) {
  self->nativeHandlesStruct = *value;
}

//  reads the data member PassType QVkCommandBuffer::recordingPass
extern "C" Q_DECL_EXPORT
QVkCommandBuffer::PassType ritual_get_16QVkCommandBuffer13recordingPass(
    QVkCommandBuffer *self) {
  return self->recordingPass;
}

//  writes the data member PassType QVkCommandBuffer::recordingPass
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer13recordingPass(
    QVkCommandBuffer *self,
    QVkCommandBuffer::PassType value) {
  self->recordingPass = value;
}

//  reads the data member bool QVkCommandBuffer::passUsesSecondaryCb
extern "C" Q_DECL_EXPORT
bool ritual_get_16QVkCommandBuffer19passUsesSecondaryCb(
    QVkCommandBuffer *self) {
  return self->passUsesSecondaryCb;
}

//  writes the data member bool QVkCommandBuffer::passUsesSecondaryCb
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer19passUsesSecondaryCb(
    QVkCommandBuffer *self,
    bool value) {
  self->passUsesSecondaryCb = value;
}

//  reads the data member double QVkCommandBuffer::lastGpuTime
extern "C" Q_DECL_EXPORT
double ritual_get_16QVkCommandBuffer11lastGpuTime(QVkCommandBuffer *self) {
  return self->lastGpuTime;
}

//  writes the data member double QVkCommandBuffer::lastGpuTime
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer11lastGpuTime(
    QVkCommandBuffer *self,
    double value) {
  self->lastGpuTime = value;
}

//  reads the data member QRhiRenderTarget * QVkCommandBuffer::currentTarget
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_get_16QVkCommandBuffer13currentTarget(
    QVkCommandBuffer *self) {
  return self->currentTarget;
}

//  writes the data member QRhiRenderTarget * QVkCommandBuffer::currentTarget
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer13currentTarget(
    QVkCommandBuffer *self,
    QRhiRenderTarget *value) {
  self->currentTarget = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QVkCommandBuffer::currentGraphicsPipeline
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_16QVkCommandBuffer23currentGraphicsPipeline(
    QVkCommandBuffer *self) {
  return self->currentGraphicsPipeline;
}

//  writes the data member QRhiGraphicsPipeline *
//      QVkCommandBuffer::currentGraphicsPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer23currentGraphicsPipeline(
    QVkCommandBuffer *self,
    QRhiGraphicsPipeline *value) {
  self->currentGraphicsPipeline = value;
}

//  reads the data member QRhiComputePipeline *
//      QVkCommandBuffer::currentComputePipeline
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_get_16QVkCommandBuffer22currentComputePipeline(
    QVkCommandBuffer *self) {
  return self->currentComputePipeline;
}

//  writes the data member QRhiComputePipeline *
//      QVkCommandBuffer::currentComputePipeline
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer22currentComputePipeline(
    QVkCommandBuffer *self,
    QRhiComputePipeline *value) {
  self->currentComputePipeline = value;
}

//  reads the data member uint QVkCommandBuffer::currentPipelineGeneration
extern "C" Q_DECL_EXPORT
uint ritual_get_16QVkCommandBuffer25currentPipelineGeneration(
    QVkCommandBuffer *self) {
  return self->currentPipelineGeneration;
}

//  writes the data member uint QVkCommandBuffer::currentPipelineGeneration
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer25currentPipelineGeneration(
    QVkCommandBuffer *self,
    uint value) {
  self->currentPipelineGeneration = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QVkCommandBuffer::currentGraphicsSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_16QVkCommandBuffer18currentGraphicsSrb(
    QVkCommandBuffer *self) {
  return self->currentGraphicsSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QVkCommandBuffer::currentGraphicsSrb
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer18currentGraphicsSrb(
    QVkCommandBuffer *self,
    QRhiShaderResourceBindings *value) {
  self->currentGraphicsSrb = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QVkCommandBuffer::currentComputeSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_16QVkCommandBuffer17currentComputeSrb(
    QVkCommandBuffer *self) {
  return self->currentComputeSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QVkCommandBuffer::currentComputeSrb
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer17currentComputeSrb(
    QVkCommandBuffer *self,
    QRhiShaderResourceBindings *value) {
  self->currentComputeSrb = value;
}

//  reads the data member uint QVkCommandBuffer::currentSrbGeneration
extern "C" Q_DECL_EXPORT
uint ritual_get_16QVkCommandBuffer20currentSrbGeneration(
    QVkCommandBuffer *self) {
  return self->currentSrbGeneration;
}

//  writes the data member uint QVkCommandBuffer::currentSrbGeneration
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer20currentSrbGeneration(
    QVkCommandBuffer *self,
    uint value) {
  self->currentSrbGeneration = value;
}

//  reads the data member int QVkCommandBuffer::currentDescSetSlot
extern "C" Q_DECL_EXPORT
int ritual_get_16QVkCommandBuffer18currentDescSetSlot(
    QVkCommandBuffer *self) {
  return self->currentDescSetSlot;
}

//  writes the data member int QVkCommandBuffer::currentDescSetSlot
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer18currentDescSetSlot(
    QVkCommandBuffer *self,
    int value) {
  self->currentDescSetSlot = value;
}

//  reads the data member VkBuffer QVkCommandBuffer::currentIndexBuffer
extern "C" Q_DECL_EXPORT
VkBuffer ritual_get_16QVkCommandBuffer18currentIndexBuffer(
    QVkCommandBuffer *self) {
  return self->currentIndexBuffer;
}

//  writes the data member VkBuffer QVkCommandBuffer::currentIndexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer18currentIndexBuffer(
    QVkCommandBuffer *self,
    VkBuffer value) {
  self->currentIndexBuffer = value;
}

//  reads the data member quint32 QVkCommandBuffer::currentIndexOffset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QVkCommandBuffer18currentIndexOffset(
    QVkCommandBuffer *self) {
  return self->currentIndexOffset;
}

//  writes the data member quint32 QVkCommandBuffer::currentIndexOffset
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer18currentIndexOffset(
    QVkCommandBuffer *self,
    quint32 value) {
  self->currentIndexOffset = value;
}

//  reads the data member bool QVkCommandBuffer::inExternal
extern "C" Q_DECL_EXPORT
bool ritual_get_16QVkCommandBuffer10inExternal(QVkCommandBuffer *self) {
  return self->inExternal;
}

//  writes the data member bool QVkCommandBuffer::inExternal
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer10inExternal(
    QVkCommandBuffer *self,
    bool value) {
  self->inExternal = value;
}

//  reads the data member bool QVkCommandBuffer::hasShadingRateSet
extern "C" Q_DECL_EXPORT
bool ritual_get_16QVkCommandBuffer17hasShadingRateSet(
    QVkCommandBuffer *self) {
  return self->hasShadingRateSet;
}

//  writes the data member bool QVkCommandBuffer::hasShadingRateSet
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer17hasShadingRateSet(
    QVkCommandBuffer *self,
    bool value) {
  self->hasShadingRateSet = value;
}

//  reads the data member bool QVkCommandBuffer::hasCustomScissorSet
extern "C" Q_DECL_EXPORT
bool ritual_get_16QVkCommandBuffer19hasCustomScissorSet(
    QVkCommandBuffer *self) {
  return self->hasCustomScissorSet;
}

//  writes the data member bool QVkCommandBuffer::hasCustomScissorSet
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer19hasCustomScissorSet(
    QVkCommandBuffer *self,
    bool value) {
  self->hasCustomScissorSet = value;
}

//  reads the data member QRhiViewport QVkCommandBuffer::currentViewport
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_get_16QVkCommandBuffer15currentViewport(
    QVkCommandBuffer *self) {
  return &self->currentViewport;
}

//  writes the data member QRhiViewport QVkCommandBuffer::currentViewport
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer15currentViewport(
    QVkCommandBuffer *self,
    const QRhiViewport *value) {
  self->currentViewport = *value;
}

//  reads the data member QVector<QRhiPassResourceTracker>
//      QVkCommandBuffer::passResTrackers
extern "C" Q_DECL_EXPORT
QList<QRhiPassResourceTracker> *ritual_get_16QVkCommandBuffer15passResTrackers(
    QVkCommandBuffer *self) {
  return &self->passResTrackers;
}

//  writes the data member QVector<QRhiPassResourceTracker>
//      QVkCommandBuffer::passResTrackers
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer15passResTrackers(
    QVkCommandBuffer *self,
    const QList<QRhiPassResourceTracker> *value) {
  self->passResTrackers = *value;
}

//  reads the data member int QVkCommandBuffer::currentPassResTrackerIndex
extern "C" Q_DECL_EXPORT
int ritual_get_16QVkCommandBuffer26currentPassResTrackerIndex(
    QVkCommandBuffer *self) {
  return self->currentPassResTrackerIndex;
}

//  writes the data member int QVkCommandBuffer::currentPassResTrackerIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer26currentPassResTrackerIndex(
    QVkCommandBuffer *self,
    int value) {
  self->currentPassResTrackerIndex = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkCommandBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkCommandBuffer() {
  return new QMetaType(QMetaType::fromType<QVkCommandBuffer>());
}

#endif  // QT_CONFIG(vulkan)
