//  Written by dev_tooling.RitualGenerator from the records of
//  QtTextToSpeech/6.12.0/QtTextToSpeech/private/qtexttospeech_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtTextToSpeech/qtexttospeech.h>
#include <QtTextToSpeech/QtTextToSpeech>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtTextToSpeech/private/qtexttospeech_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QMultiHash>
#include <QtCore/QString>
#include <QtCore/QCborMap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtTextToSpeech/qtexttospeech.h>
#include <QtTextToSpeech/private/qtexttospeech_p.h>
#include <QtCore/qcborarray.h>
#include <QtCore/qdebug.h>
#include <QtCore/private/qfactoryloader_p.h>
#include <QtMultimedia/qaudiobuffer.h>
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

using namespace Qt::StringLiterals;

//  from ../qtspeech/src/tts/qtexttospeech.cpp, line 24, as _ZN20QTextToSpeechPrivateC1EP13QTextToSpeech
inline QTextToSpeechPrivate::QTextToSpeechPrivate(QTextToSpeech *speech)
    : q_ptr(speech)
{
    qRegisterMetaType<QTextToSpeech::State>();
    qRegisterMetaType<QTextToSpeech::ErrorReason>();
}

//  from ../qtspeech/src/tts/qtexttospeech.cpp, line 31, as _ZN20QTextToSpeechPrivateD1Ev
inline QTextToSpeechPrivate::~QTextToSpeechPrivate()
{
}

//  from ../qtspeech/src/tts/qtexttospeech.cpp, line 155, as _ZN20QTextToSpeechPrivate11updateStateEN13QTextToSpeech5StateE
inline void QTextToSpeechPrivate::updateState(QTextToSpeech::State newState)
{
    Q_Q(QTextToSpeech);
    if (m_state == newState)
        return;

    if (newState == QTextToSpeech::Ready) {
        // If we have more text to process, start the next request immediately,
        // and ignore the transition to Ready (don't emit the signals).
        if (!m_pendingUtterances.isEmpty()) {
            const QString nextText = m_pendingUtterances.first();
            // QTextToSpeech::pause prepends an empty entry to request a pause
            if (nextText.isEmpty()) {
                m_state = QTextToSpeech::Paused;
                m_pendingUtterances.dequeue();
            } else {
                const auto nextFunction = [this]{
                    switch (m_state) {
                    case QTextToSpeech::Synthesizing:
                        return &QTextToSpeechEngine::synthesize;
                    case QTextToSpeech::Speaking:
                    case QTextToSpeech::Paused:
                        return &QTextToSpeechEngine::say;
                    default:
                        break;
                    }
                    return decltype(&QTextToSpeechEngine::synthesize)(nullptr);
                }();
                if (nextFunction) {
                    const auto oldState = m_state;
                    emit q->aboutToSynthesize(m_currentUtterance);
                    // connected slot could have called pause or stop, in which
                    // case the state changed or the pendingTexts got reset.
                    if (m_state == oldState && !m_pendingUtterances.isEmpty()) {
                        m_pendingUtterances.dequeue();
                        ++m_currentUtterance;
                        (m_engine.get()->*nextFunction)(nextText);
                        return;
                    } else if (m_state == QTextToSpeech::Paused) {
                        // In case of pause(), empty strings got inserted.
                        // We are already idle, so remove them again.
                        while (!m_pendingUtterances.isEmpty() && m_pendingUtterances.first().isEmpty())
                            m_pendingUtterances.dequeue();
                        return;
                    }
                    // in case of stop(), disconnect and update the state
                    disconnectSynthesizeFunctor();
                }
            }
        } else {
            // If we are done synthesizing and the functor-overload was used,
            // clear the temporary connection.
            disconnectSynthesizeFunctor();
        }
    }
    m_state = newState;
    emit q->stateChanged(newState);
}

//  from ../qtspeech/src/tts/qtexttospeech.cpp, line 214, as _ZN20QTextToSpeechPrivate27disconnectSynthesizeFunctorEv
inline void QTextToSpeechPrivate::disconnectSynthesizeFunctor()
{
    if (m_slotObject) {
        m_slotObject->destroyIfLastRef();
        m_slotObject = nullptr;
        m_engine->disconnect(m_synthesizeConnection);
    }
}
//  -----------------------------------------------------------------------

