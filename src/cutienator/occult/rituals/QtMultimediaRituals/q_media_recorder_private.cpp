//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmediarecorder_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/qmediarecorder.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmediarecorder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QMediaRecorder *QMediaRecorderPrivate::q_func()
extern "C" Q_DECL_EXPORT
QMediaRecorder *ritual_ZN21QMediaRecorderPrivate6q_funcEv(
    QMediaRecorderPrivate *self) {
  return self->q_func();
}

//  const QMediaRecorder *QMediaRecorderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QMediaRecorder *ritual_ZNK21QMediaRecorderPrivate6q_funcEv(
    const QMediaRecorderPrivate *self) {
  return self->q_func();
}

//  QMediaRecorderPrivate::QMediaRecorderPrivate()
extern "C" Q_DECL_EXPORT
QMediaRecorderPrivate *ritual_ZN21QMediaRecorderPrivateC1Ev() {
  return new QMediaRecorderPrivate();
}

//  QString QMediaRecorderPrivate::msgFailedStartRecording()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QMediaRecorderPrivate23msgFailedStartRecordingEv() {
  return new QString(QMediaRecorderPrivate::msgFailedStartRecording());
}

//  QMediaRecorderPrivate::~QMediaRecorderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMediaRecorderPrivateD1Ev(QMediaRecorderPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtMultimedia/private/qplatformmediarecorder_p.h>

//  QMediaRecorderPrivate::QMediaRecorderPrivate(const QMediaRecorderPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QMediaRecorderPrivate *ritual_ZN21QMediaRecorderPrivateC1ERKS_(
    const QMediaRecorderPrivate *other) {
  return new QMediaRecorderPrivate(*other);
}

//  reads the data member QMediaCaptureSession *
//      QMediaRecorderPrivate::captureSession
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_get_21QMediaRecorderPrivate14captureSession(
    QMediaRecorderPrivate *self) {
  return self->captureSession;
}

//  writes the data member QMediaCaptureSession *
//      QMediaRecorderPrivate::captureSession
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaRecorderPrivate14captureSession(
    QMediaRecorderPrivate *self,
    QMediaCaptureSession *value) {
  self->captureSession = value;
}

//  reads the data member QPlatformMediaRecorder *
//      QMediaRecorderPrivate::control
extern "C" Q_DECL_EXPORT
QPlatformMediaRecorder *ritual_get_21QMediaRecorderPrivate7control(
    QMediaRecorderPrivate *self) {
  return self->control;
}

//  writes the data member QPlatformMediaRecorder *
//      QMediaRecorderPrivate::control
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaRecorderPrivate7control(
    QMediaRecorderPrivate *self,
    QPlatformMediaRecorder *value) {
  self->control = value;
}

//  reads the data member QString QMediaRecorderPrivate::initErrorMessage
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QMediaRecorderPrivate16initErrorMessage(
    QMediaRecorderPrivate *self) {
  return new QString(self->initErrorMessage);
}

//  writes the data member QString QMediaRecorderPrivate::initErrorMessage
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaRecorderPrivate16initErrorMessage(
    QMediaRecorderPrivate *self,
    const QString *value) {
  self->initErrorMessage = *value;
}

//  reads the data member bool QMediaRecorderPrivate::autoStop
extern "C" Q_DECL_EXPORT
bool ritual_get_21QMediaRecorderPrivate8autoStop(
    QMediaRecorderPrivate *self) {
  return self->autoStop;
}

//  writes the data member bool QMediaRecorderPrivate::autoStop
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaRecorderPrivate8autoStop(
    QMediaRecorderPrivate *self,
    bool value) {
  self->autoStop = value;
}

//  reads the data member bool QMediaRecorderPrivate::settingsChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_21QMediaRecorderPrivate15settingsChanged(
    QMediaRecorderPrivate *self) {
  return self->settingsChanged;
}

//  writes the data member bool QMediaRecorderPrivate::settingsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaRecorderPrivate15settingsChanged(
    QMediaRecorderPrivate *self,
    bool value) {
  self->settingsChanged = value;
}

//  reads the data member QMediaEncoderSettings
//      QMediaRecorderPrivate::encoderSettings
extern "C" Q_DECL_EXPORT
QMediaEncoderSettings *ritual_get_21QMediaRecorderPrivate15encoderSettings(
    QMediaRecorderPrivate *self) {
  return &self->encoderSettings;
}

//  writes the data member QMediaEncoderSettings
//      QMediaRecorderPrivate::encoderSettings
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaRecorderPrivate15encoderSettings(
    QMediaRecorderPrivate *self,
    const QMediaEncoderSettings *value) {
  self->encoderSettings = *value;
}

//  reads the data member QMediaRecorder * QMediaRecorderPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QMediaRecorder *ritual_get_21QMediaRecorderPrivate5q_ptr(
    QMediaRecorderPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QMediaRecorder * QMediaRecorderPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_21QMediaRecorderPrivate5q_ptr(
    QMediaRecorderPrivate *self,
    QMediaRecorder *value) {
  self->q_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMediaRecorderPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMediaRecorderPrivate() {
  return new QMetaType(QMetaType::fromType<QMediaRecorderPrivate>());
}
