//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGlyphAttributes::~QGlyphAttributes()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGlyphAttributesD1Ev(QGlyphAttributes *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGlyphAttributes::QGlyphAttributes()
extern "C" Q_DECL_EXPORT
QGlyphAttributes *ritual_ZN16QGlyphAttributesC1Ev() {
  return new QGlyphAttributes();
}

//  QGlyphAttributes::QGlyphAttributes(const QGlyphAttributes &other)
extern "C" Q_DECL_EXPORT
QGlyphAttributes *ritual_ZN16QGlyphAttributesC1ERKS_(
    const QGlyphAttributes *other) {
  return new QGlyphAttributes(*other);
}

//  reads the data member uchar QGlyphAttributes::clusterStart
extern "C" Q_DECL_EXPORT
uchar ritual_get_16QGlyphAttributes12clusterStart(QGlyphAttributes *self) {
  return self->clusterStart;
}

//  writes the data member uchar QGlyphAttributes::clusterStart
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphAttributes12clusterStart(
    QGlyphAttributes *self,
    uchar value) {
  self->clusterStart = value;
}

//  reads the data member uchar QGlyphAttributes::dontPrint
extern "C" Q_DECL_EXPORT
uchar ritual_get_16QGlyphAttributes9dontPrint(QGlyphAttributes *self) {
  return self->dontPrint;
}

//  writes the data member uchar QGlyphAttributes::dontPrint
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphAttributes9dontPrint(
    QGlyphAttributes *self,
    uchar value) {
  self->dontPrint = value;
}

//  reads the data member uchar QGlyphAttributes::justification
extern "C" Q_DECL_EXPORT
uchar ritual_get_16QGlyphAttributes13justification(QGlyphAttributes *self) {
  return self->justification;
}

//  writes the data member uchar QGlyphAttributes::justification
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphAttributes13justification(
    QGlyphAttributes *self,
    uchar value) {
  self->justification = value;
}

//  reads the data member uchar QGlyphAttributes::reserved
extern "C" Q_DECL_EXPORT
uchar ritual_get_16QGlyphAttributes8reserved(QGlyphAttributes *self) {
  return self->reserved;
}

//  writes the data member uchar QGlyphAttributes::reserved
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphAttributes8reserved(
    QGlyphAttributes *self,
    uchar value) {
  self->reserved = value;
}
