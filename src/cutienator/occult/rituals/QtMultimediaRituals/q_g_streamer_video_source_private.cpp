//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qgstreamervideosource_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(gstreamer_qt_api)
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(gstreamer_qt_api)
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/spi/qgstreamervideosource.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qgstreamervideosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGStreamerVideoSource *QGStreamerVideoSourcePrivate::q_func()
extern "C" Q_DECL_EXPORT
QGStreamerVideoSource *ritual_ZN28QGStreamerVideoSourcePrivate6q_funcEv(
    QGStreamerVideoSourcePrivate *self) {
  return self->q_func();
}

//  const QGStreamerVideoSource *QGStreamerVideoSourcePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGStreamerVideoSource *ritual_ZNK28QGStreamerVideoSourcePrivate6q_funcEv(
    const QGStreamerVideoSourcePrivate *self) {
  return self->q_func();
}

//  QGStreamerVideoSourcePrivate
//      *QGStreamerVideoSourcePrivate::get(QGStreamerVideoSource *source)
extern "C" Q_DECL_EXPORT
QGStreamerVideoSourcePrivate *ritual_ZN28QGStreamerVideoSourcePrivate3getEP21QGStreamerVideoSource(
    QGStreamerVideoSource *source) {
  return QGStreamerVideoSourcePrivate::get(source);
}

//  void
//      QGStreamerVideoSourcePrivate::createPlatformCamera(QGStreamerVideoSou
//      rce *source, GstElementOrDescription elementOrDesc, bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QGStreamerVideoSourcePrivate20createPlatformCameraEP21QGStreamerVideoSourceSt7variantIJ7QStringP11_GstElementEEb(
    QGStreamerVideoSourcePrivate *self,
    QGStreamerVideoSource *source,
    const GstElementOrDescription *elementOrDesc,
    bool active) {
  self->createPlatformCamera(source, *elementOrDesc, active);
}

#endif  // QT_CONFIG(gstreamer_qt_api)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(gstreamer_qt_api)
#include <QtCore/qstring.h>

//  QGStreamerVideoSourcePrivate::QGStreamerVideoSourcePrivate()
extern "C" Q_DECL_EXPORT
QGStreamerVideoSourcePrivate *ritual_ZN28QGStreamerVideoSourcePrivateC1Ev() {
  return new QGStreamerVideoSourcePrivate();
}

//  reads the data member QString
//      QGStreamerVideoSourcePrivate::gstBinDescription
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QGStreamerVideoSourcePrivate17gstBinDescription(
    QGStreamerVideoSourcePrivate *self) {
  return new QString(self->gstBinDescription);
}

//  writes the data member QString
//      QGStreamerVideoSourcePrivate::gstBinDescription
extern "C" Q_DECL_EXPORT
void ritual_set_28QGStreamerVideoSourcePrivate17gstBinDescription(
    QGStreamerVideoSourcePrivate *self,
    const QString *value) {
  self->gstBinDescription = *value;
}

//  reads the data member QPlatformCamera *
//      QGStreamerVideoSourcePrivate::platformCamera
extern "C" Q_DECL_EXPORT
QPlatformCamera *ritual_get_28QGStreamerVideoSourcePrivate14platformCamera(
    QGStreamerVideoSourcePrivate *self) {
  return self->platformCamera;
}

//  writes the data member QPlatformCamera *
//      QGStreamerVideoSourcePrivate::platformCamera
extern "C" Q_DECL_EXPORT
void ritual_set_28QGStreamerVideoSourcePrivate14platformCamera(
    QGStreamerVideoSourcePrivate *self,
    QPlatformCamera *value) {
  self->platformCamera = value;
}

//  reads the data member QMediaCaptureSession *
//      QGStreamerVideoSourcePrivate::captureSession
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_get_28QGStreamerVideoSourcePrivate14captureSession(
    QGStreamerVideoSourcePrivate *self) {
  return self->captureSession;
}

//  writes the data member QMediaCaptureSession *
//      QGStreamerVideoSourcePrivate::captureSession
extern "C" Q_DECL_EXPORT
void ritual_set_28QGStreamerVideoSourcePrivate14captureSession(
    QGStreamerVideoSourcePrivate *self,
    QMediaCaptureSession *value) {
  self->captureSession = value;
}

#endif  // QT_CONFIG(gstreamer_qt_api)
