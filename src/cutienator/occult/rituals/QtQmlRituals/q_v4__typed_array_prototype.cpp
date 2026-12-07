//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4typedarray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::TypedArrayPrototype::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV419TypedArrayPrototype10__dataTestEv(
    QV4::TypedArrayPrototype *self) {
  self->__dataTest();
}

//  QV4::Heap::TypedArrayPrototype *QV4::TypedArrayPrototype::d_unchecked()
//      const
extern "C" Q_DECL_EXPORT
QV4::Heap::TypedArrayPrototype *ritual_ZNK3QV419TypedArrayPrototype11d_uncheckedEv(
    const QV4::TypedArrayPrototype *self) {
  return self->d_unchecked();
}

//  QV4::Heap::TypedArrayPrototype *QV4::TypedArrayPrototype::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::TypedArrayPrototype *ritual_ZNK3QV419TypedArrayPrototype1dEv(
    const QV4::TypedArrayPrototype *self) {
  return self->d();
}

//  QV4::Object
//      *QV4::TypedArrayPrototype::defaultPrototype(QV4::ExecutionEngine *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV419TypedArrayPrototype16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::TypedArrayPrototype::defaultPrototype(e);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::TypedArrayPrototype, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_TypedArrayPrototype() {
  return new QMetaType(QMetaType::fromType<QV4::TypedArrayPrototype>());
}
