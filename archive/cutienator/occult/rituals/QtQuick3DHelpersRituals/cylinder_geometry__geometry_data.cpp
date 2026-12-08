//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/cylindergeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/private/cylindergeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtGui/qvectornd.h>

//  CylinderGeometry::GeometryData::GeometryData()
extern "C" Q_DECL_EXPORT
CylinderGeometry::GeometryData *ritual_ZN16CylinderGeometry12GeometryDataC1Ev() {
  return new CylinderGeometry::GeometryData();
}

//  reads the data member QByteArray
//      CylinderGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16CylinderGeometry12GeometryData10vertexData(
    CylinderGeometry::GeometryData *self) {
  return &self->vertexData;
}

//  writes the data member QByteArray
//      CylinderGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
void ritual_set_16CylinderGeometry12GeometryData10vertexData(
    CylinderGeometry::GeometryData *self,
    const QByteArray *value) {
  self->vertexData = *value;
}

//  reads the data member QByteArray
//      CylinderGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16CylinderGeometry12GeometryData9indexData(
    CylinderGeometry::GeometryData *self) {
  return &self->indexData;
}

//  writes the data member QByteArray
//      CylinderGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
void ritual_set_16CylinderGeometry12GeometryData9indexData(
    CylinderGeometry::GeometryData *self,
    const QByteArray *value) {
  self->indexData = *value;
}

//  reads the data member QVector3D CylinderGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CylinderGeometry12GeometryData9boundsMin(
    CylinderGeometry::GeometryData *self) {
  return &self->boundsMin;
}

//  writes the data member QVector3D
//      CylinderGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
void ritual_set_16CylinderGeometry12GeometryData9boundsMin(
    CylinderGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMin = *value;
}

//  reads the data member QVector3D CylinderGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CylinderGeometry12GeometryData9boundsMax(
    CylinderGeometry::GeometryData *self) {
  return &self->boundsMax;
}

//  writes the data member QVector3D
//      CylinderGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
void ritual_set_16CylinderGeometry12GeometryData9boundsMax(
    CylinderGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMax = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  CylinderGeometry::GeometryData::~GeometryData()
extern "C" Q_DECL_EXPORT
void ritual_ZN16CylinderGeometry12GeometryDataD1Ev(
    CylinderGeometry::GeometryData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CylinderGeometry::GeometryData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CylinderGeometry_GeometryData() {
  return new QMetaType(QMetaType::fromType<CylinderGeometry::GeometryData>());
}
