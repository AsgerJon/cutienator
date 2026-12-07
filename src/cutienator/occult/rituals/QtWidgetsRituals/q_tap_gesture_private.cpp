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

//  A QTapGesturePrivate that Python can take functions over in. Every QTapGesturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQTapGesturePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQTapGesturePrivate : public QTapGesturePrivate {
public:
  using QTapGesturePrivate::QTapGesturePrivate;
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
      CuteQTapGesturePrivateCall0 cuteCall = reinterpret_cast<CuteQTapGesturePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QTapGesture *QTapGesturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QTapGesture *ritual_ZN18QTapGesturePrivate6q_funcEv(
    QTapGesturePrivate *self) {
  return self->q_func();
}

//  const QTapGesture *QTapGesturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QTapGesture *ritual_ZNK18QTapGesturePrivate6q_funcEv(
    const QTapGesturePrivate *self) {
  return self->q_func();
}

//  QTapGesturePrivate::QTapGesturePrivate()
extern "C" Q_DECL_EXPORT
QTapGesturePrivate *ritual_ZN18QTapGesturePrivateC1Ev() {
  return new CuteQTapGesturePrivate();
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)
#include <QtCore/qpoint.h>

//  reads the data member QPointF QTapGesturePrivate::position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QTapGesturePrivate8position(QTapGesturePrivate *self) {
  return &self->position;
}

//  writes the data member QPointF QTapGesturePrivate::position
extern "C" Q_DECL_EXPORT
void ritual_set_18QTapGesturePrivate8position(
    QTapGesturePrivate *self,
    const QPointF *value) {
  self->position = *value;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  a Python function taken by a CuteQTapGesturePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTapGesturePrivate(
    QTapGesturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTapGesturePrivate *>(self)->take(key, call);
}

//  the QMetaType of QTapGesturePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTapGesturePrivate() {
  return new QMetaType(QMetaType::fromType<QTapGesturePrivate>());
}

#endif  // !defined(QT_NO_GESTURES)
