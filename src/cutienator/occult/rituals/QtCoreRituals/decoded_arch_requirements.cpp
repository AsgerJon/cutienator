//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qplugin_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qplugin_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(DecodedArchRequirements r1, DecodedArchRequirements r2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12_GLOBAL__N_1eqENS_23DecodedArchRequirementsES0_(
    const DecodedArchRequirements *r1,
    const DecodedArchRequirements *r2) {
  return operator==(*r1, *r2);
}

//  DecodedArchRequirements::~DecodedArchRequirements()
extern "C" Q_DECL_EXPORT
void ritual_ZN12_GLOBAL__N_123DecodedArchRequirementsD1Ev(
    DecodedArchRequirements *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  DecodedArchRequirements::DecodedArchRequirements()
extern "C" Q_DECL_EXPORT
DecodedArchRequirements *ritual_ZN12_GLOBAL__N_123DecodedArchRequirementsC1Ev() {
  return new DecodedArchRequirements();
}

//  DecodedArchRequirements::DecodedArchRequirements(const
//      DecodedArchRequirements &other)
extern "C" Q_DECL_EXPORT
DecodedArchRequirements *ritual_ZN12_GLOBAL__N_123DecodedArchRequirementsC1ERKS0_(
    const DecodedArchRequirements *other) {
  return new DecodedArchRequirements(*other);
}

//  reads the data member quint8 DecodedArchRequirements::level
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12_GLOBAL__N_123DecodedArchRequirements5level(
    DecodedArchRequirements *self) {
  return self->level;
}

//  writes the data member quint8 DecodedArchRequirements::level
extern "C" Q_DECL_EXPORT
void ritual_set_12_GLOBAL__N_123DecodedArchRequirements5level(
    DecodedArchRequirements *self,
    quint8 value) {
  self->level = value;
}

//  reads the data member bool DecodedArchRequirements::isDebug
extern "C" Q_DECL_EXPORT
bool ritual_get_12_GLOBAL__N_123DecodedArchRequirements7isDebug(
    DecodedArchRequirements *self) {
  return self->isDebug;
}

//  writes the data member bool DecodedArchRequirements::isDebug
extern "C" Q_DECL_EXPORT
void ritual_set_12_GLOBAL__N_123DecodedArchRequirements7isDebug(
    DecodedArchRequirements *self,
    bool value) {
  self->isDebug = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DecodedArchRequirements, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DecodedArchRequirements() {
  return new QMetaType(QMetaType::fromType<DecodedArchRequirements>());
}
