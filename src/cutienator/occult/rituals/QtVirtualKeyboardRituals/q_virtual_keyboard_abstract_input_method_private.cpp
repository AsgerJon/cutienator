//  Written by dev_tooling.RitualGenerator from the records of QtVirtualKeybo
//  ard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboardabstractinputmethod_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/private/qvirtualkeyboardabstractinputmethod_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QVirtualKeyboardAbstractInputMethodPrivate that Python can take functions over in. Every QVirtualKeyboardAbstractInputMethodPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQVirtualKeyboardAbstractInputMethodPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQVirtualKeyboardAbstractInputMethodPrivate : public QVirtualKeyboardAbstractInputMethodPrivate {
public:
  using QVirtualKeyboardAbstractInputMethodPrivate::QVirtualKeyboardAbstractInputMethodPrivate;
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
      CuteQVirtualKeyboardAbstractInputMethodPrivateCall0 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QVirtualKeyboardAbstractInputMethodPrivate::QVirtualKeyboardAbstractInput
//      MethodPrivate()
extern "C" Q_DECL_EXPORT
QVirtualKeyboardAbstractInputMethodPrivate *ritual_ZN42QVirtualKeyboardAbstractInputMethodPrivateC1Ev() {
  return new CuteQVirtualKeyboardAbstractInputMethodPrivate();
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a
//      CuteQVirtualKeyboardAbstractInputMethodPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVirtualKeyboardAbstractInputMethodPrivate(
    QVirtualKeyboardAbstractInputMethodPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVirtualKeyboardAbstractInputMethodPrivate *>(self)->take(key, call);
}

//  the QMetaType of QVirtualKeyboardAbstractInputMethodPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVirtualKeyboardAbstractInputMethodPrivate() {
  return new QMetaType(QMetaType::fromType<QVirtualKeyboardAbstractInputMethodPrivate>());
}
