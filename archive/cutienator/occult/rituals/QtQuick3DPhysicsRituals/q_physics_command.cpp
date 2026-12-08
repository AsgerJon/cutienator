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

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicscommands.cpp, line 21, as _ZN15QPhysicsCommandD2Ev
inline QPhysicsCommand::~QPhysicsCommand()
    = default;
//  -----------------------------------------------------------------------

//  A QPhysicsCommand that Python can take functions over in. Every QPhysicsCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQPhysicsCommandCall0)(const void *, const QDynamicRigidBody *, physx::PxRigidBody *, int *);
class CuteQPhysicsCommand : public QPhysicsCommand {
public:
  using QPhysicsCommand::QPhysicsCommand;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QPhysicsCommand7executeERK17QDynamicRigidBodyRN5physx11PxRigidBodyE")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QPhysicsCommand::execute(const QDynamicRigidBody &rigidBody,
  //      physx::PxRigidBody &body)
  void execute(
      const QDynamicRigidBody &rigidBody,
      physx::PxRigidBody &body) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPhysicsCommandCall0 cuteCall = reinterpret_cast<CuteQPhysicsCommandCall0>(taken[0]);
      cuteCall(this, &rigidBody, &body, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QPhysicsCommand::~QPhysicsCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPhysicsCommandD1Ev(QPhysicsCommand *self) {
  delete self;
}

//  void QPhysicsCommand::execute(const QDynamicRigidBody &rigidBody,
//      physx::PxRigidBody &body)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPhysicsCommand7executeERK17QDynamicRigidBodyRN5physx11PxRigidBodyE(
    QPhysicsCommand *self,
    const QDynamicRigidBody *rigidBody,
    physx::PxRigidBody *body) {
  self->execute(*rigidBody, *body);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QPhysicsCommand::QPhysicsCommand()
extern "C" Q_DECL_EXPORT
QPhysicsCommand *ritual_ZN15QPhysicsCommandC1Ev() {
  return new CuteQPhysicsCommand();
}

//  a Python function taken by a CuteQPhysicsCommand, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPhysicsCommand(
    QPhysicsCommand *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPhysicsCommand *>(self)->take(key, call);
}

//  the QMetaType of QPhysicsCommand, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPhysicsCommand() {
  return new QMetaType(QMetaType::fromType<QPhysicsCommand>());
}
