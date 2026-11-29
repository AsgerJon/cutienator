//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectnode_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ProxyReplicaInfo::~ProxyReplicaInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16ProxyReplicaInfoD1Ev(ProxyReplicaInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ProxyReplicaInfo::ProxyReplicaInfo()
extern "C" Q_DECL_EXPORT
ProxyReplicaInfo *ritual_ZN16ProxyReplicaInfoC1Ev() {
  return new ProxyReplicaInfo();
}

//  ProxyReplicaInfo::ProxyReplicaInfo(const ProxyReplicaInfo &other)
extern "C" Q_DECL_EXPORT
ProxyReplicaInfo *ritual_ZN16ProxyReplicaInfoC1ERKS_(
    const ProxyReplicaInfo *other) {
  return new ProxyReplicaInfo(*other);
}

//  reads the data member QObject * ProxyReplicaInfo::replica
extern "C" Q_DECL_EXPORT
QObject *ritual_get_16ProxyReplicaInfo7replica(ProxyReplicaInfo *self) {
  return self->replica;
}

//  writes the data member QObject * ProxyReplicaInfo::replica
extern "C" Q_DECL_EXPORT
void ritual_set_16ProxyReplicaInfo7replica(
    ProxyReplicaInfo *self,
    QObject *value) {
  self->replica = value;
}

//  reads the data member ProxyInfo::ProxyDirection
//      ProxyReplicaInfo::direction
extern "C" Q_DECL_EXPORT
ProxyInfo::ProxyDirection ritual_get_16ProxyReplicaInfo9direction(
    ProxyReplicaInfo *self) {
  return self->direction;
}

//  writes the data member ProxyInfo::ProxyDirection
//      ProxyReplicaInfo::direction
extern "C" Q_DECL_EXPORT
void ritual_set_16ProxyReplicaInfo9direction(
    ProxyReplicaInfo *self,
    ProxyInfo::ProxyDirection value) {
  self->direction = value;
}
