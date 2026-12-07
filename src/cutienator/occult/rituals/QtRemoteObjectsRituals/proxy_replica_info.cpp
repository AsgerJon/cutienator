//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectnode_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectnode_p.h>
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

//  Added by hand on 2026-11-30: the rituals of QHash<QString,
//  ProxyReplicaInfo *>, which the cute class calls; written as the generator
//  writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QString, ProxyReplicaInfo *>: QHash<QString, ProxyReplicaInfo *>()
extern "C" Q_DECL_EXPORT
QHash<QString, ProxyReplicaInfo *> *ritual_map_make_QHash_QString_ProxyReplicaInfo_ptr() {
  return new QHash<QString, ProxyReplicaInfo *>();
}

//  QHash<QString, ProxyReplicaInfo *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_ProxyReplicaInfo_ptr(
    QHash<QString, ProxyReplicaInfo *> *self,
    const QString *key,
    ProxyReplicaInfo *value) {
  self->insert(*key, value);
}

//  QHash<QString, ProxyReplicaInfo *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_ProxyReplicaInfo_ptr(
    const QHash<QString, ProxyReplicaInfo *> *self) {
  return self->size();
}

//  QHash<QString, ProxyReplicaInfo *>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QHash_QString_ProxyReplicaInfo_ptr(
    const QHash<QString, ProxyReplicaInfo *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, ProxyReplicaInfo *>: the value at a place
extern "C" Q_DECL_EXPORT
ProxyReplicaInfo *ritual_map_value_QHash_QString_ProxyReplicaInfo_ptr(
    const QHash<QString, ProxyReplicaInfo *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QString, ProxyReplicaInfo *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_ProxyReplicaInfo_ptr(
    const QHash<QString, ProxyReplicaInfo *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, ProxyReplicaInfo *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
ProxyReplicaInfo *ritual_map_get_QHash_QString_ProxyReplicaInfo_ptr(
    const QHash<QString, ProxyReplicaInfo *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QHash<QString, ProxyReplicaInfo *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_ProxyReplicaInfo_ptr(QHash<QString, ProxyReplicaInfo *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ProxyReplicaInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ProxyReplicaInfo() {
  return new QMetaType(QMetaType::fromType<ProxyReplicaInfo>());
}

//  the QMetaType of QHash<QString, ProxyReplicaInfo *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_ProxyReplicaInfo_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QString, ProxyReplicaInfo *>>());
}

//  the QMetaAssociation of QHash<QString, ProxyReplicaInfo *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_ProxyReplicaInfo_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, ProxyReplicaInfo *>>());
}
