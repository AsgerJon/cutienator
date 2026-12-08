//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qblitframebuffer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qblitframebuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/qblitframebuffer.h>
#include <Qt3DRender/private/qblitframebuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/framegraph/qblitframebuffer.cpp, line 162, as _ZN10Qt3DRender23QBlitFramebufferPrivateC1Ev
namespace Qt3DRender {
inline QBlitFramebufferPrivate::QBlitFramebufferPrivate()
    : QFrameGraphNodePrivate()
    , m_source(nullptr)
    , m_destination(nullptr)
    , m_sourceRect(QRect())
    , m_destinationRect(QRect())
    , m_sourceAttachmentPoint(Qt3DRender::QRenderTargetOutput::AttachmentPoint::Color0)
    , m_destinationAttachmentPoint(Qt3DRender::QRenderTargetOutput::AttachmentPoint::Color0)
    , m_interpolationMethod(QBlitFramebuffer::Linear)
{
}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  A Qt3DRender::QBlitFramebufferPrivate that Python can take functions over in. Every Qt3DRender::QBlitFramebufferPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QBlitFramebufferPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QBlitFramebufferPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QBlitFramebufferPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QBlitFramebufferPrivate : public Qt3DRender::QBlitFramebufferPrivate {
public:
  using Qt3DRender::QBlitFramebufferPrivate::QBlitFramebufferPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QBlitFramebufferPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QBlitFramebufferPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QBlitFramebufferPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QBlitFramebufferPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QBlitFramebufferPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QBlitFramebufferPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QBlitFramebufferPrivate::QBlitFramebufferPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlitFramebufferPrivate *ritual_ZN10Qt3DRender23QBlitFramebufferPrivateC1Ev() {
  return new CuteQt3DRender_QBlitFramebufferPrivate();
}

//  QBlitFramebuffer *Qt3DRender::QBlitFramebufferPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlitFramebuffer *ritual_ZN10Qt3DRender23QBlitFramebufferPrivate6q_funcEv(
    Qt3DRender::QBlitFramebufferPrivate *self) {
  return self->q_func();
}

//  const QBlitFramebuffer *Qt3DRender::QBlitFramebufferPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QBlitFramebuffer *ritual_ZNK10Qt3DRender23QBlitFramebufferPrivate6q_funcEv(
    const Qt3DRender::QBlitFramebufferPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DRender_QBlitFramebufferPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QBlitFramebufferPrivate(
    Qt3DRender::QBlitFramebufferPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QBlitFramebufferPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  reads the data member QRenderTarget *
//      Qt3DRender::QBlitFramebufferPrivate::m_source
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTarget *ritual_get_10Qt3DRender23QBlitFramebufferPrivate8m_source(
    Qt3DRender::QBlitFramebufferPrivate *self) {
  return self->m_source;
}

//  writes the data member QRenderTarget *
//      Qt3DRender::QBlitFramebufferPrivate::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QBlitFramebufferPrivate8m_source(
    Qt3DRender::QBlitFramebufferPrivate *self,
    Qt3DRender::QRenderTarget *value) {
  self->m_source = value;
}

//  reads the data member QRenderTarget *
//      Qt3DRender::QBlitFramebufferPrivate::m_destination
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTarget *ritual_get_10Qt3DRender23QBlitFramebufferPrivate13m_destination(
    Qt3DRender::QBlitFramebufferPrivate *self) {
  return self->m_destination;
}

//  writes the data member QRenderTarget *
//      Qt3DRender::QBlitFramebufferPrivate::m_destination
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QBlitFramebufferPrivate13m_destination(
    Qt3DRender::QBlitFramebufferPrivate *self,
    Qt3DRender::QRenderTarget *value) {
  self->m_destination = value;
}

//  reads the data member QRect
//      Qt3DRender::QBlitFramebufferPrivate::m_sourceRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_10Qt3DRender23QBlitFramebufferPrivate12m_sourceRect(
    Qt3DRender::QBlitFramebufferPrivate *self) {
  return &self->m_sourceRect;
}

//  writes the data member QRect
//      Qt3DRender::QBlitFramebufferPrivate::m_sourceRect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QBlitFramebufferPrivate12m_sourceRect(
    Qt3DRender::QBlitFramebufferPrivate *self,
    const QRect *value) {
  self->m_sourceRect = *value;
}

//  reads the data member QRect
//      Qt3DRender::QBlitFramebufferPrivate::m_destinationRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_10Qt3DRender23QBlitFramebufferPrivate17m_destinationRect(
    Qt3DRender::QBlitFramebufferPrivate *self) {
  return &self->m_destinationRect;
}

//  writes the data member QRect
//      Qt3DRender::QBlitFramebufferPrivate::m_destinationRect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QBlitFramebufferPrivate17m_destinationRect(
    Qt3DRender::QBlitFramebufferPrivate *self,
    const QRect *value) {
  self->m_destinationRect = *value;
}

//  reads the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::QBlitFramebufferPrivate::m_sourceAttachmentPoint
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutput::AttachmentPoint ritual_get_10Qt3DRender23QBlitFramebufferPrivate23m_sourceAttachmentPoint(
    Qt3DRender::QBlitFramebufferPrivate *self) {
  return self->m_sourceAttachmentPoint;
}

//  writes the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::QBlitFramebufferPrivate::m_sourceAttachmentPoint
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QBlitFramebufferPrivate23m_sourceAttachmentPoint(
    Qt3DRender::QBlitFramebufferPrivate *self,
    Qt3DRender::QRenderTargetOutput::AttachmentPoint value) {
  self->m_sourceAttachmentPoint = value;
}

//  reads the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::QBlitFramebufferPrivate::m_destinationAttachmentPoint
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutput::AttachmentPoint ritual_get_10Qt3DRender23QBlitFramebufferPrivate28m_destinationAttachmentPoint(
    Qt3DRender::QBlitFramebufferPrivate *self) {
  return self->m_destinationAttachmentPoint;
}

//  writes the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::QBlitFramebufferPrivate::m_destinationAttachmentPoint
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QBlitFramebufferPrivate28m_destinationAttachmentPoint(
    Qt3DRender::QBlitFramebufferPrivate *self,
    Qt3DRender::QRenderTargetOutput::AttachmentPoint value) {
  self->m_destinationAttachmentPoint = value;
}

//  reads the data member QBlitFramebuffer::InterpolationMethod
//      Qt3DRender::QBlitFramebufferPrivate::m_interpolationMethod
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlitFramebuffer::InterpolationMethod ritual_get_10Qt3DRender23QBlitFramebufferPrivate21m_interpolationMethod(
    Qt3DRender::QBlitFramebufferPrivate *self) {
  return self->m_interpolationMethod;
}

//  writes the data member QBlitFramebuffer::InterpolationMethod
//      Qt3DRender::QBlitFramebufferPrivate::m_interpolationMethod
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QBlitFramebufferPrivate21m_interpolationMethod(
    Qt3DRender::QBlitFramebufferPrivate *self,
    Qt3DRender::QBlitFramebuffer::InterpolationMethod value) {
  self->m_interpolationMethod = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QBlitFramebufferPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QBlitFramebufferPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QBlitFramebufferPrivate>());
}
