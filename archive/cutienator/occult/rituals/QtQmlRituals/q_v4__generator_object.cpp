//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4generatorobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4generatorobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::GeneratorObject::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV415GeneratorObject10__dataTestEv(
    QV4::GeneratorObject *self) {
  self->__dataTest();
}

//  QV4::Heap::GeneratorObject *QV4::GeneratorObject::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::GeneratorObject *ritual_ZNK3QV415GeneratorObject11d_uncheckedEv(
    const QV4::GeneratorObject *self) {
  return self->d_unchecked();
}

//  QV4::Heap::GeneratorObject *QV4::GeneratorObject::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::GeneratorObject *ritual_ZNK3QV415GeneratorObject1dEv(
    const QV4::GeneratorObject *self) {
  return self->d();
}

//  Heap::InternalClass
//      *QV4::GeneratorObject::defaultInternalClass(QV4::EngineBase *e)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV415GeneratorObject20defaultInternalClassEPNS_10EngineBaseE(
    QV4::EngineBase *e) {
  return QV4::GeneratorObject::defaultInternalClass(e);
}

//  QV4::Object *QV4::GeneratorObject::defaultPrototype(QV4::ExecutionEngine
//      *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV415GeneratorObject16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::GeneratorObject::defaultPrototype(e);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::GeneratorObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_GeneratorObject() {
  return new QMetaType(QMetaType::fromType<QV4::GeneratorObject>());
}
