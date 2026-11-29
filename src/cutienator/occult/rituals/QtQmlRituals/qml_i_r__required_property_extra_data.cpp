//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h>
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
