//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qlevelofdetail_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qlevelofdetail_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QLevelOfDetailPrivate that Python can take functions over in. Every Qt3DRender::QLevelOfDetailPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QLevelOfDetailPrivateCall0)(const void *, int, int *);
typedef void (*CuteQt3DRender_QLevelOfDetailPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QLevelOfDetailPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QLevelOfDetailPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QLevelOfDetailPrivate : public Qt3DRender::QLevelOfDetailPrivate {
public:
  using Qt3DRender::QLevelOfDetailPrivate::QLevelOfDetailPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender21QLevelOfDetailPrivate15setCurrentIndexEi")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DRender::QLevelOfDetailPrivate::setCurrentIndex(int
  //      currentIndex)
  void setCurrentIndex(int currentIndex) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QLevelOfDetailPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QLevelOfDetailPrivateCall0>(taken[0]);
      call(this, currentIndex, &handled);
      if (handled) return;
    }
    Qt3DRender::QLevelOfDetailPrivate::setCurrentIndex(currentIndex);
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QLevelOfDetailPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QLevelOfDetailPrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QLevelOfDetailPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QLevelOfDetailPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_QLevelOfDetailPrivateCall3 call = reinterpret_cast<CuteQt3DRender_QLevelOfDetailPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QLevelOfDetailPrivate::QLevelOfDetailPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetailPrivate *ritual_ZN10Qt3DRender21QLevelOfDetailPrivateC1Ev() {
  return new CuteQt3DRender_QLevelOfDetailPrivate();
}

//  QLevelOfDetail *Qt3DRender::QLevelOfDetailPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetail *ritual_ZN10Qt3DRender21QLevelOfDetailPrivate6q_funcEv(
    Qt3DRender::QLevelOfDetailPrivate *self) {
  return self->q_func();
}

//  const QLevelOfDetail *Qt3DRender::QLevelOfDetailPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QLevelOfDetail *ritual_ZNK10Qt3DRender21QLevelOfDetailPrivate6q_funcEv(
    const Qt3DRender::QLevelOfDetailPrivate *self) {
  return self->q_func();
}

//  void Qt3DRender::QLevelOfDetailPrivate::setCurrentIndex(int currentIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender21QLevelOfDetailPrivate15setCurrentIndexEi(
    Qt3DRender::QLevelOfDetailPrivate *self,
    int currentIndex) {
  self->setCurrentIndex(currentIndex);
}

//  a Python function taken by a CuteQt3DRender_QLevelOfDetailPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QLevelOfDetailPrivate(
    Qt3DRender::QLevelOfDetailPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QLevelOfDetailPrivate *>(self)->take(key, call);
}

//  void Qt3DRender::QLevelOfDetailPrivate::setCurrentIndex(int currentIndex)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender21QLevelOfDetailPrivate15setCurrentIndexEi(
    Qt3DRender::QLevelOfDetailPrivate *self,
    int currentIndex) {
  self->Qt3DRender::QLevelOfDetailPrivate::setCurrentIndex(currentIndex);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/qlevelofdetailboundingsphere.h>
#include <QtCore/qlist.h>

//  reads the data member QCamera *
//      Qt3DRender::QLevelOfDetailPrivate::m_camera
extern "C" Q_DECL_EXPORT
Qt3DRender::QCamera *ritual_get_10Qt3DRender21QLevelOfDetailPrivate8m_camera(
    Qt3DRender::QLevelOfDetailPrivate *self) {
  return self->m_camera;
}

//  writes the data member QCamera *
//      Qt3DRender::QLevelOfDetailPrivate::m_camera
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QLevelOfDetailPrivate8m_camera(
    Qt3DRender::QLevelOfDetailPrivate *self,
    Qt3DRender::QCamera *value) {
  self->m_camera = value;
}

//  reads the data member int
//      Qt3DRender::QLevelOfDetailPrivate::m_currentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender21QLevelOfDetailPrivate14m_currentIndex(
    Qt3DRender::QLevelOfDetailPrivate *self) {
  return self->m_currentIndex;
}

//  writes the data member int
//      Qt3DRender::QLevelOfDetailPrivate::m_currentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QLevelOfDetailPrivate14m_currentIndex(
    Qt3DRender::QLevelOfDetailPrivate *self,
    int value) {
  self->m_currentIndex = value;
}

//  reads the data member QLevelOfDetail::ThresholdType
//      Qt3DRender::QLevelOfDetailPrivate::m_thresholdType
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetail::ThresholdType ritual_get_10Qt3DRender21QLevelOfDetailPrivate15m_thresholdType(
    Qt3DRender::QLevelOfDetailPrivate *self) {
  return self->m_thresholdType;
}

//  writes the data member QLevelOfDetail::ThresholdType
//      Qt3DRender::QLevelOfDetailPrivate::m_thresholdType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QLevelOfDetailPrivate15m_thresholdType(
    Qt3DRender::QLevelOfDetailPrivate *self,
    Qt3DRender::QLevelOfDetail::ThresholdType value) {
  self->m_thresholdType = value;
}

//  reads the data member QList<qreal>
//      Qt3DRender::QLevelOfDetailPrivate::m_thresholds
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_10Qt3DRender21QLevelOfDetailPrivate12m_thresholds(
    Qt3DRender::QLevelOfDetailPrivate *self) {
  return &self->m_thresholds;
}

//  writes the data member QList<qreal>
//      Qt3DRender::QLevelOfDetailPrivate::m_thresholds
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QLevelOfDetailPrivate12m_thresholds(
    Qt3DRender::QLevelOfDetailPrivate *self,
    const QList<double> *value) {
  self->m_thresholds = *value;
}

//  reads the data member QLevelOfDetailBoundingSphere
//      Qt3DRender::QLevelOfDetailPrivate::m_volumeOverride
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetailBoundingSphere *ritual_get_10Qt3DRender21QLevelOfDetailPrivate16m_volumeOverride(
    Qt3DRender::QLevelOfDetailPrivate *self) {
  return &self->m_volumeOverride;
}

//  writes the data member QLevelOfDetailBoundingSphere
//      Qt3DRender::QLevelOfDetailPrivate::m_volumeOverride
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QLevelOfDetailPrivate16m_volumeOverride(
    Qt3DRender::QLevelOfDetailPrivate *self,
    const Qt3DRender::QLevelOfDetailBoundingSphere *value) {
  self->m_volumeOverride = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QLevelOfDetailPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QLevelOfDetailPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QLevelOfDetailPrivate>());
}
