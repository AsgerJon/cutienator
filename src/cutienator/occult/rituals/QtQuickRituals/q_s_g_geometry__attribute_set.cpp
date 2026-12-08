//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsggeometry.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>
#include <QtCore/qmetatype.h>

//  QSGGeometry::AttributeSet::AttributeSet()
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeSet *ritual_ZN11QSGGeometry12AttributeSetC1Ev() {
  return new QSGGeometry::AttributeSet();
}

//  QSGGeometry::AttributeSet::AttributeSet(const QSGGeometry::AttributeSet
//      &other)
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeSet *ritual_ZN11QSGGeometry12AttributeSetC1ERKS0_(
    const QSGGeometry::AttributeSet *other) {
  return new QSGGeometry::AttributeSet(*other);
}

//  QSGGeometry::AttributeSet::~AttributeSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry12AttributeSetD1Ev(
    QSGGeometry::AttributeSet *self) {
  delete self;
}

//  reads the data member int QSGGeometry::AttributeSet::count
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry12AttributeSet5count(
    QSGGeometry::AttributeSet *self) {
  return self->count;
}

//  writes the data member int QSGGeometry::AttributeSet::count
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry12AttributeSet5count(
    QSGGeometry::AttributeSet *self,
    int value) {
  self->count = value;
}

//  reads the data member int QSGGeometry::AttributeSet::stride
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry12AttributeSet6stride(
    QSGGeometry::AttributeSet *self) {
  return self->stride;
}

//  writes the data member int QSGGeometry::AttributeSet::stride
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry12AttributeSet6stride(
    QSGGeometry::AttributeSet *self,
    int value) {
  self->stride = value;
}

//  reads the data member const Attribute *
//      QSGGeometry::AttributeSet::attributes
extern "C" Q_DECL_EXPORT
const QSGGeometry::Attribute *ritual_get_11QSGGeometry12AttributeSet10attributes(
    QSGGeometry::AttributeSet *self) {
  return self->attributes;
}

//  writes the data member const Attribute *
//      QSGGeometry::AttributeSet::attributes
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry12AttributeSet10attributes(
    QSGGeometry::AttributeSet *self,
    const QSGGeometry::Attribute *value) {
  self->attributes = value;
}

//  the QMetaType of QSGGeometry::AttributeSet, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGeometry_AttributeSet() {
  return new QMetaType(QMetaType::fromType<QSGGeometry::AttributeSet>());
}
