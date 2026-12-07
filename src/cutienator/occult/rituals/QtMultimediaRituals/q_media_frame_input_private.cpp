//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmediaframeinput_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmediaframeinput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmediaframeinput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/qmediaframeinput.cpp, line 8, as _ZN23QMediaFrameInputPrivate17setCaptureSessionEP20QMediaCaptureSession
inline void QMediaFrameInputPrivate::setCaptureSession(QMediaCaptureSession *session)
{
    if (session == m_captureSession)
        return;

    auto prevSession = std::exchange(m_captureSession, session);
    updateCaptureSessionConnections(prevSession, session);
    updateCanSendMediaFrame();
}

//  from ../qtmultimedia/src/multimedia/qmediaframeinput.cpp, line 18, as _ZN23QMediaFrameInputPrivate23updateCanSendMediaFrameEv
inline void QMediaFrameInputPrivate::updateCanSendMediaFrame()
{
    const bool canSendMediaFrame = m_captureSession && checkIfCanSendMediaFrame();
    if (m_canSendMediaFrame != canSendMediaFrame) {
        m_canSendMediaFrame = canSendMediaFrame;
        if (m_canSendMediaFrame)
            emitReadyToSendMediaFrame();
    }
}

//  from ../qtmultimedia/src/multimedia/qmediaframeinput.cpp, line 28, as _ZN23QMediaFrameInputPrivate24postponeCheckReadyToSendEv
inline void QMediaFrameInputPrivate::postponeCheckReadyToSend()
{
    if (m_canSendMediaFrame && !m_postponeReadyToSendCheckRun) {
        m_postponeReadyToSendCheckRun = true;
        QMetaObject::invokeMethod(
                q_ptr,
                [this]() {
                    m_postponeReadyToSendCheckRun = false;
                    if (m_canSendMediaFrame)
                        emitReadyToSendMediaFrame();
                },
                Qt::QueuedConnection);
    }
}
//  -----------------------------------------------------------------------

//  void QMediaFrameInputPrivate::setCaptureSession(QMediaCaptureSession
//      *session)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QMediaFrameInputPrivate17setCaptureSessionEP20QMediaCaptureSession(
    QMediaFrameInputPrivate *self,
    QMediaCaptureSession *session) {
  self->setCaptureSession(session);
}

//  QMediaCaptureSession *QMediaFrameInputPrivate::captureSession() const
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_ZNK23QMediaFrameInputPrivate14captureSessionEv(
    const QMediaFrameInputPrivate *self) {
  return self->captureSession();
}

//  void QMediaFrameInputPrivate::updateCanSendMediaFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QMediaFrameInputPrivate23updateCanSendMediaFrameEv(
    QMediaFrameInputPrivate *self) {
  self->updateCanSendMediaFrame();
}

//  void QMediaFrameInputPrivate::postponeCheckReadyToSend()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QMediaFrameInputPrivate24postponeCheckReadyToSendEv(
    QMediaFrameInputPrivate *self) {
  self->postponeCheckReadyToSend();
}

//  bool QMediaFrameInputPrivate::checkIfCanSendMediaFrame() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QMediaFrameInputPrivate24checkIfCanSendMediaFrameEv(
    const QMediaFrameInputPrivate *self) {
  return self->checkIfCanSendMediaFrame();
}

//  void QMediaFrameInputPrivate::emitReadyToSendMediaFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QMediaFrameInputPrivate25emitReadyToSendMediaFrameEv(
    QMediaFrameInputPrivate *self) {
  self->emitReadyToSendMediaFrame();
}

//  void QMediaFrameInputPrivate::updateCaptureSessionConnections(QMediaCaptu
//      reSession *prevSession, QMediaCaptureSession *currentSession)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QMediaFrameInputPrivate31updateCaptureSessionConnectionsEP20QMediaCaptureSessionS1_(
    QMediaFrameInputPrivate *self,
    QMediaCaptureSession *prevSession,
    QMediaCaptureSession *currentSession) {
  self->updateCaptureSessionConnections(prevSession, currentSession);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QMediaCaptureSession *
//      QMediaFrameInputPrivate::m_captureSession
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_get_23QMediaFrameInputPrivate16m_captureSession(
    QMediaFrameInputPrivate *self) {
  return self->m_captureSession;
}

//  writes the data member QMediaCaptureSession *
//      QMediaFrameInputPrivate::m_captureSession
extern "C" Q_DECL_EXPORT
void ritual_set_23QMediaFrameInputPrivate16m_captureSession(
    QMediaFrameInputPrivate *self,
    QMediaCaptureSession *value) {
  self->m_captureSession = value;
}

//  reads the data member bool QMediaFrameInputPrivate::m_canSendMediaFrame
extern "C" Q_DECL_EXPORT
bool ritual_get_23QMediaFrameInputPrivate19m_canSendMediaFrame(
    QMediaFrameInputPrivate *self) {
  return self->m_canSendMediaFrame;
}

//  writes the data member bool QMediaFrameInputPrivate::m_canSendMediaFrame
extern "C" Q_DECL_EXPORT
void ritual_set_23QMediaFrameInputPrivate19m_canSendMediaFrame(
    QMediaFrameInputPrivate *self,
    bool value) {
  self->m_canSendMediaFrame = value;
}

//  reads the data member bool
//      QMediaFrameInputPrivate::m_postponeReadyToSendCheckRun
extern "C" Q_DECL_EXPORT
bool ritual_get_23QMediaFrameInputPrivate29m_postponeReadyToSendCheckRun(
    QMediaFrameInputPrivate *self) {
  return self->m_postponeReadyToSendCheckRun;
}

//  writes the data member bool
//      QMediaFrameInputPrivate::m_postponeReadyToSendCheckRun
extern "C" Q_DECL_EXPORT
void ritual_set_23QMediaFrameInputPrivate29m_postponeReadyToSendCheckRun(
    QMediaFrameInputPrivate *self,
    bool value) {
  self->m_postponeReadyToSendCheckRun = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMediaFrameInputPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMediaFrameInputPrivate() {
  return new QMetaType(QMetaType::fromType<QMediaFrameInputPrivate>());
}
