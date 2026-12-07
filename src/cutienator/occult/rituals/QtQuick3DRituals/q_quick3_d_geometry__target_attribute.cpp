//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/qquick3dgeometry.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3D/qquick3dgeometry.h>

//  QQuick3DGeometry::TargetAttribute::~TargetAttribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DGeometry15TargetAttributeD1Ev(
    QQuick3DGeometry::TargetAttribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DGeometry::TargetAttribute::TargetAttribute()
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::TargetAttribute *ritual_ZN16QQuick3DGeometry15TargetAttributeC1Ev() {
  return new QQuick3DGeometry::TargetAttribute();
}

//  QQuick3DGeometry::TargetAttribute::TargetAttribute(const
//      QQuick3DGeometry::TargetAttribute &other)
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::TargetAttribute *ritual_ZN16QQuick3DGeometry15TargetAttributeC1ERKS0_(
    const QQuick3DGeometry::TargetAttribute *other) {
  return new QQuick3DGeometry::TargetAttribute(*other);
}

//  reads the data member quint32 QQuick3DGeometry::TargetAttribute::targetId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QQuick3DGeometry15TargetAttribute8targetId(
    QQuick3DGeometry::TargetAttribute *self) {
  return self->targetId;
}

//  writes the data member quint32
//      QQuick3DGeometry::TargetAttribute::targetId
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DGeometry15TargetAttribute8targetId(
    QQuick3DGeometry::TargetAttribute *self,
    quint32 value) {
  self->targetId = value;
}

//  reads the data member Attribute QQuick3DGeometry::TargetAttribute::attr
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::Attribute *ritual_get_16QQuick3DGeometry15TargetAttribute4attr(
    QQuick3DGeometry::TargetAttribute *self) {
  return &self->attr;
}

//  writes the data member Attribute QQuick3DGeometry::TargetAttribute::attr
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DGeometry15TargetAttribute4attr(
    QQuick3DGeometry::TargetAttribute *self,
    const QQuick3DGeometry::Attribute *value) {
  self->attr = *value;
}

//  reads the data member int QQuick3DGeometry::TargetAttribute::stride
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuick3DGeometry15TargetAttribute6stride(
    QQuick3DGeometry::TargetAttribute *self) {
  return self->stride;
}

//  writes the data member int QQuick3DGeometry::TargetAttribute::stride
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DGeometry15TargetAttribute6stride(
    QQuick3DGeometry::TargetAttribute *self,
    int value) {
  self->stride = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DGeometry::TargetAttribute, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DGeometry_TargetAttribute() {
  return new QMetaType(QMetaType::fromType<QQuick3DGeometry::TargetAttribute>());
}
