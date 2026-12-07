//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qqsbcollection_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qqsbcollection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QQsbCollection::Entry::Entry()
extern "C" Q_DECL_EXPORT
QQsbCollection::Entry *ritual_ZN14QQsbCollection5EntryC1Ev() {
  return new QQsbCollection::Entry();
}

//  QQsbCollection::Entry::Entry(const QByteArray &key)
extern "C" Q_DECL_EXPORT
QQsbCollection::Entry *ritual_ZN14QQsbCollection5EntryC1ERK10QByteArray(
    const QByteArray *key) {
  return new QQsbCollection::Entry(*key);
}

//  QQsbCollection::Entry::Entry(const QByteArray &key, qint64 value)
extern "C" Q_DECL_EXPORT
QQsbCollection::Entry *ritual_ZN14QQsbCollection5EntryC1ERK10QByteArrayx(
    const QByteArray *key,
    qint64 value) {
  return new QQsbCollection::Entry(*key, value);
}

//  bool QQsbCollection::Entry::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQsbCollection5Entry7isValidEv(
    const QQsbCollection::Entry *self) {
  return self->isValid();
}

//  QQsbCollection::Entry::~Entry()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQsbCollection5EntryD1Ev(QQsbCollection::Entry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQsbCollection::Entry::Entry(const QQsbCollection::Entry &other)
extern "C" Q_DECL_EXPORT
QQsbCollection::Entry *ritual_ZN14QQsbCollection5EntryC1ERKS0_(
    const QQsbCollection::Entry *other) {
  return new QQsbCollection::Entry(*other);
}

//  reads the data member QByteArray QQsbCollection::Entry::key
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QQsbCollection5Entry3key(
    QQsbCollection::Entry *self) {
  return &self->key;
}

//  writes the data member QByteArray QQsbCollection::Entry::key
extern "C" Q_DECL_EXPORT
void ritual_set_14QQsbCollection5Entry3key(
    QQsbCollection::Entry *self,
    const QByteArray *value) {
  self->key = *value;
}

//  reads the data member qint64 QQsbCollection::Entry::value
extern "C" Q_DECL_EXPORT
qint64 ritual_get_14QQsbCollection5Entry5value(QQsbCollection::Entry *self) {
  return self->value;
}

//  writes the data member qint64 QQsbCollection::Entry::value
extern "C" Q_DECL_EXPORT
void ritual_set_14QQsbCollection5Entry5value(
    QQsbCollection::Entry *self,
    qint64 value) {
  self->value = value;
}

//  reads the data member size_t QQsbCollection::Entry::hashKey
extern "C" Q_DECL_EXPORT
size_t ritual_get_14QQsbCollection5Entry7hashKey(
    QQsbCollection::Entry *self) {
  return self->hashKey;
}

//  writes the data member size_t QQsbCollection::Entry::hashKey
extern "C" Q_DECL_EXPORT
void ritual_set_14QQsbCollection5Entry7hashKey(
    QQsbCollection::Entry *self,
    size_t value) {
  self->hashKey = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QQsbCollection::Entry>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QQsbCollection::Entry> *ritual_qset_make_QQsbCollection__Entry() {
  return new QSet<QQsbCollection::Entry>();
}

//  void QSet<QQsbCollection::Entry>::insert(const QQsbCollection::Entry
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QQsbCollection__Entry(
    QSet<QQsbCollection::Entry> *self,
    const QQsbCollection::Entry *element) {
  self->insert(*element);
}

//  qsizetype QSet<QQsbCollection::Entry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QQsbCollection__Entry(
    const QSet<QQsbCollection::Entry> *self) {
  return self->size();
}

//  const QQsbCollection::Entry
//      &QSet<QQsbCollection::Entry>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QQsbCollection::Entry *ritual_qset_at_QQsbCollection__Entry(
    const QSet<QQsbCollection::Entry> *self,
    long long index) {
  return new QQsbCollection::Entry(*std::next(self->cbegin(), index));
}

//  QSet<QQsbCollection::Entry>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QQsbCollection__Entry(
    QSet<QQsbCollection::Entry> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQsbCollection::Entry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQsbCollection_Entry() {
  return new QMetaType(QMetaType::fromType<QQsbCollection::Entry>());
}

//  the QMetaType of QSet<QQsbCollection::Entry>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QQsbCollection__Entry() {
  return new QMetaType(QMetaType::fromType<QSet<QQsbCollection::Entry>>());
}

//  the QMetaSequence of QSet<QQsbCollection::Entry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QQsbCollection__Entry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QQsbCollection::Entry>>());
}
