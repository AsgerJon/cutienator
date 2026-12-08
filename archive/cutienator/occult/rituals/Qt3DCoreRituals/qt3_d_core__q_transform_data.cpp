//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qtransform_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qtransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::QTransformData::~QTransformData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QTransformDataD1Ev(Qt3DCore::QTransformData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qquaternion.h>
#include <QtGui/qvectornd.h>

//  Qt3DCore::QTransformData::QTransformData()
extern "C" Q_DECL_EXPORT
Qt3DCore::QTransformData *ritual_ZN8Qt3DCore14QTransformDataC1Ev() {
  return new Qt3DCore::QTransformData();
}

//  Qt3DCore::QTransformData::QTransformData(const Qt3DCore::QTransformData
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QTransformData *ritual_ZN8Qt3DCore14QTransformDataC1ERKS0_(
    const Qt3DCore::QTransformData *other) {
  return new Qt3DCore::QTransformData(*other);
}

//  reads the data member QQuaternion Qt3DCore::QTransformData::rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_8Qt3DCore14QTransformData8rotation(
    Qt3DCore::QTransformData *self) {
  return &self->rotation;
}

//  writes the data member QQuaternion Qt3DCore::QTransformData::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QTransformData8rotation(
    Qt3DCore::QTransformData *self,
    const QQuaternion *value) {
  self->rotation = *value;
}

//  reads the data member QVector3D Qt3DCore::QTransformData::scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore14QTransformData5scale(
    Qt3DCore::QTransformData *self) {
  return &self->scale;
}

//  writes the data member QVector3D Qt3DCore::QTransformData::scale
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QTransformData5scale(
    Qt3DCore::QTransformData *self,
    const QVector3D *value) {
  self->scale = *value;
}

//  reads the data member QVector3D Qt3DCore::QTransformData::translation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore14QTransformData11translation(
    Qt3DCore::QTransformData *self) {
  return &self->translation;
}

//  writes the data member QVector3D Qt3DCore::QTransformData::translation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QTransformData11translation(
    Qt3DCore::QTransformData *self,
    const QVector3D *value) {
  self->translation = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QTransformData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QTransformData() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QTransformData>());
}