//  A QTextToSpeechPrivate that Python can take functions over in. Every QTextToSpeechPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQTextToSpeechPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQTextToSpeechPrivate : public QTextToSpeechPrivate {
public:
  using QTextToSpeechPrivate::QTextToSpeechPrivate;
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
      CuteQTextToSpeechPrivateCall0 cuteCall = reinterpret_cast<CuteQTextToSpeechPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QTextToSpeech *QTextToSpeechPrivate::q_func()
extern "C" Q_DECL_EXPORT
QTextToSpeech *ritual_ZN20QTextToSpeechPrivate6q_funcEv(
    QTextToSpeechPrivate *self) {
  return self->q_func();
}

//  const QTextToSpeech *QTextToSpeechPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QTextToSpeech *ritual_ZNK20QTextToSpeechPrivate6q_funcEv(
    const QTextToSpeechPrivate *self) {
  return self->q_func();
}

//  QTextToSpeechPrivate::QTextToSpeechPrivate(QTextToSpeech *speech)
extern "C" Q_DECL_EXPORT
QTextToSpeechPrivate *ritual_ZN20QTextToSpeechPrivateC1EP13QTextToSpeech(
    QTextToSpeech *speech) {
  return new CuteQTextToSpeechPrivate(speech);
}

//  QTextToSpeechPrivate::~QTextToSpeechPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTextToSpeechPrivateD1Ev(QTextToSpeechPrivate *self) {
  delete self;
}

//  void QTextToSpeechPrivate::updateState(QTextToSpeech::State newState)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTextToSpeechPrivate11updateStateEN13QTextToSpeech5StateE(
    QTextToSpeechPrivate *self,
    QTextToSpeech::State newState) {
  self->updateState(newState);
}

//  void QTextToSpeechPrivate::disconnectSynthesizeFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTextToSpeechPrivate27disconnectSynthesizeFunctorEv(
    QTextToSpeechPrivate *self) {
  self->disconnectSynthesizeFunctor();
}

//  a QMultiHash<QString, QCborMap> a ritual of QTextToSpeechPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTextToSpeechPrivate__QMultiHash_QString_QCborMap(
    QMultiHash<QString, QCborMap> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qcbormap.h>
#include <QtCore/qobjectdefs.h>

//  reads the data member QTextToSpeech * QTextToSpeechPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QTextToSpeech *ritual_get_20QTextToSpeechPrivate5q_ptr(
    QTextToSpeechPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QTextToSpeech * QTextToSpeechPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate5q_ptr(
    QTextToSpeechPrivate *self,
    QTextToSpeech *value) {
  self->q_ptr = value;
}

//  reads the data member QTextToSpeechPlugin *
//      QTextToSpeechPrivate::m_plugin
extern "C" Q_DECL_EXPORT
QTextToSpeechPlugin *ritual_get_20QTextToSpeechPrivate8m_plugin(
    QTextToSpeechPrivate *self) {
  return self->m_plugin;
}

//  writes the data member QTextToSpeechPlugin *
//      QTextToSpeechPrivate::m_plugin
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate8m_plugin(
    QTextToSpeechPrivate *self,
    QTextToSpeechPlugin *value) {
  self->m_plugin = value;
}

//  reads the data member QString QTextToSpeechPrivate::m_providerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QTextToSpeechPrivate14m_providerName(
    QTextToSpeechPrivate *self) {
  return new QString(self->m_providerName);
}

//  writes the data member QString QTextToSpeechPrivate::m_providerName
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate14m_providerName(
    QTextToSpeechPrivate *self,
    const QString *value) {
  self->m_providerName = *value;
}

//  reads the data member QCborMap QTextToSpeechPrivate::m_metaData
extern "C" Q_DECL_EXPORT
QCborMap *ritual_get_20QTextToSpeechPrivate10m_metaData(
    QTextToSpeechPrivate *self) {
  return &self->m_metaData;
}

//  writes the data member QCborMap QTextToSpeechPrivate::m_metaData
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate10m_metaData(
    QTextToSpeechPrivate *self,
    const QCborMap *value) {
  self->m_metaData = *value;
}

//  reads the data member QTextToSpeech::State QTextToSpeechPrivate::m_state
extern "C" Q_DECL_EXPORT
QTextToSpeech::State ritual_get_20QTextToSpeechPrivate7m_state(
    QTextToSpeechPrivate *self) {
  return self->m_state;
}

