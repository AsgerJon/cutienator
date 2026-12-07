//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwaylandshellsurface_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandshellsurface.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwaylandshellsurface_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QWaylandShellSurfacePrivate that Python can take functions over in. Every QWaylandShellSurfacePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWaylandShellSurfacePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWaylandShellSurfacePrivate : public QWaylandShellSurfacePrivate {
public:
  using QWaylandShellSurfacePrivate::QWaylandShellSurfacePrivate;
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
      CuteQWaylandShellSurfacePrivateCall0 cuteCall = reinterpret_cast<CuteQWaylandShellSurfacePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWaylandShellSurface *QWaylandShellSurfacePrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandShellSurface *ritual_ZN27QWaylandShellSurfacePrivate6q_funcEv(
    QWaylandShellSurfacePrivate *self) {
  return self->q_func();
}

//  const QWaylandShellSurface *QWaylandShellSurfacePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandShellSurface *ritual_ZNK27QWaylandShellSurfacePrivate6q_funcEv(
    const QWaylandShellSurfacePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWaylandShellSurfacePrivate::QWaylandShellSurfacePrivate()
extern "C" Q_DECL_EXPORT
QWaylandShellSurfacePrivate *ritual_ZN27QWaylandShellSurfacePrivateC1Ev() {
  return new CuteQWaylandShellSurfacePrivate();
}

//  reads the data member bool QWaylandShellSurfacePrivate::modal
extern "C" Q_DECL_EXPORT
bool ritual_get_27QWaylandShellSurfacePrivate5modal(
    QWaylandShellSurfacePrivate *self) {
  return self->modal;
}

//  writes the data member bool QWaylandShellSurfacePrivate::modal
extern "C" Q_DECL_EXPORT
void ritual_set_27QWaylandShellSurfacePrivate5modal(
    QWaylandShellSurfacePrivate *self,
    bool value) {
  self->modal = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQWaylandShellSurfacePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandShellSurfacePrivate(
    QWaylandShellSurfacePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandShellSurfacePrivate *>(self)->take(key, call);
}

//  the QMetaType of QWaylandShellSurfacePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandShellSurfacePrivate() {
  return new QMetaType(QMetaType::fromType<QWaylandShellSurfacePrivate>());
}
