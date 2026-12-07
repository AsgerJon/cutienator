//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qpointsize_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qpointsize_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QPointSizePrivate that Python can take functions over in. Every Qt3DRender::QPointSizePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QPointSizePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QPointSizePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QPointSizePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QPointSizePrivate : public Qt3DRender::QPointSizePrivate {
public:
  using Qt3DRender::QPointSizePrivate::QPointSizePrivate;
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
      CuteQt3DRender_QPointSizePrivateCall0 call = reinterpret_cast<CuteQt3DRender_QPointSizePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QPointSizePrivateCall1 call = reinterpret_cast<CuteQt3DRender_QPointSizePrivateCall1>(taken[1]);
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
      CuteQt3DRender_QPointSizePrivateCall2 call = reinterpret_cast<CuteQt3DRender_QPointSizePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QPointSizePrivate::QPointSizePrivate(QPointSize::SizeMode
//      sizeMode, float value)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPointSizePrivate *ritual_ZN10Qt3DRender17QPointSizePrivateC1ENS_10QPointSize8SizeModeEf(
    Qt3DRender::QPointSize::SizeMode sizeMode,
    float value) {
  return new CuteQt3DRender_QPointSizePrivate(sizeMode, value);
}

//  QPointSize *Qt3DRender::QPointSizePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPointSize *ritual_ZN10Qt3DRender17QPointSizePrivate6q_funcEv(
    Qt3DRender::QPointSizePrivate *self) {
  return self->q_func();
}

//  const QPointSize *Qt3DRender::QPointSizePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QPointSize *ritual_ZNK10Qt3DRender17QPointSizePrivate6q_funcEv(
    const Qt3DRender::QPointSizePrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DRender_QPointSizePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QPointSizePrivate(
    Qt3DRender::QPointSizePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QPointSizePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPointSize::SizeMode
//      Qt3DRender::QPointSizePrivate::m_sizeMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QPointSize::SizeMode ritual_get_10Qt3DRender17QPointSizePrivate10m_sizeMode(
    Qt3DRender::QPointSizePrivate *self) {
  return self->m_sizeMode;
}

//  writes the data member QPointSize::SizeMode
//      Qt3DRender::QPointSizePrivate::m_sizeMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPointSizePrivate10m_sizeMode(
    Qt3DRender::QPointSizePrivate *self,
    Qt3DRender::QPointSize::SizeMode value) {
  self->m_sizeMode = value;
}

//  reads the data member float Qt3DRender::QPointSizePrivate::m_value
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender17QPointSizePrivate7m_value(
    Qt3DRender::QPointSizePrivate *self) {
  return self->m_value;
}

//  writes the data member float Qt3DRender::QPointSizePrivate::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPointSizePrivate7m_value(
    Qt3DRender::QPointSizePrivate *self,
    float value) {
  self->m_value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QPointSizePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QPointSizePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QPointSizePrivate>());
}
