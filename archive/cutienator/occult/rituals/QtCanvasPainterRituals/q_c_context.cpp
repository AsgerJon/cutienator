//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCContext::~QCContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QCContextD1Ev(QCContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qtransform.h>
#include <QtCore/qrect.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qlist.h>

//  QCContext::QCContext()
extern "C" Q_DECL_EXPORT
QCContext *ritual_ZN9QCContextC1Ev() {
  return new QCContext();
}

//  QCContext::QCContext(const QCContext &other)
extern "C" Q_DECL_EXPORT
QCContext *ritual_ZN9QCContextC1ERKS_(const QCContext *other) {
  return new QCContext(*other);
}

//  reads the data member QCPath * QCContext::currentPath
extern "C" Q_DECL_EXPORT
QCPath *ritual_get_9QCContext11currentPath(QCContext *self) {
  return self->currentPath;
}

//  writes the data member QCPath * QCContext::currentPath
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext11currentPath(QCContext *self, QCPath *value) {
  self->currentPath = value;
}

//  reads the data member QTransform QCContext::preparedPathTransform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_9QCContext21preparedPathTransform(QCContext *self) {
  return &self->preparedPathTransform;
}

//  writes the data member QTransform QCContext::preparedPathTransform
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext21preparedPathTransform(
    QCContext *self,
    const QTransform *value) {
  self->preparedPathTransform = *value;
}

//  reads the data member QList<QCState> QCContext::states
extern "C" Q_DECL_EXPORT
QList<QCState> *ritual_get_9QCContext6states(QCContext *self) {
  return &self->states;
}

//  writes the data member QList<QCState> QCContext::states
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext6states(
    QCContext *self,
    const QList<QCState> *value) {
  self->states = *value;
}

//  reads the data member QRectF QCContext::view
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_9QCContext4view(QCContext *self) {
  return &self->view;
}

//  writes the data member QRectF QCContext::view
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext4view(QCContext *self, const QRectF *value) {
  self->view = *value;
}

//  reads the data member QRectF QCContext::bounds
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_9QCContext6bounds(QCContext *self) {
  return &self->bounds;
}

//  writes the data member QRectF QCContext::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext6bounds(QCContext *self, const QRectF *value) {
  self->bounds = *value;
}

//  reads the data member QMatrix4x4 QCContext::customMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_9QCContext12customMatrix(QCContext *self) {
  return &self->customMatrix;
}

//  writes the data member QMatrix4x4 QCContext::customMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext12customMatrix(
    QCContext *self,
    const QMatrix4x4 *value) {
  self->customMatrix = *value;
}

//  reads the data member QCDebugCounters QCContext::debugCounters
extern "C" Q_DECL_EXPORT
QCDebugCounters *ritual_get_9QCContext13debugCounters(QCContext *self) {
  return &self->debugCounters;
}

//  writes the data member QCDebugCounters QCContext::debugCounters
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext13debugCounters(
    QCContext *self,
    const QCDebugCounters *value) {
  self->debugCounters = *value;
}

//  reads the data member float QCContext::dpr
extern "C" Q_DECL_EXPORT
float ritual_get_9QCContext3dpr(QCContext *self) {
  return self->dpr;
}

//  writes the data member float QCContext::dpr
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext3dpr(QCContext *self, float value) {
  self->dpr = value;
}

//  reads the data member float QCContext::divsTol
extern "C" Q_DECL_EXPORT
float ritual_get_9QCContext7divsTol(QCContext *self) {
  return self->divsTol;
}

//  writes the data member float QCContext::divsTol
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext7divsTol(QCContext *self, float value) {
  self->divsTol = value;
}

//  reads the data member float QCContext::tessTol
extern "C" Q_DECL_EXPORT
float ritual_get_9QCContext7tessTol(QCContext *self) {
  return self->tessTol;
}

//  writes the data member float QCContext::tessTol
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext7tessTol(QCContext *self, float value) {
  self->tessTol = value;
}

//  reads the data member float QCContext::distTol
extern "C" Q_DECL_EXPORT
float ritual_get_9QCContext7distTol(QCContext *self) {
  return self->distTol;
}

//  writes the data member float QCContext::distTol
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext7distTol(QCContext *self, float value) {
  self->distTol = value;
}

//  reads the data member float QCContext::devicePxRatio
extern "C" Q_DECL_EXPORT
float ritual_get_9QCContext13devicePxRatio(QCContext *self) {
  return self->devicePxRatio;
}

//  writes the data member float QCContext::devicePxRatio
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext13devicePxRatio(QCContext *self, float value) {
  self->devicePxRatio = value;
}

//  reads the data member float QCContext::prevX
extern "C" Q_DECL_EXPORT
float ritual_get_9QCContext5prevX(QCContext *self) {
  return self->prevX;
}

//  writes the data member float QCContext::prevX
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext5prevX(QCContext *self, float value) {
  self->prevX = value;
}

//  reads the data member float QCContext::prevY
extern "C" Q_DECL_EXPORT
float ritual_get_9QCContext5prevY(QCContext *self) {
  return self->prevY;
}

//  writes the data member float QCContext::prevY
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext5prevY(QCContext *self, float value) {
  self->prevY = value;
}

//  reads the data member int QCContext::commandsCount
extern "C" Q_DECL_EXPORT
int ritual_get_9QCContext13commandsCount(QCContext *self) {
  return self->commandsCount;
}

//  writes the data member int QCContext::commandsCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext13commandsCount(QCContext *self, int value) {
  self->commandsCount = value;
}

