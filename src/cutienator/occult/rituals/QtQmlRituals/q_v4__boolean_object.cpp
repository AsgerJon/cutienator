//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4object_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4object_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::BooleanObject::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413BooleanObject10__dataTestEv(QV4::BooleanObject *self) {
  self->__dataTest();
}

//  QV4::Heap::BooleanObject *QV4::BooleanObject::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::BooleanObject *ritual_ZNK3QV413BooleanObject11d_uncheckedEv(
    const QV4::BooleanObject *self) {
  return self->d_unchecked();
}

//  QV4::Heap::BooleanObject *QV4::BooleanObject::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::BooleanObject *ritual_ZNK3QV413BooleanObject1dEv(
    const QV4::BooleanObject *self) {
  return self->d();
}

//  QV4::Object *QV4::BooleanObject::defaultPrototype(QV4::ExecutionEngine
//      *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV413BooleanObject16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::BooleanObject::defaultPrototype(e);
}

//  bool QV4::BooleanObject::value() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV413BooleanObject5valueEv(const QV4::BooleanObject *self) {
  return self->value();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::BooleanObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_BooleanObject() {
  return new QMetaType(QMetaType::fromType<QV4::BooleanObject>());
}
