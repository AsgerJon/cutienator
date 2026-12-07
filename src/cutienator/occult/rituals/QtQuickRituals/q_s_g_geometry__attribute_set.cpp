//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsggeometry.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>

//  QSGGeometry::AttributeSet::~AttributeSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry12AttributeSetD1Ev(
    QSGGeometry::AttributeSet *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGeometry::AttributeSet, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGeometry_AttributeSet() {
  return new QMetaType(QMetaType::fromType<QSGGeometry::AttributeSet>());
}
