//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickrendertarget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickrendertarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickRenderTargetPrivate
//      *QQuickRenderTargetPrivate::get(QQuickRenderTarget *rt)
extern "C" Q_DECL_EXPORT
QQuickRenderTargetPrivate *ritual_ZN25QQuickRenderTargetPrivate3getEP18QQuickRenderTarget(
    QQuickRenderTarget *rt) {
  return QQuickRenderTargetPrivate::get(rt);
}

//  const QQuickRenderTargetPrivate *QQuickRenderTargetPrivate::get(const
//      QQuickRenderTarget *rt)
extern "C" Q_DECL_EXPORT
const QQuickRenderTargetPrivate *ritual_ZN25QQuickRenderTargetPrivate3getEPK18QQuickRenderTarget(
    const QQuickRenderTarget *rt) {
  return QQuickRenderTargetPrivate::get(rt);
}

//  QQuickRenderTargetPrivate::QQuickRenderTargetPrivate()
extern "C" Q_DECL_EXPORT
QQuickRenderTargetPrivate *ritual_ZN25QQuickRenderTargetPrivateC1Ev() {
  return new QQuickRenderTargetPrivate();
}

//  QQuickRenderTargetPrivate::QQuickRenderTargetPrivate(const
//      QQuickRenderTargetPrivate &other)
extern "C" Q_DECL_EXPORT
QQuickRenderTargetPrivate *ritual_ZN25QQuickRenderTargetPrivateC1ERKS_(
    const QQuickRenderTargetPrivate *other) {
  return new QQuickRenderTargetPrivate(*other);
}

//  bool QQuickRenderTargetPrivate::resolve(QRhi *rhi,
//      QQuickWindowRenderTarget *dst)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QQuickRenderTargetPrivate7resolveEP4QRhiP24QQuickWindowRenderTarget(
    QQuickRenderTargetPrivate *self,
    QRhi *rhi,
    QQuickWindowRenderTarget *dst) {
  return self->resolve(rhi, dst);
}

//  QQuickRenderTargetPrivate::~QQuickRenderTargetPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickRenderTargetPrivateD1Ev(
    QQuickRenderTargetPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtCore/qsize.h>

//  reads the data member QAtomicInt QQuickRenderTargetPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_25QQuickRenderTargetPrivate3ref(
    QQuickRenderTargetPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QQuickRenderTargetPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate3ref(
    QQuickRenderTargetPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member Type QQuickRenderTargetPrivate::type
extern "C" Q_DECL_EXPORT
QQuickRenderTargetPrivate::Type ritual_get_25QQuickRenderTargetPrivate4type(
    QQuickRenderTargetPrivate *self) {
  return self->type;
}

//  writes the data member Type QQuickRenderTargetPrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate4type(
    QQuickRenderTargetPrivate *self,
    QQuickRenderTargetPrivate::Type value) {
  self->type = value;
}

//  reads the data member QSize QQuickRenderTargetPrivate::pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_25QQuickRenderTargetPrivate9pixelSize(
    QQuickRenderTargetPrivate *self) {
  return &self->pixelSize;
}

//  writes the data member QSize QQuickRenderTargetPrivate::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate9pixelSize(
    QQuickRenderTargetPrivate *self,
    const QSize *value) {
  self->pixelSize = *value;
}

//  reads the data member qreal QQuickRenderTargetPrivate::devicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QQuickRenderTargetPrivate16devicePixelRatio(
    QQuickRenderTargetPrivate *self) {
  return self->devicePixelRatio;
}

//  writes the data member qreal QQuickRenderTargetPrivate::devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate16devicePixelRatio(
    QQuickRenderTargetPrivate *self,
    qreal value) {
  self->devicePixelRatio = value;
}

//  reads the data member int QQuickRenderTargetPrivate::sampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_25QQuickRenderTargetPrivate11sampleCount(
    QQuickRenderTargetPrivate *self) {
  return self->sampleCount;
}

//  writes the data member int QQuickRenderTargetPrivate::sampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate11sampleCount(
    QQuickRenderTargetPrivate *self,
    int value) {
  self->sampleCount = value;
}

//  reads the data member QRhiTexture *
//      QQuickRenderTargetPrivate::customDepthTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_25QQuickRenderTargetPrivate18customDepthTexture(
    QQuickRenderTargetPrivate *self) {
  return self->customDepthTexture;
}

//  writes the data member QRhiTexture *
//      QQuickRenderTargetPrivate::customDepthTexture
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate18customDepthTexture(
    QQuickRenderTargetPrivate *self,
    QRhiTexture *value) {
  self->customDepthTexture = value;
}

//  reads the data member bool QQuickRenderTargetPrivate::mirrorVertically
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickRenderTargetPrivate16mirrorVertically(
    QQuickRenderTargetPrivate *self) {
  return self->mirrorVertically;
}

//  writes the data member bool QQuickRenderTargetPrivate::mirrorVertically
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate16mirrorVertically(
    QQuickRenderTargetPrivate *self,
    bool value) {
  self->mirrorVertically = value;
}

//  reads the data member bool QQuickRenderTargetPrivate::multisampleResolve
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickRenderTargetPrivate18multisampleResolve(
    QQuickRenderTargetPrivate *self) {
  return self->multisampleResolve;
}

//  writes the data member bool QQuickRenderTargetPrivate::multisampleResolve
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate18multisampleResolve(
    QQuickRenderTargetPrivate *self,
    bool value) {
  self->multisampleResolve = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickRenderTargetPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickRenderTargetPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickRenderTargetPrivate>());
}
