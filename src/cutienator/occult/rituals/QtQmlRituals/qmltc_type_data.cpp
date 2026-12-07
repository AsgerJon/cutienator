//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltcobjectcreationhelper_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltcobjectcreationhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QmltcTypeData::~QmltcTypeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QmltcTypeDataD1Ev(QmltcTypeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QmltcTypeData::QmltcTypeData(const QmltcTypeData &other)
extern "C" Q_DECL_EXPORT
QmltcTypeData *ritual_ZN13QmltcTypeDataC1ERKS_(const QmltcTypeData *other) {
  return new QmltcTypeData(*other);
}

//  reads the data member QQmlType::RegistrationType QmltcTypeData::regType
extern "C" Q_DECL_EXPORT
QQmlType::RegistrationType ritual_get_13QmltcTypeData7regType(
    QmltcTypeData *self) {
  return self->regType;
}

//  writes the data member QQmlType::RegistrationType QmltcTypeData::regType
extern "C" Q_DECL_EXPORT
void ritual_set_13QmltcTypeData7regType(
    QmltcTypeData *self,
    QQmlType::RegistrationType value) {
  self->regType = value;
}

//  reads the data member int QmltcTypeData::allocationSize
extern "C" Q_DECL_EXPORT
int ritual_get_13QmltcTypeData14allocationSize(QmltcTypeData *self) {
  return self->allocationSize;
}

//  writes the data member int QmltcTypeData::allocationSize
extern "C" Q_DECL_EXPORT
void ritual_set_13QmltcTypeData14allocationSize(
    QmltcTypeData *self,
    int value) {
  self->allocationSize = value;
}

//  reads the data member const QMetaObject * QmltcTypeData::metaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_13QmltcTypeData10metaObject(
    QmltcTypeData *self) {
  return self->metaObject;
}

//  writes the data member const QMetaObject * QmltcTypeData::metaObject
extern "C" Q_DECL_EXPORT
void ritual_set_13QmltcTypeData10metaObject(
    QmltcTypeData *self,
    const QMetaObject *value) {
  self->metaObject = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmltcTypeData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmltcTypeData() {
  return new QMetaType(QMetaType::fromType<QmltcTypeData>());
}
