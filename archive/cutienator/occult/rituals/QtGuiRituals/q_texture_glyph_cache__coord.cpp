//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextureglyphcache_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextureglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QTextureGlyphCache::Coord::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QTextureGlyphCache5Coord6isNullEv(
    const QTextureGlyphCache::Coord *self) {
  return self->isNull();
}

//  QTextureGlyphCache::Coord::~Coord()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextureGlyphCache5CoordD1Ev(
    QTextureGlyphCache::Coord *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextureGlyphCache::Coord::Coord()
extern "C" Q_DECL_EXPORT
QTextureGlyphCache::Coord *ritual_ZN18QTextureGlyphCache5CoordC1Ev() {
  return new QTextureGlyphCache::Coord();
}

//  QTextureGlyphCache::Coord::Coord(const QTextureGlyphCache::Coord &other)
extern "C" Q_DECL_EXPORT
QTextureGlyphCache::Coord *ritual_ZN18QTextureGlyphCache5CoordC1ERKS0_(
    const QTextureGlyphCache::Coord *other) {
  return new QTextureGlyphCache::Coord(*other);
}

//  reads the data member int QTextureGlyphCache::Coord::x
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextureGlyphCache5Coord1x(
    QTextureGlyphCache::Coord *self) {
  return self->x;
}

//  writes the data member int QTextureGlyphCache::Coord::x
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureGlyphCache5Coord1x(
    QTextureGlyphCache::Coord *self,
    int value) {
  self->x = value;
}

//  reads the data member int QTextureGlyphCache::Coord::y
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextureGlyphCache5Coord1y(
    QTextureGlyphCache::Coord *self) {
  return self->y;
}

//  writes the data member int QTextureGlyphCache::Coord::y
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureGlyphCache5Coord1y(
    QTextureGlyphCache::Coord *self,
    int value) {
  self->y = value;
}

//  reads the data member int QTextureGlyphCache::Coord::w
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextureGlyphCache5Coord1w(
    QTextureGlyphCache::Coord *self) {
  return self->w;
}

//  writes the data member int QTextureGlyphCache::Coord::w
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureGlyphCache5Coord1w(
    QTextureGlyphCache::Coord *self,
    int value) {
  self->w = value;
}

//  reads the data member int QTextureGlyphCache::Coord::h
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextureGlyphCache5Coord1h(
    QTextureGlyphCache::Coord *self) {
  return self->h;
}

//  writes the data member int QTextureGlyphCache::Coord::h
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureGlyphCache5Coord1h(
    QTextureGlyphCache::Coord *self,
    int value) {
  self->h = value;
}

//  reads the data member int QTextureGlyphCache::Coord::baseLineX
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextureGlyphCache5Coord9baseLineX(
    QTextureGlyphCache::Coord *self) {
  return self->baseLineX;
}

//  writes the data member int QTextureGlyphCache::Coord::baseLineX
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureGlyphCache5Coord9baseLineX(
    QTextureGlyphCache::Coord *self,
    int value) {
  self->baseLineX = value;
}

//  reads the data member int QTextureGlyphCache::Coord::baseLineY
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextureGlyphCache5Coord9baseLineY(
    QTextureGlyphCache::Coord *self) {
  return self->baseLineY;
}

//  writes the data member int QTextureGlyphCache::Coord::baseLineY
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureGlyphCache5Coord9baseLineY(
    QTextureGlyphCache::Coord *self,
    int value) {
  self->baseLineY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextureGlyphCache::Coord, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextureGlyphCache_Coord() {
  return new QMetaType(QMetaType::fromType<QTextureGlyphCache::Coord>());
}
