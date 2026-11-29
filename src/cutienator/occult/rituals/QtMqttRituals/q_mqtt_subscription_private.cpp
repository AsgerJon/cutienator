//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttsubscription_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtMqtt/6.12.0/QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/qmqttsubscription.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/6.12.0/QtMqtt/private/qmqttsubscription_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/qmqttsubscription.h>
#include <QtMqtt/private/qmqttsubscription_p.h>
#include <QtMqtt/qmqttclient.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmqtt/src/mqtt/qmqttsubscription.cpp, line 219, as _ZN24QMqttSubscriptionPrivateC1Ev
inline QMqttSubscriptionPrivate::QMqttSubscriptionPrivate()
    : QObjectPrivate()
{

}
//  -----------------------------------------------------------------------

//  QMqttSubscription *QMqttSubscriptionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QMqttSubscription *ritual_ZN24QMqttSubscriptionPrivate6q_funcEv(
    QMqttSubscriptionPrivate *self) {
  return self->q_func();
}

//  const QMqttSubscription *QMqttSubscriptionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QMqttSubscription *ritual_ZNK24QMqttSubscriptionPrivate6q_funcEv(
    const QMqttSubscriptionPrivate *self) {
  return self->q_func();
}

//  QMqttSubscriptionPrivate::QMqttSubscriptionPrivate()
extern "C" Q_DECL_EXPORT
QMqttSubscriptionPrivate *ritual_ZN24QMqttSubscriptionPrivateC1Ev() {
  return new QMqttSubscriptionPrivate();
}

//  QMqttSubscriptionPrivate::~QMqttSubscriptionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QMqttSubscriptionPrivateD1Ev(
    QMqttSubscriptionPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtMqtt/qmqtttopicfilter.h>
#include <QtCore/qstring.h>
#include <QtMqtt/qmqtttype.h>

//  reads the data member QMqttClient * QMqttSubscriptionPrivate::m_client
extern "C" Q_DECL_EXPORT
QMqttClient *ritual_get_24QMqttSubscriptionPrivate8m_client(
    QMqttSubscriptionPrivate *self) {
  return self->m_client;
}

//  writes the data member QMqttClient * QMqttSubscriptionPrivate::m_client
extern "C" Q_DECL_EXPORT
void ritual_set_24QMqttSubscriptionPrivate8m_client(
    QMqttSubscriptionPrivate *self,
    QMqttClient *value) {
  self->m_client = value;
}

//  reads the data member QMqttTopicFilter QMqttSubscriptionPrivate::m_topic
extern "C" Q_DECL_EXPORT
QMqttTopicFilter *ritual_get_24QMqttSubscriptionPrivate7m_topic(
    QMqttSubscriptionPrivate *self) {
  return &self->m_topic;
}

//  writes the data member QMqttTopicFilter QMqttSubscriptionPrivate::m_topic
extern "C" Q_DECL_EXPORT
void ritual_set_24QMqttSubscriptionPrivate7m_topic(
    QMqttSubscriptionPrivate *self,
    const QMqttTopicFilter *value) {
  self->m_topic = *value;
}

//  reads the data member QString QMqttSubscriptionPrivate::m_reasonString
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QMqttSubscriptionPrivate14m_reasonString(
    QMqttSubscriptionPrivate *self) {
  return new QString(self->m_reasonString);
}

//  writes the data member QString QMqttSubscriptionPrivate::m_reasonString
extern "C" Q_DECL_EXPORT
void ritual_set_24QMqttSubscriptionPrivate14m_reasonString(
    QMqttSubscriptionPrivate *self,
    const QString *value) {
  self->m_reasonString = *value;
}

//  reads the data member QMqttUserProperties
//      QMqttSubscriptionPrivate::m_userProperties
extern "C" Q_DECL_EXPORT
QMqttUserProperties *ritual_get_24QMqttSubscriptionPrivate16m_userProperties(
    QMqttSubscriptionPrivate *self) {
  return &self->m_userProperties;
}

//  writes the data member QMqttUserProperties
//      QMqttSubscriptionPrivate::m_userProperties
extern "C" Q_DECL_EXPORT
void ritual_set_24QMqttSubscriptionPrivate16m_userProperties(
    QMqttSubscriptionPrivate *self,
    const QMqttUserProperties *value) {
  self->m_userProperties = *value;
}

//  reads the data member QString
//      QMqttSubscriptionPrivate::m_sharedSubscriptionName
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QMqttSubscriptionPrivate24m_sharedSubscriptionName(
    QMqttSubscriptionPrivate *self) {
  return new QString(self->m_sharedSubscriptionName);
}

//  writes the data member QString
//      QMqttSubscriptionPrivate::m_sharedSubscriptionName
extern "C" Q_DECL_EXPORT
void ritual_set_24QMqttSubscriptionPrivate24m_sharedSubscriptionName(
    QMqttSubscriptionPrivate *self,
    const QString *value) {
  self->m_sharedSubscriptionName = *value;
}

//  reads the data member QMqttSubscription::SubscriptionState
//      QMqttSubscriptionPrivate::m_state
extern "C" Q_DECL_EXPORT
QMqttSubscription::SubscriptionState ritual_get_24QMqttSubscriptionPrivate7m_state(
    QMqttSubscriptionPrivate *self) {
  return self->m_state;
}

//  writes the data member QMqttSubscription::SubscriptionState
//      QMqttSubscriptionPrivate::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_24QMqttSubscriptionPrivate7m_state(
    QMqttSubscriptionPrivate *self,
    QMqttSubscription::SubscriptionState value) {
  self->m_state = value;
}

//  reads the data member QMqtt::ReasonCode
//      QMqttSubscriptionPrivate::m_reasonCode
extern "C" Q_DECL_EXPORT
QMqtt::ReasonCode ritual_get_24QMqttSubscriptionPrivate12m_reasonCode(
    QMqttSubscriptionPrivate *self) {
  return self->m_reasonCode;
}

//  writes the data member QMqtt::ReasonCode
//      QMqttSubscriptionPrivate::m_reasonCode
extern "C" Q_DECL_EXPORT
void ritual_set_24QMqttSubscriptionPrivate12m_reasonCode(
    QMqttSubscriptionPrivate *self,
    QMqtt::ReasonCode value) {
  self->m_reasonCode = value;
}

//  reads the data member quint8 QMqttSubscriptionPrivate::m_qos
extern "C" Q_DECL_EXPORT
quint8 ritual_get_24QMqttSubscriptionPrivate5m_qos(
    QMqttSubscriptionPrivate *self) {
  return self->m_qos;
}

//  writes the data member quint8 QMqttSubscriptionPrivate::m_qos
extern "C" Q_DECL_EXPORT
void ritual_set_24QMqttSubscriptionPrivate5m_qos(
    QMqttSubscriptionPrivate *self,
    quint8 value) {
  self->m_qos = value;
}

//  reads the data member bool QMqttSubscriptionPrivate::m_shared
extern "C" Q_DECL_EXPORT
bool ritual_get_24QMqttSubscriptionPrivate8m_shared(
    QMqttSubscriptionPrivate *self) {
  return self->m_shared;
}

//  writes the data member bool QMqttSubscriptionPrivate::m_shared
extern "C" Q_DECL_EXPORT
void ritual_set_24QMqttSubscriptionPrivate8m_shared(
    QMqttSubscriptionPrivate *self,
    bool value) {
  self->m_shared = value;
}
