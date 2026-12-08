//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbindingstorage.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbindingstorage.h>
#include <QtCore/qmetatype.h>

//  QBindingStorage::QBindingStorage()
extern "C" Q_DECL_EXPORT
QBindingStorage *ritual_ZN15QBindingStorageC1Ev() {
  return new QBindingStorage();
}

//  QBindingStorage::~QBindingStorage()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBindingStorageD1Ev(QBindingStorage *self) {
  delete self;
}

//  bool QBindingStorage::isEmpty()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QBindingStorage7isEmptyEv(QBindingStorage *self) {
  return self->isEmpty();
}

//  bool QBindingStorage::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QBindingStorage7isValidEv(const QBindingStorage *self) {
  return self->isValid();
}

//  QBindingStorage::QBindingStorage(const QBindingStorage &other)
extern "C" Q_DECL_EXPORT
QBindingStorage *ritual_ZN15QBindingStorageC1ERKS_(
    const QBindingStorage *other) {
  return new QBindingStorage(*other);
}

//  the QMetaType of QBindingStorage, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBindingStorage() {
  return new QMetaType(QMetaType::fromType<QBindingStorage>());
}
