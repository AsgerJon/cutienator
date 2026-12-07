//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirloader_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlIRLoader::QQmlIRLoader(const QV4::CompiledData::Unit *unit,
//      QmlIR::Document *output)
extern "C" Q_DECL_EXPORT
QQmlIRLoader *ritual_ZN12QQmlIRLoaderC1EPKN3QV412CompiledData4UnitEPN5QmlIR8DocumentE(
    const QV4::CompiledData::Unit *unit,
    QmlIR::Document *output) {
  return new QQmlIRLoader(unit, output);
}

//  void QQmlIRLoader::load()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlIRLoader4loadEv(QQmlIRLoader *self) {
  self->load();
}

//  QmlIR::Object *QQmlIRLoader::loadObject(const QV4::CompiledData::Object
//      *serializedObject)
extern "C" Q_DECL_EXPORT
QmlIR::Object *ritual_ZN12QQmlIRLoader10loadObjectEPKN3QV412CompiledData6ObjectE(
    QQmlIRLoader *self,
    const QV4::CompiledData::Object *serializedObject) {
  return self->loadObject(serializedObject);
}

//  QQmlIRLoader::~QQmlIRLoader()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlIRLoaderD1Ev(QQmlIRLoader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlIRLoader::QQmlIRLoader(const QQmlIRLoader &other)
extern "C" Q_DECL_EXPORT
QQmlIRLoader *ritual_ZN12QQmlIRLoaderC1ERKS_(const QQmlIRLoader *other) {
  return new QQmlIRLoader(*other);
}

//  reads the data member const QV4::CompiledData::Unit * QQmlIRLoader::unit
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Unit *ritual_get_12QQmlIRLoader4unit(
    QQmlIRLoader *self) {
  return self->unit;
}

//  writes the data member const QV4::CompiledData::Unit * QQmlIRLoader::unit
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlIRLoader4unit(
    QQmlIRLoader *self,
    const QV4::CompiledData::Unit *value) {
  self->unit = value;
}

//  reads the data member QmlIR::Document * QQmlIRLoader::output
extern "C" Q_DECL_EXPORT
QmlIR::Document *ritual_get_12QQmlIRLoader6output(QQmlIRLoader *self) {
  return self->output;
}

//  writes the data member QmlIR::Document * QQmlIRLoader::output
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlIRLoader6output(
    QQmlIRLoader *self,
    QmlIR::Document *value) {
  self->output = value;
}

//  reads the data member QQmlJS::MemoryPool * QQmlIRLoader::pool
extern "C" Q_DECL_EXPORT
QQmlJS::MemoryPool *ritual_get_12QQmlIRLoader4pool(QQmlIRLoader *self) {
  return self->pool;
}

//  writes the data member QQmlJS::MemoryPool * QQmlIRLoader::pool
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlIRLoader4pool(
    QQmlIRLoader *self,
    QQmlJS::MemoryPool *value) {
  self->pool = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlIRLoader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlIRLoader() {
  return new QMetaType(QMetaType::fromType<QQmlIRLoader>());
}
