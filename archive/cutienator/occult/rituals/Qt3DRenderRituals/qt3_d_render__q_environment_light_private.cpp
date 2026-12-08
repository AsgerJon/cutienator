//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qenvironmentlight_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qenvironmentlight_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QEnvironmentLightPrivate that Python can take functions over in. Every Qt3DRender::QEnvironmentLightPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QEnvironmentLightPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QEnvironmentLightPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QEnvironmentLightPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QEnvironmentLightPrivate : public Qt3DRender::QEnvironmentLightPrivate {
public:
  using Qt3DRender::QEnvironmentLightPrivate::QEnvironmentLightPrivate;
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
      CuteQt3DRender_QEnvironmentLightPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QEnvironmentLightPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QEnvironmentLightPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QEnvironmentLightPrivateCall1>(taken[1]);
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
      CuteQt3DRender_QEnvironmentLightPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QEnvironmentLightPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QEnvironmentLightPrivate::QEnvironmentLightPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QEnvironmentLightPrivate *ritual_ZN10Qt3DRender24QEnvironmentLightPrivateC1Ev() {
  return new CuteQt3DRender_QEnvironmentLightPrivate();
}

//  Qt3DRender::QEnvironmentLightPrivate::~QEnvironmentLightPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender24QEnvironmentLightPrivateD1Ev(
    Qt3DRender::QEnvironmentLightPrivate *self) {
  delete self;
}

//  QEnvironmentLight *Qt3DRender::QEnvironmentLightPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QEnvironmentLight *ritual_ZN10Qt3DRender24QEnvironmentLightPrivate6q_funcEv(
    Qt3DRender::QEnvironmentLightPrivate *self) {
  return self->q_func();
}

//  const QEnvironmentLight *Qt3DRender::QEnvironmentLightPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QEnvironmentLight *ritual_ZNK10Qt3DRender24QEnvironmentLightPrivate6q_funcEv(
    const Qt3DRender::QEnvironmentLightPrivate *self) {
  return self->q_func();
}

//  void Qt3DRender::QEnvironmentLightPrivate::_q_updateEnvMapsSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender24QEnvironmentLightPrivate20_q_updateEnvMapsSizeEv(
    Qt3DRender::QEnvironmentLightPrivate *self) {
  self->_q_updateEnvMapsSize();
}

//  a Python function taken by a CuteQt3DRender_QEnvironmentLightPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QEnvironmentLightPrivate(
    Qt3DRender::QEnvironmentLightPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QEnvironmentLightPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QShaderData *
//      Qt3DRender::QEnvironmentLightPrivate::m_shaderData
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderData *ritual_get_10Qt3DRender24QEnvironmentLightPrivate12m_shaderData(
    Qt3DRender::QEnvironmentLightPrivate *self) {
  return self->m_shaderData;
}

//  writes the data member QShaderData *
//      Qt3DRender::QEnvironmentLightPrivate::m_shaderData
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QEnvironmentLightPrivate12m_shaderData(
    Qt3DRender::QEnvironmentLightPrivate *self,
    Qt3DRender::QShaderData *value) {
  self->m_shaderData = value;
}

//  reads the data member QAbstractTexture *
//      Qt3DRender::QEnvironmentLightPrivate::m_irradiance
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_get_10Qt3DRender24QEnvironmentLightPrivate12m_irradiance(
    Qt3DRender::QEnvironmentLightPrivate *self) {
  return self->m_irradiance;
}

//  writes the data member QAbstractTexture *
//      Qt3DRender::QEnvironmentLightPrivate::m_irradiance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QEnvironmentLightPrivate12m_irradiance(
    Qt3DRender::QEnvironmentLightPrivate *self,
    Qt3DRender::QAbstractTexture *value) {
  self->m_irradiance = value;
}

//  reads the data member QAbstractTexture *
//      Qt3DRender::QEnvironmentLightPrivate::m_specular
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_get_10Qt3DRender24QEnvironmentLightPrivate10m_specular(
    Qt3DRender::QEnvironmentLightPrivate *self) {
  return self->m_specular;
}

//  writes the data member QAbstractTexture *
//      Qt3DRender::QEnvironmentLightPrivate::m_specular
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QEnvironmentLightPrivate10m_specular(
    Qt3DRender::QEnvironmentLightPrivate *self,
    Qt3DRender::QAbstractTexture *value) {
  self->m_specular = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QEnvironmentLightPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QEnvironmentLightPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QEnvironmentLightPrivate>());
}
