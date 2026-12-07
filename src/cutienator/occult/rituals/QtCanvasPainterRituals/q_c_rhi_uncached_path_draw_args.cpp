//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterrhirenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCRhiUncachedPathDrawArgs::~QCRhiUncachedPathDrawArgs()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCRhiUncachedPathDrawArgsD1Ev(
    QCRhiUncachedPathDrawArgs *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCRhiUncachedPathDrawArgs::QCRhiUncachedPathDrawArgs(const
//      QCRhiUncachedPathDrawArgs &other)
extern "C" Q_DECL_EXPORT
QCRhiUncachedPathDrawArgs *ritual_ZN25QCRhiUncachedPathDrawArgsC1ERKS_(
    const QCRhiUncachedPathDrawArgs *other) {
  return new QCRhiUncachedPathDrawArgs(*other);
}

//  reads the data member const QCPaths & QCRhiUncachedPathDrawArgs::paths
extern "C" Q_DECL_EXPORT
const QCPaths *ritual_get_25QCRhiUncachedPathDrawArgs5paths(
    QCRhiUncachedPathDrawArgs *self) {
  return &(self->paths);
}

//  reads the data member int QCRhiUncachedPathDrawArgs::pathsCount
extern "C" Q_DECL_EXPORT
int ritual_get_25QCRhiUncachedPathDrawArgs10pathsCount(
    QCRhiUncachedPathDrawArgs *self) {
  return self->pathsCount;
}

//  writes the data member int QCRhiUncachedPathDrawArgs::pathsCount
extern "C" Q_DECL_EXPORT
void ritual_set_25QCRhiUncachedPathDrawArgs10pathsCount(
    QCRhiUncachedPathDrawArgs *self,
    int value) {
  self->pathsCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiUncachedPathDrawArgs, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiUncachedPathDrawArgs() {
  return new QMetaType(QMetaType::fromType<QCRhiUncachedPathDrawArgs>());
}
