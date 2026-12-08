//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qjoint_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qjoint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::QJointData::~QJointData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore10QJointDataD1Ev(Qt3DCore::QJointData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>
#include <Qt3DCore/qnodeid.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Qt3DCore::QJointData::QJointData()
extern "C" Q_DECL_EXPORT
Qt3DCore::QJointData *ritual_ZN8Qt3DCore10QJointDataC1Ev() {
  return new Qt3DCore::QJointData();
}

//  Qt3DCore::QJointData::QJointData(const Qt3DCore::QJointData &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QJointData *ritual_ZN8Qt3DCore10QJointDataC1ERKS0_(
    const Qt3DCore::QJointData *other) {
  return new Qt3DCore::QJointData(*other);
}

//  reads the data member QMatrix4x4 Qt3DCore::QJointData::inverseBindMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_8Qt3DCore10QJointData17inverseBindMatrix(
    Qt3DCore::QJointData *self) {
  return &self->inverseBindMatrix;
}

//  writes the data member QMatrix4x4 Qt3DCore::QJointData::inverseBindMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10QJointData17inverseBindMatrix(
    Qt3DCore::QJointData *self,
    const QMatrix4x4 *value) {
  self->inverseBindMatrix = *value;
}

//  reads the data member QNodeIdVector Qt3DCore::QJointData::childJointIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_8Qt3DCore10QJointData13childJointIds(
    Qt3DCore::QJointData *self) {
  return &self->childJointIds;
}

//  writes the data member QNodeIdVector Qt3DCore::QJointData::childJointIds
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10QJointData13childJointIds(
    Qt3DCore::QJointData *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->childJointIds = *value;
}

//  reads the data member QQuaternion Qt3DCore::QJointData::rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_8Qt3DCore10QJointData8rotation(
    Qt3DCore::QJointData *self) {
  return &self->rotation;
}

//  writes the data member QQuaternion Qt3DCore::QJointData::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10QJointData8rotation(
    Qt3DCore::QJointData *self,
    const QQuaternion *value) {
  self->rotation = *value;
}

//  reads the data member QVector3D Qt3DCore::QJointData::translation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore10QJointData11translation(
    Qt3DCore::QJointData *self) {
  return &self->translation;
}

//  writes the data member QVector3D Qt3DCore::QJointData::translation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10QJointData11translation(
    Qt3DCore::QJointData *self,
    const QVector3D *value) {
  self->translation = *value;
}

//  reads the data member QVector3D Qt3DCore::QJointData::scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore10QJointData5scale(
    Qt3DCore::QJointData *self) {
  return &self->scale;
}

//  writes the data member QVector3D Qt3DCore::QJointData::scale
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10QJointData5scale(
    Qt3DCore::QJointData *self,
    const QVector3D *value) {
  self->scale = *value;
}

//  reads the data member QString Qt3DCore::QJointData::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_8Qt3DCore10QJointData4name(Qt3DCore::QJointData *self) {
  return new QString(self->name);
}

//  writes the data member QString Qt3DCore::QJointData::name
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore10QJointData4name(
    Qt3DCore::QJointData *self,
    const QString *value) {
  self->name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QJointData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QJointData() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QJointData>());
}
