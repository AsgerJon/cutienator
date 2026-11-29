//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapture_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qrendercapture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/qrendercapture.h>
#include <Qt3DRender/private/qrendercapture_p.h>
#include <QtCore/QPointer>
#include <QtCore/QMutexLocker>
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

//  Qt3DRender::QRenderCaptureReplyPrivate::QRenderCaptureReplyPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureReplyPrivate *ritual_ZN10Qt3DRender26QRenderCaptureReplyPrivateC1Ev() {
  return new Qt3DRender::QRenderCaptureReplyPrivate();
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