//  writes the data member QTextToSpeech::State QTextToSpeechPrivate::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate7m_state(
    QTextToSpeechPrivate *self,
    QTextToSpeech::State value) {
  self->m_state = value;
}

//  reads the data member QMetaObject::Connection
//      QTextToSpeechPrivate::m_synthesizeConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_20QTextToSpeechPrivate22m_synthesizeConnection(
    QTextToSpeechPrivate *self) {
  return &self->m_synthesizeConnection;
}

//  writes the data member QMetaObject::Connection
//      QTextToSpeechPrivate::m_synthesizeConnection
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate22m_synthesizeConnection(
    QTextToSpeechPrivate *self,
    const QMetaObject::Connection *value) {
  self->m_synthesizeConnection = *value;
}

//  reads the data member QtPrivate::QSlotObjectBase *
//      QTextToSpeechPrivate::m_slotObject
extern "C" Q_DECL_EXPORT
QtPrivate::QSlotObjectBase *ritual_get_20QTextToSpeechPrivate12m_slotObject(
    QTextToSpeechPrivate *self) {
  return self->m_slotObject;
}

//  writes the data member QtPrivate::QSlotObjectBase *
//      QTextToSpeechPrivate::m_slotObject
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate12m_slotObject(
    QTextToSpeechPrivate *self,
    QtPrivate::QSlotObjectBase *value) {
  self->m_slotObject = value;
}

//  reads the data member qsizetype QTextToSpeechPrivate::m_utteranceCounter
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QTextToSpeechPrivate18m_utteranceCounter(
    QTextToSpeechPrivate *self) {
  return self->m_utteranceCounter;
}

//  writes the data member qsizetype QTextToSpeechPrivate::m_utteranceCounter
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate18m_utteranceCounter(
    QTextToSpeechPrivate *self,
    qsizetype value) {
  self->m_utteranceCounter = value;
}

//  reads the data member qsizetype QTextToSpeechPrivate::m_currentUtterance
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QTextToSpeechPrivate18m_currentUtterance(
    QTextToSpeechPrivate *self) {
  return self->m_currentUtterance;
}

//  writes the data member qsizetype QTextToSpeechPrivate::m_currentUtterance
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate18m_currentUtterance(
    QTextToSpeechPrivate *self,
    qsizetype value) {
  self->m_currentUtterance = value;
}

//  reads the data member double QTextToSpeechPrivate::m_storedPitch
extern "C" Q_DECL_EXPORT
double ritual_get_20QTextToSpeechPrivate13m_storedPitch(
    QTextToSpeechPrivate *self) {
  return self->m_storedPitch;
}

//  writes the data member double QTextToSpeechPrivate::m_storedPitch
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate13m_storedPitch(
    QTextToSpeechPrivate *self,
    double value) {
  self->m_storedPitch = value;
}

//  reads the data member double QTextToSpeechPrivate::m_storedVolume
extern "C" Q_DECL_EXPORT
double ritual_get_20QTextToSpeechPrivate14m_storedVolume(
    QTextToSpeechPrivate *self) {
  return self->m_storedVolume;
}

//  writes the data member double QTextToSpeechPrivate::m_storedVolume
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate14m_storedVolume(
    QTextToSpeechPrivate *self,
    double value) {
  self->m_storedVolume = value;
}

//  reads the data member double QTextToSpeechPrivate::m_storedRate
extern "C" Q_DECL_EXPORT
double ritual_get_20QTextToSpeechPrivate12m_storedRate(
    QTextToSpeechPrivate *self) {
  return self->m_storedRate;
}

//  writes the data member double QTextToSpeechPrivate::m_storedRate
extern "C" Q_DECL_EXPORT
void ritual_set_20QTextToSpeechPrivate12m_storedRate(
    QTextToSpeechPrivate *self,
    double value) {
  self->m_storedRate = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQTextToSpeechPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTextToSpeechPrivate(
    QTextToSpeechPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTextToSpeechPrivate *>(self)->take(key, call);
}

//  the QMetaType of QTextToSpeechPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextToSpeechPrivate() {
  return new QMetaType(QMetaType::fromType<QTextToSpeechPrivate>());
}
