//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4internalclass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::PropertyHash::Entry::~Entry()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412PropertyHash5EntryD1Ev(QV4::PropertyHash::Entry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4propertykey_p.h>

//  QV4::PropertyHash::Entry::Entry()
extern "C" Q_DECL_EXPORT
QV4::PropertyHash::Entry *ritual_ZN3QV412PropertyHash5EntryC1Ev() {
  return new QV4::PropertyHash::Entry();
}

//  QV4::PropertyHash::Entry::Entry(const QV4::PropertyHash::Entry &other)
extern "C" Q_DECL_EXPORT
QV4::PropertyHash::Entry *ritual_ZN3QV412PropertyHash5EntryC1ERKS1_(
    const QV4::PropertyHash::Entry *other) {
  return new QV4::PropertyHash::Entry(*other);
}

//  reads the data member PropertyKey QV4::PropertyHash::Entry::identifier
extern "C" Q_DECL_EXPORT
QV4::PropertyKey *ritual_get_3QV412PropertyHash5Entry10identifier(
    QV4::PropertyHash::Entry *self) {
  return &self->identifier;
}

//  writes the data member PropertyKey QV4::PropertyHash::Entry::identifier
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412PropertyHash5Entry10identifier(
    QV4::PropertyHash::Entry *self,
    const QV4::PropertyKey *value) {
  self->identifier = *value;
}

//  reads the data member uint QV4::PropertyHash::Entry::index
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV412PropertyHash5Entry5index(
    QV4::PropertyHash::Entry *self) {
  return self->index;
}

//  writes the data member uint QV4::PropertyHash::Entry::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412PropertyHash5Entry5index(
    QV4::PropertyHash::Entry *self,
    uint value) {
  self->index = value;
}

//  reads the data member uint QV4::PropertyHash::Entry::setterIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV412PropertyHash5Entry11setterIndex(
    QV4::PropertyHash::Entry *self) {
  return self->setterIndex;
}

//  writes the data member uint QV4::PropertyHash::Entry::setterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412PropertyHash5Entry11setterIndex(
    QV4::PropertyHash::Entry *self,
    uint value) {
  self->setterIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::PropertyHash::Entry, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_PropertyHash_Entry() {
  return new QMetaType(QMetaType::fromType<QV4::PropertyHash::Entry>());
}
