//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qpickingsettings_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qpickingsettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QPickingSettingsPrivate that Python can take functions over in. Every Qt3DRender::QPickingSettingsPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QPickingSettingsPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QPickingSettingsPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QPickingSettingsPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QPickingSettingsPrivate : public Qt3DRender::QPickingSettingsPrivate {
public:
  using Qt3DRender::QPickingSettingsPrivate::QPickingSettingsPrivate;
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
      CuteQt3DRender_QPickingSettingsPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QPickingSettingsPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsPrivateCall1>(taken[1]);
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
      CuteQt3DRender_QPickingSettingsPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QPickingSettingsPrivate::QPickingSettingsPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettingsPrivate *ritual_ZN10Qt3DRender23QPickingSettingsPrivateC1Ev() {
  return new CuteQt3DRender_QPickingSettingsPrivate();
}

//  a Python function taken by a CuteQt3DRender_QPickingSettingsPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QPickingSettingsPrivate(
    Qt3DRender::QPickingSettingsPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QPickingSettingsPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPickingSettings::PickMethod
//      Qt3DRender::QPickingSettingsPrivate::m_pickMethod
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickMethod ritual_get_10Qt3DRender23QPickingSettingsPrivate12m_pickMethod(
    Qt3DRender::QPickingSettingsPrivate *self) {
  return self->m_pickMethod;
}

//  writes the data member QPickingSettings::PickMethod
//      Qt3DRender::QPickingSettingsPrivate::m_pickMethod
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QPickingSettingsPrivate12m_pickMethod(
    Qt3DRender::QPickingSettingsPrivate *self,
    Qt3DRender::QPickingSettings::PickMethod value) {
  self->m_pickMethod = value;
}

//  reads the data member QPickingSettings::PickResultMode
//      Qt3DRender::QPickingSettingsPrivate::m_pickResultMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickResultMode ritual_get_10Qt3DRender23QPickingSettingsPrivate16m_pickResultMode(
    Qt3DRender::QPickingSettingsPrivate *self) {
  return self->m_pickResultMode;
}

//  writes the data member QPickingSettings::PickResultMode
//      Qt3DRender::QPickingSettingsPrivate::m_pickResultMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QPickingSettingsPrivate16m_pickResultMode(
    Qt3DRender::QPickingSettingsPrivate *self,
    Qt3DRender::QPickingSettings::PickResultMode value) {
  self->m_pickResultMode = value;
}

//  reads the data member QPickingSettings::FaceOrientationPickingMode
//      Qt3DRender::QPickingSettingsPrivate::m_faceOrientationPickingMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::FaceOrientationPickingMode ritual_get_10Qt3DRender23QPickingSettingsPrivate28m_faceOrientationPickingMode(
    Qt3DRender::QPickingSettingsPrivate *self) {
  return self->m_faceOrientationPickingMode;
}

//  writes the data member QPickingSettings::FaceOrientationPickingMode
//      Qt3DRender::QPickingSettingsPrivate::m_faceOrientationPickingMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QPickingSettingsPrivate28m_faceOrientationPickingMode(
    Qt3DRender::QPickingSettingsPrivate *self,
    Qt3DRender::QPickingSettings::FaceOrientationPickingMode value) {
  self->m_faceOrientationPickingMode = value;
}

//  reads the data member float
//      Qt3DRender::QPickingSettingsPrivate::m_worldSpaceTolerance
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender23QPickingSettingsPrivate21m_worldSpaceTolerance(
    Qt3DRender::QPickingSettingsPrivate *self) {
  return self->m_worldSpaceTolerance;
}

//  writes the data member float
//      Qt3DRender::QPickingSettingsPrivate::m_worldSpaceTolerance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QPickingSettingsPrivate21m_worldSpaceTolerance(
    Qt3DRender::QPickingSettingsPrivate *self,
    float value) {
  self->m_worldSpaceTolerance = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QPickingSettingsPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QPickingSettingsPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QPickingSettingsPrivate>());
}
