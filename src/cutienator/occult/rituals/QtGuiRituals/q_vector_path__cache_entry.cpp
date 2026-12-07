//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qvectorpath_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qvectorpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVectorPath::CacheEntry::~CacheEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QVectorPath10CacheEntryD1Ev(QVectorPath::CacheEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVectorPath::CacheEntry::CacheEntry()
extern "C" Q_DECL_EXPORT
QVectorPath::CacheEntry *ritual_ZN11QVectorPath10CacheEntryC1Ev() {
  return new QVectorPath::CacheEntry();
}

//  QVectorPath::CacheEntry::CacheEntry(const QVectorPath::CacheEntry &other)
extern "C" Q_DECL_EXPORT
QVectorPath::CacheEntry *ritual_ZN11QVectorPath10CacheEntryC1ERKS0_(
    const QVectorPath::CacheEntry *other) {
  return new QVectorPath::CacheEntry(*other);
}

//  reads the data member QPaintEngineEx * QVectorPath::CacheEntry::engine
extern "C" Q_DECL_EXPORT
QPaintEngineEx *ritual_get_11QVectorPath10CacheEntry6engine(
    QVectorPath::CacheEntry *self) {
  return self->engine;
}

//  writes the data member QPaintEngineEx * QVectorPath::CacheEntry::engine
extern "C" Q_DECL_EXPORT
void ritual_set_11QVectorPath10CacheEntry6engine(
    QVectorPath::CacheEntry *self,
    QPaintEngineEx *value) {
  self->engine = value;
}

//  reads the data member void * QVectorPath::CacheEntry::data
extern "C" Q_DECL_EXPORT
void *ritual_get_11QVectorPath10CacheEntry4data(
    QVectorPath::CacheEntry *self) {
  return self->data;
}

//  writes the data member void * QVectorPath::CacheEntry::data
extern "C" Q_DECL_EXPORT
void ritual_set_11QVectorPath10CacheEntry4data(
    QVectorPath::CacheEntry *self,
    void *value) {
  self->data = value;
}

//  reads the data member qvectorpath_cache_cleanup
//      QVectorPath::CacheEntry::cleanup
extern "C" Q_DECL_EXPORT
void *ritual_get_11QVectorPath10CacheEntry7cleanup(
    QVectorPath::CacheEntry *self) {
  return reinterpret_cast<void *>(self->cleanup);
}

//  writes the data member qvectorpath_cache_cleanup
//      QVectorPath::CacheEntry::cleanup
extern "C" Q_DECL_EXPORT
void ritual_set_11QVectorPath10CacheEntry7cleanup(
    QVectorPath::CacheEntry *self,
    void *value) {
  self->cleanup = reinterpret_cast<qvectorpath_cache_cleanup>(value);
}

//  reads the data member CacheEntry * QVectorPath::CacheEntry::next
extern "C" Q_DECL_EXPORT
QVectorPath::CacheEntry *ritual_get_11QVectorPath10CacheEntry4next(
    QVectorPath::CacheEntry *self) {
  return self->next;
}

//  writes the data member CacheEntry * QVectorPath::CacheEntry::next
extern "C" Q_DECL_EXPORT
void ritual_set_11QVectorPath10CacheEntry4next(
    QVectorPath::CacheEntry *self,
    QVectorPath::CacheEntry *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVectorPath::CacheEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVectorPath_CacheEntry() {
  return new QMetaType(QMetaType::fromType<QVectorPath::CacheEntry>());
}
