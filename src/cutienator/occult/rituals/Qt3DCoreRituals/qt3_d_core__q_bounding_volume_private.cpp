//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qboundingvolume_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qboundingvolume_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <cstring>

//  A Qt3DCore::QBoundingVolumePrivate that Python can take functions over in. Every Qt3DCore::QBoundingVolumePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QBoundingVolumePrivateCall0)(const void *, Qt3DCore::QGeometryView *, int *);
typedef void (*CuteQt3DCore_QBoundingVolumePrivateCall1)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DCore_QBoundingVolumePrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QBoundingVolumePrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QBoundingVolumePrivate : public Qt3DCore::QBoundingVolumePrivate {
public:
  using Qt3DCore::QBoundingVolumePrivate::QBoundingVolumePrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore22QBoundingVolumePrivate7setViewEPNS_13QGeometryViewE")) {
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

  //  void Qt3DCore::QBoundingVolumePrivate::setView(QGeometryView *view)
  void setView(Qt3DCore::QGeometryView *view) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QBoundingVolumePrivateCall0 call = reinterpret_cast<CuteQt3DCore_QBoundingVolumePrivateCall0>(taken[0]);
      call(this, view, &handled);
      if (handled) return;
    }
    Qt3DCore::QBoundingVolumePrivate::setView(view);
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QBoundingVolumePrivateCall1 call = reinterpret_cast<CuteQt3DCore_QBoundingVolumePrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_QBoundingVolumePrivateCall2 call = reinterpret_cast<CuteQt3DCore_QBoundingVolumePrivateCall2>(taken[2]);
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
      CuteQt3DCore_QBoundingVolumePrivateCall3 call = reinterpret_cast<CuteQt3DCore_QBoundingVolumePrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QBoundingVolume *Qt3DCore::QBoundingVolumePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QBoundingVolume *ritual_ZN8Qt3DCore22QBoundingVolumePrivate6q_funcEv(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return self->q_func();
}

//  const QBoundingVolume *Qt3DCore::QBoundingVolumePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QBoundingVolume *ritual_ZNK8Qt3DCore22QBoundingVolumePrivate6q_funcEv(
    const Qt3DCore::QBoundingVolumePrivate *self) {
  return self->q_func();
}

//  Qt3DCore::QBoundingVolumePrivate::QBoundingVolumePrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QBoundingVolumePrivate *ritual_ZN8Qt3DCore22QBoundingVolumePrivateC1Ev() {
  return new CuteQt3DCore_QBoundingVolumePrivate();
}

//  void Qt3DCore::QBoundingVolumePrivate::setImplicitBounds(const QVector3D
//      &minPoint, const QVector3D &maxPoint, const QVector3D &center, float
//      radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore22QBoundingVolumePrivate17setImplicitBoundsERK9QVector3DS3_S3_f(
    Qt3DCore::QBoundingVolumePrivate *self,
    const QVector3D *minPoint,
    const QVector3D *maxPoint,
    const QVector3D *center,
    float radius) {
  self->setImplicitBounds(*minPoint, *maxPoint, *center, radius);
}

//  void Qt3DCore::QBoundingVolumePrivate::setView(QGeometryView *view)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore22QBoundingVolumePrivate7setViewEPNS_13QGeometryViewE(
    Qt3DCore::QBoundingVolumePrivate *self,
    Qt3DCore::QGeometryView *view) {
  self->setView(view);
}

//  QBoundingVolumePrivate
//      *Qt3DCore::QBoundingVolumePrivate::get(QBoundingVolume *q)
extern "C" Q_DECL_EXPORT
Qt3DCore::QBoundingVolumePrivate *ritual_ZN8Qt3DCore22QBoundingVolumePrivate3getEPNS_15QBoundingVolumeE(
    Qt3DCore::QBoundingVolume *q) {
  return Qt3DCore::QBoundingVolumePrivate::get(q);
}

//  a Python function taken by a CuteQt3DCore_QBoundingVolumePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QBoundingVolumePrivate(
    Qt3DCore::QBoundingVolumePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QBoundingVolumePrivate *>(self)->take(key, call);
}

