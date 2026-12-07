//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qcamera_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/qcamera.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qcamera_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qcameradevice.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qcamera_p.h>
#include <QtMultimedia/qcameradevice.h>
#include <QtMultimedia/private/qplatformcamera_p.h>
#include <QtMultimedia/private/qplatformimagecapture_p.h>
#include <QtMultimedia/private/qplatformmediaintegration_p.h>
#include <QtMultimedia/private/qplatformmediacapture_p.h>
#include <QtMultimedia/qmediadevices.h>
#include <QtMultimedia/qmediacapturesession.h>
#include <QtCore/QDebug>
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

//  from ../qtmultimedia/src/multimedia/camera/qcamera.cpp, line 90, as _ZN14QCameraPrivate4initERK13QCameraDevice
inline void QCameraPrivate::init(const QCameraDevice &device)
{
    Q_Q(QCamera);

    auto maybeControl = QPlatformMediaIntegration::instance()->createCamera(q);
    if (!maybeControl) {
        qWarning() << "Failed to initialize QCamera" << maybeControl.error();
        return;
    }
    control = maybeControl.value();
    cameraDevice = !device.isNull() ? device : QMediaDevices::defaultVideoInput();
    if (cameraDevice.isNull())
        control->updateError(QCamera::CameraError, QStringLiteral("No camera detected"));
    control->setCamera(cameraDevice);
    q->connect(control, &QPlatformVideoSource::activeChanged, q, &QCamera::activeChanged);
    q->connect(control, &QPlatformCamera::errorChanged, q, &QCamera::errorChanged);
    q->connect(control, &QPlatformCamera::errorOccurred, q, &QCamera::errorOccurred);
}
//  -----------------------------------------------------------------------

//  A QCameraPrivate that Python can take functions over in. Every QCameraPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQCameraPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQCameraPrivate : public QCameraPrivate {
public:
  using QCameraPrivate::QCameraPrivate;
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
      CuteQCameraPrivateCall0 cuteCall = reinterpret_cast<CuteQCameraPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCamera *QCameraPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCamera *ritual_ZN14QCameraPrivate6q_funcEv(QCameraPrivate *self) {
  return self->q_func();
}

//  const QCamera *QCameraPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCamera *ritual_ZNK14QCameraPrivate6q_funcEv(
    const QCameraPrivate *self) {
  return self->q_func();
}

//  void QCameraPrivate::init(const QCameraDevice &device)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QCameraPrivate4initERK13QCameraDevice(
    QCameraPrivate *self,
    const QCameraDevice *device) {
  self->init(*device);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCameraPrivate::QCameraPrivate()
extern "C" Q_DECL_EXPORT
QCameraPrivate *ritual_ZN14QCameraPrivateC1Ev() {
  return new CuteQCameraPrivate();
}

//  reads the data member QMediaCaptureSession *
//      QCameraPrivate::captureSession
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_get_14QCameraPrivate14captureSession(
    QCameraPrivate *self) {
  return self->captureSession;
}

//  writes the data member QMediaCaptureSession *
//      QCameraPrivate::captureSession
extern "C" Q_DECL_EXPORT
void ritual_set_14QCameraPrivate14captureSession(
    QCameraPrivate *self,
    QMediaCaptureSession *value) {
  self->captureSession = value;
}

//  reads the data member QPlatformCamera * QCameraPrivate::control
extern "C" Q_DECL_EXPORT
QPlatformCamera *ritual_get_14QCameraPrivate7control(QCameraPrivate *self) {
  return self->control;
}

//  writes the data member QPlatformCamera * QCameraPrivate::control
extern "C" Q_DECL_EXPORT
void ritual_set_14QCameraPrivate7control(
    QCameraPrivate *self,
    QPlatformCamera *value) {
  self->control = value;
}

//  reads the data member QCameraDevice QCameraPrivate::cameraDevice
extern "C" Q_DECL_EXPORT
QCameraDevice *ritual_get_14QCameraPrivate12cameraDevice(
    QCameraPrivate *self) {
  return &self->cameraDevice;
}

//  writes the data member QCameraDevice QCameraPrivate::cameraDevice
extern "C" Q_DECL_EXPORT
void ritual_set_14QCameraPrivate12cameraDevice(
    QCameraPrivate *self,
    const QCameraDevice *value) {
  self->cameraDevice = *value;
}

//  reads the data member QCameraFormat QCameraPrivate::cameraFormat
extern "C" Q_DECL_EXPORT
QCameraFormat *ritual_get_14QCameraPrivate12cameraFormat(
    QCameraPrivate *self) {
  return &self->cameraFormat;
}

//  writes the data member QCameraFormat QCameraPrivate::cameraFormat
extern "C" Q_DECL_EXPORT
void ritual_set_14QCameraPrivate12cameraFormat(
    QCameraPrivate *self,
    const QCameraFormat *value) {
  self->cameraFormat = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQCameraPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCameraPrivate(
    QCameraPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCameraPrivate *>(self)->take(key, call);
}

//  the QMetaType of QCameraPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCameraPrivate() {
  return new QMetaType(QMetaType::fromType<QCameraPrivate>());
}
