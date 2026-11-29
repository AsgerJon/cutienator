//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qwindowcapture_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qwindowcapture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowCapturePrivate *QWindowCapturePrivate::get(QWindowCapture
//      &capture)
extern "C" Q_DECL_EXPORT
QWindowCapturePrivate *ritual_ZN21QWindowCapturePrivate3getER14QWindowCapture(
    QWindowCapture *capture) {
  return QWindowCapturePrivate::get(*capture);
}

//  void QWindowCapturePrivate::setIgnoreCursor(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWindowCapturePrivate15setIgnoreCursorEb(
    QWindowCapturePrivate *self,
    bool a0) {
  self->setIgnoreCursor(a0);
}

//  void QWindowCapturePrivate::setIgnoreDropShadow(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWindowCapturePrivate19setIgnoreDropShadowEb(
    QWindowCapturePrivate *self,
    bool a0) {
  self->setIgnoreDropShadow(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowCapturePrivate::QWindowCapturePrivate()
extern "C" Q_DECL_EXPORT
QWindowCapturePrivate *ritual_ZN21QWindowCapturePrivateC1Ev() {
  return new QWindowCapturePrivate();
}

//  reads the data member QMediaCaptureSession *
//      QWindowCapturePrivate::captureSession
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_get_21QWindowCapturePrivate14captureSession(
    QWindowCapturePrivate *self) {
  return self->captureSession;
}

//  writes the data member QMediaCaptureSession *
//      QWindowCapturePrivate::captureSession
extern "C" Q_DECL_EXPORT
void ritual_set_21QWindowCapturePrivate14captureSession(
    QWindowCapturePrivate *self,
    QMediaCaptureSession *value) {
  self->captureSession = value;
}
