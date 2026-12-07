//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhimetal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QMetalCommandBuffer that Python can take functions over in. Every QMetalCommandBuffer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQMetalCommandBufferCall0)(const void *, int *);
typedef int (*CuteQMetalCommandBufferCall1)(const void *, int *);
class CuteQMetalCommandBuffer : public QMetalCommandBuffer {
public:
  using QMetalCommandBuffer::QMetalCommandBuffer;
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

  //  void QMetalCommandBuffer::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQMetalCommandBufferCall0 call = reinterpret_cast<CuteQMetalCommandBufferCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QMetalCommandBuffer::destroy();
  }

  //  QRhiResource::Type QRhiCommandBuffer::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQMetalCommandBufferCall1 call = reinterpret_cast<CuteQMetalCommandBufferCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiCommandBuffer::resourceType();
  }
};

//  void QMetalCommandBuffer::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMetalCommandBuffer7destroyEv(QMetalCommandBuffer *self) {
  self->destroy();
}

//  a Python function taken by a CuteQMetalCommandBuffer, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMetalCommandBuffer(
    QMetalCommandBuffer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMetalCommandBuffer *>(self)->take(key, call);
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)
#include <QtGui/rhi/qrhi_platform.h>
#include <QtGui/rhi/qrhi.h>
#include <QtGui/qcolor.h>

//  reads the data member QMetalCommandBufferData * QMetalCommandBuffer::d
extern "C" Q_DECL_EXPORT
QMetalCommandBufferData *ritual_get_19QMetalCommandBuffer1d(
    QMetalCommandBuffer *self) {
  return self->d;
}

//  writes the data member QMetalCommandBufferData * QMetalCommandBuffer::d
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer1d(
    QMetalCommandBuffer *self,
    QMetalCommandBufferData *value) {
  self->d = value;
}

//  reads the data member QRhiMetalCommandBufferNativeHandles
//      QMetalCommandBuffer::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
QRhiMetalCommandBufferNativeHandles *ritual_get_19QMetalCommandBuffer19nativeHandlesStruct(
    QMetalCommandBuffer *self) {
  return &self->nativeHandlesStruct;
}

//  writes the data member QRhiMetalCommandBufferNativeHandles
//      QMetalCommandBuffer::nativeHandlesStruct
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer19nativeHandlesStruct(
    QMetalCommandBuffer *self,
    const QRhiMetalCommandBufferNativeHandles *value) {
  self->nativeHandlesStruct = *value;
}

//  reads the data member PassType QMetalCommandBuffer::recordingPass
extern "C" Q_DECL_EXPORT
QMetalCommandBuffer::PassType ritual_get_19QMetalCommandBuffer13recordingPass(
    QMetalCommandBuffer *self) {
  return self->recordingPass;
}

//  writes the data member PassType QMetalCommandBuffer::recordingPass
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer13recordingPass(
    QMetalCommandBuffer *self,
    QMetalCommandBuffer::PassType value) {
  self->recordingPass = value;
}

//  reads the data member QRhiRenderTarget *
//      QMetalCommandBuffer::currentTarget
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_get_19QMetalCommandBuffer13currentTarget(
    QMetalCommandBuffer *self) {
  return self->currentTarget;
}

//  writes the data member QRhiRenderTarget *
//      QMetalCommandBuffer::currentTarget
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer13currentTarget(
    QMetalCommandBuffer *self,
    QRhiRenderTarget *value) {
  self->currentTarget = value;
}

//  reads the data member QMetalGraphicsPipeline *
//      QMetalCommandBuffer::currentGraphicsPipeline
extern "C" Q_DECL_EXPORT
QMetalGraphicsPipeline *ritual_get_19QMetalCommandBuffer23currentGraphicsPipeline(
    QMetalCommandBuffer *self) {
  return self->currentGraphicsPipeline;
}

//  writes the data member QMetalGraphicsPipeline *
//      QMetalCommandBuffer::currentGraphicsPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer23currentGraphicsPipeline(
    QMetalCommandBuffer *self,
    QMetalGraphicsPipeline *value) {
  self->currentGraphicsPipeline = value;
}

//  reads the data member QMetalComputePipeline *
//      QMetalCommandBuffer::currentComputePipeline
extern "C" Q_DECL_EXPORT
QMetalComputePipeline *ritual_get_19QMetalCommandBuffer22currentComputePipeline(
    QMetalCommandBuffer *self) {
  return self->currentComputePipeline;
}

//  writes the data member QMetalComputePipeline *
//      QMetalCommandBuffer::currentComputePipeline
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer22currentComputePipeline(
    QMetalCommandBuffer *self,
    QMetalComputePipeline *value) {
  self->currentComputePipeline = value;
}

