//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qregion.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qregion.h>

//  QRegion::QRegionData::QRegionData()
extern "C" Q_DECL_EXPORT
QRegion::QRegionData *ritual_ZN7QRegion11QRegionDataC1Ev() {
  return new QRegion::QRegionData();
}

//  reads the data member QRegionPrivate * QRegion::QRegionData::qt_rgn
extern "C" Q_DECL_EXPORT
QRegionPrivate *ritual_get_7QRegion11QRegionData6qt_rgn(
    QRegion::QRegionData *self) {
  return self->qt_rgn;
}

//  writes the data member QRegionPrivate * QRegion::QRegionData::qt_rgn
extern "C" Q_DECL_EXPORT
void ritual_set_7QRegion11QRegionData6qt_rgn(
    QRegion::QRegionData *self,
    QRegionPrivate *value) {
  self->qt_rgn = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRegion::QRegionData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRegion_QRegionData() {
  return new QMetaType(QMetaType::fromType<QRegion::QRegionData>());
}
