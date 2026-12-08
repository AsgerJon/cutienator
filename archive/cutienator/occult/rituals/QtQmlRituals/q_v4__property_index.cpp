//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4property_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4property_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::PropertyIndex::set(EngineBase *e, Value newVal)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413PropertyIndex3setEPNS_10EngineBaseENS_5ValueE(
    QV4::PropertyIndex *self,
    QV4::EngineBase *e,
    const QV4::Value *newVal) {
  self->set(e, *newVal);
}

//  const Value *QV4::PropertyIndex::operator->() const
extern "C" Q_DECL_EXPORT
const QV4::Value *ritual_ZNK3QV413PropertyIndexptEv(
    const QV4::PropertyIndex *self) {
  return self->operator->();
}

//  const Value &QV4::PropertyIndex::operator*() const
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_ZNK3QV413PropertyIndexdeEv(
    const QV4::PropertyIndex *self) {
  return new QV4::Value(self->operator*());
}

//  bool QV4::PropertyIndex::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV413PropertyIndex6isNullEv(const QV4::PropertyIndex *self) {
  return self->isNull();
}

//  QV4::PropertyIndex::~PropertyIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413PropertyIndexD1Ev(QV4::PropertyIndex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::PropertyIndex::PropertyIndex()
extern "C" Q_DECL_EXPORT
QV4::PropertyIndex *ritual_ZN3QV413PropertyIndexC1Ev() {
  return new QV4::PropertyIndex();
}

//  QV4::PropertyIndex::PropertyIndex(const QV4::PropertyIndex &other)
extern "C" Q_DECL_EXPORT
QV4::PropertyIndex *ritual_ZN3QV413PropertyIndexC1ERKS0_(
    const QV4::PropertyIndex *other) {
  return new QV4::PropertyIndex(*other);
}

//  reads the data member Heap::Base * QV4::PropertyIndex::base
extern "C" Q_DECL_EXPORT
QV4::Heap::Base *ritual_get_3QV413PropertyIndex4base(
    QV4::PropertyIndex *self) {
  return self->base;
}

//  writes the data member Heap::Base * QV4::PropertyIndex::base
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413PropertyIndex4base(
    QV4::PropertyIndex *self,
    QV4::Heap::Base *value) {
  self->base = value;
}

//  reads the data member Value * QV4::PropertyIndex::slot
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_get_3QV413PropertyIndex4slot(QV4::PropertyIndex *self) {
  return self->slot;
}

//  writes the data member Value * QV4::PropertyIndex::slot
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413PropertyIndex4slot(
    QV4::PropertyIndex *self,
    QV4::Value *value) {
  self->slot = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::PropertyIndex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_PropertyIndex() {
  return new QMetaType(QMetaType::fromType<QV4::PropertyIndex>());
}
