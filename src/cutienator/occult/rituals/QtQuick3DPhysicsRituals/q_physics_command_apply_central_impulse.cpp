//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicscommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicscommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qphysicsworld_p.h>
#include <QtQuick3DPhysics/private/qphysicscommands_p.h>
#include <QtQuick3DPhysics/private/qdynamicrigidbody_p.h>
#include <QtGui/qquaternion.h>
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

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicscommands.cpp, line 82, as _ZN34QPhysicsCommandApplyCentralImpulseD1Ev
inline QPhysicsCommandApplyCentralImpulse::~QPhysicsCommandApplyCentralImpulse()
    = default;
//  -----------------------------------------------------------------------

//  QPhysicsCommandApplyCentralImpulse::~QPhysicsCommandApplyCentralImpulse()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QPhysicsCommandApplyCentralImpulseD1Ev(
    QPhysicsCommandApplyCentralImpulse *self) {
  delete self;
}

//  void QPhysicsCommandApplyCentralImpulse::execute(const QDynamicRigidBody
//      &rigidBody, physx::PxRigidBody &body)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QPhysicsCommandApplyCentralImpulse7executeERK17QDynamicRigidBodyRN5physx11PxRigidBodyE(
    QPhysicsCommandApplyCentralImpulse *self,
    const QDynamicRigidBody *rigidBody,
    physx::PxRigidBody *body) {
  self->execute(*rigidBody, *body);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  reads the data member QVector3D
//      QPhysicsCommandApplyCentralImpulse::impulse
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_34QPhysicsCommandApplyCentralImpulse7impulse(
    QPhysicsCommandApplyCentralImpulse *self) {
  return &self->impulse;
}

//  writes the data member QVector3D
//      QPhysicsCommandApplyCentralImpulse::impulse
extern "C" Q_DECL_EXPORT
void ritual_set_34QPhysicsCommandApplyCentralImpulse7impulse(
    QPhysicsCommandApplyCentralImpulse *self,
    const QVector3D *value) {
  self->impulse = *value;
}
