//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qgstreamervideosource_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(gstreamer_qt_api)
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(gstreamer_qt_api)
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/spi/qgstreamervideosource.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qgstreamervideosource_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QGStreamerVideoSourcePrivate that Python can take functions over in. Every QGStreamerVideoSourcePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGStreamerVideoSourcePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGStreamerVideoSourcePrivate : public QGStreamerVideoSourcePrivate {
public:
  using QGStreamerVideoSourcePrivate::QGStreamerVideoSourcePrivate;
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
      CuteQGStreamerVideoSourcePrivateCall0 cuteCall = reinterpret_cast<CuteQGStreamerVideoSourcePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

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
  return new CuteQGStreamerVideoSourcePrivate();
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(gstreamer_qt_api)

//  a Python function taken by a CuteQGStreamerVideoSourcePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGStreamerVideoSourcePrivate(
    QGStreamerVideoSourcePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGStreamerVideoSourcePrivate *>(self)->take(key, call);
}

//  the QMetaType of QGStreamerVideoSourcePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGStreamerVideoSourcePrivate() {
  return new QMetaType(QMetaType::fromType<QGStreamerVideoSourcePrivate>());
}

#endif  // QT_CONFIG(gstreamer_qt_api)
