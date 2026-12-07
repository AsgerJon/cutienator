//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttconnection_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/private/qmqttconnection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMqttConnection::PublishData::PublishData()
extern "C" Q_DECL_EXPORT
QMqttConnection::PublishData *ritual_ZN15QMqttConnection11PublishDataC1Ev() {
  return new QMqttConnection::PublishData();
}

//  reads the data member quint8 QMqttConnection::PublishData::qos
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QMqttConnection11PublishData3qos(
    QMqttConnection::PublishData *self) {
  return self->qos;
}

//  writes the data member quint8 QMqttConnection::PublishData::qos
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection11PublishData3qos(
    QMqttConnection::PublishData *self,
    quint8 value) {
  self->qos = value;
}

//  reads the data member bool QMqttConnection::PublishData::dup
extern "C" Q_DECL_EXPORT
bool ritual_get_15QMqttConnection11PublishData3dup(
    QMqttConnection::PublishData *self) {
  return self->dup;
}

//  writes the data member bool QMqttConnection::PublishData::dup
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection11PublishData3dup(
    QMqttConnection::PublishData *self,
    bool value) {
  self->dup = value;
}

//  reads the data member bool QMqttConnection::PublishData::retain
extern "C" Q_DECL_EXPORT
bool ritual_get_15QMqttConnection11PublishData6retain(
    QMqttConnection::PublishData *self) {
  return self->retain;
}

//  writes the data member bool QMqttConnection::PublishData::retain
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection11PublishData6retain(
    QMqttConnection::PublishData *self,
    bool value) {
  self->retain = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QMqttConnection::PublishData::~PublishData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMqttConnection11PublishDataD1Ev(
    QMqttConnection::PublishData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMqttConnection::PublishData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttConnection_PublishData() {
  return new QMetaType(QMetaType::fromType<QMqttConnection::PublishData>());
}
