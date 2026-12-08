//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4objectiterator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4objectiterator_p.h>
#include <QtQml/private/qv4propertykey_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::ObjectIterator::ObjectIterator(Scope &scope, const Object *o, uint
//      flags)
extern "C" Q_DECL_EXPORT
QV4::ObjectIterator *ritual_ZN3QV414ObjectIteratorC1ERNS_5ScopeEPKNS_6ObjectEj(
    QV4::Scope *scope,
    const QV4::Object *o,
    uint flags) {
  return new QV4::ObjectIterator(*scope, o, flags);
}

//  QV4::ObjectIterator::~ObjectIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414ObjectIteratorD1Ev(QV4::ObjectIterator *self) {
  delete self;
}

//  PropertyKey QV4::ObjectIterator::next(Property *pd, PropertyAttributes
//      *attributes)
extern "C" Q_DECL_EXPORT
QV4::PropertyKey *ritual_ZN3QV414ObjectIterator4nextEPNS_8PropertyEPNS_18PropertyAttributesE(
    QV4::ObjectIterator *self,
    QV4::Property *pd,
    QV4::PropertyAttributes *attributes) {
  return new QV4::PropertyKey(self->next(pd, attributes));
}

//  ReturnedValue QV4::ObjectIterator::nextPropertyName(Value *value)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV414ObjectIterator16nextPropertyNameEPNS_5ValueE(
    QV4::ObjectIterator *self,
    QV4::Value *value) {
  return self->nextPropertyName(value);
}

//  ReturnedValue QV4::ObjectIterator::nextPropertyNameAsString(Value *value)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV414ObjectIterator24nextPropertyNameAsStringEPNS_5ValueE(
    QV4::ObjectIterator *self,
    QV4::Value *value) {
  return self->nextPropertyNameAsString(value);
}

//  ReturnedValue QV4::ObjectIterator::nextPropertyNameAsString()
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV414ObjectIterator24nextPropertyNameAsStringEv(
    QV4::ObjectIterator *self) {
  return self->nextPropertyNameAsString();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::ObjectIterator::ObjectIterator(const QV4::ObjectIterator &other)
extern "C" Q_DECL_EXPORT
QV4::ObjectIterator *ritual_ZN3QV414ObjectIteratorC1ERKS0_(
    const QV4::ObjectIterator *other) {
  return new QV4::ObjectIterator(*other);
}

//  reads the data member ExecutionEngine * QV4::ObjectIterator::engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV414ObjectIterator6engine(
    QV4::ObjectIterator *self) {
  return self->engine;
}

//  writes the data member ExecutionEngine * QV4::ObjectIterator::engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414ObjectIterator6engine(
    QV4::ObjectIterator *self,
    QV4::ExecutionEngine *value) {
  self->engine = value;
}

//  reads the data member Object * QV4::ObjectIterator::object
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_get_3QV414ObjectIterator6object(
    QV4::ObjectIterator *self) {
  return self->object;
}

//  writes the data member Object * QV4::ObjectIterator::object
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414ObjectIterator6object(
    QV4::ObjectIterator *self,
    QV4::Object *value) {
  self->object = value;
}

//  reads the data member OwnPropertyKeyIterator *
//      QV4::ObjectIterator::iterator
extern "C" Q_DECL_EXPORT
QV4::OwnPropertyKeyIterator *ritual_get_3QV414ObjectIterator8iterator(
    QV4::ObjectIterator *self) {
  return self->iterator;
}

//  writes the data member OwnPropertyKeyIterator *
//      QV4::ObjectIterator::iterator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414ObjectIterator8iterator(
    QV4::ObjectIterator *self,
    QV4::OwnPropertyKeyIterator *value) {
  self->iterator = value;
}

//  reads the data member uint QV4::ObjectIterator::flags
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV414ObjectIterator5flags(QV4::ObjectIterator *self) {
  return self->flags;
}

//  writes the data member uint QV4::ObjectIterator::flags
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414ObjectIterator5flags(
    QV4::ObjectIterator *self,
    uint value) {
  self->flags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::ObjectIterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ObjectIterator() {
  return new QMetaType(QMetaType::fromType<QV4::ObjectIterator>());
}
