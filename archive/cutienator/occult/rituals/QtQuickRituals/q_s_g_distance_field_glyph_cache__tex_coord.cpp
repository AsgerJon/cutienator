//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGDistanceFieldGlyphCache::TexCoord::TexCoord()
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::TexCoord *ritual_ZN26QSGDistanceFieldGlyphCache8TexCoordC1Ev() {
  return new QSGDistanceFieldGlyphCache::TexCoord();
}

//  bool QSGDistanceFieldGlyphCache::TexCoord::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSGDistanceFieldGlyphCache8TexCoord6isNullEv(
    const QSGDistanceFieldGlyphCache::TexCoord *self) {
  return self->isNull();
}

//  bool QSGDistanceFieldGlyphCache::TexCoord::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSGDistanceFieldGlyphCache8TexCoord7isValidEv(
    const QSGDistanceFieldGlyphCache::TexCoord *self) {
  return self->isValid();
}

//  QSGDistanceFieldGlyphCache::TexCoord::~TexCoord()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache8TexCoordD1Ev(
    QSGDistanceFieldGlyphCache::TexCoord *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGDistanceFieldGlyphCache::TexCoord::TexCoord(const
//      QSGDistanceFieldGlyphCache::TexCoord &other)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::TexCoord *ritual_ZN26QSGDistanceFieldGlyphCache8TexCoordC1ERKS0_(
    const QSGDistanceFieldGlyphCache::TexCoord *other) {
  return new QSGDistanceFieldGlyphCache::TexCoord(*other);
}

//  reads the data member qreal QSGDistanceFieldGlyphCache::TexCoord::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache8TexCoord1x(
    QSGDistanceFieldGlyphCache::TexCoord *self) {
  return self->x;
}

//  writes the data member qreal QSGDistanceFieldGlyphCache::TexCoord::x
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache8TexCoord1x(
    QSGDistanceFieldGlyphCache::TexCoord *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QSGDistanceFieldGlyphCache::TexCoord::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache8TexCoord1y(
    QSGDistanceFieldGlyphCache::TexCoord *self) {
  return self->y;
}

//  writes the data member qreal QSGDistanceFieldGlyphCache::TexCoord::y
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache8TexCoord1y(
    QSGDistanceFieldGlyphCache::TexCoord *self,
    qreal value) {
  self->y = value;
}

//  reads the data member qreal QSGDistanceFieldGlyphCache::TexCoord::width
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache8TexCoord5width(
    QSGDistanceFieldGlyphCache::TexCoord *self) {
  return self->width;
}

//  writes the data member qreal QSGDistanceFieldGlyphCache::TexCoord::width
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache8TexCoord5width(
    QSGDistanceFieldGlyphCache::TexCoord *self,
    qreal value) {
  self->width = value;
}

//  reads the data member qreal QSGDistanceFieldGlyphCache::TexCoord::height
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache8TexCoord6height(
    QSGDistanceFieldGlyphCache::TexCoord *self) {
  return self->height;
}

//  writes the data member qreal QSGDistanceFieldGlyphCache::TexCoord::height
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache8TexCoord6height(
    QSGDistanceFieldGlyphCache::TexCoord *self,
    qreal value) {
  self->height = value;
}

//  reads the data member qreal QSGDistanceFieldGlyphCache::TexCoord::xMargin
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache8TexCoord7xMargin(
    QSGDistanceFieldGlyphCache::TexCoord *self) {
  return self->xMargin;
}

//  writes the data member qreal
//      QSGDistanceFieldGlyphCache::TexCoord::xMargin
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache8TexCoord7xMargin(
    QSGDistanceFieldGlyphCache::TexCoord *self,
    qreal value) {
  self->xMargin = value;
}

//  reads the data member qreal QSGDistanceFieldGlyphCache::TexCoord::yMargin
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache8TexCoord7yMargin(
    QSGDistanceFieldGlyphCache::TexCoord *self) {
  return self->yMargin;
}

//  writes the data member qreal
//      QSGDistanceFieldGlyphCache::TexCoord::yMargin
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache8TexCoord7yMargin(
    QSGDistanceFieldGlyphCache::TexCoord *self,
    qreal value) {
  self->yMargin = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGDistanceFieldGlyphCache::TexCoord, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDistanceFieldGlyphCache_TexCoord() {
  return new QMetaType(QMetaType::fromType<QSGDistanceFieldGlyphCache::TexCoord>());
}
