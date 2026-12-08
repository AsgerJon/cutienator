//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterrhirenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCRhiCachedPathDrawArgs::~QCRhiCachedPathDrawArgs()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCRhiCachedPathDrawArgsD1Ev(QCRhiCachedPathDrawArgs *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qtransform.h>

//  QCRhiCachedPathDrawArgs::QCRhiCachedPathDrawArgs(const
//      QCRhiCachedPathDrawArgs &other)
extern "C" Q_DECL_EXPORT
QCRhiCachedPathDrawArgs *ritual_ZN23QCRhiCachedPathDrawArgsC1ERKS_(
    const QCRhiCachedPathDrawArgs *other) {
  return new QCRhiCachedPathDrawArgs(*other);
}

//  reads the data member QCanvasPath * QCRhiCachedPathDrawArgs::canvasPath
extern "C" Q_DECL_EXPORT
QCanvasPath *ritual_get_23QCRhiCachedPathDrawArgs10canvasPath(
    QCRhiCachedPathDrawArgs *self) {
  return self->canvasPath;
}

//  writes the data member QCanvasPath * QCRhiCachedPathDrawArgs::canvasPath
extern "C" Q_DECL_EXPORT
void ritual_set_23QCRhiCachedPathDrawArgs10canvasPath(
    QCRhiCachedPathDrawArgs *self,
    QCanvasPath *value) {
  self->canvasPath = value;
}

//  reads the data member int QCRhiCachedPathDrawArgs::pathGroup
extern "C" Q_DECL_EXPORT
int ritual_get_23QCRhiCachedPathDrawArgs9pathGroup(
    QCRhiCachedPathDrawArgs *self) {
  return self->pathGroup;
}

//  writes the data member int QCRhiCachedPathDrawArgs::pathGroup
extern "C" Q_DECL_EXPORT
void ritual_set_23QCRhiCachedPathDrawArgs9pathGroup(
    QCRhiCachedPathDrawArgs *self,
    int value) {
  self->pathGroup = value;
}

//  reads the data member const QTransform &
//      QCRhiCachedPathDrawArgs::pathTransform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_23QCRhiCachedPathDrawArgs13pathTransform(
    QCRhiCachedPathDrawArgs *self) {
  return new QTransform(self->pathTransform);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member std::optional<QCRhiUncachedPathDrawArgs>
//      QCRhiCachedPathDrawArgs::updateData
extern "C" Q_DECL_EXPORT
QCRhiUncachedPathDrawArgs *ritual_get_23QCRhiCachedPathDrawArgs10updateData(
    QCRhiCachedPathDrawArgs *self) {
  return [](std::optional<QCRhiUncachedPathDrawArgs> given) -> QCRhiUncachedPathDrawArgs * {
    return given ? new QCRhiUncachedPathDrawArgs(std::move(*given)) : nullptr;
  }(self->updateData);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiCachedPathDrawArgs, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiCachedPathDrawArgs() {
  return new QMetaType(QMetaType::fromType<QCRhiCachedPathDrawArgs>());
}
