//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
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
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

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

//  from src/gui/rhi/qrhigles2.cpp, line 7206, as _ZN19QGles2CommandBuffer7destroyEv
inline void QGles2CommandBuffer::destroy()
{
    // nothing to do here
}
//  -----------------------------------------------------------------------

//  A QGles2CommandBuffer that Python can take functions over in. Every QGles2CommandBuffer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGles2CommandBufferCall0)(const void *, int *);
typedef int (*CuteQGles2CommandBufferCall1)(const void *, int *);
class CuteQGles2CommandBuffer : public QGles2CommandBuffer {
public:
  using QGles2CommandBuffer::QGles2CommandBuffer;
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

  //  void QGles2CommandBuffer::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQGles2CommandBufferCall0 call = reinterpret_cast<CuteQGles2CommandBufferCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QGles2CommandBuffer::destroy();
  }

  //  QRhiResource::Type QRhiCommandBuffer::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQGles2CommandBufferCall1 call = reinterpret_cast<CuteQGles2CommandBufferCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiCommandBuffer::resourceType();
  }
};

//  QGles2CommandBuffer::QGles2CommandBuffer(QRhiImplementation *rhi)
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer *ritual_ZN19QGles2CommandBufferC1EP18QRhiImplementation(
    QRhiImplementation *rhi) {
  return new CuteQGles2CommandBuffer(rhi);
}

//  QGles2CommandBuffer::~QGles2CommandBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBufferD1Ev(QGles2CommandBuffer *self) {
  delete self;
}

//  void QGles2CommandBuffer::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer7destroyEv(QGles2CommandBuffer *self) {
  self->destroy();
}

//  const void *QGles2CommandBuffer::retainData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
const void *ritual_ZN19QGles2CommandBuffer10retainDataERK10QByteArray(
    QGles2CommandBuffer *self,
    const QByteArray *data) {
  return self->retainData(*data);
}

//  const uchar *QGles2CommandBuffer::retainBufferData(const QRhiBufferData
//      &data)
extern "C" Q_DECL_EXPORT
const uchar *ritual_ZN19QGles2CommandBuffer16retainBufferDataERK14QRhiBufferData(
    QGles2CommandBuffer *self,
    const QRhiBufferData *data) {
  return self->retainBufferData(*data);
}

//  const void *QGles2CommandBuffer::retainImage(const QImage &image)
extern "C" Q_DECL_EXPORT
const void *ritual_ZN19QGles2CommandBuffer11retainImageERK6QImage(
    QGles2CommandBuffer *self,
    const QImage *image) {
  return self->retainImage(*image);
}

//  void QGles2CommandBuffer::resetCommands()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer13resetCommandsEv(
    QGles2CommandBuffer *self) {
  self->resetCommands();
}

//  void QGles2CommandBuffer::resetState()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer10resetStateEv(
    QGles2CommandBuffer *self) {
  self->resetState();
}

//  void QGles2CommandBuffer::resetCachedState()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer16resetCachedStateEv(
    QGles2CommandBuffer *self) {
  self->resetCachedState();
}

//  a Python function taken by a CuteQGles2CommandBuffer, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGles2CommandBuffer(
    QGles2CommandBuffer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGles2CommandBuffer *>(self)->take(key, call);
}

//  void QGles2CommandBuffer::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QGles2CommandBuffer7destroyEv(
    QGles2CommandBuffer *self) {
  self->QGles2CommandBuffer::destroy();
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  reads the data member int QGles2CommandBuffer::currentPassResTrackerIndex
extern "C" Q_DECL_EXPORT
int ritual_get_19QGles2CommandBuffer26currentPassResTrackerIndex(
    QGles2CommandBuffer *self) {
  return self->currentPassResTrackerIndex;
}

//  writes the data member int
//      QGles2CommandBuffer::currentPassResTrackerIndex
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer26currentPassResTrackerIndex(
    QGles2CommandBuffer *self,
    int value) {
  self->currentPassResTrackerIndex = value;
}

//  reads the data member PassType QGles2CommandBuffer::recordingPass
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::PassType ritual_get_19QGles2CommandBuffer13recordingPass(
    QGles2CommandBuffer *self) {
  return self->recordingPass;
}

//  writes the data member PassType QGles2CommandBuffer::recordingPass
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer13recordingPass(
    QGles2CommandBuffer *self,
    QGles2CommandBuffer::PassType value) {
  self->recordingPass = value;
}

//  reads the data member bool QGles2CommandBuffer::passNeedsResourceTracking
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer25passNeedsResourceTracking(
    QGles2CommandBuffer *self) {
  return self->passNeedsResourceTracking;
}

//  writes the data member bool
//      QGles2CommandBuffer::passNeedsResourceTracking
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer25passNeedsResourceTracking(
    QGles2CommandBuffer *self,
    bool value) {
  self->passNeedsResourceTracking = value;
}

//  reads the data member double QGles2CommandBuffer::lastGpuTime
extern "C" Q_DECL_EXPORT
double ritual_get_19QGles2CommandBuffer11lastGpuTime(
    QGles2CommandBuffer *self) {
  return self->lastGpuTime;
}

//  writes the data member double QGles2CommandBuffer::lastGpuTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer11lastGpuTime(
    QGles2CommandBuffer *self,
    double value) {
  self->lastGpuTime = value;
}

