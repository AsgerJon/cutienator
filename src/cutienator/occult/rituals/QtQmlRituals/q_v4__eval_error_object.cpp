//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4errorobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4errorobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Object *QV4::EvalErrorObject::defaultPrototype(QV4::ExecutionEngine
//      *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV415EvalErrorObject16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::EvalErrorObject::defaultPrototype(e);
}

//  const Data *QV4::EvalErrorObject::d() const
extern "C" Q_DECL_EXPORT
const QV4::EvalErrorObject::Data *ritual_ZNK3QV415EvalErrorObject1dEv(
    const QV4::EvalErrorObject *self) {
  return self->d();
}

//  Data *QV4::EvalErrorObject::d()
extern "C" Q_DECL_EXPORT
QV4::EvalErrorObject::Data *ritual_ZN3QV415EvalErrorObject1dEv(
    QV4::EvalErrorObject *self) {
  return self->d();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::EvalErrorObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_EvalErrorObject() {
  return new QMetaType(QMetaType::fromType<QV4::EvalErrorObject>());
}
