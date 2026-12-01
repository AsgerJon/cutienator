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