//  reads the data member uint QMetalCommandBuffer::currentPipelineGeneration
extern "C" Q_DECL_EXPORT
uint ritual_get_19QMetalCommandBuffer25currentPipelineGeneration(
    QMetalCommandBuffer *self) {
  return self->currentPipelineGeneration;
}

//  writes the data member uint
//      QMetalCommandBuffer::currentPipelineGeneration
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer25currentPipelineGeneration(
    QMetalCommandBuffer *self,
    uint value) {
  self->currentPipelineGeneration = value;
}

//  reads the data member QMetalShaderResourceBindings *
//      QMetalCommandBuffer::currentGraphicsSrb
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings *ritual_get_19QMetalCommandBuffer18currentGraphicsSrb(
    QMetalCommandBuffer *self) {
  return self->currentGraphicsSrb;
}

//  writes the data member QMetalShaderResourceBindings *
//      QMetalCommandBuffer::currentGraphicsSrb
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer18currentGraphicsSrb(
    QMetalCommandBuffer *self,
    QMetalShaderResourceBindings *value) {
  self->currentGraphicsSrb = value;
}

//  reads the data member QMetalShaderResourceBindings *
//      QMetalCommandBuffer::currentComputeSrb
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings *ritual_get_19QMetalCommandBuffer17currentComputeSrb(
    QMetalCommandBuffer *self) {
  return self->currentComputeSrb;
}

//  writes the data member QMetalShaderResourceBindings *
//      QMetalCommandBuffer::currentComputeSrb
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer17currentComputeSrb(
    QMetalCommandBuffer *self,
    QMetalShaderResourceBindings *value) {
  self->currentComputeSrb = value;
}

//  reads the data member uint QMetalCommandBuffer::currentSrbGeneration
extern "C" Q_DECL_EXPORT
uint ritual_get_19QMetalCommandBuffer20currentSrbGeneration(
    QMetalCommandBuffer *self) {
  return self->currentSrbGeneration;
}

//  writes the data member uint QMetalCommandBuffer::currentSrbGeneration
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer20currentSrbGeneration(
    QMetalCommandBuffer *self,
    uint value) {
  self->currentSrbGeneration = value;
}

//  reads the data member int QMetalCommandBuffer::currentResSlot
extern "C" Q_DECL_EXPORT
int ritual_get_19QMetalCommandBuffer14currentResSlot(
    QMetalCommandBuffer *self) {
  return self->currentResSlot;
}

//  writes the data member int QMetalCommandBuffer::currentResSlot
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer14currentResSlot(
    QMetalCommandBuffer *self,
    int value) {
  self->currentResSlot = value;
}

//  reads the data member QMetalBuffer *
//      QMetalCommandBuffer::currentIndexBuffer
extern "C" Q_DECL_EXPORT
QMetalBuffer *ritual_get_19QMetalCommandBuffer18currentIndexBuffer(
    QMetalCommandBuffer *self) {
  return self->currentIndexBuffer;
}

//  writes the data member QMetalBuffer *
//      QMetalCommandBuffer::currentIndexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer18currentIndexBuffer(
    QMetalCommandBuffer *self,
    QMetalBuffer *value) {
  self->currentIndexBuffer = value;
}

//  reads the data member quint32 QMetalCommandBuffer::currentIndexOffset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QMetalCommandBuffer18currentIndexOffset(
    QMetalCommandBuffer *self) {
  return self->currentIndexOffset;
}

//  writes the data member quint32 QMetalCommandBuffer::currentIndexOffset
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer18currentIndexOffset(
    QMetalCommandBuffer *self,
    quint32 value) {
  self->currentIndexOffset = value;
}

//  reads the data member QRhiCommandBuffer::IndexFormat
//      QMetalCommandBuffer::currentIndexFormat
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer::IndexFormat ritual_get_19QMetalCommandBuffer18currentIndexFormat(
    QMetalCommandBuffer *self) {
  return self->currentIndexFormat;
}

//  writes the data member QRhiCommandBuffer::IndexFormat
//      QMetalCommandBuffer::currentIndexFormat
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer18currentIndexFormat(
    QMetalCommandBuffer *self,
    QRhiCommandBuffer::IndexFormat value) {
  self->currentIndexFormat = value;
}

//  reads the data member int QMetalCommandBuffer::currentCullMode
extern "C" Q_DECL_EXPORT
int ritual_get_19QMetalCommandBuffer15currentCullMode(
    QMetalCommandBuffer *self) {
  return self->currentCullMode;
}

//  writes the data member int QMetalCommandBuffer::currentCullMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer15currentCullMode(
    QMetalCommandBuffer *self,
    int value) {
  self->currentCullMode = value;
}

//  reads the data member int QMetalCommandBuffer::currentTriangleFillMode
extern "C" Q_DECL_EXPORT
int ritual_get_19QMetalCommandBuffer23currentTriangleFillMode(
    QMetalCommandBuffer *self) {
  return self->currentTriangleFillMode;
}

