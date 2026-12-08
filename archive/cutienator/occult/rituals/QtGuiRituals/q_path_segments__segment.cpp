//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpathclipper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPathSegments::Segment::Segment(int pathId, int vertexA, int vertexB)
extern "C" Q_DECL_EXPORT
QPathSegments::Segment *ritual_ZN13QPathSegments7SegmentC1Eiii(
    int pathId,
    int vertexA,
    int vertexB) {
  return new QPathSegments::Segment(pathId, vertexA, vertexB);
}

//  QPathSegments::Segment::~Segment()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPathSegments7SegmentD1Ev(QPathSegments::Segment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  QPathSegments::Segment::Segment(const QPathSegments::Segment &other)
extern "C" Q_DECL_EXPORT
QPathSegments::Segment *ritual_ZN13QPathSegments7SegmentC1ERKS0_(
    const QPathSegments::Segment *other) {
  return new QPathSegments::Segment(*other);
}

//  reads the data member int QPathSegments::Segment::path
extern "C" Q_DECL_EXPORT
int ritual_get_13QPathSegments7Segment4path(QPathSegments::Segment *self) {
  return self->path;
}

//  writes the data member int QPathSegments::Segment::path
extern "C" Q_DECL_EXPORT
void ritual_set_13QPathSegments7Segment4path(
    QPathSegments::Segment *self,
    int value) {
  self->path = value;
}

//  reads the data member int QPathSegments::Segment::va
extern "C" Q_DECL_EXPORT
int ritual_get_13QPathSegments7Segment2va(QPathSegments::Segment *self) {
  return self->va;
}

//  writes the data member int QPathSegments::Segment::va
extern "C" Q_DECL_EXPORT
void ritual_set_13QPathSegments7Segment2va(
    QPathSegments::Segment *self,
    int value) {
  self->va = value;
}

//  reads the data member int QPathSegments::Segment::vb
extern "C" Q_DECL_EXPORT
int ritual_get_13QPathSegments7Segment2vb(QPathSegments::Segment *self) {
  return self->vb;
}

//  writes the data member int QPathSegments::Segment::vb
extern "C" Q_DECL_EXPORT
void ritual_set_13QPathSegments7Segment2vb(
    QPathSegments::Segment *self,
    int value) {
  self->vb = value;
}

//  reads the data member int QPathSegments::Segment::intersection
extern "C" Q_DECL_EXPORT
int ritual_get_13QPathSegments7Segment12intersection(
    QPathSegments::Segment *self) {
  return self->intersection;
}

//  writes the data member int QPathSegments::Segment::intersection
extern "C" Q_DECL_EXPORT
void ritual_set_13QPathSegments7Segment12intersection(
    QPathSegments::Segment *self,
    int value) {
  self->intersection = value;
}

//  reads the data member QRectF QPathSegments::Segment::bounds
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_13QPathSegments7Segment6bounds(
    QPathSegments::Segment *self) {
  return &self->bounds;
}

//  writes the data member QRectF QPathSegments::Segment::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_13QPathSegments7Segment6bounds(
    QPathSegments::Segment *self,
    const QRectF *value) {
  self->bounds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPathSegments::Segment, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPathSegments_Segment() {
  return new QMetaType(QMetaType::fromType<QPathSegments::Segment>());
}
