//  Written by dev_tooling.RitualGenerator from the records of
//  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/inputmethod_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/private/inputmethod_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  A QtVirtualKeyboard::InputMethodPrivate that Python can take functions over in. Every QtVirtualKeyboard::InputMethodPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQtVirtualKeyboard_InputMethodPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQtVirtualKeyboard_InputMethodPrivate : public QtVirtualKeyboard::InputMethodPrivate {
public:
  using QtVirtualKeyboard::InputMethodPrivate::InputMethodPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_InputMethodPrivateCall0 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_InputMethodPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QtVirtualKeyboard::InputMethodPrivate::InputMethodPrivate()
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::InputMethodPrivate *ritual_ZN17QtVirtualKeyboard18InputMethodPrivateC1Ev() {
  return new CuteQtVirtualKeyboard_InputMethodPrivate();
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQtVirtualKeyboard_InputMethodPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtVirtualKeyboard_InputMethodPrivate(
    QtVirtualKeyboard::InputMethodPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtVirtualKeyboard_InputMethodPrivate *>(self)->take(key, call);
}

//  the QMetaType of QtVirtualKeyboard::InputMethodPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtVirtualKeyboard_InputMethodPrivate() {
  return new QMetaType(QMetaType::fromType<QtVirtualKeyboard::InputMethodPrivate>());
}
