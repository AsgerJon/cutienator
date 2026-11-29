//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpainterpath_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qpainterpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVectorPathConverter::QVectorPathData::QVectorPathData(const
//      QList<QPainterPath::Element> &path, bool hasWindingFill, bool convex)
extern "C" Q_DECL_EXPORT
QVectorPathConverter::QVectorPathData *ritual_ZN20QVectorPathConverter15QVectorPathDataC1ERK5QListIN12QPainterPath7ElementEEbb(
    const QList<QPainterPath::Element> *path,
    bool hasWindingFill,
    bool convex) {
  return new QVectorPathConverter::QVectorPathData(
      *path,
      hasWindingFill,
      convex);
}

//  QVectorPathConverter::QVectorPathData::~QVectorPathData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVectorPathConverter15QVectorPathDataD1Ev(
    QVectorPathConverter::QVectorPathData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVectorPathConverter::QVectorPathData::QVectorPathData(const
//      QVectorPathConverter::QVectorPathData &other)
extern "C" Q_DECL_EXPORT
QVectorPathConverter::QVectorPathData *ritual_ZN20QVectorPathConverter15QVectorPathDataC1ERKS0_(
    const QVectorPathConverter::QVectorPathData *other) {
  return new QVectorPathConverter::QVectorPathData(*other);
}

//  reads the data member uint QVectorPathConverter::QVectorPathData::flags
extern "C" Q_DECL_EXPORT
uint ritual_get_20QVectorPathConverter15QVectorPathData5flags(
    QVectorPathConverter::QVectorPathData *self) {
  return self->flags;
}

//  writes the data member uint QVectorPathConverter::QVectorPathData::flags
extern "C" Q_DECL_EXPORT
void ritual_set_20QVectorPathConverter15QVectorPathData5flags(
    QVectorPathConverter::QVectorPathData *self,
    uint value) {
  self->flags = value;
}