//  writes the data member int QMetalCommandBuffer::currentTriangleFillMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer23currentTriangleFillMode(
    QMetalCommandBuffer *self,
    int value) {
  self->currentTriangleFillMode = value;
}

//  reads the data member int QMetalCommandBuffer::currentDepthClipMode
extern "C" Q_DECL_EXPORT
int ritual_get_19QMetalCommandBuffer20currentDepthClipMode(
    QMetalCommandBuffer *self) {
  return self->currentDepthClipMode;
}

//  writes the data member int QMetalCommandBuffer::currentDepthClipMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer20currentDepthClipMode(
    QMetalCommandBuffer *self,
    int value) {
  self->currentDepthClipMode = value;
}

//  reads the data member int QMetalCommandBuffer::currentFrontFaceWinding
extern "C" Q_DECL_EXPORT
int ritual_get_19QMetalCommandBuffer23currentFrontFaceWinding(
    QMetalCommandBuffer *self) {
  return self->currentFrontFaceWinding;
}

//  writes the data member int QMetalCommandBuffer::currentFrontFaceWinding
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer23currentFrontFaceWinding(
    QMetalCommandBuffer *self,
    int value) {
  self->currentFrontFaceWinding = value;
}

//  reads the data member bool QMetalCommandBuffer::hasCustomScissorSet
extern "C" Q_DECL_EXPORT
bool ritual_get_19QMetalCommandBuffer19hasCustomScissorSet(
    QMetalCommandBuffer *self) {
  return self->hasCustomScissorSet;
}

//  writes the data member bool QMetalCommandBuffer::hasCustomScissorSet
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer19hasCustomScissorSet(
    QMetalCommandBuffer *self,
    bool value) {
  self->hasCustomScissorSet = value;
}

//  reads the data member QRhiScissor QMetalCommandBuffer::currentScissor
extern "C" Q_DECL_EXPORT
QRhiScissor *ritual_get_19QMetalCommandBuffer14currentScissor(
    QMetalCommandBuffer *self) {
  return &self->currentScissor;
}

//  writes the data member QRhiScissor QMetalCommandBuffer::currentScissor
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer14currentScissor(
    QMetalCommandBuffer *self,
    const QRhiScissor *value) {
  self->currentScissor = *value;
}

//  reads the data member QRhiViewport QMetalCommandBuffer::currentViewport
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_get_19QMetalCommandBuffer15currentViewport(
    QMetalCommandBuffer *self) {
  return &self->currentViewport;
}

//  writes the data member QRhiViewport QMetalCommandBuffer::currentViewport
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer15currentViewport(
    QMetalCommandBuffer *self,
    const QRhiViewport *value) {
  self->currentViewport = *value;
}

//  reads the data member bool QMetalCommandBuffer::hasBlendConstantsSet
extern "C" Q_DECL_EXPORT
bool ritual_get_19QMetalCommandBuffer20hasBlendConstantsSet(
    QMetalCommandBuffer *self) {
  return self->hasBlendConstantsSet;
}

//  writes the data member bool QMetalCommandBuffer::hasBlendConstantsSet
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer20hasBlendConstantsSet(
    QMetalCommandBuffer *self,
    bool value) {
  self->hasBlendConstantsSet = value;
}

//  reads the data member QColor QMetalCommandBuffer::currentBlendConstants
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QMetalCommandBuffer21currentBlendConstants(
    QMetalCommandBuffer *self) {
  return &self->currentBlendConstants;
}

//  writes the data member QColor QMetalCommandBuffer::currentBlendConstants
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer21currentBlendConstants(
    QMetalCommandBuffer *self,
    const QColor *value) {
  self->currentBlendConstants = *value;
}

//  reads the data member bool QMetalCommandBuffer::hasStencilRefSet
extern "C" Q_DECL_EXPORT
bool ritual_get_19QMetalCommandBuffer16hasStencilRefSet(
    QMetalCommandBuffer *self) {
  return self->hasStencilRefSet;
}

//  writes the data member bool QMetalCommandBuffer::hasStencilRefSet
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer16hasStencilRefSet(
    QMetalCommandBuffer *self,
    bool value) {
  self->hasStencilRefSet = value;
}

//  reads the data member quint32 QMetalCommandBuffer::currentStencilRef
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QMetalCommandBuffer17currentStencilRef(
    QMetalCommandBuffer *self) {
  return self->currentStencilRef;
}

//  writes the data member quint32 QMetalCommandBuffer::currentStencilRef
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetalCommandBuffer17currentStencilRef(
    QMetalCommandBuffer *self,
    quint32 value) {
  self->currentStencilRef = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QMetalCommandBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetalCommandBuffer() {
  return new QMetaType(QMetaType::fromType<QMetalCommandBuffer>());
}

#endif  // QT_CONFIG(metal)
