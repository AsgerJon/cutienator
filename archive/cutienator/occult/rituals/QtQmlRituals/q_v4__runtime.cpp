//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4runtimeapi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QHash>

//  QHash<const void *, const char *> QV4::Runtime::symbolTable()
extern "C" Q_DECL_EXPORT
QHash<const void *, const char *> *ritual_ZN3QV47Runtime11symbolTableEv() {
  return new QHash<const void *, const char *>(QV4::Runtime::symbolTable());
}

//  QV4::Runtime::~Runtime()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47RuntimeD1Ev(QV4::Runtime *self) {
  delete self;
}

//  a QHash<const void *, const char *> a ritual of QV4::Runtime gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QV4_Runtime__QHash_const_void_const_char(
    QHash<const void *, const char *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::Runtime()
extern "C" Q_DECL_EXPORT
QV4::Runtime *ritual_ZN3QV47RuntimeC1Ev() {
  return new QV4::Runtime();
}

//  QV4::Runtime::Runtime(const QV4::Runtime &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime *ritual_ZN3QV47RuntimeC1ERKS0_(const QV4::Runtime *other) {
  return new QV4::Runtime(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Runtime, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Runtime() {
  return new QMetaType(QMetaType::fromType<QV4::Runtime>());
}
