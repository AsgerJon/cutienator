//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebChannel/6.12.0/QtWebChannel/private/qmetaobjectpublisher_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtWebChannel/QtWebChannel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebChannel/6.12.0/QtWebChannel/private/qmetaobjectpublisher_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMetaObjectPublisher::TransportState::TransportState()
extern "C" Q_DECL_EXPORT
QMetaObjectPublisher::TransportState *ritual_ZN20QMetaObjectPublisher14TransportStateC1Ev() {
  return new QMetaObjectPublisher::TransportState();
}

//  reads the data member bool
//      QMetaObjectPublisher::TransportState::clientIsIdle
extern "C" Q_DECL_EXPORT
bool ritual_get_20QMetaObjectPublisher14TransportState12clientIsIdle(
    QMetaObjectPublisher::TransportState *self) {
  return self->clientIsIdle;
}

//  writes the data member bool
//      QMetaObjectPublisher::TransportState::clientIsIdle
extern "C" Q_DECL_EXPORT
void ritual_set_20QMetaObjectPublisher14TransportState12clientIsIdle(
    QMetaObjectPublisher::TransportState *self,
    bool value) {
  self->clientIsIdle = value;
}
