//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  CacheEntry::CacheEntry()
extern "C" Q_DECL_EXPORT
CacheEntry *ritual_ZN10CacheEntryC1Ev() {
  return new CacheEntry();
}

//  CacheEntry::~CacheEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN10CacheEntryD1Ev(CacheEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  CacheEntry::CacheEntry(const CacheEntry &other)
extern "C" Q_DECL_EXPORT
CacheEntry *ritual_ZN10CacheEntryC1ERKS_(const CacheEntry *other) {
  return new CacheEntry(*other);
}

//  reads the data member QHash<int, QVariant> CacheEntry::data
extern "C" Q_DECL_EXPORT
QHash<int, QVariant> *ritual_get_10CacheEntry4data(CacheEntry *self) {
  return &self->data;
}

//  writes the data member QHash<int, QVariant> CacheEntry::data
extern "C" Q_DECL_EXPORT
void ritual_set_10CacheEntry4data(
    CacheEntry *self,
    const QHash<int, QVariant> *value) {
  self->data = *value;
}

//  reads the data member Qt::ItemFlags CacheEntry::flags
extern "C" Q_DECL_EXPORT
int ritual_get_10CacheEntry5flags(CacheEntry *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member Qt::ItemFlags CacheEntry::flags
extern "C" Q_DECL_EXPORT
void ritual_set_10CacheEntry5flags(CacheEntry *self, int value) {
  self->flags = QFlags<Qt::ItemFlag>::fromInt(value);
}

//  QList<CacheEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<CacheEntry> *ritual_list_make_CacheEntry() {
  return new QList<CacheEntry>();
}

//  void QList<CacheEntry>::append(const CacheEntry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_CacheEntry(
    QList<CacheEntry> *self,
    const CacheEntry *element) {
  self->append(*element);
}

//  qsizetype QList<CacheEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_CacheEntry(const QList<CacheEntry> *self) {
  return self->size();
}

//  const CacheEntry &QList<CacheEntry>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
CacheEntry *ritual_list_at_CacheEntry(
    const QList<CacheEntry> *self,
    long long index) {
  return new CacheEntry(self->at(index));
}

//  QList<CacheEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_CacheEntry(QList<CacheEntry> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CacheEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CacheEntry() {
  return new QMetaType(QMetaType::fromType<CacheEntry>());
}

//  the QMetaType of QList<CacheEntry>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_CacheEntry() {
  return new QMetaType(QMetaType::fromType<QList<CacheEntry>>());
}

//  the QMetaSequence of QList<CacheEntry>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_CacheEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<CacheEntry>>());
}