//  void Qt3DCore::QBoundingVolumePrivate::setView(QGeometryView *view)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore22QBoundingVolumePrivate7setViewEPNS_13QGeometryViewE(
    Qt3DCore::QBoundingVolumePrivate *self,
    Qt3DCore::QGeometryView *view) {
  self->Qt3DCore::QBoundingVolumePrivate::setView(view);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QGeometryView *
//      Qt3DCore::QBoundingVolumePrivate::m_view
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryView *ritual_get_8Qt3DCore22QBoundingVolumePrivate6m_view(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return self->m_view;
}

//  writes the data member QGeometryView *
//      Qt3DCore::QBoundingVolumePrivate::m_view
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate6m_view(
    Qt3DCore::QBoundingVolumePrivate *self,
    Qt3DCore::QGeometryView *value) {
  self->m_view = value;
}

//  reads the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_implicitMinPoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore22QBoundingVolumePrivate18m_implicitMinPoint(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return &self->m_implicitMinPoint;
}

//  writes the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_implicitMinPoint
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate18m_implicitMinPoint(
    Qt3DCore::QBoundingVolumePrivate *self,
    const QVector3D *value) {
  self->m_implicitMinPoint = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_implicitMaxPoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore22QBoundingVolumePrivate18m_implicitMaxPoint(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return &self->m_implicitMaxPoint;
}

//  writes the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_implicitMaxPoint
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate18m_implicitMaxPoint(
    Qt3DCore::QBoundingVolumePrivate *self,
    const QVector3D *value) {
  self->m_implicitMaxPoint = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_implicitCenter
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore22QBoundingVolumePrivate16m_implicitCenter(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return &self->m_implicitCenter;
}

//  writes the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_implicitCenter
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate16m_implicitCenter(
    Qt3DCore::QBoundingVolumePrivate *self,
    const QVector3D *value) {
  self->m_implicitCenter = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_minPoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore22QBoundingVolumePrivate10m_minPoint(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return &self->m_minPoint;
}

//  writes the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_minPoint
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate10m_minPoint(
    Qt3DCore::QBoundingVolumePrivate *self,
    const QVector3D *value) {
  self->m_minPoint = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_maxPoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore22QBoundingVolumePrivate10m_maxPoint(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return &self->m_maxPoint;
}

//  writes the data member QVector3D
//      Qt3DCore::QBoundingVolumePrivate::m_maxPoint
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate10m_maxPoint(
    Qt3DCore::QBoundingVolumePrivate *self,
    const QVector3D *value) {
  self->m_maxPoint = *value;
}

//  reads the data member float
//      Qt3DCore::QBoundingVolumePrivate::m_implicitRadius
extern "C" Q_DECL_EXPORT
float ritual_get_8Qt3DCore22QBoundingVolumePrivate16m_implicitRadius(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return self->m_implicitRadius;
}

//  writes the data member float
//      Qt3DCore::QBoundingVolumePrivate::m_implicitRadius
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate16m_implicitRadius(
    Qt3DCore::QBoundingVolumePrivate *self,
    float value) {
  self->m_implicitRadius = value;
}

//  reads the data member bool
//      Qt3DCore::QBoundingVolumePrivate::m_implicitPointsValid
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore22QBoundingVolumePrivate21m_implicitPointsValid(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return self->m_implicitPointsValid;
}

//  writes the data member bool
//      Qt3DCore::QBoundingVolumePrivate::m_implicitPointsValid
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate21m_implicitPointsValid(
    Qt3DCore::QBoundingVolumePrivate *self,
    bool value) {
  self->m_implicitPointsValid = value;
}

//  reads the data member bool
//      Qt3DCore::QBoundingVolumePrivate::m_explicitPointsValid
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore22QBoundingVolumePrivate21m_explicitPointsValid(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return self->m_explicitPointsValid;
}

//  writes the data member bool
//      Qt3DCore::QBoundingVolumePrivate::m_explicitPointsValid
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate21m_explicitPointsValid(
    Qt3DCore::QBoundingVolumePrivate *self,
    bool value) {
  self->m_explicitPointsValid = value;
}

//  reads the data member bool
//      Qt3DCore::QBoundingVolumePrivate::m_primaryProvider
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore22QBoundingVolumePrivate17m_primaryProvider(
    Qt3DCore::QBoundingVolumePrivate *self) {
  return self->m_primaryProvider;
}

//  writes the data member bool
//      Qt3DCore::QBoundingVolumePrivate::m_primaryProvider
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QBoundingVolumePrivate17m_primaryProvider(
    Qt3DCore::QBoundingVolumePrivate *self,
    bool value) {
  self->m_primaryProvider = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QBoundingVolumePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QBoundingVolumePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QBoundingVolumePrivate>());
}
