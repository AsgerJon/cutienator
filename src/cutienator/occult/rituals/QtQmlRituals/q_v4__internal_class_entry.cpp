//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4internalclass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QV4::InternalClassEntry::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV418InternalClassEntry7isValidEv(
    const QV4::InternalClassEntry *self) {
  return self->isValid();
}

//  QV4::InternalClassEntry::~InternalClassEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV418InternalClassEntryD1Ev(QV4::InternalClassEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4global_p.h>

//  QV4::InternalClassEntry::InternalClassEntry()
extern "C" Q_DECL_EXPORT
QV4::InternalClassEntry *ritual_ZN3QV418InternalClassEntryC1Ev() {
  return new QV4::InternalClassEntry();
}

//  QV4::InternalClassEntry::InternalClassEntry(const QV4::InternalClassEntry
//      &other)
extern "C" Q_DECL_EXPORT
QV4::InternalClassEntry *ritual_ZN3QV418InternalClassEntryC1ERKS0_(
    const QV4::InternalClassEntry *other) {
  return new QV4::InternalClassEntry(*other);
}

//  reads the data member uint QV4::InternalClassEntry::index
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV418InternalClassEntry5index(
    QV4::InternalClassEntry *self) {
  return self->index;
}

//  writes the data member uint QV4::InternalClassEntry::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV418InternalClassEntry5index(
    QV4::InternalClassEntry *self,
    uint value) {
  self->index = value;
}

//  reads the data member uint QV4::InternalClassEntry::setterIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV418InternalClassEntry11setterIndex(
    QV4::InternalClassEntry *self) {
  return self->setterIndex;
}

//  writes the data member uint QV4::InternalClassEntry::setterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV418InternalClassEntry11setterIndex(
    QV4::InternalClassEntry *self,
    uint value) {
  self->setterIndex = value;
}

//  reads the data member PropertyAttributes
//      QV4::InternalClassEntry::attributes
extern "C" Q_DECL_EXPORT
QV4::PropertyAttributes *ritual_get_3QV418InternalClassEntry10attributes(
    QV4::InternalClassEntry *self) {
  return &self->attributes;
}

//  writes the data member PropertyAttributes
//      QV4::InternalClassEntry::attributes
extern "C" Q_DECL_EXPORT
void ritual_set_3QV418InternalClassEntry10attributes(
    QV4::InternalClassEntry *self,
    const QV4::PropertyAttributes *value) {
  self->attributes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::InternalClassEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_InternalClassEntry() {
  return new QMetaType(QMetaType::fromType<QV4::InternalClassEntry>());
}
