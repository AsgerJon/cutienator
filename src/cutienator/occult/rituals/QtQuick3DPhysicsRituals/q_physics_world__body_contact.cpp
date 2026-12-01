//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsworld_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsworld_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  QPhysicsWorld::BodyContact::BodyContact()
extern "C" Q_DECL_EXPORT
QPhysicsWorld::BodyContact *ritual_ZN13QPhysicsWorld11BodyContactC1Ev() {
  return new QPhysicsWorld::BodyContact();
}

//  reads the data member QAbstractPhysicsNode *
//      QPhysicsWorld::BodyContact::sender
extern "C" Q_DECL_EXPORT
QAbstractPhysicsNode *ritual_get_13QPhysicsWorld11BodyContact6sender(
    QPhysicsWorld::BodyContact *self) {
  return self->sender;
}

//  writes the data member QAbstractPhysicsNode *
//      QPhysicsWorld::BodyContact::sender
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld11BodyContact6sender(
    QPhysicsWorld::BodyContact *self,
    QAbstractPhysicsNode *value) {
  self->sender = value;
}

//  reads the data member QAbstractPhysicsNode *
//      QPhysicsWorld::BodyContact::receiver
extern "C" Q_DECL_EXPORT
QAbstractPhysicsNode *ritual_get_13QPhysicsWorld11BodyContact8receiver(
    QPhysicsWorld::BodyContact *self) {
  return self->receiver;
}

//  writes the data member QAbstractPhysicsNode *
//      QPhysicsWorld::BodyContact::receiver
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld11BodyContact8receiver(
    QPhysicsWorld::BodyContact *self,
    QAbstractPhysicsNode *value) {
  self->receiver = value;
}

//  reads the data member QVector<QVector3D>
//      QPhysicsWorld::BodyContact::positions
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_get_13QPhysicsWorld11BodyContact9positions(
    QPhysicsWorld::BodyContact *self) {
  return &self->positions;
}

//  writes the data member QVector<QVector3D>
//      QPhysicsWorld::BodyContact::positions
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld11BodyContact9positions(
    QPhysicsWorld::BodyContact *self,
    const QList<QVector3D> *value) {
  self->positions = *value;
}

//  reads the data member QVector<QVector3D>
//      QPhysicsWorld::BodyContact::impulses
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_get_13QPhysicsWorld11BodyContact8impulses(
    QPhysicsWorld::BodyContact *self) {
  return &self->impulses;
}

//  writes the data member QVector<QVector3D>
//      QPhysicsWorld::BodyContact::impulses
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld11BodyContact8impulses(
    QPhysicsWorld::BodyContact *self,
    const QList<QVector3D> *value) {
  self->impulses = *value;
}

//  reads the data member QVector<QVector3D>
//      QPhysicsWorld::BodyContact::normals
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_get_13QPhysicsWorld11BodyContact7normals(
    QPhysicsWorld::BodyContact *self) {
  return &self->normals;
}

//  writes the data member QVector<QVector3D>
//      QPhysicsWorld::BodyContact::normals
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld11BodyContact7normals(
    QPhysicsWorld::BodyContact *self,
    const QList<QVector3D> *value) {
  self->normals = *value;
}
