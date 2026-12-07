//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qabstractaspect_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qabstractaspect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::NodeTreeChange::~NodeTreeChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14NodeTreeChangeD1Ev(Qt3DCore::NodeTreeChange *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DCore::NodeTreeChange::NodeTreeChange()
extern "C" Q_DECL_EXPORT
Qt3DCore::NodeTreeChange *ritual_ZN8Qt3DCore14NodeTreeChangeC1Ev() {
  return new Qt3DCore::NodeTreeChange();
}

//  Qt3DCore::NodeTreeChange::NodeTreeChange(const Qt3DCore::NodeTreeChange
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::NodeTreeChange *ritual_ZN8Qt3DCore14NodeTreeChangeC1ERKS0_(
    const Qt3DCore::NodeTreeChange *other) {
  return new Qt3DCore::NodeTreeChange(*other);
}

//  reads the data member Qt3DCore::QNodeId Qt3DCore::NodeTreeChange::id
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_8Qt3DCore14NodeTreeChange2id(
    Qt3DCore::NodeTreeChange *self) {
  return &self->id;
}

//  writes the data member Qt3DCore::QNodeId Qt3DCore::NodeTreeChange::id
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14NodeTreeChange2id(
    Qt3DCore::NodeTreeChange *self,
    const Qt3DCore::QNodeId *value) {
  self->id = *value;
}

//  reads the data member const QMetaObject *
//      Qt3DCore::NodeTreeChange::metaObj
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_8Qt3DCore14NodeTreeChange7metaObj(
    Qt3DCore::NodeTreeChange *self) {
  return self->metaObj;
}

//  writes the data member const QMetaObject *
//      Qt3DCore::NodeTreeChange::metaObj
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14NodeTreeChange7metaObj(
    Qt3DCore::NodeTreeChange *self,
    const QMetaObject *value) {
  self->metaObj = value;
}

//  reads the data member NodeTreeChangeType Qt3DCore::NodeTreeChange::type
extern "C" Q_DECL_EXPORT
Qt3DCore::NodeTreeChange::NodeTreeChangeType ritual_get_8Qt3DCore14NodeTreeChange4type(
    Qt3DCore::NodeTreeChange *self) {
  return self->type;
}

//  writes the data member NodeTreeChangeType Qt3DCore::NodeTreeChange::type
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14NodeTreeChange4type(
    Qt3DCore::NodeTreeChange *self,
    Qt3DCore::NodeTreeChange::NodeTreeChangeType value) {
  self->type = value;
}

//  reads the data member Qt3DCore::QNode * Qt3DCore::NodeTreeChange::node
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_get_8Qt3DCore14NodeTreeChange4node(
    Qt3DCore::NodeTreeChange *self) {
  return self->node;
}

//  writes the data member Qt3DCore::QNode * Qt3DCore::NodeTreeChange::node
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14NodeTreeChange4node(
    Qt3DCore::NodeTreeChange *self,
    Qt3DCore::QNode *value) {
  self->node = value;
}

//  QList<Qt3DCore::NodeTreeChange>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::NodeTreeChange> *ritual_list_make_Qt3DCore__NodeTreeChange() {
  return new QList<Qt3DCore::NodeTreeChange>();
}

//  void QList<Qt3DCore::NodeTreeChange>::append(const
//      Qt3DCore::NodeTreeChange &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DCore__NodeTreeChange(
    QList<Qt3DCore::NodeTreeChange> *self,
    const Qt3DCore::NodeTreeChange *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DCore::NodeTreeChange>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DCore__NodeTreeChange(
    const QList<Qt3DCore::NodeTreeChange> *self) {
  return self->size();
}

//  const Qt3DCore::NodeTreeChange
//      &QList<Qt3DCore::NodeTreeChange>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DCore::NodeTreeChange *ritual_list_at_Qt3DCore__NodeTreeChange(
    const QList<Qt3DCore::NodeTreeChange> *self,
    long long index) {
  return new Qt3DCore::NodeTreeChange(self->at(index));
}

//  QList<Qt3DCore::NodeTreeChange>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DCore__NodeTreeChange(
    QList<Qt3DCore::NodeTreeChange> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::NodeTreeChange, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_NodeTreeChange() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::NodeTreeChange>());
}

//  the QMetaType of QList<Qt3DCore::NodeTreeChange>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DCore__NodeTreeChange() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DCore::NodeTreeChange>>());
}

//  the QMetaSequence of QList<Qt3DCore::NodeTreeChange>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DCore__NodeTreeChange() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DCore::NodeTreeChange>>());
}
