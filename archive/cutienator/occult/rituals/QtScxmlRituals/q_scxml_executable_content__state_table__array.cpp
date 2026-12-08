//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScxmlExecutableContent::StateTable::Array::Array(const int *start)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Array *ritual_ZN23QScxmlExecutableContent10StateTable5ArrayC1EPKi(
    const int *start) {
  return new QScxmlExecutableContent::StateTable::Array(start);
}

//  int QScxmlExecutableContent::StateTable::Array::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent10StateTable5Array4sizeEv(
    const QScxmlExecutableContent::StateTable::Array *self) {
  return self->size();
}

//  bool QScxmlExecutableContent::StateTable::Array::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QScxmlExecutableContent10StateTable5Array7isValidEv(
    const QScxmlExecutableContent::StateTable::Array *self) {
  return self->isValid();
}

//  int QScxmlExecutableContent::StateTable::Array::operator[](int idx) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent10StateTable5ArrayixEi(
    const QScxmlExecutableContent::StateTable::Array *self,
    int idx) {
  return self->operator[](idx);
}

//  const_iterator QScxmlExecutableContent::StateTable::Array::begin() const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Array::const_iterator *ritual_ZNK23QScxmlExecutableContent10StateTable5Array5beginEv(
    const QScxmlExecutableContent::StateTable::Array *self) {
  return new QScxmlExecutableContent::StateTable::Array::const_iterator(
      self->begin());
}

//  const_iterator QScxmlExecutableContent::StateTable::Array::end() const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Array::const_iterator *ritual_ZNK23QScxmlExecutableContent10StateTable5Array3endEv(
    const QScxmlExecutableContent::StateTable::Array *self) {
  return new QScxmlExecutableContent::StateTable::Array::const_iterator(
      self->end());
}

//  QScxmlExecutableContent::StateTable::Array::~Array()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent10StateTable5ArrayD1Ev(
    QScxmlExecutableContent::StateTable::Array *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::StateTable::Array::Array(const
//      QScxmlExecutableContent::StateTable::Array &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Array *ritual_ZN23QScxmlExecutableContent10StateTable5ArrayC1ERKS1_(
    const QScxmlExecutableContent::StateTable::Array *other) {
  return new QScxmlExecutableContent::StateTable::Array(*other);
}

//  reads the data member const int *
//      QScxmlExecutableContent::StateTable::Array::start
extern "C" Q_DECL_EXPORT
const int *ritual_get_23QScxmlExecutableContent10StateTable5Array5start(
    QScxmlExecutableContent::StateTable::Array *self) {
  return self->start;
}

//  writes the data member const int *
//      QScxmlExecutableContent::StateTable::Array::start
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5Array5start(
    QScxmlExecutableContent::StateTable::Array *self,
    const int *value) {
  self->start = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::StateTable::Array, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_StateTable_Array() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::StateTable::Array>());
}
