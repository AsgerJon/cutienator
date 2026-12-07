//  Written by dev_tooling.RitualGenerator from the records of QtVirtualKeybo
//  ard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboardinputcontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/private/qvirtualkeyboardinputcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVirtualKeyboardScopedState::QVirtualKeyboardScopedState(QVirtualKeyboard
//      InputContextPrivate *d, QVirtualKeyboardInputContextPrivate::State
//      state)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardScopedState *ritual_ZN27QVirtualKeyboardScopedStateC1EP35QVirtualKeyboardInputContextPrivateNS0_5StateE(
    QVirtualKeyboardInputContextPrivate *d,
    QVirtualKeyboardInputContextPrivate::State state) {
  return new QVirtualKeyboardScopedState(d, state);
}

//  QVirtualKeyboardScopedState::~QVirtualKeyboardScopedState()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardScopedStateD1Ev(
    QVirtualKeyboardScopedState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QVirtualKeyboardInputContextPrivate *
//      QVirtualKeyboardScopedState::d
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContextPrivate *ritual_get_27QVirtualKeyboardScopedState1d(
    QVirtualKeyboardScopedState *self) {
  return self->d;
}

//  writes the data member QVirtualKeyboardInputContextPrivate *
//      QVirtualKeyboardScopedState::d
extern "C" Q_DECL_EXPORT
void ritual_set_27QVirtualKeyboardScopedState1d(
    QVirtualKeyboardScopedState *self,
    QVirtualKeyboardInputContextPrivate *value) {
  self->d = value;
}

//  reads the data member QVirtualKeyboardInputContextPrivate::State
//      QVirtualKeyboardScopedState::state
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContextPrivate::State ritual_get_27QVirtualKeyboardScopedState5state(
    QVirtualKeyboardScopedState *self) {
  return self->state;
}

//  writes the data member QVirtualKeyboardInputContextPrivate::State
//      QVirtualKeyboardScopedState::state
extern "C" Q_DECL_EXPORT
void ritual_set_27QVirtualKeyboardScopedState5state(
    QVirtualKeyboardScopedState *self,
    QVirtualKeyboardInputContextPrivate::State value) {
  self->state = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVirtualKeyboardScopedState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVirtualKeyboardScopedState() {
  return new QMetaType(QMetaType::fromType<QVirtualKeyboardScopedState>());
}
