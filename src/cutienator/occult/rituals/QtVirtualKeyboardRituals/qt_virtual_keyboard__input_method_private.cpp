//  Written by dev_tooling.RitualGenerator from the records of
//  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/inputmethod_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/inputmethod_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtVirtualKeyboard::InputMethodPrivate::InputMethodPrivate()
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::InputMethodPrivate *ritual_ZN17QtVirtualKeyboard18InputMethodPrivateC1Ev() {
  return new QtVirtualKeyboard::InputMethodPrivate();
}

//  reads the data member bool
//      QtVirtualKeyboard::InputMethodPrivate::resetLock
extern "C" Q_DECL_EXPORT
bool ritual_get_17QtVirtualKeyboard18InputMethodPrivate9resetLock(
    QtVirtualKeyboard::InputMethodPrivate *self) {
  return self->resetLock;
}

//  writes the data member bool
//      QtVirtualKeyboard::InputMethodPrivate::resetLock
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard18InputMethodPrivate9resetLock(
    QtVirtualKeyboard::InputMethodPrivate *self,
    bool value) {
  self->resetLock = value;
}

//  reads the data member bool
//      QtVirtualKeyboard::InputMethodPrivate::updateLock
extern "C" Q_DECL_EXPORT
bool ritual_get_17QtVirtualKeyboard18InputMethodPrivate10updateLock(
    QtVirtualKeyboard::InputMethodPrivate *self) {
  return self->updateLock;
}

//  writes the data member bool
//      QtVirtualKeyboard::InputMethodPrivate::updateLock
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard18InputMethodPrivate10updateLock(
    QtVirtualKeyboard::InputMethodPrivate *self,
    bool value) {
  self->updateLock = value;
}

//  reads the data member bool
//      QtVirtualKeyboard::InputMethodPrivate::clearInputModeLock
extern "C" Q_DECL_EXPORT
bool ritual_get_17QtVirtualKeyboard18InputMethodPrivate18clearInputModeLock(
    QtVirtualKeyboard::InputMethodPrivate *self) {
  return self->clearInputModeLock;
}

//  writes the data member bool
//      QtVirtualKeyboard::InputMethodPrivate::clearInputModeLock
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard18InputMethodPrivate18clearInputModeLock(
    QtVirtualKeyboard::InputMethodPrivate *self,
    bool value) {
  self->clearInputModeLock = value;
}
