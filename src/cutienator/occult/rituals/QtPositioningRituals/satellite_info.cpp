//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qnmeasatelliteinfosource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/6.12.0/QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/6.12.0/QtPositioning/private/qnmeasatelliteinfosource_p.h>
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
