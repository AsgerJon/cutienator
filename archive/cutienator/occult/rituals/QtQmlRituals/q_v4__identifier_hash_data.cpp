//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4identifierhashdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4identifierhashdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::IdentifierHashData::IdentifierHashData(IdentifierTable *table, int
//      numBits)
extern "C" Q_DECL_EXPORT
QV4::IdentifierHashData *ritual_ZN3QV418IdentifierHashDataC1EPNS_15IdentifierTableEi(
    QV4::IdentifierTable *table,
    int numBits) {
  return new QV4::IdentifierHashData(table, numBits);
}

//  QV4::IdentifierHashData::IdentifierHashData(IdentifierHashData *other)
extern "C" Q_DECL_EXPORT
QV4::IdentifierHashData *ritual_ZN3QV418IdentifierHashDataC1EPS0_(
    QV4::IdentifierHashData *other) {
  return new QV4::IdentifierHashData(other);
}

//  QV4::IdentifierHashData::~IdentifierHashData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV418IdentifierHashDataD1Ev(QV4::IdentifierHashData *self) {
  delete self;
}

//  void QV4::IdentifierHashData::markObjects(MarkStack *markStack) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK3QV418IdentifierHashData11markObjectsEPNS_9MarkStackE(
    const QV4::IdentifierHashData *self,
    QV4::MarkStack *markStack) {
  self->markObjects(markStack);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QV4::IdentifierHashData::alloc
extern "C" Q_DECL_EXPORT
int ritual_get_3QV418IdentifierHashData5alloc(
    QV4::IdentifierHashData *self) {
  return self->alloc;
}

//  writes the data member int QV4::IdentifierHashData::alloc
extern "C" Q_DECL_EXPORT
void ritual_set_3QV418IdentifierHashData5alloc(
    QV4::IdentifierHashData *self,
    int value) {
  self->alloc = value;
}

//  reads the data member int QV4::IdentifierHashData::size
extern "C" Q_DECL_EXPORT
int ritual_get_3QV418IdentifierHashData4size(QV4::IdentifierHashData *self) {
  return self->size;
}

//  writes the data member int QV4::IdentifierHashData::size
extern "C" Q_DECL_EXPORT
void ritual_set_3QV418IdentifierHashData4size(
    QV4::IdentifierHashData *self,
    int value) {
  self->size = value;
}

//  reads the data member int QV4::IdentifierHashData::numBits
extern "C" Q_DECL_EXPORT
int ritual_get_3QV418IdentifierHashData7numBits(
    QV4::IdentifierHashData *self) {
  return self->numBits;
}

//  writes the data member int QV4::IdentifierHashData::numBits
extern "C" Q_DECL_EXPORT
void ritual_set_3QV418IdentifierHashData7numBits(
    QV4::IdentifierHashData *self,
    int value) {
  self->numBits = value;
}

//  reads the data member IdentifierTable *
//      QV4::IdentifierHashData::identifierTable
extern "C" Q_DECL_EXPORT
QV4::IdentifierTable *ritual_get_3QV418IdentifierHashData15identifierTable(
    QV4::IdentifierHashData *self) {
  return self->identifierTable;
}

//  writes the data member IdentifierTable *
//      QV4::IdentifierHashData::identifierTable
extern "C" Q_DECL_EXPORT
void ritual_set_3QV418IdentifierHashData15identifierTable(
    QV4::IdentifierHashData *self,
    QV4::IdentifierTable *value) {
  self->identifierTable = value;
}

//  reads the data member IdentifierHashEntry *
//      QV4::IdentifierHashData::entries
extern "C" Q_DECL_EXPORT
QV4::IdentifierHashEntry *ritual_get_3QV418IdentifierHashData7entries(
    QV4::IdentifierHashData *self) {
  return self->entries;
}

//  writes the data member IdentifierHashEntry *
//      QV4::IdentifierHashData::entries
extern "C" Q_DECL_EXPORT
void ritual_set_3QV418IdentifierHashData7entries(
    QV4::IdentifierHashData *self,
    QV4::IdentifierHashEntry *value) {
  self->entries = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QV4::IdentifierHashData *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QV4::IdentifierHashData *> *ritual_qset_make_QV4__IdentifierHashData_ptr() {
  return new QSet<QV4::IdentifierHashData *>();
}

//  void QSet<QV4::IdentifierHashData *>::insert(const
//      QV4::IdentifierHashData * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QV4__IdentifierHashData_ptr(
    QSet<QV4::IdentifierHashData *> *self,
    QV4::IdentifierHashData *element) {
  self->insert(element);
}

//  qsizetype QSet<QV4::IdentifierHashData *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QV4__IdentifierHashData_ptr(
    const QSet<QV4::IdentifierHashData *> *self) {
  return self->size();
}

//  const QV4::IdentifierHashData * &QSet<QV4::IdentifierHashData
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QV4::IdentifierHashData *ritual_qset_at_QV4__IdentifierHashData_ptr(
    const QSet<QV4::IdentifierHashData *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QV4::IdentifierHashData *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QV4__IdentifierHashData_ptr(
    QSet<QV4::IdentifierHashData *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::IdentifierHashData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_IdentifierHashData() {
  return new QMetaType(QMetaType::fromType<QV4::IdentifierHashData>());
}

//  the QMetaType of QSet<QV4::IdentifierHashData *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QV4__IdentifierHashData_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QV4::IdentifierHashData *>>());
}

//  the QMetaSequence of QSet<QV4::IdentifierHashData *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QV4__IdentifierHashData_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QV4::IdentifierHashData *>>());
}
