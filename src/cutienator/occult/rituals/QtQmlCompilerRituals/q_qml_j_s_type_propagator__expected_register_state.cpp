//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljstypepropagator_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljstypepropagator_p.h>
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
