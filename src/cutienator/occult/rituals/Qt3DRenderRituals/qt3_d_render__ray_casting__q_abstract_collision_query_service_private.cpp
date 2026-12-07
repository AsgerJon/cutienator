//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qabstractcollisionqueryservice_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qabstractcollisionqueryservice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate that Python can take functions over in. Every Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_RayCasting_QAbstractCollisionQueryServicePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_RayCasting_QAbstractCollisionQueryServicePrivate : public Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate {
public:
  using Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate::QAbstractCollisionQueryServicePrivate;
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
      CuteQt3DRender_RayCasting_QAbstractCollisionQueryServicePrivateCall0 cuteCall = reinterpret_cast<CuteQt3DRender_RayCasting_QAbstractCollisionQueryServicePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate::QAbstractC
//      ollisionQueryServicePrivate(const QString &description)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate *ritual_ZN10Qt3DRender10RayCasting37QAbstractCollisionQueryServicePrivateC1ERK7QString(
    const QString *description) {
  return new CuteQt3DRender_RayCasting_QAbstractCollisionQueryServicePrivate(
      *description);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a
//      CuteQt3DRender_RayCasting_QAbstractCollisionQueryServicePrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_RayCasting_QAbstractCollisionQueryServicePrivate(
    Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_RayCasting_QAbstractCollisionQueryServicePrivate *>(self)->take(key, call);
}

//  the QMetaType of
//      Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_RayCasting_QAbstractCollisionQueryServicePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate>());
}
