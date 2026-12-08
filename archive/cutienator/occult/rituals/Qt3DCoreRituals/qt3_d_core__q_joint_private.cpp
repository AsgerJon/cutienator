//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qjoint_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qjoint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DCore::QJointPrivate that Python can take functions over in. Every Qt3DCore::QJointPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QJointPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DCore_QJointPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QJointPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QJointPrivate : public Qt3DCore::QJointPrivate {
public:
  using Qt3DCore::QJointPrivate::QJointPrivate;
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
      CuteQt3DCore_QJointPrivateCall0 call = reinterpret_cast<CuteQt3DCore_QJointPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QJointPrivateCall1 call = reinterpret_cast<CuteQt3DCore_QJointPrivateCall1>(taken[1]);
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
      CuteQt3DCore_QJointPrivateCall2 call = reinterpret_cast<CuteQt3DCore_QJointPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DCore::QJointPrivate::QJointPrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QJointPrivate *ritual_ZN8Qt3DCore13QJointPrivateC1Ev() {
  return new CuteQt3DCore_QJointPrivate();
}

//  QJoint *Qt3DCore::QJointPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QJoint *ritual_ZN8Qt3DCore13QJointPrivate6q_funcEv(
    Qt3DCore::QJointPrivate *self) {
  return self->q_func();
}

//  const QJoint *Qt3DCore::QJointPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QJoint *ritual_ZNK8Qt3DCore13QJointPrivate6q_funcEv(
    const Qt3DCore::QJointPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DCore_QJointPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QJointPrivate(
    Qt3DCore::QJointPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QJointPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>
#include <Qt3DCore/qjoint.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QMatrix4x4
//      Qt3DCore::QJointPrivate::m_inverseBindMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_8Qt3DCore13QJointPrivate19m_inverseBindMatrix(
    Qt3DCore::QJointPrivate *self) {
  return &self->m_inverseBindMatrix;
}

//  writes the data member QMatrix4x4
//      Qt3DCore::QJointPrivate::m_inverseBindMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QJointPrivate19m_inverseBindMatrix(
    Qt3DCore::QJointPrivate *self,
    const QMatrix4x4 *value) {
  self->m_inverseBindMatrix = *value;
}

//  reads the data member QList<QJoint *>
//      Qt3DCore::QJointPrivate::m_childJoints
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QJoint *> *ritual_get_8Qt3DCore13QJointPrivate13m_childJoints(
    Qt3DCore::QJointPrivate *self) {
  return &self->m_childJoints;
}

//  writes the data member QList<QJoint *>
//      Qt3DCore::QJointPrivate::m_childJoints
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QJointPrivate13m_childJoints(
    Qt3DCore::QJointPrivate *self,
    const QList<Qt3DCore::QJoint *> *value) {
  self->m_childJoints = *value;
}

//  reads the data member QQuaternion Qt3DCore::QJointPrivate::m_rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_8Qt3DCore13QJointPrivate10m_rotation(
    Qt3DCore::QJointPrivate *self) {
  return &self->m_rotation;
}

//  writes the data member QQuaternion Qt3DCore::QJointPrivate::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QJointPrivate10m_rotation(
    Qt3DCore::QJointPrivate *self,
    const QQuaternion *value) {
  self->m_rotation = *value;
}

//  reads the data member QVector3D Qt3DCore::QJointPrivate::m_translation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore13QJointPrivate13m_translation(
    Qt3DCore::QJointPrivate *self) {
  return &self->m_translation;
}

//  writes the data member QVector3D Qt3DCore::QJointPrivate::m_translation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QJointPrivate13m_translation(
    Qt3DCore::QJointPrivate *self,
    const QVector3D *value) {
  self->m_translation = *value;
}

//  reads the data member QVector3D Qt3DCore::QJointPrivate::m_scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore13QJointPrivate7m_scale(
    Qt3DCore::QJointPrivate *self) {
  return &self->m_scale;
}

//  writes the data member QVector3D Qt3DCore::QJointPrivate::m_scale
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QJointPrivate7m_scale(
    Qt3DCore::QJointPrivate *self,
    const QVector3D *value) {
  self->m_scale = *value;
}

//  reads the data member QString Qt3DCore::QJointPrivate::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_8Qt3DCore13QJointPrivate6m_name(
    Qt3DCore::QJointPrivate *self) {
  return new QString(self->m_name);
}

//  writes the data member QString Qt3DCore::QJointPrivate::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QJointPrivate6m_name(
    Qt3DCore::QJointPrivate *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::QJointPrivate::m_eulerRotationAngles
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore13QJointPrivate21m_eulerRotationAngles(
    Qt3DCore::QJointPrivate *self) {
  return &self->m_eulerRotationAngles;
}

//  writes the data member QVector3D
//      Qt3DCore::QJointPrivate::m_eulerRotationAngles
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QJointPrivate21m_eulerRotationAngles(
    Qt3DCore::QJointPrivate *self,
    const QVector3D *value) {
  self->m_eulerRotationAngles = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QJointPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QJointPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QJointPrivate>());
}
