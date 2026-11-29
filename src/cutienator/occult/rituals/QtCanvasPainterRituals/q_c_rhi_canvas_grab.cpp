//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/6.12.0/QtGui/rhi/qrhi.h>

//  QCRhiCanvasGrab::QCRhiCanvasGrab()
extern "C" Q_DECL_EXPORT
QCRhiCanvasGrab *ritual_ZN15QCRhiCanvasGrabC1Ev() {
  return new QCRhiCanvasGrab();
}

//  reads the data member QRhiReadbackResult QCRhiCanvasGrab::readbackResult
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_get_15QCRhiCanvasGrab14readbackResult(
    QCRhiCanvasGrab *self) {
  return &self->readbackResult;
}

//  writes the data member QRhiReadbackResult QCRhiCanvasGrab::readbackResult
extern "C" Q_DECL_EXPORT
void ritual_set_15QCRhiCanvasGrab14readbackResult(
    QCRhiCanvasGrab *self,
    const QRhiReadbackResult *value) {
  self->readbackResult = *value;
}

//  reads the data member bool QCRhiCanvasGrab::hasContext
extern "C" Q_DECL_EXPORT
bool ritual_get_15QCRhiCanvasGrab10hasContext(QCRhiCanvasGrab *self) {
  return self->hasContext;
}

//  writes the data member bool QCRhiCanvasGrab::hasContext
extern "C" Q_DECL_EXPORT
void ritual_set_15QCRhiCanvasGrab10hasContext(
    QCRhiCanvasGrab *self,
    bool value) {
  self->hasContext = value;
}
