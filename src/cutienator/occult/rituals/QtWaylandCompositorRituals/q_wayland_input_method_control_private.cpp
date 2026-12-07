//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwaylandinputmethodcontrol_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#if QT_CONFIG(im)
#if QT_CONFIG(im)
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#if QT_CONFIG(im)
#include <QtWaylandCompositor/qwaylandinputmethodcontrol.h>
#endif
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwaylandinputmethodcontrol_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QWaylandInputMethodControlPrivate that Python can take functions over in. Every QWaylandInputMethodControlPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWaylandInputMethodControlPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWaylandInputMethodControlPrivate : public QWaylandInputMethodControlPrivate {
public:
  using QWaylandInputMethodControlPrivate::QWaylandInputMethodControlPrivate;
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
      CuteQWaylandInputMethodControlPrivateCall0 cuteCall = reinterpret_cast<CuteQWaylandInputMethodControlPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWaylandInputMethodControl *QWaylandInputMethodControlPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandInputMethodControl *ritual_ZN33QWaylandInputMethodControlPrivate6q_funcEv(
    QWaylandInputMethodControlPrivate *self) {
  return self->q_func();
}

//  const QWaylandInputMethodControl
//      *QWaylandInputMethodControlPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandInputMethodControl *ritual_ZNK33QWaylandInputMethodControlPrivate6q_funcEv(
    const QWaylandInputMethodControlPrivate *self) {
  return self->q_func();
}

//  QWaylandInputMethodControlPrivate::QWaylandInputMethodControlPrivate(QWay
//      landSurface *surface)
extern "C" Q_DECL_EXPORT
QWaylandInputMethodControlPrivate *ritual_ZN33QWaylandInputMethodControlPrivateC1EP15QWaylandSurface(
    QWaylandSurface *surface) {
  return new CuteQWaylandInputMethodControlPrivate(surface);
}

//  QWaylandTextInput *QWaylandInputMethodControlPrivate::textInput() const
extern "C" Q_DECL_EXPORT
QWaylandTextInput *ritual_ZNK33QWaylandInputMethodControlPrivate9textInputEv(
    const QWaylandInputMethodControlPrivate *self) {
  return self->textInput();
}

//  QWaylandTextInputV3 *QWaylandInputMethodControlPrivate::textInputV3()
//      const
extern "C" Q_DECL_EXPORT
QWaylandTextInputV3 *ritual_ZNK33QWaylandInputMethodControlPrivate11textInputV3Ev(
    const QWaylandInputMethodControlPrivate *self) {
  return self->textInputV3();
}

//  QWaylandQtTextInputMethod
//      *QWaylandInputMethodControlPrivate::textInputMethod() const
extern "C" Q_DECL_EXPORT
QWaylandQtTextInputMethod *ritual_ZNK33QWaylandInputMethodControlPrivate15textInputMethodEv(
    const QWaylandInputMethodControlPrivate *self) {
  return self->textInputMethod();
}

#endif  // QT_CONFIG(im)
#endif  // QT_CONFIG(im)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(im)
#if QT_CONFIG(im)

//  reads the data member QWaylandCompositor *
//      QWaylandInputMethodControlPrivate::compositor
extern "C" Q_DECL_EXPORT
QWaylandCompositor *ritual_get_33QWaylandInputMethodControlPrivate10compositor(
    QWaylandInputMethodControlPrivate *self) {
  return self->compositor;
}

//  writes the data member QWaylandCompositor *
//      QWaylandInputMethodControlPrivate::compositor
extern "C" Q_DECL_EXPORT
void ritual_set_33QWaylandInputMethodControlPrivate10compositor(
    QWaylandInputMethodControlPrivate *self,
    QWaylandCompositor *value) {
  self->compositor = value;
}

//  reads the data member QWaylandSeat *
//      QWaylandInputMethodControlPrivate::seat
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_get_33QWaylandInputMethodControlPrivate4seat(
    QWaylandInputMethodControlPrivate *self) {
  return self->seat;
}

//  writes the data member QWaylandSeat *
//      QWaylandInputMethodControlPrivate::seat
extern "C" Q_DECL_EXPORT
void ritual_set_33QWaylandInputMethodControlPrivate4seat(
    QWaylandInputMethodControlPrivate *self,
    QWaylandSeat *value) {
  self->seat = value;
}

//  reads the data member QWaylandSurface *
//      QWaylandInputMethodControlPrivate::surface
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_get_33QWaylandInputMethodControlPrivate7surface(
    QWaylandInputMethodControlPrivate *self) {
  return self->surface;
}

//  writes the data member QWaylandSurface *
//      QWaylandInputMethodControlPrivate::surface
extern "C" Q_DECL_EXPORT
void ritual_set_33QWaylandInputMethodControlPrivate7surface(
    QWaylandInputMethodControlPrivate *self,
    QWaylandSurface *value) {
  self->surface = value;
}

//  reads the data member bool QWaylandInputMethodControlPrivate::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_33QWaylandInputMethodControlPrivate7enabled(
    QWaylandInputMethodControlPrivate *self) {
  return self->enabled;
}

//  writes the data member bool QWaylandInputMethodControlPrivate::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_33QWaylandInputMethodControlPrivate7enabled(
    QWaylandInputMethodControlPrivate *self,
    bool value) {
  self->enabled = value;
}

#endif  // QT_CONFIG(im)
#endif  // QT_CONFIG(im)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(im)
#if QT_CONFIG(im)

//  a Python function taken by a CuteQWaylandInputMethodControlPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandInputMethodControlPrivate(
    QWaylandInputMethodControlPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandInputMethodControlPrivate *>(self)->take(key, call);
}

//  the QMetaType of QWaylandInputMethodControlPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandInputMethodControlPrivate() {
  return new QMetaType(QMetaType::fromType<QWaylandInputMethodControlPrivate>());
}

#endif  // QT_CONFIG(im)
#endif  // QT_CONFIG(im)
