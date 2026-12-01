//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttconnection_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtMqtt/6.12.0/QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/6.12.0/QtMqtt/private/qmqttconnection_p.h>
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