//  reads the data member int QCContext::commandsDataCount
extern "C" Q_DECL_EXPORT
int ritual_get_9QCContext17commandsDataCount(QCContext *self) {
  return self->commandsDataCount;
}

//  writes the data member int QCContext::commandsDataCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext17commandsDataCount(QCContext *self, int value) {
  self->commandsDataCount = value;
}

//  reads the data member int QCContext::verticesCount
extern "C" Q_DECL_EXPORT
int ritual_get_9QCContext13verticesCount(QCContext *self) {
  return self->verticesCount;
}

//  writes the data member int QCContext::verticesCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext13verticesCount(QCContext *self, int value) {
  self->verticesCount = value;
}

//  reads the data member int QCContext::pointsCount
extern "C" Q_DECL_EXPORT
int ritual_get_9QCContext11pointsCount(QCContext *self) {
  return self->pointsCount;
}

//  writes the data member int QCContext::pointsCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext11pointsCount(QCContext *self, int value) {
  self->pointsCount = value;
}

//  reads the data member int QCContext::pathsCount
extern "C" Q_DECL_EXPORT
int ritual_get_9QCContext10pathsCount(QCContext *self) {
  return self->pathsCount;
}

//  writes the data member int QCContext::pathsCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext10pathsCount(QCContext *self, int value) {
  self->pathsCount = value;
}

//  reads the data member int QCContext::fontId
extern "C" Q_DECL_EXPORT
int ritual_get_9QCContext6fontId(QCContext *self) {
  return self->fontId;
}

//  writes the data member int QCContext::fontId
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext6fontId(QCContext *self, int value) {
  self->fontId = value;
}

//  reads the data member int QCContext::colorFontId
extern "C" Q_DECL_EXPORT
int ritual_get_9QCContext11colorFontId(QCContext *self) {
  return self->colorFontId;
}

//  writes the data member int QCContext::colorFontId
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext11colorFontId(QCContext *self, int value) {
  self->colorFontId = value;
}

//  reads the data member float QCContext::fontAlphaMin
extern "C" Q_DECL_EXPORT
float ritual_get_9QCContext12fontAlphaMin(QCContext *self) {
  return self->fontAlphaMin;
}

//  writes the data member float QCContext::fontAlphaMin
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext12fontAlphaMin(QCContext *self, float value) {
  self->fontAlphaMin = value;
}

//  reads the data member float QCContext::fontAlphaMax
extern "C" Q_DECL_EXPORT
float ritual_get_9QCContext12fontAlphaMax(QCContext *self) {
  return self->fontAlphaMax;
}

//  writes the data member float QCContext::fontAlphaMax
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext12fontAlphaMax(QCContext *self, float value) {
  self->fontAlphaMax = value;
}

//  reads the data member uint QCContext::preparedPathSerial
extern "C" Q_DECL_EXPORT
uint ritual_get_9QCContext18preparedPathSerial(QCContext *self) {
  return self->preparedPathSerial;
}

//  writes the data member uint QCContext::preparedPathSerial
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext18preparedPathSerial(QCContext *self, uint value) {
  self->preparedPathSerial = value;
}

//  reads the data member int QCContext::preparedPathIterations
extern "C" Q_DECL_EXPORT
int ritual_get_9QCContext22preparedPathIterations(QCContext *self) {
  return self->preparedPathIterations;
}

//  writes the data member int QCContext::preparedPathIterations
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext22preparedPathIterations(
    QCContext *self,
    int value) {
  self->preparedPathIterations = value;
}

//  reads the data member int QCContext::preparedPathCommandsCount
extern "C" Q_DECL_EXPORT
int ritual_get_9QCContext25preparedPathCommandsCount(QCContext *self) {
  return self->preparedPathCommandsCount;
}

//  writes the data member int QCContext::preparedPathCommandsCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext25preparedPathCommandsCount(
    QCContext *self,
    int value) {
  self->preparedPathCommandsCount = value;
}

//  reads the data member bool QCContext::customMatrixValid
extern "C" Q_DECL_EXPORT
bool ritual_get_9QCContext17customMatrixValid(QCContext *self) {
  return self->customMatrixValid;
}

//  writes the data member bool QCContext::customMatrixValid
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext17customMatrixValid(QCContext *self, bool value) {
  self->customMatrixValid = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<uint, QCCachedPath>
//      QCContext::cachedFillPaths
extern "C" Q_DECL_EXPORT
QHash<unsigned int, QCCachedPath> *ritual_get_9QCContext15cachedFillPaths(
    QCContext *self) {
  return &self->cachedFillPaths;
}

//  writes the data member QHash<uint, QCCachedPath>
//      QCContext::cachedFillPaths
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext15cachedFillPaths(
    QCContext *self,
    const QHash<unsigned int, QCCachedPath> *value) {
  self->cachedFillPaths = *value;
}

//  reads the data member QHash<uint, QCCachedPath>
//      QCContext::cachedStrokePaths
extern "C" Q_DECL_EXPORT
QHash<unsigned int, QCCachedPath> *ritual_get_9QCContext17cachedStrokePaths(
    QCContext *self) {
  return &self->cachedStrokePaths;
}

//  writes the data member QHash<uint, QCCachedPath>
//      QCContext::cachedStrokePaths
extern "C" Q_DECL_EXPORT
void ritual_set_9QCContext17cachedStrokePaths(
    QCContext *self,
    const QHash<unsigned int, QCCachedPath> *value) {
  self->cachedStrokePaths = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCContext, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCContext() {
  return new QMetaType(QMetaType::fromType<QCContext>());
}
