//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4functionobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::ArrowFunction::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413ArrowFunction10__dataTestEv(QV4::ArrowFunction *self) {
  self->__dataTest();
}

//  QV4::Heap::ArrowFunction *QV4::ArrowFunction::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::ArrowFunction *ritual_ZNK3QV413ArrowFunction11d_uncheckedEv(
    const QV4::ArrowFunction *self) {
  return self->d_unchecked();
}

//  QV4::Heap::ArrowFunction *QV4::ArrowFunction::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::ArrowFunction *ritual_ZNK3QV413ArrowFunction1dEv(
    const QV4::ArrowFunction *self) {
  return self->d();
}

//  Heap::InternalClass
//      *QV4::ArrowFunction::defaultInternalClass(QV4::EngineBase *e)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV413ArrowFunction20defaultInternalClassEPNS_10EngineBaseE(
    QV4::EngineBase *e) {
  return QV4::ArrowFunction::defaultInternalClass(e);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::ArrowFunction, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ArrowFunction() {
  return new QMetaType(QMetaType::fromType<QV4::ArrowFunction>());
}
