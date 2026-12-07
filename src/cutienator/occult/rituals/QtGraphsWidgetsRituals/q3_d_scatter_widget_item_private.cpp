//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphsWidgets/6.12.0/QtGraphsWidgets/private/q3dscatterwidgetitem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphsWidgets/qgraphswidgetsglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(graphs_3d_scatter3d)
#include <QtCore/private/qglobal_p.h>
#include <QtGraphsWidgets/q3dscatterwidgetitem.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphsWidgets/QtGraphsWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphsWidgets/private/q3dscatterwidgetitem_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A Q3DScatterWidgetItemPrivate that Python can take functions over in. Every Q3DScatterWidgetItemPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQ3DScatterWidgetItemPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQ3DScatterWidgetItemPrivate : public Q3DScatterWidgetItemPrivate {
public:
  using Q3DScatterWidgetItemPrivate::Q3DScatterWidgetItemPrivate;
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
      CuteQ3DScatterWidgetItemPrivateCall0 cuteCall = reinterpret_cast<CuteQ3DScatterWidgetItemPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Q3DScatterWidgetItem *Q3DScatterWidgetItemPrivate::q_func()
extern "C" Q_DECL_EXPORT
Q3DScatterWidgetItem *ritual_ZN27Q3DScatterWidgetItemPrivate6q_funcEv(
    Q3DScatterWidgetItemPrivate *self) {
  return self->q_func();
}

//  const Q3DScatterWidgetItem *Q3DScatterWidgetItemPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Q3DScatterWidgetItem *ritual_ZNK27Q3DScatterWidgetItemPrivate6q_funcEv(
    const Q3DScatterWidgetItemPrivate *self) {
  return self->q_func();
}

//  Q3DScatterWidgetItemPrivate::Q3DScatterWidgetItemPrivate()
extern "C" Q_DECL_EXPORT
Q3DScatterWidgetItemPrivate *ritual_ZN27Q3DScatterWidgetItemPrivateC1Ev() {
  return new CuteQ3DScatterWidgetItemPrivate();
}

#endif  // QT_CONFIG(graphs_3d_scatter3d)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphs_3d_scatter3d)

//  a Python function taken by a CuteQ3DScatterWidgetItemPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Q3DScatterWidgetItemPrivate(
    Q3DScatterWidgetItemPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQ3DScatterWidgetItemPrivate *>(self)->take(key, call);
}

//  the QMetaType of Q3DScatterWidgetItemPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Q3DScatterWidgetItemPrivate() {
  return new QMetaType(QMetaType::fromType<Q3DScatterWidgetItemPrivate>());
}

#endif  // QT_CONFIG(graphs_3d_scatter3d)
