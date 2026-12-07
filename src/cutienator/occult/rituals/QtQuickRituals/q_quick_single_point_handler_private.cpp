//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicksinglepointhandler_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicksinglepointhandler_p.h>
#include <QtQuick/private/qquicksinglepointhandler_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickSinglePointHandlerPrivate that Python can take functions over in. Every QQuickSinglePointHandlerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickSinglePointHandlerPrivateCall0)(const void *, QQuickItem *, QQuickItem *, int *);
typedef void (*CuteQQuickSinglePointHandlerPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickSinglePointHandlerPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickSinglePointHandlerPrivate : public QQuickSinglePointHandlerPrivate {
public:
  using QQuickSinglePointHandlerPrivate::QQuickSinglePointHandlerPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10QQuickItemS1_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickPointerHandlerPrivate::onParentChanged(QQuickItem *a0,
  //      QQuickItem *a1)
  void onParentChanged(QQuickItem *a0, QQuickItem *a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerPrivateCall0 call = reinterpret_cast<CuteQQuickSinglePointHandlerPrivateCall0>(taken[0]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onParentChanged(a0, a1);
  }

  //  void QQuickPointerHandlerPrivate::onEnabledChanged()
  void onEnabledChanged() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerPrivateCall1 call = reinterpret_cast<CuteQQuickSinglePointHandlerPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onEnabledChanged();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerPrivateCall2 call = reinterpret_cast<CuteQQuickSinglePointHandlerPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickSinglePointHandler *QQuickSinglePointHandlerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickSinglePointHandler *ritual_ZN31QQuickSinglePointHandlerPrivate6q_funcEv(
    QQuickSinglePointHandlerPrivate *self) {
  return self->q_func();
}

//  const QQuickSinglePointHandler *QQuickSinglePointHandlerPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickSinglePointHandler *ritual_ZNK31QQuickSinglePointHandlerPrivate6q_funcEv(
    const QQuickSinglePointHandlerPrivate *self) {
  return self->q_func();
}

//  QQuickSinglePointHandlerPrivate
//      *QQuickSinglePointHandlerPrivate::get(QQuickSinglePointHandler *q)
extern "C" Q_DECL_EXPORT
QQuickSinglePointHandlerPrivate *ritual_ZN31QQuickSinglePointHandlerPrivate3getEP24QQuickSinglePointHandler(
    QQuickSinglePointHandler *q) {
  return QQuickSinglePointHandlerPrivate::get(q);
}

//  const QQuickSinglePointHandlerPrivate
//      *QQuickSinglePointHandlerPrivate::get(const QQuickSinglePointHandler
//      *q)
extern "C" Q_DECL_EXPORT
const QQuickSinglePointHandlerPrivate *ritual_ZN31QQuickSinglePointHandlerPrivate3getEPK24QQuickSinglePointHandler(
    const QQuickSinglePointHandler *q) {
  return QQuickSinglePointHandlerPrivate::get(q);
}

//  QQuickSinglePointHandlerPrivate::QQuickSinglePointHandlerPrivate()
extern "C" Q_DECL_EXPORT
QQuickSinglePointHandlerPrivate *ritual_ZN31QQuickSinglePointHandlerPrivateC1Ev() {
  return new CuteQQuickSinglePointHandlerPrivate();
}

//  void QQuickSinglePointHandlerPrivate::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuickSinglePointHandlerPrivate5resetEv(
    QQuickSinglePointHandlerPrivate *self) {
  self->reset();
}

//  a Python function taken by a CuteQQuickSinglePointHandlerPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickSinglePointHandlerPrivate(
    QQuickSinglePointHandlerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickSinglePointHandlerPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/private/qquickhandlerpoint_p.h>

//  reads the data member QQuickHandlerPoint
//      QQuickSinglePointHandlerPrivate::pointInfo
extern "C" Q_DECL_EXPORT
QQuickHandlerPoint *ritual_get_31QQuickSinglePointHandlerPrivate9pointInfo(
    QQuickSinglePointHandlerPrivate *self) {
  return &self->pointInfo;
}

//  writes the data member QQuickHandlerPoint
//      QQuickSinglePointHandlerPrivate::pointInfo
extern "C" Q_DECL_EXPORT
void ritual_set_31QQuickSinglePointHandlerPrivate9pointInfo(
    QQuickSinglePointHandlerPrivate *self,
    const QQuickHandlerPoint *value) {
  self->pointInfo = *value;
}

//  reads the data member bool
//      QQuickSinglePointHandlerPrivate::ignoreAdditionalPoints
extern "C" Q_DECL_EXPORT
bool ritual_get_31QQuickSinglePointHandlerPrivate22ignoreAdditionalPoints(
    QQuickSinglePointHandlerPrivate *self) {
  return self->ignoreAdditionalPoints;
}

//  writes the data member bool
//      QQuickSinglePointHandlerPrivate::ignoreAdditionalPoints
extern "C" Q_DECL_EXPORT
void ritual_set_31QQuickSinglePointHandlerPrivate22ignoreAdditionalPoints(
    QQuickSinglePointHandlerPrivate *self,
    bool value) {
  self->ignoreAdditionalPoints = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickSinglePointHandlerPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickSinglePointHandlerPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickSinglePointHandlerPrivate>());
}
