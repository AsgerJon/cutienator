//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttmessage_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/private/qmqttmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QMqttMessagePrivate::operator==(const QMqttMessagePrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QMqttMessagePrivateeqERKS_(
    const QMqttMessagePrivate *self,
    const QMqttMessagePrivate *other) {
  return self->operator==(*other);
}

//  QMqttMessagePrivate::~QMqttMessagePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMqttMessagePrivateD1Ev(QMqttMessagePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtMqtt/qmqtttopicname.h>
#include <QtCore/qbytearray.h>
#include <QtMqtt/qmqttpublishproperties.h>

//  QMqttMessagePrivate::QMqttMessagePrivate()
extern "C" Q_DECL_EXPORT
QMqttMessagePrivate *ritual_ZN19QMqttMessagePrivateC1Ev() {
  return new QMqttMessagePrivate();
}

//  QMqttMessagePrivate::QMqttMessagePrivate(const QMqttMessagePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QMqttMessagePrivate *ritual_ZN19QMqttMessagePrivateC1ERKS_(
    const QMqttMessagePrivate *other) {
  return new QMqttMessagePrivate(*other);
}

//  reads the data member QMqttTopicName QMqttMessagePrivate::m_topic
extern "C" Q_DECL_EXPORT
QMqttTopicName *ritual_get_19QMqttMessagePrivate7m_topic(
    QMqttMessagePrivate *self) {
  return &self->m_topic;
}

//  writes the data member QMqttTopicName QMqttMessagePrivate::m_topic
extern "C" Q_DECL_EXPORT
void ritual_set_19QMqttMessagePrivate7m_topic(
    QMqttMessagePrivate *self,
    const QMqttTopicName *value) {
  self->m_topic = *value;
}

//  reads the data member QByteArray QMqttMessagePrivate::m_payload
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QMqttMessagePrivate9m_payload(
    QMqttMessagePrivate *self) {
  return &self->m_payload;
}

//  writes the data member QByteArray QMqttMessagePrivate::m_payload
extern "C" Q_DECL_EXPORT
void ritual_set_19QMqttMessagePrivate9m_payload(
    QMqttMessagePrivate *self,
    const QByteArray *value) {
  self->m_payload = *value;
}

//  reads the data member quint16 QMqttMessagePrivate::m_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_19QMqttMessagePrivate4m_id(QMqttMessagePrivate *self) {
  return self->m_id;
}

//  writes the data member quint16 QMqttMessagePrivate::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_19QMqttMessagePrivate4m_id(
    QMqttMessagePrivate *self,
    quint16 value) {
  self->m_id = value;
}

//  reads the data member quint8 QMqttMessagePrivate::m_qos
extern "C" Q_DECL_EXPORT
quint8 ritual_get_19QMqttMessagePrivate5m_qos(QMqttMessagePrivate *self) {
  return self->m_qos;
}

//  writes the data member quint8 QMqttMessagePrivate::m_qos
extern "C" Q_DECL_EXPORT
void ritual_set_19QMqttMessagePrivate5m_qos(
    QMqttMessagePrivate *self,
    quint8 value) {
  self->m_qos = value;
}

//  reads the data member bool QMqttMessagePrivate::m_duplicate
extern "C" Q_DECL_EXPORT
bool ritual_get_19QMqttMessagePrivate11m_duplicate(
    QMqttMessagePrivate *self) {
  return self->m_duplicate;
}

//  writes the data member bool QMqttMessagePrivate::m_duplicate
extern "C" Q_DECL_EXPORT
void ritual_set_19QMqttMessagePrivate11m_duplicate(
    QMqttMessagePrivate *self,
    bool value) {
  self->m_duplicate = value;
}

//  reads the data member bool QMqttMessagePrivate::m_retain
extern "C" Q_DECL_EXPORT
bool ritual_get_19QMqttMessagePrivate8m_retain(QMqttMessagePrivate *self) {
  return self->m_retain;
}

//  writes the data member bool QMqttMessagePrivate::m_retain
extern "C" Q_DECL_EXPORT
void ritual_set_19QMqttMessagePrivate8m_retain(
    QMqttMessagePrivate *self,
    bool value) {
  self->m_retain = value;
}

//  reads the data member QMqttPublishProperties
//      QMqttMessagePrivate::m_publishProperties
extern "C" Q_DECL_EXPORT
QMqttPublishProperties *ritual_get_19QMqttMessagePrivate19m_publishProperties(
    QMqttMessagePrivate *self) {
  return &self->m_publishProperties;
}

//  writes the data member QMqttPublishProperties
//      QMqttMessagePrivate::m_publishProperties
extern "C" Q_DECL_EXPORT
void ritual_set_19QMqttMessagePrivate19m_publishProperties(
    QMqttMessagePrivate *self,
    const QMqttPublishProperties *value) {
  self->m_publishProperties = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMqttMessagePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttMessagePrivate() {
  return new QMetaType(QMetaType::fromType<QMqttMessagePrivate>());
}
