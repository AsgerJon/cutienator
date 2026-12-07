//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandshell_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandshell.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwaylandshell_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QWaylandShellPrivate that Python can take functions over in. Every QWaylandShellPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWaylandShellPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWaylandShellPrivate : public QWaylandShellPrivate {
public:
  using QWaylandShellPrivate::QWaylandShellPrivate;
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
      CuteQWaylandShellPrivateCall0 cuteCall = reinterpret_cast<CuteQWaylandShellPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWaylandShell *QWaylandShellPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandShell *ritual_ZN20QWaylandShellPrivate6q_funcEv(
    QWaylandShellPrivate *self) {
  return self->q_func();
}

//  const QWaylandShell *QWaylandShellPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandShell *ritual_ZNK20QWaylandShellPrivate6q_funcEv(
    const QWaylandShellPrivate *self) {
  return self->q_func();
}

//  QWaylandShellPrivate::QWaylandShellPrivate()
extern "C" Q_DECL_EXPORT
QWaylandShellPrivate *ritual_ZN20QWaylandShellPrivateC1Ev() {
  return new CuteQWaylandShellPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QWaylandShell::FocusPolicy
//      QWaylandShellPrivate::focusPolicy
extern "C" Q_DECL_EXPORT
QWaylandShell::FocusPolicy ritual_get_20QWaylandShellPrivate11focusPolicy(
    QWaylandShellPrivate *self) {
  return self->focusPolicy;
}

//  writes the data member QWaylandShell::FocusPolicy
//      QWaylandShellPrivate::focusPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_20QWaylandShellPrivate11focusPolicy(
    QWaylandShellPrivate *self,
    QWaylandShell::FocusPolicy value) {
  self->focusPolicy = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQWaylandShellPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandShellPrivate(
    QWaylandShellPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandShellPrivate *>(self)->take(key, call);
}

//  the QMetaType of QWaylandShellPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandShellPrivate() {
  return new QMetaType(QMetaType::fromType<QWaylandShellPrivate>());
}
