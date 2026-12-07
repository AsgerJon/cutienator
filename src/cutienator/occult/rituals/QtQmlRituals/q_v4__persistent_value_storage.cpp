//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4persistent_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4persistent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::PersistentValueStorage::PersistentValueStorage(ExecutionEngine
//      *engine)
extern "C" Q_DECL_EXPORT
QV4::PersistentValueStorage *ritual_ZN3QV422PersistentValueStorageC1EPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *engine) {
  return new QV4::PersistentValueStorage(engine);
}

//  QV4::PersistentValueStorage::~PersistentValueStorage()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV422PersistentValueStorageD1Ev(
    QV4::PersistentValueStorage *self) {
  delete self;
}

//  Value *QV4::PersistentValueStorage::allocate()
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_ZN3QV422PersistentValueStorage8allocateEv(
    QV4::PersistentValueStorage *self) {
  return self->allocate();
}

//  void QV4::PersistentValueStorage::free(Value *v)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV422PersistentValueStorage4freeEPNS_5ValueE(QV4::Value *v) {
  QV4::PersistentValueStorage::free(v);
}

//  void QV4::PersistentValueStorage::mark(MarkStack *markStack)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV422PersistentValueStorage4markEPNS_9MarkStackE(
    QV4::PersistentValueStorage *self,
    QV4::MarkStack *markStack) {
  self->mark(markStack);
}

//  void QV4::PersistentValueStorage::clearFreePageHint()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV422PersistentValueStorage17clearFreePageHintEv(
    QV4::PersistentValueStorage *self) {
  self->clearFreePageHint();
}

//  ExecutionEngine *QV4::PersistentValueStorage::getEngine(const Value *v)
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_ZN3QV422PersistentValueStorage9getEngineEPKNS_5ValueE(
    const QV4::Value *v) {
  return QV4::PersistentValueStorage::getEngine(v);
}

//  void QV4::PersistentValueStorage::freeUnchecked(Value *v)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV422PersistentValueStorage13freeUncheckedEPNS_5ValueE(
    QV4::Value *v) {
  QV4::PersistentValueStorage::freeUnchecked(v);
}

//  void QV4::PersistentValueStorage::freePage(void *page)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV422PersistentValueStorage8freePageEPv(void *page) {
  QV4::PersistentValueStorage::freePage(page);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::PersistentValueStorage::PersistentValueStorage(const
//      QV4::PersistentValueStorage &other)
extern "C" Q_DECL_EXPORT
QV4::PersistentValueStorage *ritual_ZN3QV422PersistentValueStorageC1ERKS0_(
    const QV4::PersistentValueStorage *other) {
  return new QV4::PersistentValueStorage(*other);
}

//  reads the data member ExecutionEngine *
//      QV4::PersistentValueStorage::engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV422PersistentValueStorage6engine(
    QV4::PersistentValueStorage *self) {
  return self->engine;
}

//  writes the data member ExecutionEngine *
//      QV4::PersistentValueStorage::engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV422PersistentValueStorage6engine(
    QV4::PersistentValueStorage *self,
    QV4::ExecutionEngine *value) {
  self->engine = value;
}

//  reads the data member void * QV4::PersistentValueStorage::firstPage
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV422PersistentValueStorage9firstPage(
    QV4::PersistentValueStorage *self) {
  return self->firstPage;
}

//  writes the data member void * QV4::PersistentValueStorage::firstPage
extern "C" Q_DECL_EXPORT
void ritual_set_3QV422PersistentValueStorage9firstPage(
    QV4::PersistentValueStorage *self,
    void *value) {
  self->firstPage = value;
}

//  reads the data member void * QV4::PersistentValueStorage::freePageHint
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV422PersistentValueStorage12freePageHint(
    QV4::PersistentValueStorage *self) {
  return self->freePageHint;
}

//  writes the data member void * QV4::PersistentValueStorage::freePageHint
extern "C" Q_DECL_EXPORT
void ritual_set_3QV422PersistentValueStorage12freePageHint(
    QV4::PersistentValueStorage *self,
    void *value) {
  self->freePageHint = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::PersistentValueStorage, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_PersistentValueStorage() {
  return new QMetaType(QMetaType::fromType<QV4::PersistentValueStorage>());
}
