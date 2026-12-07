//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmediacapturesession_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/qmediacapturesession.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmediacapturesession_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qmediacapturesession.h>
#include <QtMultimedia/private/qmediacapturesession_p.h>
#include <QtMultimedia/qaudiobufferinput.h>
#include <QtMultimedia/qaudiodevice.h>
#include <QtMultimedia/qaudioinput.h>
#include <QtMultimedia/qaudiooutput.h>
#include <QtMultimedia/qcamera.h>
#include <QtMultimedia/qimagecapture.h>
#include <QtMultimedia/qmediarecorder.h>
#include <QtMultimedia/qscreencapture.h>
#include <QtMultimedia/qvideoframeinput.h>
#include <QtMultimedia/qvideosink.h>
#include <QtMultimedia/qwindowcapture.h>
#include <QtMultimedia/private/qplatformmediaintegration_p.h>
#include <QtMultimedia/private/qplatformmediacapture_p.h>
#include <cstring>
#if QT_CONFIG(gstreamer_qt_api)
#  include <QtMultimedia/spi/qgstreamervideosource.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/recording/qmediacapturesession.cpp, line 27, as _ZN27QMediaCaptureSessionPrivate12setVideoSinkEP10QVideoSink
inline void QMediaCaptureSessionPrivate::setVideoSink(QVideoSink *sink)
{
    Q_Q(QMediaCaptureSession);

    if (sink == videoSink)
        return;
    if (videoSink)
        videoSink->setSource(nullptr);
    videoSink = sink;
    if (sink)
        sink->setSource(q);
    if (captureSession)
        captureSession->setVideoPreview(sink);
    emit q->videoOutputChanged();
}
//  -----------------------------------------------------------------------

//  A QMediaCaptureSessionPrivate that Python can take functions over in. Every QMediaCaptureSessionPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQMediaCaptureSessionPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQMediaCaptureSessionPrivate : public QMediaCaptureSessionPrivate {
public:
  using QMediaCaptureSessionPrivate::QMediaCaptureSessionPrivate;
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
      CuteQMediaCaptureSessionPrivateCall0 cuteCall = reinterpret_cast<CuteQMediaCaptureSessionPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QMediaCaptureSessionPrivate
//      *QMediaCaptureSessionPrivate::get(QMediaCaptureSession *session)
extern "C" Q_DECL_EXPORT
QMediaCaptureSessionPrivate *ritual_ZN27QMediaCaptureSessionPrivate3getEP20QMediaCaptureSession(
    QMediaCaptureSession *session) {
  return QMediaCaptureSessionPrivate::get(session);
}

//  QMediaCaptureSession *QMediaCaptureSessionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_ZN27QMediaCaptureSessionPrivate6q_funcEv(
    QMediaCaptureSessionPrivate *self) {
  return self->q_func();
}

//  const QMediaCaptureSession *QMediaCaptureSessionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QMediaCaptureSession *ritual_ZNK27QMediaCaptureSessionPrivate6q_funcEv(
    const QMediaCaptureSessionPrivate *self) {
  return self->q_func();
}

