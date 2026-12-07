//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompiledData::TypeReference::TypeReference(const Location &loc)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::TypeReference *ritual_ZN3QV412CompiledData13TypeReferenceC1ERKNS0_8LocationE(
    const QV4::CompiledData::Location *loc) {
  return new QV4::CompiledData::TypeReference(*loc);
}

//  QV4::CompiledData::TypeReference::~TypeReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData13TypeReferenceD1Ev(
    QV4::CompiledData::TypeReference *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::TypeReference::TypeReference(const
//      QV4::CompiledData::TypeReference &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::TypeReference *ritual_ZN3QV412CompiledData13TypeReferenceC1ERKS1_(
    const QV4::CompiledData::TypeReference *other) {
  return new QV4::CompiledData::TypeReference(*other);
}

//  reads the data member Location QV4::CompiledData::TypeReference::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData13TypeReference8location(
    QV4::CompiledData::TypeReference *self) {
  return &self->location;
}

//  writes the data member Location
//      QV4::CompiledData::TypeReference::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData13TypeReference8location(
    QV4::CompiledData::TypeReference *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  reads the data member bool
//      QV4::CompiledData::TypeReference::needsCreation
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV412CompiledData13TypeReference13needsCreation(
    QV4::CompiledData::TypeReference *self) {
  return self->needsCreation;
}

//  writes the data member bool
//      QV4::CompiledData::TypeReference::needsCreation
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData13TypeReference13needsCreation(
    QV4::CompiledData::TypeReference *self,
    bool value) {
  self->needsCreation = value;
}

//  reads the data member bool
//      QV4::CompiledData::TypeReference::errorWhenNotFound
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV412CompiledData13TypeReference17errorWhenNotFound(
    QV4::CompiledData::TypeReference *self) {
  return self->errorWhenNotFound;
}

//  writes the data member bool
//      QV4::CompiledData::TypeReference::errorWhenNotFound
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData13TypeReference17errorWhenNotFound(
    QV4::CompiledData::TypeReference *self,
    bool value) {
  self->errorWhenNotFound = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::TypeReference, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_TypeReference() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::TypeReference>());
}
