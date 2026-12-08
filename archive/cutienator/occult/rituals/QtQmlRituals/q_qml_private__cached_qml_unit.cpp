//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::CachedQmlUnit::~CachedQmlUnit()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate13CachedQmlUnitD1Ev(
    QQmlPrivate::CachedQmlUnit *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPrivate::CachedQmlUnit::CachedQmlUnit()
extern "C" Q_DECL_EXPORT
QQmlPrivate::CachedQmlUnit *ritual_ZN11QQmlPrivate13CachedQmlUnitC1Ev() {
  return new QQmlPrivate::CachedQmlUnit();
}

//  QQmlPrivate::CachedQmlUnit::CachedQmlUnit(const
//      QQmlPrivate::CachedQmlUnit &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::CachedQmlUnit *ritual_ZN11QQmlPrivate13CachedQmlUnitC1ERKS0_(
    const QQmlPrivate::CachedQmlUnit *other) {
  return new QQmlPrivate::CachedQmlUnit(*other);
}

//  reads the data member const QV4::CompiledData::Unit *
//      QQmlPrivate::CachedQmlUnit::qmlData
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Unit *ritual_get_11QQmlPrivate13CachedQmlUnit7qmlData(
    QQmlPrivate::CachedQmlUnit *self) {
  return self->qmlData;
}

//  writes the data member const QV4::CompiledData::Unit *
//      QQmlPrivate::CachedQmlUnit::qmlData
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate13CachedQmlUnit7qmlData(
    QQmlPrivate::CachedQmlUnit *self,
    const QV4::CompiledData::Unit *value) {
  self->qmlData = value;
}

//  reads the data member const AOTCompiledFunction *
//      QQmlPrivate::CachedQmlUnit::aotCompiledFunctions
extern "C" Q_DECL_EXPORT
const QQmlPrivate::AOTCompiledFunction *ritual_get_11QQmlPrivate13CachedQmlUnit20aotCompiledFunctions(
    QQmlPrivate::CachedQmlUnit *self) {
  return self->aotCompiledFunctions;
}

//  writes the data member const AOTCompiledFunction *
//      QQmlPrivate::CachedQmlUnit::aotCompiledFunctions
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate13CachedQmlUnit20aotCompiledFunctions(
    QQmlPrivate::CachedQmlUnit *self,
    const QQmlPrivate::AOTCompiledFunction *value) {
  self->aotCompiledFunctions = value;
}

//  reads the data member QV4::CompiledData::LookupValidationFn
//      QQmlPrivate::CachedQmlUnit::validateLookupSignatures
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate13CachedQmlUnit24validateLookupSignatures(
    QQmlPrivate::CachedQmlUnit *self) {
  return reinterpret_cast<void *>(self->validateLookupSignatures);
}

//  writes the data member QV4::CompiledData::LookupValidationFn
//      QQmlPrivate::CachedQmlUnit::validateLookupSignatures
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate13CachedQmlUnit24validateLookupSignatures(
    QQmlPrivate::CachedQmlUnit *self,
    void *value) {
  self->validateLookupSignatures = reinterpret_cast<QV4::CompiledData::LookupValidationFn>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPrivate::CachedQmlUnit, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_CachedQmlUnit() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::CachedQmlUnit>());
}
