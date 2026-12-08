//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qcoresettings_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qcoresettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DCore::QCoreSettingsPrivate that Python can take functions over in. Every Qt3DCore::QCoreSettingsPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QCoreSettingsPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DCore_QCoreSettingsPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QCoreSettingsPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QCoreSettingsPrivate : public Qt3DCore::QCoreSettingsPrivate {
public:
  using Qt3DCore::QCoreSettingsPrivate::QCoreSettingsPrivate;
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
      CuteQt3DCore_QCoreSettingsPrivateCall0 call = reinterpret_cast<CuteQt3DCore_QCoreSettingsPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QCoreSettingsPrivateCall1 call = reinterpret_cast<CuteQt3DCore_QCoreSettingsPrivateCall1>(taken[1]);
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
      CuteQt3DCore_QCoreSettingsPrivateCall2 call = reinterpret_cast<CuteQt3DCore_QCoreSettingsPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCoreSettings *Qt3DCore::QCoreSettingsPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QCoreSettings *ritual_ZN8Qt3DCore20QCoreSettingsPrivate6q_funcEv(
    Qt3DCore::QCoreSettingsPrivate *self) {
  return self->q_func();
}

//  const QCoreSettings *Qt3DCore::QCoreSettingsPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QCoreSettings *ritual_ZNK8Qt3DCore20QCoreSettingsPrivate6q_funcEv(
    const Qt3DCore::QCoreSettingsPrivate *self) {
  return self->q_func();
}

//  Qt3DCore::QCoreSettingsPrivate::QCoreSettingsPrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QCoreSettingsPrivate *ritual_ZN8Qt3DCore20QCoreSettingsPrivateC1Ev() {
  return new CuteQt3DCore_QCoreSettingsPrivate();
}

//  QCoreSettingsPrivate *Qt3DCore::QCoreSettingsPrivate::get(QCoreSettings
//      *q)
extern "C" Q_DECL_EXPORT
Qt3DCore::QCoreSettingsPrivate *ritual_ZN8Qt3DCore20QCoreSettingsPrivate3getEPNS_13QCoreSettingsE(
    Qt3DCore::QCoreSettings *q) {
  return Qt3DCore::QCoreSettingsPrivate::get(q);
}

//  a Python function taken by a CuteQt3DCore_QCoreSettingsPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QCoreSettingsPrivate(
    Qt3DCore::QCoreSettingsPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QCoreSettingsPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      Qt3DCore::QCoreSettingsPrivate::m_boundingVolumesEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore20QCoreSettingsPrivate24m_boundingVolumesEnabled(
    Qt3DCore::QCoreSettingsPrivate *self) {
  return self->m_boundingVolumesEnabled;
}

//  writes the data member bool
//      Qt3DCore::QCoreSettingsPrivate::m_boundingVolumesEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QCoreSettingsPrivate24m_boundingVolumesEnabled(
    Qt3DCore::QCoreSettingsPrivate *self,
    bool value) {
  self->m_boundingVolumesEnabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QCoreSettingsPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QCoreSettingsPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QCoreSettingsPrivate>());
}