//  void QMediaCaptureSessionPrivate::setVideoSink(QVideoSink *sink)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QMediaCaptureSessionPrivate12setVideoSinkEP10QVideoSink(
    QMediaCaptureSessionPrivate *self,
    QVideoSink *sink) {
  self->setVideoSink(sink);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMediaCaptureSessionPrivate::QMediaCaptureSessionPrivate()
extern "C" Q_DECL_EXPORT
QMediaCaptureSessionPrivate *ritual_ZN27QMediaCaptureSessionPrivateC1Ev() {
  return new CuteQMediaCaptureSessionPrivate();
}

//  reads the data member QAudioInput *
//      QMediaCaptureSessionPrivate::audioInput
extern "C" Q_DECL_EXPORT
QAudioInput *ritual_get_27QMediaCaptureSessionPrivate10audioInput(
    QMediaCaptureSessionPrivate *self) {
  return self->audioInput;
}

//  writes the data member QAudioInput *
//      QMediaCaptureSessionPrivate::audioInput
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate10audioInput(
    QMediaCaptureSessionPrivate *self,
    QAudioInput *value) {
  self->audioInput = value;
}

//  reads the data member QAudioOutput *
//      QMediaCaptureSessionPrivate::audioOutput
extern "C" Q_DECL_EXPORT
QAudioOutput *ritual_get_27QMediaCaptureSessionPrivate11audioOutput(
    QMediaCaptureSessionPrivate *self) {
  return self->audioOutput;
}

//  writes the data member QAudioOutput *
//      QMediaCaptureSessionPrivate::audioOutput
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate11audioOutput(
    QMediaCaptureSessionPrivate *self,
    QAudioOutput *value) {
  self->audioOutput = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

//  reads the data member QPointer<QAudioBufferInput>
//      QMediaCaptureSessionPrivate::audioBufferInput
extern "C" Q_DECL_EXPORT
QAudioBufferInput *ritual_get_27QMediaCaptureSessionPrivate16audioBufferInput(
    QMediaCaptureSessionPrivate *self) {
  return (self->audioBufferInput).data();
}

//  writes the data member QPointer<QAudioBufferInput>
//      QMediaCaptureSessionPrivate::audioBufferInput
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate16audioBufferInput(
    QMediaCaptureSessionPrivate *self,
    QAudioBufferInput *value) {
  self->audioBufferInput = QPointer<QAudioBufferInput>(value);
}

//  reads the data member QPointer<QCamera>
//      QMediaCaptureSessionPrivate::camera
extern "C" Q_DECL_EXPORT
QCamera *ritual_get_27QMediaCaptureSessionPrivate6camera(
    QMediaCaptureSessionPrivate *self) {
  return (self->camera).data();
}

//  writes the data member QPointer<QCamera>
//      QMediaCaptureSessionPrivate::camera
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate6camera(
    QMediaCaptureSessionPrivate *self,
    QCamera *value) {
  self->camera = QPointer<QCamera>(value);
}

//  reads the data member QPointer<QObject>
//      QMediaCaptureSessionPrivate::nativeVideoSource
extern "C" Q_DECL_EXPORT
QObject *ritual_get_27QMediaCaptureSessionPrivate17nativeVideoSource(
    QMediaCaptureSessionPrivate *self) {
  return (self->nativeVideoSource).data();
}

//  writes the data member QPointer<QObject>
//      QMediaCaptureSessionPrivate::nativeVideoSource
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate17nativeVideoSource(
    QMediaCaptureSessionPrivate *self,
    QObject *value) {
  self->nativeVideoSource = QPointer<QObject>(value);
}

//  reads the data member QPointer<QScreenCapture>
//      QMediaCaptureSessionPrivate::screenCapture
extern "C" Q_DECL_EXPORT
QScreenCapture *ritual_get_27QMediaCaptureSessionPrivate13screenCapture(
    QMediaCaptureSessionPrivate *self) {
  return (self->screenCapture).data();
}

//  writes the data member QPointer<QScreenCapture>
//      QMediaCaptureSessionPrivate::screenCapture
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate13screenCapture(
    QMediaCaptureSessionPrivate *self,
    QScreenCapture *value) {
  self->screenCapture = QPointer<QScreenCapture>(value);
}

//  reads the data member QPointer<QWindowCapture>
//      QMediaCaptureSessionPrivate::windowCapture
extern "C" Q_DECL_EXPORT
QWindowCapture *ritual_get_27QMediaCaptureSessionPrivate13windowCapture(
    QMediaCaptureSessionPrivate *self) {
  return (self->windowCapture).data();
}

//  writes the data member QPointer<QWindowCapture>
//      QMediaCaptureSessionPrivate::windowCapture
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate13windowCapture(
    QMediaCaptureSessionPrivate *self,
    QWindowCapture *value) {
  self->windowCapture = QPointer<QWindowCapture>(value);
}

//  reads the data member QPointer<QVideoFrameInput>
//      QMediaCaptureSessionPrivate::videoFrameInput
extern "C" Q_DECL_EXPORT
QVideoFrameInput *ritual_get_27QMediaCaptureSessionPrivate15videoFrameInput(
    QMediaCaptureSessionPrivate *self) {
  return (self->videoFrameInput).data();
}

//  writes the data member QPointer<QVideoFrameInput>
//      QMediaCaptureSessionPrivate::videoFrameInput
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate15videoFrameInput(
    QMediaCaptureSessionPrivate *self,
    QVideoFrameInput *value) {
  self->videoFrameInput = QPointer<QVideoFrameInput>(value);
}

//  reads the data member QPointer<QImageCapture>
//      QMediaCaptureSessionPrivate::imageCapture
extern "C" Q_DECL_EXPORT
QImageCapture *ritual_get_27QMediaCaptureSessionPrivate12imageCapture(
    QMediaCaptureSessionPrivate *self) {
  return (self->imageCapture).data();
}

//  writes the data member QPointer<QImageCapture>
//      QMediaCaptureSessionPrivate::imageCapture
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate12imageCapture(
    QMediaCaptureSessionPrivate *self,
    QImageCapture *value) {
  self->imageCapture = QPointer<QImageCapture>(value);
}

//  reads the data member QPointer<QMediaRecorder>
//      QMediaCaptureSessionPrivate::recorder
extern "C" Q_DECL_EXPORT
QMediaRecorder *ritual_get_27QMediaCaptureSessionPrivate8recorder(
    QMediaCaptureSessionPrivate *self) {
  return (self->recorder).data();
}

//  writes the data member QPointer<QMediaRecorder>
//      QMediaCaptureSessionPrivate::recorder
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate8recorder(
    QMediaCaptureSessionPrivate *self,
    QMediaRecorder *value) {
  self->recorder = QPointer<QMediaRecorder>(value);
}

//  reads the data member QPointer<QVideoSink>
//      QMediaCaptureSessionPrivate::videoSink
extern "C" Q_DECL_EXPORT
QVideoSink *ritual_get_27QMediaCaptureSessionPrivate9videoSink(
    QMediaCaptureSessionPrivate *self) {
  return (self->videoSink).data();
}

//  writes the data member QPointer<QVideoSink>
//      QMediaCaptureSessionPrivate::videoSink
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate9videoSink(
    QMediaCaptureSessionPrivate *self,
    QVideoSink *value) {
  self->videoSink = QPointer<QVideoSink>(value);
}

//  reads the data member QPointer<QObject>
//      QMediaCaptureSessionPrivate::videoOutput
extern "C" Q_DECL_EXPORT
QObject *ritual_get_27QMediaCaptureSessionPrivate11videoOutput(
    QMediaCaptureSessionPrivate *self) {
  return (self->videoOutput).data();
}

//  writes the data member QPointer<QObject>
//      QMediaCaptureSessionPrivate::videoOutput
extern "C" Q_DECL_EXPORT
void ritual_set_27QMediaCaptureSessionPrivate11videoOutput(
    QMediaCaptureSessionPrivate *self,
    QObject *value) {
  self->videoOutput = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQMediaCaptureSessionPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMediaCaptureSessionPrivate(
    QMediaCaptureSessionPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMediaCaptureSessionPrivate *>(self)->take(key, call);
}

//  the QMetaType of QMediaCaptureSessionPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMediaCaptureSessionPrivate() {
  return new QMetaType(QMetaType::fromType<QMediaCaptureSessionPrivate>());
}
