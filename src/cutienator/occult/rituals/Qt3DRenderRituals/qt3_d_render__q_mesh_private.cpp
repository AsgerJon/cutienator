//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qmesh_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QMeshPrivate that Python can take functions over in. Every Qt3DRender::QMeshPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QMeshPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QMeshPrivateCall1)(const void *, Qt3DCore::QGeometryView *, int *);
typedef void (*CuteQt3DRender_QMeshPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QMeshPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QMeshPrivate : public Qt3DRender::QMeshPrivate {
public:
  using Qt3DRender::QMeshPrivate::QMeshPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore22QBoundingVolumePrivate7setViewEPNS_13QGeometryViewE")) {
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

  //  void Qt3DRender::QMeshPrivate::setScene(Qt3DCore::QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QMeshPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QMeshPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DRender::QMeshPrivate::setScene(scene);
  }

  //  void
  //      Qt3DRender::QGeometryRendererPrivate::setView(Qt3DCore::QGeometry
  //      View *view)
  void setView(Qt3DCore::QGeometryView *view) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QMeshPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QMeshPrivateCall1>(taken[1]);
      call(this, view, &handled);
      if (handled) return;
    }
    Qt3DRender::QGeometryRendererPrivate::setView(view);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QMeshPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QMeshPrivateCall2>(taken[2]);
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
      CuteQt3DRender_QMeshPrivateCall3 call = reinterpret_cast<CuteQt3DRender_QMeshPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QMeshPrivate::QMeshPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QMeshPrivate *ritual_ZN10Qt3DRender12QMeshPrivateC1Ev() {
  return new CuteQt3DRender_QMeshPrivate();
}

//  QMesh *Qt3DRender::QMeshPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QMesh *ritual_ZN10Qt3DRender12QMeshPrivate6q_funcEv(
    Qt3DRender::QMeshPrivate *self) {
  return self->q_func();
}

//  const QMesh *Qt3DRender::QMeshPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QMesh *ritual_ZNK10Qt3DRender12QMeshPrivate6q_funcEv(
    const Qt3DRender::QMeshPrivate *self) {
  return self->q_func();
}

//  QMeshPrivate *Qt3DRender::QMeshPrivate::get(QMesh *q)
extern "C" Q_DECL_EXPORT
Qt3DRender::QMeshPrivate *ritual_ZN10Qt3DRender12QMeshPrivate3getEPNS_5QMeshE(
    Qt3DRender::QMesh *q) {
  return Qt3DRender::QMeshPrivate::get(q);
}

//  void Qt3DRender::QMeshPrivate::setScene(Qt3DCore::QScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QMeshPrivate8setSceneEPN8Qt3DCore6QSceneE(
    Qt3DRender::QMeshPrivate *self,
    Qt3DCore::QScene *scene) {
  self->setScene(scene);
}

//  void Qt3DRender::QMeshPrivate::updateFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QMeshPrivate13updateFunctorEv(
    Qt3DRender::QMeshPrivate *self) {
  self->updateFunctor();
}

//  void Qt3DRender::QMeshPrivate::setStatus(QMesh::Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QMeshPrivate9setStatusENS_5QMesh6StatusE(
    Qt3DRender::QMeshPrivate *self,
    Qt3DRender::QMesh::Status status) {
  self->setStatus(status);
}

//  a Python function taken by a CuteQt3DRender_QMeshPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QMeshPrivate(
    Qt3DRender::QMeshPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QMeshPrivate *>(self)->take(key, call);
}

//  void Qt3DRender::QMeshPrivate::setScene(Qt3DCore::QScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender12QMeshPrivate8setSceneEPN8Qt3DCore6QSceneE(
    Qt3DRender::QMeshPrivate *self,
    Qt3DCore::QScene *scene) {
  self->Qt3DRender::QMeshPrivate::setScene(scene);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtCore/qstring.h>

//  reads the data member QUrl Qt3DRender::QMeshPrivate::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DRender12QMeshPrivate8m_source(
    Qt3DRender::QMeshPrivate *self) {
  return &self->m_source;
}

//  writes the data member QUrl Qt3DRender::QMeshPrivate::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QMeshPrivate8m_source(
    Qt3DRender::QMeshPrivate *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member QString Qt3DRender::QMeshPrivate::m_meshName
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender12QMeshPrivate10m_meshName(
    Qt3DRender::QMeshPrivate *self) {
  return new QString(self->m_meshName);
}

//  writes the data member QString Qt3DRender::QMeshPrivate::m_meshName
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QMeshPrivate10m_meshName(
    Qt3DRender::QMeshPrivate *self,
    const QString *value) {
  self->m_meshName = *value;
}

//  reads the data member QMesh::Status Qt3DRender::QMeshPrivate::m_status
extern "C" Q_DECL_EXPORT
Qt3DRender::QMesh::Status ritual_get_10Qt3DRender12QMeshPrivate8m_status(
    Qt3DRender::QMeshPrivate *self) {
  return self->m_status;
}

//  writes the data member QMesh::Status Qt3DRender::QMeshPrivate::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender12QMeshPrivate8m_status(
    Qt3DRender::QMeshPrivate *self,
    Qt3DRender::QMesh::Status value) {
  self->m_status = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QMeshPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QMeshPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QMeshPrivate>());
}
