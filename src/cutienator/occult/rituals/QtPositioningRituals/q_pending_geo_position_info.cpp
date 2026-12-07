//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qnmeapositioninfosource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qnmeapositioninfosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPendingGeoPositionInfo::~QPendingGeoPositionInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPendingGeoPositionInfoD1Ev(QPendingGeoPositionInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtPositioning/qgeopositioninfo.h>

//  QPendingGeoPositionInfo::QPendingGeoPositionInfo()
extern "C" Q_DECL_EXPORT
QPendingGeoPositionInfo *ritual_ZN23QPendingGeoPositionInfoC1Ev() {
  return new QPendingGeoPositionInfo();
}

//  QPendingGeoPositionInfo::QPendingGeoPositionInfo(const
//      QPendingGeoPositionInfo &other)
extern "C" Q_DECL_EXPORT
QPendingGeoPositionInfo *ritual_ZN23QPendingGeoPositionInfoC1ERKS_(
    const QPendingGeoPositionInfo *other) {
  return new QPendingGeoPositionInfo(*other);
}

//  reads the data member QGeoPositionInfo QPendingGeoPositionInfo::info
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_get_23QPendingGeoPositionInfo4info(
    QPendingGeoPositionInfo *self) {
  return &self->info;
}

//  writes the data member QGeoPositionInfo QPendingGeoPositionInfo::info
extern "C" Q_DECL_EXPORT
void ritual_set_23QPendingGeoPositionInfo4info(
    QPendingGeoPositionInfo *self,
    const QGeoPositionInfo *value) {
  self->info = *value;
}

//  reads the data member bool QPendingGeoPositionInfo::hasFix
extern "C" Q_DECL_EXPORT
bool ritual_get_23QPendingGeoPositionInfo6hasFix(
    QPendingGeoPositionInfo *self) {
  return self->hasFix;
}

//  writes the data member bool QPendingGeoPositionInfo::hasFix
extern "C" Q_DECL_EXPORT
void ritual_set_23QPendingGeoPositionInfo6hasFix(
    QPendingGeoPositionInfo *self,
    bool value) {
  self->hasFix = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPendingGeoPositionInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPendingGeoPositionInfo() {
  return new QMetaType(QMetaType::fromType<QPendingGeoPositionInfo>());
}
