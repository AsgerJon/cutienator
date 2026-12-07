//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/capsulegeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/private/capsulegeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtGui/qvectornd.h>

//  CapsuleGeometry::GeometryData::GeometryData()
extern "C" Q_DECL_EXPORT
CapsuleGeometry::GeometryData *ritual_ZN15CapsuleGeometry12GeometryDataC1Ev() {
  return new CapsuleGeometry::GeometryData();
}

//  reads the data member QByteArray
//      CapsuleGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15CapsuleGeometry12GeometryData10vertexData(
    CapsuleGeometry::GeometryData *self) {
  return &self->vertexData;
}

//  writes the data member QByteArray
//      CapsuleGeometry::GeometryData::vertexData
extern "C" Q_DECL_EXPORT
void ritual_set_15CapsuleGeometry12GeometryData10vertexData(
    CapsuleGeometry::GeometryData *self,
    const QByteArray *value) {
  self->vertexData = *value;
}

//  reads the data member QByteArray CapsuleGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15CapsuleGeometry12GeometryData9indexData(
    CapsuleGeometry::GeometryData *self) {
  return &self->indexData;
}

//  writes the data member QByteArray
//      CapsuleGeometry::GeometryData::indexData
extern "C" Q_DECL_EXPORT
void ritual_set_15CapsuleGeometry12GeometryData9indexData(
    CapsuleGeometry::GeometryData *self,
    const QByteArray *value) {
  self->indexData = *value;
}

//  reads the data member QVector3D CapsuleGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_15CapsuleGeometry12GeometryData9boundsMin(
    CapsuleGeometry::GeometryData *self) {
  return &self->boundsMin;
}

//  writes the data member QVector3D CapsuleGeometry::GeometryData::boundsMin
extern "C" Q_DECL_EXPORT
void ritual_set_15CapsuleGeometry12GeometryData9boundsMin(
    CapsuleGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMin = *value;
}

//  reads the data member QVector3D CapsuleGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_15CapsuleGeometry12GeometryData9boundsMax(
    CapsuleGeometry::GeometryData *self) {
  return &self->boundsMax;
}

//  writes the data member QVector3D CapsuleGeometry::GeometryData::boundsMax
extern "C" Q_DECL_EXPORT
void ritual_set_15CapsuleGeometry12GeometryData9boundsMax(
    CapsuleGeometry::GeometryData *self,
    const QVector3D *value) {
  self->boundsMax = *value;
}

//  reads the data member uint32_t CapsuleGeometry::GeometryData::stride
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_15CapsuleGeometry12GeometryData6stride(
    CapsuleGeometry::GeometryData *self) {
  return self->stride;
}

//  writes the data member uint32_t CapsuleGeometry::GeometryData::stride
extern "C" Q_DECL_EXPORT
void ritual_set_15CapsuleGeometry12GeometryData6stride(
    CapsuleGeometry::GeometryData *self,
    uint32_t value) {
  self->stride = value;
}

//  reads the data member uint32_t
//      CapsuleGeometry::GeometryData::strideNormal
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_15CapsuleGeometry12GeometryData12strideNormal(
    CapsuleGeometry::GeometryData *self) {
  return self->strideNormal;
}

//  writes the data member uint32_t
//      CapsuleGeometry::GeometryData::strideNormal
extern "C" Q_DECL_EXPORT
void ritual_set_15CapsuleGeometry12GeometryData12strideNormal(
    CapsuleGeometry::GeometryData *self,
    uint32_t value) {
  self->strideNormal = value;
}

//  reads the data member uint32_t CapsuleGeometry::GeometryData::strideUV
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_15CapsuleGeometry12GeometryData8strideUV(
    CapsuleGeometry::GeometryData *self) {
  return self->strideUV;
}

//  writes the data member uint32_t CapsuleGeometry::GeometryData::strideUV
extern "C" Q_DECL_EXPORT
void ritual_set_15CapsuleGeometry12GeometryData8strideUV(
    CapsuleGeometry::GeometryData *self,
    uint32_t value) {
  self->strideUV = value;
}

//  reads the data member bool CapsuleGeometry::GeometryData::enableNormals
extern "C" Q_DECL_EXPORT
bool ritual_get_15CapsuleGeometry12GeometryData13enableNormals(
    CapsuleGeometry::GeometryData *self) {
  return self->enableNormals;
}

//  writes the data member bool CapsuleGeometry::GeometryData::enableNormals
extern "C" Q_DECL_EXPORT
void ritual_set_15CapsuleGeometry12GeometryData13enableNormals(
    CapsuleGeometry::GeometryData *self,
    bool value) {
  self->enableNormals = value;
}

//  reads the data member bool CapsuleGeometry::GeometryData::enableUV
extern "C" Q_DECL_EXPORT
bool ritual_get_15CapsuleGeometry12GeometryData8enableUV(
    CapsuleGeometry::GeometryData *self) {
  return self->enableUV;
}

//  writes the data member bool CapsuleGeometry::GeometryData::enableUV
extern "C" Q_DECL_EXPORT
void ritual_set_15CapsuleGeometry12GeometryData8enableUV(
    CapsuleGeometry::GeometryData *self,
    bool value) {
  self->enableUV = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  CapsuleGeometry::GeometryData::~GeometryData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15CapsuleGeometry12GeometryDataD1Ev(
    CapsuleGeometry::GeometryData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CapsuleGeometry::GeometryData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CapsuleGeometry_GeometryData() {
  return new QMetaType(QMetaType::fromType<CapsuleGeometry::GeometryData>());
}
