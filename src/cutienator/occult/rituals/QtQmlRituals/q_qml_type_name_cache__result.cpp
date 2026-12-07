//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypenamecache_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypenamecache_p.h>
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypeNameCache::Result::Result()
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache::Result *ritual_ZN17QQmlTypeNameCache6ResultC1Ev() {
  return new QQmlTypeNameCache::Result();
}

//  QQmlTypeNameCache::Result::Result(const QQmlImportRef *importNamespace)
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache::Result *ritual_ZN17QQmlTypeNameCache6ResultC1EPK13QQmlImportRef(
    const QQmlImportRef *importNamespace) {
  return new QQmlTypeNameCache::Result(importNamespace);
}

//  QQmlTypeNameCache::Result::Result(const QQmlType &type)
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache::Result *ritual_ZN17QQmlTypeNameCache6ResultC1ERK8QQmlType(
    const QQmlType *type) {
  return new QQmlTypeNameCache::Result(*type);
}

//  QQmlTypeNameCache::Result::Result(int scriptIndex)
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache::Result *ritual_ZN17QQmlTypeNameCache6ResultC1Ei(
    int scriptIndex) {
  return new QQmlTypeNameCache::Result(scriptIndex);
}

//  bool QQmlTypeNameCache::Result::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlTypeNameCache6Result7isValidEv(
    const QQmlTypeNameCache::Result *self) {
  return self->isValid();
}

//  QQmlTypeNameCache::Result::~Result()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlTypeNameCache6ResultD1Ev(
    QQmlTypeNameCache::Result *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlTypeNameCache::Result::Result(const QQmlTypeNameCache::Result &other)
extern "C" Q_DECL_EXPORT
QQmlTypeNameCache::Result *ritual_ZN17QQmlTypeNameCache6ResultC1ERKS0_(
    const QQmlTypeNameCache::Result *other) {
  return new QQmlTypeNameCache::Result(*other);
}

//  reads the data member QQmlType QQmlTypeNameCache::Result::type
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_17QQmlTypeNameCache6Result4type(
    QQmlTypeNameCache::Result *self) {
  return &self->type;
}

//  writes the data member QQmlType QQmlTypeNameCache::Result::type
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlTypeNameCache6Result4type(
    QQmlTypeNameCache::Result *self,
    const QQmlType *value) {
  self->type = *value;
}

//  reads the data member const QQmlImportRef *
//      QQmlTypeNameCache::Result::importNamespace
extern "C" Q_DECL_EXPORT
const QQmlImportRef *ritual_get_17QQmlTypeNameCache6Result15importNamespace(
    QQmlTypeNameCache::Result *self) {
  return self->importNamespace;
}

//  writes the data member const QQmlImportRef *
//      QQmlTypeNameCache::Result::importNamespace
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlTypeNameCache6Result15importNamespace(
    QQmlTypeNameCache::Result *self,
    const QQmlImportRef *value) {
  self->importNamespace = value;
}

//  reads the data member int QQmlTypeNameCache::Result::scriptIndex
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlTypeNameCache6Result11scriptIndex(
    QQmlTypeNameCache::Result *self) {
  return self->scriptIndex;
}

//  writes the data member int QQmlTypeNameCache::Result::scriptIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlTypeNameCache6Result11scriptIndex(
    QQmlTypeNameCache::Result *self,
    int value) {
  self->scriptIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeNameCache::Result, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeNameCache_Result() {
  return new QMetaType(QMetaType::fromType<QQmlTypeNameCache::Result>());
}
