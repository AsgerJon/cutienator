//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysxworld_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qphysxworld_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPhysXWorld::~QPhysXWorld()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPhysXWorldD1Ev(QPhysXWorld *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPhysXWorld::QPhysXWorld()
extern "C" Q_DECL_EXPORT
QPhysXWorld *ritual_ZN11QPhysXWorldC1Ev() {
  return new QPhysXWorld();
}

//  QPhysXWorld::QPhysXWorld(const QPhysXWorld &other)
extern "C" Q_DECL_EXPORT
QPhysXWorld *ritual_ZN11QPhysXWorldC1ERKS_(const QPhysXWorld *other) {
  return new QPhysXWorld(*other);
}

//  reads the data member physx::PxControllerManager *
//      QPhysXWorld::controllerManager
extern "C" Q_DECL_EXPORT
physx::PxControllerManager *ritual_get_11QPhysXWorld17controllerManager(
    QPhysXWorld *self) {
  return self->controllerManager;
}

//  writes the data member physx::PxControllerManager *
//      QPhysXWorld::controllerManager
extern "C" Q_DECL_EXPORT
void ritual_set_11QPhysXWorld17controllerManager(
    QPhysXWorld *self,
    physx::PxControllerManager *value) {
  self->controllerManager = value;
}

//  reads the data member SimulationEventCallback * QPhysXWorld::callback
extern "C" Q_DECL_EXPORT
SimulationEventCallback *ritual_get_11QPhysXWorld8callback(
    QPhysXWorld *self) {
  return self->callback;
}

//  writes the data member SimulationEventCallback * QPhysXWorld::callback
extern "C" Q_DECL_EXPORT
void ritual_set_11QPhysXWorld8callback(
    QPhysXWorld *self,
    SimulationEventCallback *value) {
  self->callback = value;
}

//  reads the data member physx::PxScene * QPhysXWorld::scene
extern "C" Q_DECL_EXPORT
physx::PxScene *ritual_get_11QPhysXWorld5scene(QPhysXWorld *self) {
  return self->scene;
}

//  writes the data member physx::PxScene * QPhysXWorld::scene
extern "C" Q_DECL_EXPORT
void ritual_set_11QPhysXWorld5scene(
    QPhysXWorld *self,
    physx::PxScene *value) {
  self->scene = value;
}

//  reads the data member bool QPhysXWorld::isRunning
extern "C" Q_DECL_EXPORT
bool ritual_get_11QPhysXWorld9isRunning(QPhysXWorld *self) {
  return self->isRunning;
}

//  writes the data member bool QPhysXWorld::isRunning
extern "C" Q_DECL_EXPORT
void ritual_set_11QPhysXWorld9isRunning(QPhysXWorld *self, bool value) {
  self->isRunning = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPhysXWorld, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPhysXWorld() {
  return new QMetaType(QMetaType::fromType<QPhysXWorld>());
}
