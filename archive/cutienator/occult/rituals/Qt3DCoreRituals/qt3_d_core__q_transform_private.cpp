//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qtransform_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <QtGui/qtransform.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qtransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#include <cstring>

//  A Qt3DCore::QTransformPrivate that Python can take functions over in. Every Qt3DCore::QTransformPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QTransformPrivateCall0)(const void *, int *);
typedef void (*CuteQt3DCore_QTransformPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QTransformPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QTransformPrivate : public Qt3DCore::QTransformPrivate {
public:
  using Qt3DCore::QTransformPrivate::QTransformPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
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

  //  void Qt3DCore::QTransformPrivate::update()
  void update() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QTransformPrivateCall0 call = reinterpret_cast<CuteQt3DCore_QTransformPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QTransformPrivate::update();
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QTransformPrivateCall1 call = reinterpret_cast<CuteQt3DCore_QTransformPrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_QTransformPrivateCall2 call = reinterpret_cast<CuteQt3DCore_QTransformPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QTransform *Qt3DCore::QTransformPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QTransform *ritual_ZN8Qt3DCore17QTransformPrivate6q_funcEv(
    Qt3DCore::QTransformPrivate *self) {
  return self->q_func();
}

//  const QTransform *Qt3DCore::QTransformPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QTransform *ritual_ZNK8Qt3DCore17QTransformPrivate6q_funcEv(
    const Qt3DCore::QTransformPrivate *self) {
  return self->q_func();
}

//  Qt3DCore::QTransformPrivate::QTransformPrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QTransformPrivate *ritual_ZN8Qt3DCore17QTransformPrivateC1Ev() {
  return new CuteQt3DCore_QTransformPrivate();
}

//  Qt3DCore::QTransformPrivate::~QTransformPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QTransformPrivateD1Ev(
    Qt3DCore::QTransformPrivate *self) {
  delete self;
}

//  void Qt3DCore::QTransformPrivate::setWorldMatrix(const QMatrix4x4
//      &worldMatrix)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QTransformPrivate14setWorldMatrixERK10QMatrix4x4(
    Qt3DCore::QTransformPrivate *self,
    const QMatrix4x4 *worldMatrix) {
  self->setWorldMatrix(*worldMatrix);
}

//  void Qt3DCore::QTransformPrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QTransformPrivate6updateEv(
    Qt3DCore::QTransformPrivate *self) {
  self->update();
}

//  a Python function taken by a CuteQt3DCore_QTransformPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QTransformPrivate(
    Qt3DCore::QTransformPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QTransformPrivate *>(self)->take(key, call);
}

//  void Qt3DCore::QTransformPrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore17QTransformPrivate6updateEv(
    Qt3DCore::QTransformPrivate *self) {
  self->Qt3DCore::QTransformPrivate::update();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qquaternion.h>
#include <QtGui/qvectornd.h>

//  reads the data member QQuaternion Qt3DCore::QTransformPrivate::m_rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_8Qt3DCore17QTransformPrivate10m_rotation(
    Qt3DCore::QTransformPrivate *self) {
  return &self->m_rotation;
}

//  writes the data member QQuaternion
//      Qt3DCore::QTransformPrivate::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QTransformPrivate10m_rotation(
    Qt3DCore::QTransformPrivate *self,
    const QQuaternion *value) {
  self->m_rotation = *value;
}

//  reads the data member QVector3D Qt3DCore::QTransformPrivate::m_scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore17QTransformPrivate7m_scale(
    Qt3DCore::QTransformPrivate *self) {
  return &self->m_scale;
}

//  writes the data member QVector3D Qt3DCore::QTransformPrivate::m_scale
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QTransformPrivate7m_scale(
    Qt3DCore::QTransformPrivate *self,
    const QVector3D *value) {
  self->m_scale = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::QTransformPrivate::m_translation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore17QTransformPrivate13m_translation(
    Qt3DCore::QTransformPrivate *self) {
  return &self->m_translation;
}

//  writes the data member QVector3D
//      Qt3DCore::QTransformPrivate::m_translation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QTransformPrivate13m_translation(
    Qt3DCore::QTransformPrivate *self,
    const QVector3D *value) {
  self->m_translation = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::QTransformPrivate::m_eulerRotationAngles
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore17QTransformPrivate21m_eulerRotationAngles(
    Qt3DCore::QTransformPrivate *self) {
  return &self->m_eulerRotationAngles;
}

//  writes the data member QVector3D
//      Qt3DCore::QTransformPrivate::m_eulerRotationAngles
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QTransformPrivate21m_eulerRotationAngles(
    Qt3DCore::QTransformPrivate *self,
    const QVector3D *value) {
  self->m_eulerRotationAngles = *value;
}

//  reads the data member QMatrix4x4 Qt3DCore::QTransformPrivate::m_matrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_8Qt3DCore17QTransformPrivate8m_matrix(
    Qt3DCore::QTransformPrivate *self) {
  return &self->m_matrix;
}

//  writes the data member QMatrix4x4 Qt3DCore::QTransformPrivate::m_matrix
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QTransformPrivate8m_matrix(
    Qt3DCore::QTransformPrivate *self,
    const QMatrix4x4 *value) {
  self->m_matrix = *value;
}

//  reads the data member bool Qt3DCore::QTransformPrivate::m_matrixDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore17QTransformPrivate13m_matrixDirty(
    Qt3DCore::QTransformPrivate *self) {
  return self->m_matrixDirty;
}

//  writes the data member bool Qt3DCore::QTransformPrivate::m_matrixDirty
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QTransformPrivate13m_matrixDirty(
    Qt3DCore::QTransformPrivate *self,
    bool value) {
  self->m_matrixDirty = value;
}

//  reads the data member QMatrix4x4
//      Qt3DCore::QTransformPrivate::m_worldMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_8Qt3DCore17QTransformPrivate13m_worldMatrix(
    Qt3DCore::QTransformPrivate *self) {
  return &self->m_worldMatrix;
}

//  writes the data member QMatrix4x4
//      Qt3DCore::QTransformPrivate::m_worldMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QTransformPrivate13m_worldMatrix(
    Qt3DCore::QTransformPrivate *self,
    const QMatrix4x4 *value) {
  self->m_worldMatrix = *value;
}

//  reads the data member bool Qt3DCore::QTransformPrivate::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore17QTransformPrivate7m_dirty(
    Qt3DCore::QTransformPrivate *self) {
  return self->m_dirty;
}

//  writes the data member bool Qt3DCore::QTransformPrivate::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QTransformPrivate7m_dirty(
    Qt3DCore::QTransformPrivate *self,
    bool value) {
  self->m_dirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QTransformPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QTransformPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QTransformPrivate>());
}
