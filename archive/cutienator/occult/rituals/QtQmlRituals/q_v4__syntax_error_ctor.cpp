//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4errorobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4errorobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::SyntaxErrorCtor::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV415SyntaxErrorCtor10__dataTestEv(
    QV4::SyntaxErrorCtor *self) {
  self->__dataTest();
}

//  QV4::Heap::SyntaxErrorCtor *QV4::SyntaxErrorCtor::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::SyntaxErrorCtor *ritual_ZNK3QV415SyntaxErrorCtor11d_uncheckedEv(
    const QV4::SyntaxErrorCtor *self) {
  return self->d_unchecked();
}

//  QV4::Heap::SyntaxErrorCtor *QV4::SyntaxErrorCtor::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::SyntaxErrorCtor *ritual_ZNK3QV415SyntaxErrorCtor1dEv(
    const QV4::SyntaxErrorCtor *self) {
  return self->d();
}

//  QV4::Object *QV4::SyntaxErrorCtor::defaultPrototype(QV4::ExecutionEngine
//      *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV415SyntaxErrorCtor16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::SyntaxErrorCtor::defaultPrototype(e);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::SyntaxErrorCtor, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_SyntaxErrorCtor() {
  return new QMetaType(QMetaType::fromType<QV4::SyntaxErrorCtor>());
}
