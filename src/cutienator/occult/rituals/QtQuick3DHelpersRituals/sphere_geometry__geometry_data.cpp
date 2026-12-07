//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/spheregeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/private/spheregeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtGui/qvectornd.h>

//  SphereGeometry::GeometryData::GeometryData()
extern "C" Q_DECL_EXPORT
SphereGeometry::GeometryData *ritual_ZN14SphereGeometry12GeometryDataC1Ev() {
  return new SphereGeometry::GeometryData();
}

//  reads the data member QByteArray SphereGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14SphereGeometry12GeometryData10vertexData(
    SphereGeometry::GeometryData *self) {
  return &self->vertexData;
}

//  writes the data member QByteArray
//      SphereGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
void ritual_set_14SphereGeometry12GeometryData10vertexData(
    SphereGeometry::GeometryData *self,
    const QByteArray *value) {
  self->vertexData = *value;
}

//  reads the data member QByteArray SphereGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14SphereGeometry12GeometryData9indexData(
    SphereGeometry::GeometryData *self) {
  return &self->indexData;
}

//  writes the data member QByteArray SphereGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
void ritual_set_14SphereGeometry12GeometryData9indexData(
    SphereGeometry::GeometryData *self,
    const QByteArray *value) {
  self->indexData = *value;
}

//  reads the data member QVector3D SphereGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_14SphereGeometry12GeometryData9boundsMin(
    SphereGeometry::GeometryData *self) {
  return &self->boundsMin;
}

//  writes the data member QVector3D SphereGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
void ritual_set_14SphereGeometry12GeometryData9boundsMin(
    SphereGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMin = *value;
}

//  reads the data member QVector3D SphereGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_14SphereGeometry12GeometryData9boundsMax(
    SphereGeometry::GeometryData *self) {
  return &self->boundsMax;
}

//  writes the data member QVector3D SphereGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
void ritual_set_14SphereGeometry12GeometryData9boundsMax(
    SphereGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMax = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  SphereGeometry::GeometryData::~GeometryData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14SphereGeometry12GeometryDataD1Ev(
    SphereGeometry::GeometryData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of SphereGeometry::GeometryData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_SphereGeometry_GeometryData() {
  return new QMetaType(QMetaType::fromType<SphereGeometry::GeometryData>());
}
