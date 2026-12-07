//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qarmature_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qarmature_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DCore::QArmaturePrivate that Python can take functions over in. Every Qt3DCore::QArmaturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QArmaturePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DCore_QArmaturePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QArmaturePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QArmaturePrivate : public Qt3DCore::QArmaturePrivate {
public:
  using Qt3DCore::QArmaturePrivate::QArmaturePrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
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

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QArmaturePrivateCall0 call = reinterpret_cast<CuteQt3DCore_QArmaturePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QArmaturePrivateCall1 call = reinterpret_cast<CuteQt3DCore_QArmaturePrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_QArmaturePrivateCall2 call = reinterpret_cast<CuteQt3DCore_QArmaturePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DCore::QArmaturePrivate::QArmaturePrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QArmaturePrivate *ritual_ZN8Qt3DCore16QArmaturePrivateC1Ev() {
  return new CuteQt3DCore_QArmaturePrivate();
}

//  QArmature *Qt3DCore::QArmaturePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QArmature *ritual_ZN8Qt3DCore16QArmaturePrivate6q_funcEv(
    Qt3DCore::QArmaturePrivate *self) {
  return self->q_func();
}

//  const QArmature *Qt3DCore::QArmaturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QArmature *ritual_ZNK8Qt3DCore16QArmaturePrivate6q_funcEv(
    const Qt3DCore::QArmaturePrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DCore_QArmaturePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QArmaturePrivate(
    Qt3DCore::QArmaturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QArmaturePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAbstractSkeleton *
//      Qt3DCore::QArmaturePrivate::m_skeleton
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractSkeleton *ritual_get_8Qt3DCore16QArmaturePrivate10m_skeleton(
    Qt3DCore::QArmaturePrivate *self) {
  return self->m_skeleton;
}

//  writes the data member QAbstractSkeleton *
//      Qt3DCore::QArmaturePrivate::m_skeleton
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore16QArmaturePrivate10m_skeleton(
    Qt3DCore::QArmaturePrivate *self,
    Qt3DCore::QAbstractSkeleton *value) {
  self->m_skeleton = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QArmaturePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QArmaturePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QArmaturePrivate>());
}
