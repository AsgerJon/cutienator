//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DHelpe
//  rs/6.12.0/QtQuick3DHelpers/private/extrudedtextgeometry_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/private/extrudedtextgeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtGui/qvectornd.h>

//  ExtrudedTextGeometry::GeometryData::GeometryData()
extern "C" Q_DECL_EXPORT
ExtrudedTextGeometry::GeometryData *ritual_ZN20ExtrudedTextGeometry12GeometryDataC1Ev() {
  return new ExtrudedTextGeometry::GeometryData();
}

//  reads the data member QByteArray
//      ExtrudedTextGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20ExtrudedTextGeometry12GeometryData10vertexData(
    ExtrudedTextGeometry::GeometryData *self) {
  return &self->vertexData;
}

//  writes the data member QByteArray
//      ExtrudedTextGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
void ritual_set_20ExtrudedTextGeometry12GeometryData10vertexData(
    ExtrudedTextGeometry::GeometryData *self,
    const QByteArray *value) {
  self->vertexData = *value;
}

//  reads the data member QByteArray
//      ExtrudedTextGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20ExtrudedTextGeometry12GeometryData9indexData(
    ExtrudedTextGeometry::GeometryData *self) {
  return &self->indexData;
}

//  writes the data member QByteArray
//      ExtrudedTextGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
void ritual_set_20ExtrudedTextGeometry12GeometryData9indexData(
    ExtrudedTextGeometry::GeometryData *self,
    const QByteArray *value) {
  self->indexData = *value;
}

//  reads the data member QVector3D
//      ExtrudedTextGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20ExtrudedTextGeometry12GeometryData9boundsMin(
    ExtrudedTextGeometry::GeometryData *self) {
  return &self->boundsMin;
}

//  writes the data member QVector3D
//      ExtrudedTextGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
void ritual_set_20ExtrudedTextGeometry12GeometryData9boundsMin(
    ExtrudedTextGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMin = *value;
}

//  reads the data member QVector3D
//      ExtrudedTextGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20ExtrudedTextGeometry12GeometryData9boundsMax(
    ExtrudedTextGeometry::GeometryData *self) {
  return &self->boundsMax;
}

//  writes the data member QVector3D
//      ExtrudedTextGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
void ritual_set_20ExtrudedTextGeometry12GeometryData9boundsMax(
    ExtrudedTextGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMax = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  ExtrudedTextGeometry::GeometryData::~GeometryData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20ExtrudedTextGeometry12GeometryDataD1Ev(
    ExtrudedTextGeometry::GeometryData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ExtrudedTextGeometry::GeometryData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ExtrudedTextGeometry_GeometryData() {
  return new QMetaType(QMetaType::fromType<ExtrudedTextGeometry::GeometryData>());
}
