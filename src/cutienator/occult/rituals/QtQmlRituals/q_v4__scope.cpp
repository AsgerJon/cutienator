//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4scopedvalue_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4scopedvalue_p.h>
#include <QtQml/private/qv4value_p.h>
#include <QtQml/private/qv4propertykey_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Scope::Scope(ExecutionContext *ctx)
extern "C" Q_DECL_EXPORT
QV4::Scope *ritual_ZN3QV45ScopeC1EPNS_16ExecutionContextE(
    QV4::ExecutionContext *ctx) {
  return new QV4::Scope(ctx);
}

//  QV4::Scope::Scope(ExecutionEngine *e)
extern "C" Q_DECL_EXPORT
QV4::Scope *ritual_ZN3QV45ScopeC1EPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return new QV4::Scope(e);
}

//  QV4::Scope::Scope(const Managed *m)
extern "C" Q_DECL_EXPORT
QV4::Scope *ritual_ZN3QV45ScopeC1EPKNS_7ManagedE(const QV4::Managed *m) {
  return new QV4::Scope(m);
}

//  QV4::Scope::~Scope()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV45ScopeD1Ev(QV4::Scope *self) {
  delete self;
}

//  Value *QV4::Scope::construct(int nValues, const ReturnedValue
//      &initialValue) const
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_ZNK3QV45Scope9constructEiRKy(
    const QV4::Scope *self,
    int nValues,
    QV4::ReturnedValue initialValue) {
  return self->construct(nValues, initialValue);
}

//  Value *QV4::Scope::construct(int nValues, const Value &initialValue)
//      const
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_ZNK3QV45Scope9constructEiRKNS_5ValueE(
    const QV4::Scope *self,
    int nValues,
    const QV4::Value *initialValue) {
  return self->construct(nValues, *initialValue);
}

//  Value *QV4::Scope::construct(int nValues, Heap::Base *initialValue) const
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_ZNK3QV45Scope9constructEiPNS_4Heap4BaseE(
    const QV4::Scope *self,
    int nValues,
    QV4::Heap::Base *initialValue) {
  return self->construct(nValues, initialValue);
}

//  PropertyKey *QV4::Scope::construct(int nValues, const PropertyKey
//      &initialValue) const
extern "C" Q_DECL_EXPORT
QV4::PropertyKey *ritual_ZNK3QV45Scope9constructEiRKNS_11PropertyKeyE(
    const QV4::Scope *self,
    int nValues,
    const QV4::PropertyKey *initialValue) {
  return self->construct(nValues, *initialValue);
}

//  Value *QV4::Scope::constructUndefined(int nValues) const
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_ZNK3QV45Scope18constructUndefinedEi(
    const QV4::Scope *self,
    int nValues) {
  return self->constructUndefined(nValues);
}

//  bool QV4::Scope::hasException() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV45Scope12hasExceptionEv(const QV4::Scope *self) {
  return self->hasException();
}

//  Value *QV4::Scope::alloc(int nValues) const
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_ZNK3QV45Scope5allocEi(
    const QV4::Scope *self,
    int nValues) {
  return self->alloc(nValues);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ExecutionEngine * QV4::Scope::engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV45Scope6engine(QV4::Scope *self) {
  return self->engine;
}

//  writes the data member ExecutionEngine * QV4::Scope::engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV45Scope6engine(
    QV4::Scope *self,
    QV4::ExecutionEngine *value) {
  self->engine = value;
}

//  reads the data member Value * QV4::Scope::mark
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_get_3QV45Scope4mark(QV4::Scope *self) {
  return self->mark;
}

//  writes the data member Value * QV4::Scope::mark
extern "C" Q_DECL_EXPORT
void ritual_set_3QV45Scope4mark(QV4::Scope *self, QV4::Value *value) {
  self->mark = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Scope, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Scope() {
  return new QMetaType(QMetaType::fromType<QV4::Scope>());
}
