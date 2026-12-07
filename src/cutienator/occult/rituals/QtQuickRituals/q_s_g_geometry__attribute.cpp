//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsggeometry.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>

//  Attribute QSGGeometry::Attribute::create(int pos, int tupleSize, int
//      primitiveType, bool isPosition)
extern "C" Q_DECL_EXPORT
QSGGeometry::Attribute *ritual_ZN11QSGGeometry9Attribute6createEiiib(
    int pos,
    int tupleSize,
    int primitiveType,
    bool isPosition) {
  return new QSGGeometry::Attribute(
      QSGGeometry::Attribute::create(
          pos,
          tupleSize,
          primitiveType,
          isPosition));
}

//  Attribute QSGGeometry::Attribute::createWithAttributeType(int pos, int
//      tupleSize, int primitiveType, AttributeType attributeType)
extern "C" Q_DECL_EXPORT
QSGGeometry::Attribute *ritual_ZN11QSGGeometry9Attribute23createWithAttributeTypeEiiiNS_13AttributeTypeE(
    int pos,
    int tupleSize,
    int primitiveType,
    QSGGeometry::AttributeType attributeType) {
  return new QSGGeometry::Attribute(
      QSGGeometry::Attribute::createWithAttributeType(
          pos,
          tupleSize,
          primitiveType,
          attributeType));
}

//  QSGGeometry::Attribute::~Attribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry9AttributeD1Ev(QSGGeometry::Attribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGGeometry::Attribute::Attribute()
extern "C" Q_DECL_EXPORT
QSGGeometry::Attribute *ritual_ZN11QSGGeometry9AttributeC1Ev() {
  return new QSGGeometry::Attribute();
}

//  QSGGeometry::Attribute::Attribute(const QSGGeometry::Attribute &other)
extern "C" Q_DECL_EXPORT
QSGGeometry::Attribute *ritual_ZN11QSGGeometry9AttributeC1ERKS0_(
    const QSGGeometry::Attribute *other) {
  return new QSGGeometry::Attribute(*other);
}

//  reads the data member int QSGGeometry::Attribute::position
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry9Attribute8position(
    QSGGeometry::Attribute *self) {
  return self->position;
}

//  writes the data member int QSGGeometry::Attribute::position
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry9Attribute8position(
    QSGGeometry::Attribute *self,
    int value) {
  self->position = value;
}

//  reads the data member int QSGGeometry::Attribute::tupleSize
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry9Attribute9tupleSize(
    QSGGeometry::Attribute *self) {
  return self->tupleSize;
}

//  writes the data member int QSGGeometry::Attribute::tupleSize
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry9Attribute9tupleSize(
    QSGGeometry::Attribute *self,
    int value) {
  self->tupleSize = value;
}

//  reads the data member int QSGGeometry::Attribute::type
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry9Attribute4type(QSGGeometry::Attribute *self) {
  return self->type;
}

//  writes the data member int QSGGeometry::Attribute::type
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry9Attribute4type(
    QSGGeometry::Attribute *self,
    int value) {
  self->type = value;
}

//  reads the data member uint QSGGeometry::Attribute::isVertexCoordinate
extern "C" Q_DECL_EXPORT
uint ritual_get_11QSGGeometry9Attribute18isVertexCoordinate(
    QSGGeometry::Attribute *self) {
  return self->isVertexCoordinate;
}

//  writes the data member uint QSGGeometry::Attribute::isVertexCoordinate
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry9Attribute18isVertexCoordinate(
    QSGGeometry::Attribute *self,
    uint value) {
  self->isVertexCoordinate = value;
}

//  reads the data member AttributeType QSGGeometry::Attribute::attributeType
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeType ritual_get_11QSGGeometry9Attribute13attributeType(
    QSGGeometry::Attribute *self) {
  return self->attributeType;
}

//  writes the data member AttributeType
//      QSGGeometry::Attribute::attributeType
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry9Attribute13attributeType(
    QSGGeometry::Attribute *self,
    QSGGeometry::AttributeType value) {
  self->attributeType = value;
}

//  reads the data member uint QSGGeometry::Attribute::reserved
extern "C" Q_DECL_EXPORT
uint ritual_get_11QSGGeometry9Attribute8reserved(
    QSGGeometry::Attribute *self) {
  return self->reserved;
}

//  writes the data member uint QSGGeometry::Attribute::reserved
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry9Attribute8reserved(
    QSGGeometry::Attribute *self,
    uint value) {
  self->reserved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGeometry::Attribute, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGeometry_Attribute() {
  return new QMetaType(QMetaType::fromType<QSGGeometry::Attribute>());
}
