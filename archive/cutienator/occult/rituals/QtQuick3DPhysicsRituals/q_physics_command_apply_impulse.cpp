//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicscommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qphysicscommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qphysicsworld_p.h>
#include <QtQuick3DPhysics/private/qphysicscommands_p.h>
#include <QtQuick3DPhysics/private/qdynamicrigidbody_p.h>
#include <QtGui/qquaternion.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicscommands.cpp, line 21, as _ZN15QPhysicsCommandD1Ev
inline QPhysicsCommand::~QPhysicsCommand()
    = default;

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicscommands.cpp, line 100, as _ZN27QPhysicsCommandApplyImpulseD1Ev
inline QPhysicsCommandApplyImpulse::~QPhysicsCommandApplyImpulse()
    = default;
//  -----------------------------------------------------------------------

//  A QPhysicsCommandApplyImpulse that Python can take functions over in. Every QPhysicsCommandApplyImpulse
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQPhysicsCommandApplyImpulseCall0)(const void *, const QDynamicRigidBody *, physx::PxRigidBody *, int *);
class CuteQPhysicsCommandApplyImpulse : public QPhysicsCommandApplyImpulse {
public:
  using QPhysicsCommandApplyImpulse::QPhysicsCommandApplyImpulse;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QPhysicsCommand7executeERK17QDynamicRigidBodyRN5physx11PxRigidBodyE")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QPhysicsCommandApplyImpulse::execute(const QDynamicRigidBody
  //      &rigidBody, physx::PxRigidBody &body)
  void execute(
      const QDynamicRigidBody &rigidBody,
      physx::PxRigidBody &body) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPhysicsCommandApplyImpulseCall0 cuteCall = reinterpret_cast<CuteQPhysicsCommandApplyImpulseCall0>(taken[0]);
      cuteCall(this, &rigidBody, &body, &cuteHandled);
      if (cuteHandled) return;
    }
    QPhysicsCommandApplyImpulse::execute(rigidBody, body);
  }
};

//  QPhysicsCommandApplyImpulse::~QPhysicsCommandApplyImpulse()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QPhysicsCommandApplyImpulseD1Ev(
    QPhysicsCommandApplyImpulse *self) {
  delete self;
}

//  void QPhysicsCommandApplyImpulse::execute(const QDynamicRigidBody
//      &rigidBody, physx::PxRigidBody &body)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QPhysicsCommandApplyImpulse7executeERK17QDynamicRigidBodyRN5physx11PxRigidBodyE(
    QPhysicsCommandApplyImpulse *self,
    const QDynamicRigidBody *rigidBody,
    physx::PxRigidBody *body) {
  self->execute(*rigidBody, *body);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  reads the data member QVector3D QPhysicsCommandApplyImpulse::impulse
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_27QPhysicsCommandApplyImpulse7impulse(
    QPhysicsCommandApplyImpulse *self) {
  return &self->impulse;
}

//  writes the data member QVector3D QPhysicsCommandApplyImpulse::impulse
extern "C" Q_DECL_EXPORT
void ritual_set_27QPhysicsCommandApplyImpulse7impulse(
    QPhysicsCommandApplyImpulse *self,
    const QVector3D *value) {
  self->impulse = *value;
}

//  reads the data member QVector3D QPhysicsCommandApplyImpulse::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_27QPhysicsCommandApplyImpulse8position(
    QPhysicsCommandApplyImpulse *self) {
  return &self->position;
}

//  writes the data member QVector3D QPhysicsCommandApplyImpulse::position
extern "C" Q_DECL_EXPORT
void ritual_set_27QPhysicsCommandApplyImpulse8position(
    QPhysicsCommandApplyImpulse *self,
    const QVector3D *value) {
  self->position = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQPhysicsCommandApplyImpulse, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPhysicsCommandApplyImpulse(
    QPhysicsCommandApplyImpulse *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPhysicsCommandApplyImpulse *>(self)->take(key, call);
}

//  the QMetaType of QPhysicsCommandApplyImpulse, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPhysicsCommandApplyImpulse() {
  return new QMetaType(QMetaType::fromType<QPhysicsCommandApplyImpulse>());
}
