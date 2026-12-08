//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qchangearbiter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qchangearbiter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::ComponentRelationshipChange::~ComponentRelationshipChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore27ComponentRelationshipChangeD1Ev(
    Qt3DCore::ComponentRelationshipChange *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DCore::ComponentRelationshipChange::ComponentRelationshipChange()
extern "C" Q_DECL_EXPORT
Qt3DCore::ComponentRelationshipChange *ritual_ZN8Qt3DCore27ComponentRelationshipChangeC1Ev() {
  return new Qt3DCore::ComponentRelationshipChange();
}

//  Qt3DCore::ComponentRelationshipChange::ComponentRelationshipChange(const
//      Qt3DCore::ComponentRelationshipChange &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::ComponentRelationshipChange *ritual_ZN8Qt3DCore27ComponentRelationshipChangeC1ERKS0_(
    const Qt3DCore::ComponentRelationshipChange *other) {
  return new Qt3DCore::ComponentRelationshipChange(*other);
}

//  reads the data member QNode * Qt3DCore::ComponentRelationshipChange::node
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_get_8Qt3DCore27ComponentRelationshipChange4node(
    Qt3DCore::ComponentRelationshipChange *self) {
  return self->node;
}

//  writes the data member QNode *
//      Qt3DCore::ComponentRelationshipChange::node
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27ComponentRelationshipChange4node(
    Qt3DCore::ComponentRelationshipChange *self,
    Qt3DCore::QNode *value) {
  self->node = value;
}

//  reads the data member QNode *
//      Qt3DCore::ComponentRelationshipChange::subNode
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_get_8Qt3DCore27ComponentRelationshipChange7subNode(
    Qt3DCore::ComponentRelationshipChange *self) {
  return self->subNode;
}

//  writes the data member QNode *
//      Qt3DCore::ComponentRelationshipChange::subNode
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27ComponentRelationshipChange7subNode(
    Qt3DCore::ComponentRelationshipChange *self,
    Qt3DCore::QNode *value) {
  self->subNode = value;
}

//  reads the data member RelationShip
//      Qt3DCore::ComponentRelationshipChange::change
extern "C" Q_DECL_EXPORT
Qt3DCore::ComponentRelationshipChange::RelationShip ritual_get_8Qt3DCore27ComponentRelationshipChange6change(
    Qt3DCore::ComponentRelationshipChange *self) {
  return self->change;
}

//  writes the data member RelationShip
//      Qt3DCore::ComponentRelationshipChange::change
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore27ComponentRelationshipChange6change(
    Qt3DCore::ComponentRelationshipChange *self,
    Qt3DCore::ComponentRelationshipChange::RelationShip value) {
  self->change = value;
}

//  QList<Qt3DCore::ComponentRelationshipChange>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::ComponentRelationshipChange> *ritual_list_make_Qt3DCore__ComponentRelationshipChange() {
  return new QList<Qt3DCore::ComponentRelationshipChange>();
}

//  void QList<Qt3DCore::ComponentRelationshipChange>::append(const
//      Qt3DCore::ComponentRelationshipChange &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DCore__ComponentRelationshipChange(
    QList<Qt3DCore::ComponentRelationshipChange> *self,
    const Qt3DCore::ComponentRelationshipChange *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DCore::ComponentRelationshipChange>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DCore__ComponentRelationshipChange(
    const QList<Qt3DCore::ComponentRelationshipChange> *self) {
  return self->size();
}

//  const Qt3DCore::ComponentRelationshipChange
//      &QList<Qt3DCore::ComponentRelationshipChange>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DCore::ComponentRelationshipChange *ritual_list_at_Qt3DCore__ComponentRelationshipChange(
    const QList<Qt3DCore::ComponentRelationshipChange> *self,
    long long index) {
  return new Qt3DCore::ComponentRelationshipChange(self->at(index));
}

//  QList<Qt3DCore::ComponentRelationshipChange>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DCore__ComponentRelationshipChange(
    QList<Qt3DCore::ComponentRelationshipChange> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::ComponentRelationshipChange, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_ComponentRelationshipChange() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::ComponentRelationshipChange>());
}

//  the QMetaType of QList<Qt3DCore::ComponentRelationshipChange>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DCore__ComponentRelationshipChange() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DCore::ComponentRelationshipChange>>());
}

//  the QMetaSequence of QList<Qt3DCore::ComponentRelationshipChange>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DCore__ComponentRelationshipChange() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DCore::ComponentRelationshipChange>>());
}
