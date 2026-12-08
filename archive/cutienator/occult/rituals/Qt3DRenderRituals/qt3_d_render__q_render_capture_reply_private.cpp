//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapture_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrendercapture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/qrendercapture.h>
#include <Qt3DRender/private/qrendercapture_p.h>
#include <QtCore/QPointer>
#include <QtCore/QMutexLocker>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/framegraph/qrendercapture.cpp, line 117, as _ZN10Qt3DRender26QRenderCaptureReplyPrivateC1Ev
namespace Qt3DRender {
inline QRenderCaptureReplyPrivate::QRenderCaptureReplyPrivate()
    : QObjectPrivate()
    , m_captureId(0)
    , m_complete(false)
{

}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  A Qt3DRender::QRenderCaptureReplyPrivate that Python can take functions over in. Every Qt3DRender::QRenderCaptureReplyPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QRenderCaptureReplyPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QRenderCaptureReplyPrivate : public Qt3DRender::QRenderCaptureReplyPrivate {
public:
  using Qt3DRender::QRenderCaptureReplyPrivate::QRenderCaptureReplyPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderCaptureReplyPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderCaptureReplyPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QRenderCaptureReplyPrivate::QRenderCaptureReplyPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureReplyPrivate *ritual_ZN10Qt3DRender26QRenderCaptureReplyPrivateC1Ev() {
  return new CuteQt3DRender_QRenderCaptureReplyPrivate();
}

//  QRenderCaptureReply *Qt3DRender::QRenderCaptureReplyPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureReply *ritual_ZN10Qt3DRender26QRenderCaptureReplyPrivate6q_funcEv(
    Qt3DRender::QRenderCaptureReplyPrivate *self) {
  return self->q_func();
}

//  const QRenderCaptureReply
//      *Qt3DRender::QRenderCaptureReplyPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderCaptureReply *ritual_ZNK10Qt3DRender26QRenderCaptureReplyPrivate6q_funcEv(
    const Qt3DRender::QRenderCaptureReplyPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qimage.h>

//  reads the data member QImage
//      Qt3DRender::QRenderCaptureReplyPrivate::m_image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_10Qt3DRender26QRenderCaptureReplyPrivate7m_image(
    Qt3DRender::QRenderCaptureReplyPrivate *self) {
  return &self->m_image;
}

//  writes the data member QImage
//      Qt3DRender::QRenderCaptureReplyPrivate::m_image
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCaptureReplyPrivate7m_image(
    Qt3DRender::QRenderCaptureReplyPrivate *self,
    const QImage *value) {
  self->m_image = *value;
}

//  reads the data member int
//      Qt3DRender::QRenderCaptureReplyPrivate::m_captureId
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCaptureReplyPrivate11m_captureId(
    Qt3DRender::QRenderCaptureReplyPrivate *self) {
  return self->m_captureId;
}

//  writes the data member int
//      Qt3DRender::QRenderCaptureReplyPrivate::m_captureId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCaptureReplyPrivate11m_captureId(
    Qt3DRender::QRenderCaptureReplyPrivate *self,
    int value) {
  self->m_captureId = value;
}

//  reads the data member bool
//      Qt3DRender::QRenderCaptureReplyPrivate::m_complete
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender26QRenderCaptureReplyPrivate10m_complete(
    Qt3DRender::QRenderCaptureReplyPrivate *self) {
  return self->m_complete;
}

//  writes the data member bool
//      Qt3DRender::QRenderCaptureReplyPrivate::m_complete
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCaptureReplyPrivate10m_complete(
    Qt3DRender::QRenderCaptureReplyPrivate *self,
    bool value) {
  self->m_complete = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQt3DRender_QRenderCaptureReplyPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QRenderCaptureReplyPrivate(
    Qt3DRender::QRenderCaptureReplyPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QRenderCaptureReplyPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DRender::QRenderCaptureReplyPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderCaptureReplyPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderCaptureReplyPrivate>());
}
