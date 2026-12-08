//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgdefaultrendercontext_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgdefaultrendercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGDefaultRenderContext::InitParams::~InitParams()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext10InitParamsD1Ev(
    QSGDefaultRenderContext::InitParams *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  QSGDefaultRenderContext::InitParams::InitParams()
extern "C" Q_DECL_EXPORT
QSGDefaultRenderContext::InitParams *ritual_ZN23QSGDefaultRenderContext10InitParamsC1Ev() {
  return new QSGDefaultRenderContext::InitParams();
}

//  QSGDefaultRenderContext::InitParams::InitParams(const
//      QSGDefaultRenderContext::InitParams &other)
extern "C" Q_DECL_EXPORT
QSGDefaultRenderContext::InitParams *ritual_ZN23QSGDefaultRenderContext10InitParamsC1ERKS0_(
    const QSGDefaultRenderContext::InitParams *other) {
  return new QSGDefaultRenderContext::InitParams(*other);
}

//  reads the data member int QSGDefaultRenderContext::InitParams::sType
extern "C" Q_DECL_EXPORT
int ritual_get_23QSGDefaultRenderContext10InitParams5sType(
    QSGDefaultRenderContext::InitParams *self) {
  return self->sType;
}

//  writes the data member int QSGDefaultRenderContext::InitParams::sType
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext10InitParams5sType(
    QSGDefaultRenderContext::InitParams *self,
    int value) {
  self->sType = value;
}

//  reads the data member QRhi * QSGDefaultRenderContext::InitParams::rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_23QSGDefaultRenderContext10InitParams3rhi(
    QSGDefaultRenderContext::InitParams *self) {
  return self->rhi;
}

//  writes the data member QRhi * QSGDefaultRenderContext::InitParams::rhi
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext10InitParams3rhi(
    QSGDefaultRenderContext::InitParams *self,
    QRhi *value) {
  self->rhi = value;
}

//  reads the data member int
//      QSGDefaultRenderContext::InitParams::sampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_23QSGDefaultRenderContext10InitParams11sampleCount(
    QSGDefaultRenderContext::InitParams *self) {
  return self->sampleCount;
}

//  writes the data member int
//      QSGDefaultRenderContext::InitParams::sampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext10InitParams11sampleCount(
    QSGDefaultRenderContext::InitParams *self,
    int value) {
  self->sampleCount = value;
}

//  reads the data member QSize
//      QSGDefaultRenderContext::InitParams::initialSurfacePixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_23QSGDefaultRenderContext10InitParams23initialSurfacePixelSize(
    QSGDefaultRenderContext::InitParams *self) {
  return &self->initialSurfacePixelSize;
}

//  writes the data member QSize
//      QSGDefaultRenderContext::InitParams::initialSurfacePixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext10InitParams23initialSurfacePixelSize(
    QSGDefaultRenderContext::InitParams *self,
    const QSize *value) {
  self->initialSurfacePixelSize = *value;
}

//  reads the data member QSurface *
//      QSGDefaultRenderContext::InitParams::maybeSurface
extern "C" Q_DECL_EXPORT
QSurface *ritual_get_23QSGDefaultRenderContext10InitParams12maybeSurface(
    QSGDefaultRenderContext::InitParams *self) {
  return self->maybeSurface;
}

//  writes the data member QSurface *
//      QSGDefaultRenderContext::InitParams::maybeSurface
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext10InitParams12maybeSurface(
    QSGDefaultRenderContext::InitParams *self,
    QSurface *value) {
  self->maybeSurface = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGDefaultRenderContext::InitParams, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDefaultRenderContext_InitParams() {
  return new QMetaType(QMetaType::fromType<QSGDefaultRenderContext::InitParams>());
}
