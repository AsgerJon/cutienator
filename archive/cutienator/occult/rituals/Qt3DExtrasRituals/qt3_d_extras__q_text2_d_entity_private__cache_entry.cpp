//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtext2dentity_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qtext2dentity_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DExtras::QText2DEntityPrivate::CacheEntry::~CacheEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QText2DEntityPrivate10CacheEntryD1Ev(
    Qt3DExtras::QText2DEntityPrivate::CacheEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DExtras::QText2DEntityPrivate::CacheEntry::CacheEntry()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QText2DEntityPrivate::CacheEntry *ritual_ZN10Qt3DExtras20QText2DEntityPrivate10CacheEntryC1Ev() {
  return new Qt3DExtras::QText2DEntityPrivate::CacheEntry();
}

//  Qt3DExtras::QText2DEntityPrivate::CacheEntry::CacheEntry(const
//      Qt3DExtras::QText2DEntityPrivate::CacheEntry &other)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QText2DEntityPrivate::CacheEntry *ritual_ZN10Qt3DExtras20QText2DEntityPrivate10CacheEntryC1ERKS1_(
    const Qt3DExtras::QText2DEntityPrivate::CacheEntry *other) {
  return new Qt3DExtras::QText2DEntityPrivate::CacheEntry(*other);
}

//  reads the data member QDistanceFieldGlyphCache *
//      Qt3DExtras::QText2DEntityPrivate::CacheEntry::glyphCache
extern "C" Q_DECL_EXPORT
Qt3DExtras::QDistanceFieldGlyphCache *ritual_get_10Qt3DExtras20QText2DEntityPrivate10CacheEntry10glyphCache(
    Qt3DExtras::QText2DEntityPrivate::CacheEntry *self) {
  return self->glyphCache;
}

//  writes the data member QDistanceFieldGlyphCache *
//      Qt3DExtras::QText2DEntityPrivate::CacheEntry::glyphCache
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate10CacheEntry10glyphCache(
    Qt3DExtras::QText2DEntityPrivate::CacheEntry *self,
    Qt3DExtras::QDistanceFieldGlyphCache *value) {
  self->glyphCache = value;
}

//  reads the data member int
//      Qt3DExtras::QText2DEntityPrivate::CacheEntry::count
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras20QText2DEntityPrivate10CacheEntry5count(
    Qt3DExtras::QText2DEntityPrivate::CacheEntry *self) {
  return self->count;
}

//  writes the data member int
//      Qt3DExtras::QText2DEntityPrivate::CacheEntry::count
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate10CacheEntry5count(
    Qt3DExtras::QText2DEntityPrivate::CacheEntry *self,
    int value) {
  self->count = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QText2DEntityPrivate::CacheEntry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QText2DEntityPrivate_CacheEntry() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QText2DEntityPrivate::CacheEntry>());
}
