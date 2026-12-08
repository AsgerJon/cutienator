//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qabstractframeadvanceservice_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qabstractframeadvanceservice_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A Qt3DCore::QAbstractFrameAdvanceServicePrivate that Python can take functions over in. Every Qt3DCore::QAbstractFrameAdvanceServicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QAbstractFrameAdvanceServicePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QAbstractFrameAdvanceServicePrivate : public Qt3DCore::QAbstractFrameAdvanceServicePrivate {
public:
  using Qt3DCore::QAbstractFrameAdvanceServicePrivate::QAbstractFrameAdvanceServicePrivate;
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
      CuteQt3DCore_QAbstractFrameAdvanceServicePrivateCall0 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractFrameAdvanceServicePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DCore::QAbstractFrameAdvanceServicePrivate::QAbstractFrameAdvanceServi
//      cePrivate(const QString &description)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractFrameAdvanceServicePrivate *ritual_ZN8Qt3DCore35QAbstractFrameAdvanceServicePrivateC1ERK7QString(
    const QString *description) {
  return new CuteQt3DCore_QAbstractFrameAdvanceServicePrivate(*description);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a
//      CuteQt3DCore_QAbstractFrameAdvanceServicePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QAbstractFrameAdvanceServicePrivate(
    Qt3DCore::QAbstractFrameAdvanceServicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QAbstractFrameAdvanceServicePrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DCore::QAbstractFrameAdvanceServicePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QAbstractFrameAdvanceServicePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QAbstractFrameAdvanceServicePrivate>());
}
