//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QmlIR::Alias::~Alias()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR5AliasD1Ev(QmlIR::Alias *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QmlIR::Alias::Alias()
extern "C" Q_DECL_EXPORT
QmlIR::Alias *ritual_ZN5QmlIR5AliasC1Ev() {
  return new QmlIR::Alias();
}

//  QmlIR::Alias::Alias(const QmlIR::Alias &other)
extern "C" Q_DECL_EXPORT
QmlIR::Alias *ritual_ZN5QmlIR5AliasC1ERKS0_(const QmlIR::Alias *other) {
  return new QmlIR::Alias(*other);
}

//  reads the data member Alias * QmlIR::Alias::next
extern "C" Q_DECL_EXPORT
QmlIR::Alias *ritual_get_5QmlIR5Alias4next(QmlIR::Alias *self) {
  return self->next;
}

//  writes the data member Alias * QmlIR::Alias::next
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR5Alias4next(QmlIR::Alias *self, QmlIR::Alias *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::Alias, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_Alias() {
  return new QMetaType(QMetaType::fromType<QmlIR::Alias>());
}
