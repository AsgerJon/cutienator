//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphsWidgets/6.12.0/QtGraphsWidgets/private/q3dsurfacewidgetitem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphsWidgets/qgraphswidgetsglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(graphs_3d_surface3d)
#include <QtCore/private/qglobal_p.h>
#include <QtGraphsWidgets/q3dsurfacewidgetitem.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphsWidgets/QtGraphsWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphsWidgets/private/q3dsurfacewidgetitem_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A Q3DSurfaceWidgetItemPrivate that Python can take functions over in. Every Q3DSurfaceWidgetItemPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQ3DSurfaceWidgetItemPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQ3DSurfaceWidgetItemPrivate : public Q3DSurfaceWidgetItemPrivate {
public:
  using Q3DSurfaceWidgetItemPrivate::Q3DSurfaceWidgetItemPrivate;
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
      CuteQ3DSurfaceWidgetItemPrivateCall0 cuteCall = reinterpret_cast<CuteQ3DSurfaceWidgetItemPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Q3DSurfaceWidgetItem *Q3DSurfaceWidgetItemPrivate::q_func()
extern "C" Q_DECL_EXPORT
Q3DSurfaceWidgetItem *ritual_ZN27Q3DSurfaceWidgetItemPrivate6q_funcEv(
    Q3DSurfaceWidgetItemPrivate *self) {
  return self->q_func();
}

//  const Q3DSurfaceWidgetItem *Q3DSurfaceWidgetItemPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Q3DSurfaceWidgetItem *ritual_ZNK27Q3DSurfaceWidgetItemPrivate6q_funcEv(
    const Q3DSurfaceWidgetItemPrivate *self) {
  return self->q_func();
}

//  Q3DSurfaceWidgetItemPrivate::Q3DSurfaceWidgetItemPrivate()
extern "C" Q_DECL_EXPORT
Q3DSurfaceWidgetItemPrivate *ritual_ZN27Q3DSurfaceWidgetItemPrivateC1Ev() {
  return new CuteQ3DSurfaceWidgetItemPrivate();
}

#endif  // QT_CONFIG(graphs_3d_surface3d)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphs_3d_surface3d)

//  a Python function taken by a CuteQ3DSurfaceWidgetItemPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Q3DSurfaceWidgetItemPrivate(
    Q3DSurfaceWidgetItemPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQ3DSurfaceWidgetItemPrivate *>(self)->take(key, call);
}

//  the QMetaType of Q3DSurfaceWidgetItemPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Q3DSurfaceWidgetItemPrivate() {
  return new QMetaType(QMetaType::fromType<Q3DSurfaceWidgetItemPrivate>());
}

#endif  // QT_CONFIG(graphs_3d_surface3d)
