//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qnmeasatelliteinfosource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qnmeasatelliteinfosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  SatelliteInfo::~SatelliteInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN13SatelliteInfoD1Ev(SatelliteInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtPositioning/qgeosatelliteinfo.h>
#include <QtCore/qlist.h>

//  SatelliteInfo::SatelliteInfo()
extern "C" Q_DECL_EXPORT
SatelliteInfo *ritual_ZN13SatelliteInfoC1Ev() {
  return new SatelliteInfo();
}

//  SatelliteInfo::SatelliteInfo(const SatelliteInfo &other)
extern "C" Q_DECL_EXPORT
SatelliteInfo *ritual_ZN13SatelliteInfoC1ERKS_(const SatelliteInfo *other) {
  return new SatelliteInfo(*other);
}

//  reads the data member QList<QGeoSatelliteInfo>
//      SatelliteInfo::satellitesInView
extern "C" Q_DECL_EXPORT
QList<QGeoSatelliteInfo> *ritual_get_13SatelliteInfo16satellitesInView(
    SatelliteInfo *self) {
  return &self->satellitesInView;
}

//  writes the data member QList<QGeoSatelliteInfo>
//      SatelliteInfo::satellitesInView
extern "C" Q_DECL_EXPORT
void ritual_set_13SatelliteInfo16satellitesInView(
    SatelliteInfo *self,
    const QList<QGeoSatelliteInfo> *value) {
  self->satellitesInView = *value;
}

//  reads the data member QList<QGeoSatelliteInfo>
//      SatelliteInfo::satellitesInUse
extern "C" Q_DECL_EXPORT
QList<QGeoSatelliteInfo> *ritual_get_13SatelliteInfo15satellitesInUse(
    SatelliteInfo *self) {
  return &self->satellitesInUse;
}

//  writes the data member QList<QGeoSatelliteInfo>
//      SatelliteInfo::satellitesInUse
extern "C" Q_DECL_EXPORT
void ritual_set_13SatelliteInfo15satellitesInUse(
    SatelliteInfo *self,
    const QList<QGeoSatelliteInfo> *value) {
  self->satellitesInUse = *value;
}

//  reads the data member QList<int> SatelliteInfo::inUseIds
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_13SatelliteInfo8inUseIds(SatelliteInfo *self) {
  return &self->inUseIds;
}

//  writes the data member QList<int> SatelliteInfo::inUseIds
extern "C" Q_DECL_EXPORT
void ritual_set_13SatelliteInfo8inUseIds(
    SatelliteInfo *self,
    const QList<int> *value) {
  self->inUseIds = *value;
}

//  reads the data member bool SatelliteInfo::satellitesInUseReceived
extern "C" Q_DECL_EXPORT
bool ritual_get_13SatelliteInfo23satellitesInUseReceived(
    SatelliteInfo *self) {
  return self->satellitesInUseReceived;
}

//  writes the data member bool SatelliteInfo::satellitesInUseReceived
extern "C" Q_DECL_EXPORT
void ritual_set_13SatelliteInfo23satellitesInUseReceived(
    SatelliteInfo *self,
    bool value) {
  self->satellitesInUseReceived = value;
}

//  reads the data member bool SatelliteInfo::updatingGSV
extern "C" Q_DECL_EXPORT
bool ritual_get_13SatelliteInfo11updatingGSV(SatelliteInfo *self) {
  return self->updatingGSV;
}

//  writes the data member bool SatelliteInfo::updatingGSV
extern "C" Q_DECL_EXPORT
void ritual_set_13SatelliteInfo11updatingGSV(
    SatelliteInfo *self,
    bool value) {
  self->updatingGSV = value;
}

//  reads the data member bool SatelliteInfo::validInView
extern "C" Q_DECL_EXPORT
bool ritual_get_13SatelliteInfo11validInView(SatelliteInfo *self) {
  return self->validInView;
}

//  writes the data member bool SatelliteInfo::validInView
extern "C" Q_DECL_EXPORT
void ritual_set_13SatelliteInfo11validInView(
    SatelliteInfo *self,
    bool value) {
  self->validInView = value;
}

//  reads the data member bool SatelliteInfo::validInUse
extern "C" Q_DECL_EXPORT
bool ritual_get_13SatelliteInfo10validInUse(SatelliteInfo *self) {
  return self->validInUse;
}

//  writes the data member bool SatelliteInfo::validInUse
extern "C" Q_DECL_EXPORT
void ritual_set_13SatelliteInfo10validInUse(
    SatelliteInfo *self,
    bool value) {
  self->validInUse = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>:
//      QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>()
extern "C" Q_DECL_EXPORT
QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo> *ritual_map_make_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo() {
  return new QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>();
}

//  QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>: insert(const Key
//      &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo(
    QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo> *self,
    QGeoSatelliteInfo::SatelliteSystem key,
    const SatelliteInfo *value) {
  self->insert(key, *value);
}

//  QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo(
    const QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo> *self) {
  return self->size();
}

//  QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>: the key at a
//      place
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo::SatelliteSystem ritual_map_key_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo(
    const QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>: the value at a
//      place
extern "C" Q_DECL_EXPORT
SatelliteInfo *ritual_map_value_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo(
    const QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo> *self,
    long long index) {
  return new SatelliteInfo(*std::next(self->constBegin(), index));
}

//  QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>: contains(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo(
    const QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo> *self,
    QGeoSatelliteInfo::SatelliteSystem key) {
  return self->contains(key);
}

//  QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>: value(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
SatelliteInfo *ritual_map_get_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo(
    const QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo> *self,
    QGeoSatelliteInfo::SatelliteSystem key) {
  return new SatelliteInfo(self->value(key));
}

//  QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo(
    QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of SatelliteInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_SatelliteInfo() {
  return new QMetaType(QMetaType::fromType<SatelliteInfo>());
}

//  the QMetaType of QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo() {
  return new QMetaType(QMetaType::fromType<QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>>());
}

//  the QMetaAssociation of QMap<QGeoSatelliteInfo::SatelliteSystem,
//      SatelliteInfo>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>>());
}