//  reads the data member QRhiRenderTarget *
//      QGles2CommandBuffer::currentTarget
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_get_19QGles2CommandBuffer13currentTarget(
    QGles2CommandBuffer *self) {
  return self->currentTarget;
}

//  writes the data member QRhiRenderTarget *
//      QGles2CommandBuffer::currentTarget
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer13currentTarget(
    QGles2CommandBuffer *self,
    QRhiRenderTarget *value) {
  self->currentTarget = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QGles2CommandBuffer::currentGraphicsPipeline
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_19QGles2CommandBuffer23currentGraphicsPipeline(
    QGles2CommandBuffer *self) {
  return self->currentGraphicsPipeline;
}

//  writes the data member QRhiGraphicsPipeline *
//      QGles2CommandBuffer::currentGraphicsPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer23currentGraphicsPipeline(
    QGles2CommandBuffer *self,
    QRhiGraphicsPipeline *value) {
  self->currentGraphicsPipeline = value;
}

//  reads the data member QRhiComputePipeline *
//      QGles2CommandBuffer::currentComputePipeline
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_get_19QGles2CommandBuffer22currentComputePipeline(
    QGles2CommandBuffer *self) {
  return self->currentComputePipeline;
}

//  writes the data member QRhiComputePipeline *
//      QGles2CommandBuffer::currentComputePipeline
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer22currentComputePipeline(
    QGles2CommandBuffer *self,
    QRhiComputePipeline *value) {
  self->currentComputePipeline = value;
}

//  reads the data member uint QGles2CommandBuffer::currentPipelineGeneration
extern "C" Q_DECL_EXPORT
uint ritual_get_19QGles2CommandBuffer25currentPipelineGeneration(
    QGles2CommandBuffer *self) {
  return self->currentPipelineGeneration;
}

//  writes the data member uint
//      QGles2CommandBuffer::currentPipelineGeneration
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer25currentPipelineGeneration(
    QGles2CommandBuffer *self,
    uint value) {
  self->currentPipelineGeneration = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QGles2CommandBuffer::currentGraphicsSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_19QGles2CommandBuffer18currentGraphicsSrb(
    QGles2CommandBuffer *self) {
  return self->currentGraphicsSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QGles2CommandBuffer::currentGraphicsSrb
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer18currentGraphicsSrb(
    QGles2CommandBuffer *self,
    QRhiShaderResourceBindings *value) {
  self->currentGraphicsSrb = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QGles2CommandBuffer::currentComputeSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_19QGles2CommandBuffer17currentComputeSrb(
    QGles2CommandBuffer *self) {
  return self->currentComputeSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QGles2CommandBuffer::currentComputeSrb
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17currentComputeSrb(
    QGles2CommandBuffer *self,
    QRhiShaderResourceBindings *value) {
  self->currentComputeSrb = value;
}

//  reads the data member uint QGles2CommandBuffer::currentSrbGeneration
extern "C" Q_DECL_EXPORT
uint ritual_get_19QGles2CommandBuffer20currentSrbGeneration(
    QGles2CommandBuffer *self) {
  return self->currentSrbGeneration;
}

//  writes the data member uint QGles2CommandBuffer::currentSrbGeneration
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer20currentSrbGeneration(
    QGles2CommandBuffer *self,
    uint value) {
  self->currentSrbGeneration = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2CommandBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2CommandBuffer() {
  return new QMetaType(QMetaType::fromType<QGles2CommandBuffer>());
}

#endif  // QT_CONFIG(opengl)
