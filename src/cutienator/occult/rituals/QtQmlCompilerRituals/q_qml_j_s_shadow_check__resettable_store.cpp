//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsshadowcheck_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsshadowcheck_p.h>
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsregistercontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSShadowCheck::ResettableStore::ResettableStore()
extern "C" Q_DECL_EXPORT
QQmlJSShadowCheck::ResettableStore *ritual_ZN17QQmlJSShadowCheck15ResettableStoreC1Ev() {
  return new QQmlJSShadowCheck::ResettableStore();
}

//  reads the data member QQmlJSRegisterContent
//      QQmlJSShadowCheck::ResettableStore::accumulatorIn
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_get_17QQmlJSShadowCheck15ResettableStore13accumulatorIn(
    QQmlJSShadowCheck::ResettableStore *self) {
  return &self->accumulatorIn;
}

//  writes the data member QQmlJSRegisterContent
//      QQmlJSShadowCheck::ResettableStore::accumulatorIn
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSShadowCheck15ResettableStore13accumulatorIn(
    QQmlJSShadowCheck::ResettableStore *self,
    const QQmlJSRegisterContent *value) {
  self->accumulatorIn = *value;
}

//  reads the data member int
//      QQmlJSShadowCheck::ResettableStore::instructionOffset
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSShadowCheck15ResettableStore17instructionOffset(
    QQmlJSShadowCheck::ResettableStore *self) {
  return self->instructionOffset;
}

//  writes the data member int
//      QQmlJSShadowCheck::ResettableStore::instructionOffset
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSShadowCheck15ResettableStore17instructionOffset(
    QQmlJSShadowCheck::ResettableStore *self,
    int value) {
  self->instructionOffset = value;
}
