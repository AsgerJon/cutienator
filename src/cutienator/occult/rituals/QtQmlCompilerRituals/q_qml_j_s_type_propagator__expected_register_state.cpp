//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljstypepropagator_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljstypepropagator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSTypePropagator::ExpectedRegisterState::ExpectedRegisterState()
extern "C" Q_DECL_EXPORT
QQmlJSTypePropagator::ExpectedRegisterState *ritual_ZN20QQmlJSTypePropagator21ExpectedRegisterStateC1Ev() {
  return new QQmlJSTypePropagator::ExpectedRegisterState();
}

//  reads the data member int
//      QQmlJSTypePropagator::ExpectedRegisterState::originatingOffset
extern "C" Q_DECL_EXPORT
int ritual_get_20QQmlJSTypePropagator21ExpectedRegisterState17originatingOffset(
    QQmlJSTypePropagator::ExpectedRegisterState *self) {
  return self->originatingOffset;
}

//  writes the data member int
//      QQmlJSTypePropagator::ExpectedRegisterState::originatingOffset
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlJSTypePropagator21ExpectedRegisterState17originatingOffset(
    QQmlJSTypePropagator::ExpectedRegisterState *self,
    int value) {
  self->originatingOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSTypePropagator::ExpectedRegisterState::~ExpectedRegisterState()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlJSTypePropagator21ExpectedRegisterStateD1Ev(
    QQmlJSTypePropagator::ExpectedRegisterState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSTypePropagator::ExpectedRegisterState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSTypePropagator_ExpectedRegisterState() {
  return new QMetaType(QMetaType::fromType<QQmlJSTypePropagator::ExpectedRegisterState>());
}
