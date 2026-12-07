//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScxmlExecutableContent::StateTable::Array::const_iterator::const_iterato
//      r(const Array &a, int pos)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Array::const_iterator *ritual_ZN23QScxmlExecutableContent10StateTable5Array14const_iteratorC1ERKS1_i(
    const QScxmlExecutableContent::StateTable::Array *a,
    int pos) {
  return new QScxmlExecutableContent::StateTable::Array::const_iterator(
      *a,
      pos);
}

//  const_iterator
//      &QScxmlExecutableContent::StateTable::Array::const_iterator::operator
//      ++()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Array::const_iterator *ritual_ZN23QScxmlExecutableContent10StateTable5Array14const_iteratorppEv(
    QScxmlExecutableContent::StateTable::Array::const_iterator *self) {
  return &(self->operator++());
}

//  bool QScxmlExecutableContent::StateTable::Array::const_iterator::operator
//      ==(const const_iterator &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QScxmlExecutableContent10StateTable5Array14const_iteratoreqERKS2_(
    const QScxmlExecutableContent::StateTable::Array::const_iterator *self,
    const QScxmlExecutableContent::StateTable::Array::const_iterator *other) {
  return self->operator==(*other);
}

//  bool QScxmlExecutableContent::StateTable::Array::const_iterator::operator
//      !=(const StateTable::Array::const_iterator &other)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QScxmlExecutableContent10StateTable5Array14const_iteratorneERKS2_(
    QScxmlExecutableContent::StateTable::Array::const_iterator *self,
    const QScxmlExecutableContent::StateTable::Array::const_iterator *other) {
  return self->operator!=(*other);
}

//  int
//      QScxmlExecutableContent::StateTable::Array::const_iterator::operator*
//      () const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent10StateTable5Array14const_iteratordeEv(
    const QScxmlExecutableContent::StateTable::Array::const_iterator *self) {
  return self->operator*();
}

//  QScxmlExecutableContent::StateTable::Array::const_iterator::~const_iterat
//      or()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent10StateTable5Array14const_iteratorD1Ev(
    QScxmlExecutableContent::StateTable::Array::const_iterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::StateTable::Array::const_iterator::const_iterato
//      r(const QScxmlExecutableContent::StateTable::Array::const_iterator
//      &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Array::const_iterator *ritual_ZN23QScxmlExecutableContent10StateTable5Array14const_iteratorC1ERKS2_(
    const QScxmlExecutableContent::StateTable::Array::const_iterator *other) {
  return new QScxmlExecutableContent::StateTable::Array::const_iterator(
      *other);
}

//  reads the data member const Array &
//      QScxmlExecutableContent::StateTable::Array::const_iterator::a
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Array *ritual_get_23QScxmlExecutableContent10StateTable5Array14const_iterator1a(
    QScxmlExecutableContent::StateTable::Array::const_iterator *self) {
  return new QScxmlExecutableContent::StateTable::Array(self->a);
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::Array::const_iterator::pos
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5Array14const_iterator3pos(
    QScxmlExecutableContent::StateTable::Array::const_iterator *self) {
  return self->pos;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::Array::const_iterator::pos
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5Array14const_iterator3pos(
    QScxmlExecutableContent::StateTable::Array::const_iterator *self,
    int value) {
  self->pos = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QScxmlExecutableContent::StateTable::Array::const_iterator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_StateTable_Array_const_iterator() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::StateTable::Array::const_iterator>());
}
