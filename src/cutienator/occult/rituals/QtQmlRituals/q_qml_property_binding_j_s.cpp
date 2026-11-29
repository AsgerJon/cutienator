//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertybinding_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlpropertybinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QQmlPropertyBindingJS::mustCaptureBindableProperty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlPropertyBindingJS27mustCaptureBindablePropertyEv(
    const QQmlPropertyBindingJS *self) {
  return self->mustCaptureBindableProperty();
}

//  void QQmlPropertyBindingJS::expressionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlPropertyBindingJS17expressionChangedEv(
    QQmlPropertyBindingJS *self) {
  self->expressionChanged();
}

//  QQmlPropertyBinding *QQmlPropertyBindingJS::asBinding()
extern "C" Q_DECL_EXPORT
QQmlPropertyBinding *ritual_ZN21QQmlPropertyBindingJS9asBindingEv(
    QQmlPropertyBindingJS *self) {
  return self->asBinding();
}

//  const QQmlPropertyBinding *QQmlPropertyBindingJS::asBinding() const
extern "C" Q_DECL_EXPORT
const QQmlPropertyBinding *ritual_ZNK21QQmlPropertyBindingJS9asBindingEv(
    const QQmlPropertyBindingJS *self) {
  return self->asBinding();
}

//  void QQmlPropertyBindingJS::expressionChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QQmlPropertyBindingJS17expressionChangedEv(
    QQmlPropertyBindingJS *self) {
  self->QQmlPropertyBindingJS::expressionChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPropertyBindingJS::QQmlPropertyBindingJS()
extern "C" Q_DECL_EXPORT
QQmlPropertyBindingJS *ritual_ZN21QQmlPropertyBindingJSC1Ev() {
  return new QQmlPropertyBindingJS();
}
