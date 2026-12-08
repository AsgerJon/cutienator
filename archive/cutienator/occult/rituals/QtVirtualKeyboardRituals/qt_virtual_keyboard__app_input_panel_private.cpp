//  Written by dev_tooling.RitualGenerator from the records of
//  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/appinputpanel_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/private/appinputpanel_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QtVirtualKeyboard::AppInputPanelPrivate that Python can take functions over in. Every QtVirtualKeyboard::AppInputPanelPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQtVirtualKeyboard_AppInputPanelPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQtVirtualKeyboard_AppInputPanelPrivate : public QtVirtualKeyboard::AppInputPanelPrivate {
public:
  using QtVirtualKeyboard::AppInputPanelPrivate::AppInputPanelPrivate;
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
      CuteQtVirtualKeyboard_AppInputPanelPrivateCall0 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_AppInputPanelPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QtVirtualKeyboard::AppInputPanelPrivate::AppInputPanelPrivate()
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::AppInputPanelPrivate *ritual_ZN17QtVirtualKeyboard20AppInputPanelPrivateC1Ev() {
  return new CuteQtVirtualKeyboard_AppInputPanelPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      QtVirtualKeyboard::AppInputPanelPrivate::visible
extern "C" Q_DECL_EXPORT
bool ritual_get_17QtVirtualKeyboard20AppInputPanelPrivate7visible(
    QtVirtualKeyboard::AppInputPanelPrivate *self) {
  return self->visible;
}

//  writes the data member bool
//      QtVirtualKeyboard::AppInputPanelPrivate::visible
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20AppInputPanelPrivate7visible(
    QtVirtualKeyboard::AppInputPanelPrivate *self,
    bool value) {
  self->visible = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQtVirtualKeyboard_AppInputPanelPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtVirtualKeyboard_AppInputPanelPrivate(
    QtVirtualKeyboard::AppInputPanelPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtVirtualKeyboard_AppInputPanelPrivate *>(self)->take(key, call);
}

//  the QMetaType of QtVirtualKeyboard::AppInputPanelPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtVirtualKeyboard_AppInputPanelPrivate() {
  return new QMetaType(QMetaType::fromType<QtVirtualKeyboard::AppInputPanelPrivate>());
}
