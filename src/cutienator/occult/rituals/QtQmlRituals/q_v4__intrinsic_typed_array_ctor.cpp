//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4typedarray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::IntrinsicTypedArrayCtor::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV423IntrinsicTypedArrayCtor10__dataTestEv(
    QV4::IntrinsicTypedArrayCtor *self) {
  self->__dataTest();
}

//  QV4::Heap::IntrinsicTypedArrayCtor
//      *QV4::IntrinsicTypedArrayCtor::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::IntrinsicTypedArrayCtor *ritual_ZNK3QV423IntrinsicTypedArrayCtor11d_uncheckedEv(
    const QV4::IntrinsicTypedArrayCtor *self) {
  return self->d_unchecked();
}

//  QV4::Heap::IntrinsicTypedArrayCtor *QV4::IntrinsicTypedArrayCtor::d()
//      const
extern "C" Q_DECL_EXPORT
QV4::Heap::IntrinsicTypedArrayCtor *ritual_ZNK3QV423IntrinsicTypedArrayCtor1dEv(
    const QV4::IntrinsicTypedArrayCtor *self) {
  return self->d();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::IntrinsicTypedArrayCtor, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_IntrinsicTypedArrayCtor() {
  return new QMetaType(QMetaType::fromType<QV4::IntrinsicTypedArrayCtor>());
}
