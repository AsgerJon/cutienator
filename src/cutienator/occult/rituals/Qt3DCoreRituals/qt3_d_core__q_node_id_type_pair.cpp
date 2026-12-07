//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/qnode.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/qnodeid.h>

//  Qt3DCore::QNodeIdTypePair::QNodeIdTypePair()
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeIdTypePair *ritual_ZN8Qt3DCore15QNodeIdTypePairC1Ev() {
  return new Qt3DCore::QNodeIdTypePair();
}

//  Qt3DCore::QNodeIdTypePair::QNodeIdTypePair(QNodeId _id, const QMetaObject
//      *_type)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeIdTypePair *ritual_ZN8Qt3DCore15QNodeIdTypePairC1ENS_7QNodeIdEPK11QMetaObject(
    const Qt3DCore::QNodeId *_id,
    const QMetaObject *_type) {
  return new Qt3DCore::QNodeIdTypePair(*_id, _type);
}

//  Qt3DCore::QNodeIdTypePair::~QNodeIdTypePair()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QNodeIdTypePairD1Ev(
    Qt3DCore::QNodeIdTypePair *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DCore::QNodeIdTypePair::QNodeIdTypePair(const
//      Qt3DCore::QNodeIdTypePair &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeIdTypePair *ritual_ZN8Qt3DCore15QNodeIdTypePairC1ERKS0_(
    const Qt3DCore::QNodeIdTypePair *other) {
  return new Qt3DCore::QNodeIdTypePair(*other);
}

//  reads the data member QNodeId Qt3DCore::QNodeIdTypePair::id
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_8Qt3DCore15QNodeIdTypePair2id(
    Qt3DCore::QNodeIdTypePair *self) {
  return &self->id;
}

//  writes the data member QNodeId Qt3DCore::QNodeIdTypePair::id
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore15QNodeIdTypePair2id(
    Qt3DCore::QNodeIdTypePair *self,
    const Qt3DCore::QNodeId *value) {
  self->id = *value;
}

//  reads the data member const QMetaObject * Qt3DCore::QNodeIdTypePair::type
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_8Qt3DCore15QNodeIdTypePair4type(
    Qt3DCore::QNodeIdTypePair *self) {
  return self->type;
}

//  writes the data member const QMetaObject *
//      Qt3DCore::QNodeIdTypePair::type
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore15QNodeIdTypePair4type(
    Qt3DCore::QNodeIdTypePair *self,
    const QMetaObject *value) {
  self->type = value;
}

//  QList<Qt3DCore::QNodeIdTypePair>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeIdTypePair> *ritual_list_make_Qt3DCore__QNodeIdTypePair() {
  return new QList<Qt3DCore::QNodeIdTypePair>();
}

//  void QList<Qt3DCore::QNodeIdTypePair>::append(const
//      Qt3DCore::QNodeIdTypePair &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DCore__QNodeIdTypePair(
    QList<Qt3DCore::QNodeIdTypePair> *self,
    const Qt3DCore::QNodeIdTypePair *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DCore::QNodeIdTypePair>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DCore__QNodeIdTypePair(
    const QList<Qt3DCore::QNodeIdTypePair> *self) {
  return self->size();
}

//  const Qt3DCore::QNodeIdTypePair
//      &QList<Qt3DCore::QNodeIdTypePair>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeIdTypePair *ritual_list_at_Qt3DCore__QNodeIdTypePair(
    const QList<Qt3DCore::QNodeIdTypePair> *self,
    long long index) {
  return new Qt3DCore::QNodeIdTypePair(self->at(index));
}

//  QList<Qt3DCore::QNodeIdTypePair>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DCore__QNodeIdTypePair(
    QList<Qt3DCore::QNodeIdTypePair> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QNodeIdTypePair, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QNodeIdTypePair() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QNodeIdTypePair>());
}

//  the QMetaType of QList<Qt3DCore::QNodeIdTypePair>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DCore__QNodeIdTypePair() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DCore::QNodeIdTypePair>>());
}

//  the QMetaSequence of QList<Qt3DCore::QNodeIdTypePair>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DCore__QNodeIdTypePair() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DCore::QNodeIdTypePair>>());
}
