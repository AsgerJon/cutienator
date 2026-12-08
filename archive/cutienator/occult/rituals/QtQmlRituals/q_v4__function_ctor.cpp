//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4functionobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::FunctionCtor::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412FunctionCtor10__dataTestEv(QV4::FunctionCtor *self) {
  self->__dataTest();
}

//  QV4::Heap::FunctionCtor *QV4::FunctionCtor::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::FunctionCtor *ritual_ZNK3QV412FunctionCtor11d_uncheckedEv(
    const QV4::FunctionCtor *self) {
  return self->d_unchecked();
}

//  QV4::Heap::FunctionCtor *QV4::FunctionCtor::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::FunctionCtor *ritual_ZNK3QV412FunctionCtor1dEv(
    const QV4::FunctionCtor *self) {
  return self->d();
}

//  a QQmlRefPointer<QV4::ExecutableCompilationUnit> a ritual of
//      QV4::FunctionCtor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QV4_FunctionCtor__QQmlRefPointer_QV4_ExecutableCompilationUnit(
    QQmlRefPointer<QV4::ExecutableCompilationUnit> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::FunctionCtor, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_FunctionCtor() {
  return new QMetaType(QMetaType::fromType<QV4::FunctionCtor>());
}
