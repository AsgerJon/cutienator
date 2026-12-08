//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qskeletonloader_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qskeletonloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DCore::QSkeletonLoaderPrivate that Python can take functions over in. Every Qt3DCore::QSkeletonLoaderPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QSkeletonLoaderPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DCore_QSkeletonLoaderPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QSkeletonLoaderPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QSkeletonLoaderPrivate : public Qt3DCore::QSkeletonLoaderPrivate {
public:
  using Qt3DCore::QSkeletonLoaderPrivate::QSkeletonLoaderPrivate;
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
      CuteQt3DCore_QSkeletonLoaderPrivateCall0 call = reinterpret_cast<CuteQt3DCore_QSkeletonLoaderPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QSkeletonLoaderPrivateCall1 call = reinterpret_cast<CuteQt3DCore_QSkeletonLoaderPrivateCall1>(taken[1]);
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
      CuteQt3DCore_QSkeletonLoaderPrivateCall2 call = reinterpret_cast<CuteQt3DCore_QSkeletonLoaderPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DCore::QSkeletonLoaderPrivate::QSkeletonLoaderPrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QSkeletonLoaderPrivate *ritual_ZN8Qt3DCore22QSkeletonLoaderPrivateC1Ev() {
  return new CuteQt3DCore_QSkeletonLoaderPrivate();
}

//  void Qt3DCore::QSkeletonLoaderPrivate::setStatus(QSkeletonLoader::Status
//      status)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore22QSkeletonLoaderPrivate9setStatusENS_15QSkeletonLoader6StatusE(
    Qt3DCore::QSkeletonLoaderPrivate *self,
    Qt3DCore::QSkeletonLoader::Status status) {
  self->setStatus(status);
}

//  void Qt3DCore::QSkeletonLoaderPrivate::setRootJoint(QJoint *rootJoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore22QSkeletonLoaderPrivate12setRootJointEPNS_6QJointE(
    Qt3DCore::QSkeletonLoaderPrivate *self,
    Qt3DCore::QJoint *rootJoint) {
  self->setRootJoint(rootJoint);
}

//  QSkeletonLoader *Qt3DCore::QSkeletonLoaderPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QSkeletonLoader *ritual_ZN8Qt3DCore22QSkeletonLoaderPrivate6q_funcEv(
    Qt3DCore::QSkeletonLoaderPrivate *self) {
  return self->q_func();
}

//  const QSkeletonLoader *Qt3DCore::QSkeletonLoaderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QSkeletonLoader *ritual_ZNK8Qt3DCore22QSkeletonLoaderPrivate6q_funcEv(
    const Qt3DCore::QSkeletonLoaderPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DCore_QSkeletonLoaderPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QSkeletonLoaderPrivate(
    Qt3DCore::QSkeletonLoaderPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QSkeletonLoaderPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  reads the data member QUrl Qt3DCore::QSkeletonLoaderPrivate::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_8Qt3DCore22QSkeletonLoaderPrivate8m_source(
    Qt3DCore::QSkeletonLoaderPrivate *self) {
  return &self->m_source;
}

//  writes the data member QUrl Qt3DCore::QSkeletonLoaderPrivate::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QSkeletonLoaderPrivate8m_source(
    Qt3DCore::QSkeletonLoaderPrivate *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member bool
//      Qt3DCore::QSkeletonLoaderPrivate::m_createJoints
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore22QSkeletonLoaderPrivate14m_createJoints(
    Qt3DCore::QSkeletonLoaderPrivate *self) {
  return self->m_createJoints;
}

//  writes the data member bool
//      Qt3DCore::QSkeletonLoaderPrivate::m_createJoints
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QSkeletonLoaderPrivate14m_createJoints(
    Qt3DCore::QSkeletonLoaderPrivate *self,
    bool value) {
  self->m_createJoints = value;
}

//  reads the data member QSkeletonLoader::Status
//      Qt3DCore::QSkeletonLoaderPrivate::m_status
extern "C" Q_DECL_EXPORT
Qt3DCore::QSkeletonLoader::Status ritual_get_8Qt3DCore22QSkeletonLoaderPrivate8m_status(
    Qt3DCore::QSkeletonLoaderPrivate *self) {
  return self->m_status;
}

//  writes the data member QSkeletonLoader::Status
//      Qt3DCore::QSkeletonLoaderPrivate::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QSkeletonLoaderPrivate8m_status(
    Qt3DCore::QSkeletonLoaderPrivate *self,
    Qt3DCore::QSkeletonLoader::Status value) {
  self->m_status = value;
}

//  reads the data member Qt3DCore::QJoint *
//      Qt3DCore::QSkeletonLoaderPrivate::m_rootJoint
extern "C" Q_DECL_EXPORT
Qt3DCore::QJoint *ritual_get_8Qt3DCore22QSkeletonLoaderPrivate11m_rootJoint(
    Qt3DCore::QSkeletonLoaderPrivate *self) {
  return self->m_rootJoint;
}

//  writes the data member Qt3DCore::QJoint *
//      Qt3DCore::QSkeletonLoaderPrivate::m_rootJoint
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore22QSkeletonLoaderPrivate11m_rootJoint(
    Qt3DCore::QSkeletonLoaderPrivate *self,
    Qt3DCore::QJoint *value) {
  self->m_rootJoint = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QSkeletonLoaderPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QSkeletonLoaderPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QSkeletonLoaderPrivate>());
}
