//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/qquick3dgeometry.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3D/qquick3dgeometry.h>

//  QQuick3DGeometry::Attribute::~Attribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DGeometry9AttributeD1Ev(
    QQuick3DGeometry::Attribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DGeometry::Attribute::Attribute()
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::Attribute *ritual_ZN16QQuick3DGeometry9AttributeC1Ev() {
  return new QQuick3DGeometry::Attribute();
}

//  QQuick3DGeometry::Attribute::Attribute(const QQuick3DGeometry::Attribute
//      &other)
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::Attribute *ritual_ZN16QQuick3DGeometry9AttributeC1ERKS0_(
    const QQuick3DGeometry::Attribute *other) {
  return new QQuick3DGeometry::Attribute(*other);
}

//  reads the data member Semantic QQuick3DGeometry::Attribute::semantic
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::Attribute::Semantic ritual_get_16QQuick3DGeometry9Attribute8semantic(
    QQuick3DGeometry::Attribute *self) {
  return self->semantic;
}

//  writes the data member Semantic QQuick3DGeometry::Attribute::semantic
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DGeometry9Attribute8semantic(
    QQuick3DGeometry::Attribute *self,
    QQuick3DGeometry::Attribute::Semantic value) {
  self->semantic = value;
}

//  reads the data member int QQuick3DGeometry::Attribute::offset
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuick3DGeometry9Attribute6offset(
    QQuick3DGeometry::Attribute *self) {
  return self->offset;
}

//  writes the data member int QQuick3DGeometry::Attribute::offset
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DGeometry9Attribute6offset(
    QQuick3DGeometry::Attribute *self,
    int value) {
  self->offset = value;
}

//  reads the data member ComponentType
//      QQuick3DGeometry::Attribute::componentType
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::Attribute::ComponentType ritual_get_16QQuick3DGeometry9Attribute13componentType(
    QQuick3DGeometry::Attribute *self) {
  return self->componentType;
}

//  writes the data member ComponentType
//      QQuick3DGeometry::Attribute::componentType
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DGeometry9Attribute13componentType(
    QQuick3DGeometry::Attribute *self,
    QQuick3DGeometry::Attribute::ComponentType value) {
  self->componentType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DGeometry::Attribute, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DGeometry_Attribute() {
  return new QMetaType(QMetaType::fromType<QQuick3DGeometry::Attribute>());
}
