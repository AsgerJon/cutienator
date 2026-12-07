//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgesture_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if !defined(QT_NO_GESTURES)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qgesture.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgesture_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QTapAndHoldGesturePrivate that Python can take functions over in. Every QTapAndHoldGesturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQTapAndHoldGesturePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQTapAndHoldGesturePrivate : public QTapAndHoldGesturePrivate {
public:
  using QTapAndHoldGesturePrivate::QTapAndHoldGesturePrivate;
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
      CuteQTapAndHoldGesturePrivateCall0 cuteCall = reinterpret_cast<CuteQTapAndHoldGesturePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QTapAndHoldGesture *QTapAndHoldGesturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QTapAndHoldGesture *ritual_ZN25QTapAndHoldGesturePrivate6q_funcEv(
    QTapAndHoldGesturePrivate *self) {
  return self->q_func();
}

//  const QTapAndHoldGesture *QTapAndHoldGesturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QTapAndHoldGesture *ritual_ZNK25QTapAndHoldGesturePrivate6q_funcEv(
    const QTapAndHoldGesturePrivate *self) {
  return self->q_func();
}

//  QTapAndHoldGesturePrivate::QTapAndHoldGesturePrivate()
extern "C" Q_DECL_EXPORT
QTapAndHoldGesturePrivate *ritual_ZN25QTapAndHoldGesturePrivateC1Ev() {
  return new CuteQTapAndHoldGesturePrivate();
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)
#include <QtCore/qpoint.h>

//  reads the data member QPointF QTapAndHoldGesturePrivate::position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_25QTapAndHoldGesturePrivate8position(
    QTapAndHoldGesturePrivate *self) {
  return &self->position;
}

//  writes the data member QPointF QTapAndHoldGesturePrivate::position
extern "C" Q_DECL_EXPORT
void ritual_set_25QTapAndHoldGesturePrivate8position(
    QTapAndHoldGesturePrivate *self,
    const QPointF *value) {
  self->position = *value;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  a Python function taken by a CuteQTapAndHoldGesturePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTapAndHoldGesturePrivate(
    QTapAndHoldGesturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTapAndHoldGesturePrivate *>(self)->take(key, call);
}

//  the QMetaType of QTapAndHoldGesturePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTapAndHoldGesturePrivate() {
  return new QMetaType(QMetaType::fromType<QTapAndHoldGesturePrivate>());
}

#endif  // !defined(QT_NO_GESTURES)
