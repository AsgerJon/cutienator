//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCDebugCounters::~QCDebugCounters()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCDebugCountersD1Ev(QCDebugCounters *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCDebugCounters::QCDebugCounters()
extern "C" Q_DECL_EXPORT
QCDebugCounters *ritual_ZN15QCDebugCountersC1Ev() {
  return new QCDebugCounters();
}

//  QCDebugCounters::QCDebugCounters(const QCDebugCounters &other)
extern "C" Q_DECL_EXPORT
QCDebugCounters *ritual_ZN15QCDebugCountersC1ERKS_(
    const QCDebugCounters *other) {
  return new QCDebugCounters(*other);
}

//  reads the data member int QCDebugCounters::fillDrawCallCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters17fillDrawCallCount(QCDebugCounters *self) {
  return self->fillDrawCallCount;
}

//  writes the data member int QCDebugCounters::fillDrawCallCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters17fillDrawCallCount(
    QCDebugCounters *self,
    int value) {
  self->fillDrawCallCount = value;
}

//  reads the data member int QCDebugCounters::strokeDrawCallCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters19strokeDrawCallCount(
    QCDebugCounters *self) {
  return self->strokeDrawCallCount;
}

//  writes the data member int QCDebugCounters::strokeDrawCallCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters19strokeDrawCallCount(
    QCDebugCounters *self,
    int value) {
  self->strokeDrawCallCount = value;
}

//  reads the data member int QCDebugCounters::textDrawCallCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters17textDrawCallCount(QCDebugCounters *self) {
  return self->textDrawCallCount;
}

//  writes the data member int QCDebugCounters::textDrawCallCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters17textDrawCallCount(
    QCDebugCounters *self,
    int value) {
  self->textDrawCallCount = value;
}

//  reads the data member int QCDebugCounters::fillTriangleCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters17fillTriangleCount(QCDebugCounters *self) {
  return self->fillTriangleCount;
}

//  writes the data member int QCDebugCounters::fillTriangleCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters17fillTriangleCount(
    QCDebugCounters *self,
    int value) {
  self->fillTriangleCount = value;
}

//  reads the data member int QCDebugCounters::strokeTriangleCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters19strokeTriangleCount(
    QCDebugCounters *self) {
  return self->strokeTriangleCount;
}

//  writes the data member int QCDebugCounters::strokeTriangleCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters19strokeTriangleCount(
    QCDebugCounters *self,
    int value) {
  self->strokeTriangleCount = value;
}

//  reads the data member int QCDebugCounters::textTriangleCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters17textTriangleCount(QCDebugCounters *self) {
  return self->textTriangleCount;
}

//  writes the data member int QCDebugCounters::textTriangleCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters17textTriangleCount(
    QCDebugCounters *self,
    int value) {
  self->textTriangleCount = value;
}

//  reads the data member int QCDebugCounters::drawCallCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters13drawCallCount(QCDebugCounters *self) {
  return self->drawCallCount;
}

//  writes the data member int QCDebugCounters::drawCallCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters13drawCallCount(
    QCDebugCounters *self,
    int value) {
  self->drawCallCount = value;
}

//  reads the data member int QCDebugCounters::triangleCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters13triangleCount(QCDebugCounters *self) {
  return self->triangleCount;
}

//  writes the data member int QCDebugCounters::triangleCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters13triangleCount(
    QCDebugCounters *self,
    int value) {
  self->triangleCount = value;
}

//  reads the data member qsizetype QCDebugCounters::imageMemoryUsage
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_15QCDebugCounters16imageMemoryUsage(
    QCDebugCounters *self) {
  return self->imageMemoryUsage;
}

//  writes the data member qsizetype QCDebugCounters::imageMemoryUsage
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters16imageMemoryUsage(
    QCDebugCounters *self,
    qsizetype value) {
  self->imageMemoryUsage = value;
}

//  reads the data member int QCDebugCounters::imageCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters10imageCount(QCDebugCounters *self) {
  return self->imageCount;
}

//  writes the data member int QCDebugCounters::imageCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters10imageCount(
    QCDebugCounters *self,
    int value) {
  self->imageCount = value;
}

//  reads the data member int QCDebugCounters::pathGroupCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters14pathGroupCount(QCDebugCounters *self) {
  return self->pathGroupCount;
}

//  writes the data member int QCDebugCounters::pathGroupCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters14pathGroupCount(
    QCDebugCounters *self,
    int value) {
  self->pathGroupCount = value;
}

//  reads the data member int QCDebugCounters::cachedSubpathCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters18cachedSubpathCount(QCDebugCounters *self) {
  return self->cachedSubpathCount;
}

//  writes the data member int QCDebugCounters::cachedSubpathCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters18cachedSubpathCount(
    QCDebugCounters *self,
    int value) {
  self->cachedSubpathCount = value;
}

//  reads the data member int QCDebugCounters::cachedPathVertexDataSize
extern "C" Q_DECL_EXPORT
int ritual_get_15QCDebugCounters24cachedPathVertexDataSize(
    QCDebugCounters *self) {
  return self->cachedPathVertexDataSize;
}

//  writes the data member int QCDebugCounters::cachedPathVertexDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_15QCDebugCounters24cachedPathVertexDataSize(
    QCDebugCounters *self,
    int value) {
  self->cachedPathVertexDataSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCDebugCounters, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCDebugCounters() {
  return new QMetaType(QMetaType::fromType<QCDebugCounters>());
}
