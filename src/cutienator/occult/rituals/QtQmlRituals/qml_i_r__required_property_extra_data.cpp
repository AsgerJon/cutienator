//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QmlIR::RequiredPropertyExtraData::~RequiredPropertyExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR25RequiredPropertyExtraDataD1Ev(
    QmlIR::RequiredPropertyExtraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QmlIR::RequiredPropertyExtraData::RequiredPropertyExtraData()
extern "C" Q_DECL_EXPORT
QmlIR::RequiredPropertyExtraData *ritual_ZN5QmlIR25RequiredPropertyExtraDataC1Ev() {
  return new QmlIR::RequiredPropertyExtraData();
}

//  QmlIR::RequiredPropertyExtraData::RequiredPropertyExtraData(const
//      QmlIR::RequiredPropertyExtraData &other)
extern "C" Q_DECL_EXPORT
QmlIR::RequiredPropertyExtraData *ritual_ZN5QmlIR25RequiredPropertyExtraDataC1ERKS0_(
    const QmlIR::RequiredPropertyExtraData *other) {
  return new QmlIR::RequiredPropertyExtraData(*other);
}

//  reads the data member RequiredPropertyExtraData *
//      QmlIR::RequiredPropertyExtraData::next
extern "C" Q_DECL_EXPORT
QmlIR::RequiredPropertyExtraData *ritual_get_5QmlIR25RequiredPropertyExtraData4next(
    QmlIR::RequiredPropertyExtraData *self) {
  return self->next;
}

//  writes the data member RequiredPropertyExtraData *
//      QmlIR::RequiredPropertyExtraData::next
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR25RequiredPropertyExtraData4next(
    QmlIR::RequiredPropertyExtraData *self,
    QmlIR::RequiredPropertyExtraData *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::RequiredPropertyExtraData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_RequiredPropertyExtraData() {
  return new QMetaType(QMetaType::fromType<QmlIR::RequiredPropertyExtraData>());
}
