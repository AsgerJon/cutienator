//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsworld_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qphysicsworld_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QPhysicsWorld::BodyContact>::QList()
extern "C" Q_DECL_EXPORT
QList<QPhysicsWorld::BodyContact> *ritual_list_make_QPhysicsWorld__BodyContact() {
  return new QList<QPhysicsWorld::BodyContact>();
}

//  void QList<QPhysicsWorld::BodyContact>::append(const
//      QPhysicsWorld::BodyContact &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPhysicsWorld__BodyContact(
    QList<QPhysicsWorld::BodyContact> *self,
    const QPhysicsWorld::BodyContact *element) {
  self->append(*element);
}

//  qsizetype QList<QPhysicsWorld::BodyContact>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPhysicsWorld__BodyContact(
    const QList<QPhysicsWorld::BodyContact> *self) {
  return self->size();
}

//  const QPhysicsWorld::BodyContact
//      &QList<QPhysicsWorld::BodyContact>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPhysicsWorld::BodyContact *ritual_list_at_QPhysicsWorld__BodyContact(
    const QList<QPhysicsWorld::BodyContact> *self,
    long long index) {
  return new QPhysicsWorld::BodyContact(self->at(index));
}

//  QList<QPhysicsWorld::BodyContact>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPhysicsWorld__BodyContact(
    QList<QPhysicsWorld::BodyContact> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QPhysicsWorld::BodyContact::~BodyContact()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld11BodyContactD1Ev(
    QPhysicsWorld::BodyContact *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPhysicsWorld::BodyContact, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPhysicsWorld_BodyContact() {
  return new QMetaType(QMetaType::fromType<QPhysicsWorld::BodyContact>());
}

//  the QMetaType of QList<QPhysicsWorld::BodyContact>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPhysicsWorld__BodyContact() {
  return new QMetaType(QMetaType::fromType<QList<QPhysicsWorld::BodyContact>>());
}

//  the QMetaSequence of QList<QPhysicsWorld::BodyContact>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPhysicsWorld__BodyContact() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPhysicsWorld::BodyContact>>());
}
