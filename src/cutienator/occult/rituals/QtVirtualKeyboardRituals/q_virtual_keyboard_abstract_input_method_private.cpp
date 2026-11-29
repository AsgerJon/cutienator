//  Written by dev_tooling.RitualGenerator from the records of QtVirtualKeybo
//  ard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboardabstractinputmethod_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboardabstractinputmethod_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVirtualKeyboardAbstractInputMethodPrivate::QVirtualKeyboardAbstractInput
//      MethodPrivate()
extern "C" Q_DECL_EXPORT
QVirtualKeyboardAbstractInputMethodPrivate *ritual_ZN42QVirtualKeyboardAbstractInputMethodPrivateC1Ev() {
  return new QVirtualKeyboardAbstractInputMethodPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QVirtualKeyboardInputEngine *
//      QVirtualKeyboardAbstractInputMethodPrivate::inputEngine
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputEngine *ritual_get_42QVirtualKeyboardAbstractInputMethodPrivate11inputEngine(
    QVirtualKeyboardAbstractInputMethodPrivate *self) {
  return self->inputEngine;
}

//  writes the data member QVirtualKeyboardInputEngine *
//      QVirtualKeyboardAbstractInputMethodPrivate::inputEngine
extern "C" Q_DECL_EXPORT
void ritual_set_42QVirtualKeyboardAbstractInputMethodPrivate11inputEngine(
    QVirtualKeyboardAbstractInputMethodPrivate *self,
    QVirtualKeyboardInputEngine *value) {
  self->inputEngine = value;
}
