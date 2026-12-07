//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/torusgeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/private/torusgeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtGui/qvectornd.h>

//  TorusGeometry::GeometryData::GeometryData()
extern "C" Q_DECL_EXPORT
TorusGeometry::GeometryData *ritual_ZN13TorusGeometry12GeometryDataC1Ev() {
  return new TorusGeometry::GeometryData();
}

//  reads the data member QByteArray TorusGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13TorusGeometry12GeometryData10vertexData(
    TorusGeometry::GeometryData *self) {
  return &self->vertexData;
}

//  writes the data member QByteArray TorusGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
void ritual_set_13TorusGeometry12GeometryData10vertexData(
    TorusGeometry::GeometryData *self,
    const QByteArray *value) {
  self->vertexData = *value;
}

//  reads the data member QByteArray TorusGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13TorusGeometry12GeometryData9indexData(
    TorusGeometry::GeometryData *self) {
  return &self->indexData;
}

//  writes the data member QByteArray TorusGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
void ritual_set_13TorusGeometry12GeometryData9indexData(
    TorusGeometry::GeometryData *self,
    const QByteArray *value) {
  self->indexData = *value;
}

//  reads the data member QVector3D TorusGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13TorusGeometry12GeometryData9boundsMin(
    TorusGeometry::GeometryData *self) {
  return &self->boundsMin;
}

//  writes the data member QVector3D TorusGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
void ritual_set_13TorusGeometry12GeometryData9boundsMin(
    TorusGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMin = *value;
}

//  reads the data member QVector3D TorusGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13TorusGeometry12GeometryData9boundsMax(
    TorusGeometry::GeometryData *self) {
  return &self->boundsMax;
}

//  writes the data member QVector3D TorusGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
void ritual_set_13TorusGeometry12GeometryData9boundsMax(
    TorusGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMax = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  TorusGeometry::GeometryData::~GeometryData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13TorusGeometry12GeometryDataD1Ev(
    TorusGeometry::GeometryData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of TorusGeometry::GeometryData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_TorusGeometry_GeometryData() {
  return new QMetaType(QMetaType::fromType<TorusGeometry::GeometryData>());
}
