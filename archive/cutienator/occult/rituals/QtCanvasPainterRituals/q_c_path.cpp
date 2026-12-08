//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCPath::~QCPath()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QCPathD1Ev(QCPath *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCPath::QCPath()
extern "C" Q_DECL_EXPORT
QCPath *ritual_ZN6QCPathC1Ev() {
  return new QCPath();
}

//  QCPath::QCPath(const QCPath &other)
extern "C" Q_DECL_EXPORT
QCPath *ritual_ZN6QCPathC1ERKS_(const QCPath *other) {
  return new QCPath(*other);
}

//  reads the data member int QCPath::fillOffset
extern "C" Q_DECL_EXPORT
int ritual_get_6QCPath10fillOffset(QCPath *self) {
  return self->fillOffset;
}

//  writes the data member int QCPath::fillOffset
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath10fillOffset(QCPath *self, int value) {
  self->fillOffset = value;
}

//  reads the data member int QCPath::fillCount
extern "C" Q_DECL_EXPORT
int ritual_get_6QCPath9fillCount(QCPath *self) {
  return self->fillCount;
}

//  writes the data member int QCPath::fillCount
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath9fillCount(QCPath *self, int value) {
  self->fillCount = value;
}

//  reads the data member int QCPath::strokeOffset
extern "C" Q_DECL_EXPORT
int ritual_get_6QCPath12strokeOffset(QCPath *self) {
  return self->strokeOffset;
}

//  writes the data member int QCPath::strokeOffset
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath12strokeOffset(QCPath *self, int value) {
  self->strokeOffset = value;
}

//  reads the data member int QCPath::strokeCount
extern "C" Q_DECL_EXPORT
int ritual_get_6QCPath11strokeCount(QCPath *self) {
  return self->strokeCount;
}

//  writes the data member int QCPath::strokeCount
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath11strokeCount(QCPath *self, int value) {
  self->strokeCount = value;
}

//  reads the data member int QCPath::pointsOffset
extern "C" Q_DECL_EXPORT
int ritual_get_6QCPath12pointsOffset(QCPath *self) {
  return self->pointsOffset;
}

//  writes the data member int QCPath::pointsOffset
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath12pointsOffset(QCPath *self, int value) {
  self->pointsOffset = value;
}

//  reads the data member int QCPath::pointsCount
extern "C" Q_DECL_EXPORT
int ritual_get_6QCPath11pointsCount(QCPath *self) {
  return self->pointsCount;
}

//  writes the data member int QCPath::pointsCount
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath11pointsCount(QCPath *self, int value) {
  self->pointsCount = value;
}

//  reads the data member int QCPath::bevelCount
extern "C" Q_DECL_EXPORT
int ritual_get_6QCPath10bevelCount(QCPath *self) {
  return self->bevelCount;
}

//  writes the data member int QCPath::bevelCount
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath10bevelCount(QCPath *self, int value) {
  self->bevelCount = value;
}

//  reads the data member QCanvasPainter::PathWinding QCPath::winding
extern "C" Q_DECL_EXPORT
QCanvasPainter::PathWinding ritual_get_6QCPath7winding(QCPath *self) {
  return self->winding;
}

//  writes the data member QCanvasPainter::PathWinding QCPath::winding
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath7winding(
    QCPath *self,
    QCanvasPainter::PathWinding value) {
  self->winding = value;
}

//  reads the data member bool QCPath::isConvex
extern "C" Q_DECL_EXPORT
bool ritual_get_6QCPath8isConvex(QCPath *self) {
  return self->isConvex;
}

//  writes the data member bool QCPath::isConvex
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath8isConvex(QCPath *self, bool value) {
  self->isConvex = value;
}

//  reads the data member bool QCPath::isClosed
extern "C" Q_DECL_EXPORT
bool ritual_get_6QCPath8isClosed(QCPath *self) {
  return self->isClosed;
}

//  writes the data member bool QCPath::isClosed
extern "C" Q_DECL_EXPORT
void ritual_set_6QCPath8isClosed(QCPath *self, bool value) {
  self->isClosed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCPath, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCPath() {
  return new QMetaType(QMetaType::fromType<QCPath>());
}
