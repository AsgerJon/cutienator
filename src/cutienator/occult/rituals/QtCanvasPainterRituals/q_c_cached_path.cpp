//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCCachedPath::~QCCachedPath()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCCachedPathD1Ev(QCCachedPath *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCCachedPath::QCCachedPath()
extern "C" Q_DECL_EXPORT
QCCachedPath *ritual_ZN12QCCachedPathC1Ev() {
  return new QCCachedPath();
}

//  QCCachedPath::QCCachedPath(const QCCachedPath &other)
extern "C" Q_DECL_EXPORT
QCCachedPath *ritual_ZN12QCCachedPathC1ERKS_(const QCCachedPath *other) {
  return new QCCachedPath(*other);
}

//  reads the data member int QCCachedPath::pathGroup
extern "C" Q_DECL_EXPORT
int ritual_get_12QCCachedPath9pathGroup(QCCachedPath *self) {
  return self->pathGroup;
}

//  writes the data member int QCCachedPath::pathGroup
extern "C" Q_DECL_EXPORT
void ritual_set_12QCCachedPath9pathGroup(QCCachedPath *self, int value) {
  self->pathGroup = value;
}

//  reads the data member int QCCachedPath::pathIterations
extern "C" Q_DECL_EXPORT
int ritual_get_12QCCachedPath14pathIterations(QCCachedPath *self) {
  return self->pathIterations;
}

//  writes the data member int QCCachedPath::pathIterations
extern "C" Q_DECL_EXPORT
void ritual_set_12QCCachedPath14pathIterations(
    QCCachedPath *self,
    int value) {
  self->pathIterations = value;
}

//  reads the data member int QCCachedPath::commandsCount
extern "C" Q_DECL_EXPORT
int ritual_get_12QCCachedPath13commandsCount(QCCachedPath *self) {
  return self->commandsCount;
}

//  writes the data member int QCCachedPath::commandsCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QCCachedPath13commandsCount(
    QCCachedPath *self,
    int value) {
  self->commandsCount = value;
}
