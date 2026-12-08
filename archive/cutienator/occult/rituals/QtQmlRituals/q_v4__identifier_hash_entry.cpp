//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4identifierhashdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4identifierhashdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::IdentifierHashEntry::~IdentifierHashEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV419IdentifierHashEntryD1Ev(QV4::IdentifierHashEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4propertykey_p.h>

//  QV4::IdentifierHashEntry::IdentifierHashEntry()
extern "C" Q_DECL_EXPORT
QV4::IdentifierHashEntry *ritual_ZN3QV419IdentifierHashEntryC1Ev() {
  return new QV4::IdentifierHashEntry();
}

//  QV4::IdentifierHashEntry::IdentifierHashEntry(const
//      QV4::IdentifierHashEntry &other)
extern "C" Q_DECL_EXPORT
QV4::IdentifierHashEntry *ritual_ZN3QV419IdentifierHashEntryC1ERKS0_(
    const QV4::IdentifierHashEntry *other) {
  return new QV4::IdentifierHashEntry(*other);
}

//  reads the data member PropertyKey QV4::IdentifierHashEntry::identifier
extern "C" Q_DECL_EXPORT
QV4::PropertyKey *ritual_get_3QV419IdentifierHashEntry10identifier(
    QV4::IdentifierHashEntry *self) {
  return &self->identifier;
}

//  writes the data member PropertyKey QV4::IdentifierHashEntry::identifier
extern "C" Q_DECL_EXPORT
void ritual_set_3QV419IdentifierHashEntry10identifier(
    QV4::IdentifierHashEntry *self,
    const QV4::PropertyKey *value) {
  self->identifier = *value;
}

//  reads the data member int QV4::IdentifierHashEntry::value
extern "C" Q_DECL_EXPORT
int ritual_get_3QV419IdentifierHashEntry5value(
    QV4::IdentifierHashEntry *self) {
  return self->value;
}

//  writes the data member int QV4::IdentifierHashEntry::value
extern "C" Q_DECL_EXPORT
void ritual_set_3QV419IdentifierHashEntry5value(
    QV4::IdentifierHashEntry *self,
    int value) {
  self->value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::IdentifierHashEntry, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_IdentifierHashEntry() {
  return new QMetaType(QMetaType::fromType<QV4::IdentifierHashEntry>());
}
