//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrenderer_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGRenderTarget::QSGRenderTarget()
extern "C" Q_DECL_EXPORT
QSGRenderTarget *ritual_ZN15QSGRenderTargetC1Ev() {
  return new QSGRenderTarget();
}

//  QSGRenderTarget::QSGRenderTarget(QRhiRenderTarget *rt,
//      QRhiRenderPassDescriptor *rpDesc, QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
QSGRenderTarget *ritual_ZN15QSGRenderTargetC1EP16QRhiRenderTargetP24QRhiRenderPassDescriptorP17QRhiCommandBuffer(
    QRhiRenderTarget *rt,
    QRhiRenderPassDescriptor *rpDesc,
    QRhiCommandBuffer *cb) {
  return new QSGRenderTarget(rt, rpDesc, cb);
}

//  QSGRenderTarget::QSGRenderTarget(QPaintDevice *paintDevice)
extern "C" Q_DECL_EXPORT
QSGRenderTarget *ritual_ZN15QSGRenderTargetC1EP12QPaintDevice(
    QPaintDevice *paintDevice) {
  return new QSGRenderTarget(paintDevice);
}

//  QSGRenderTarget::~QSGRenderTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSGRenderTargetD1Ev(QSGRenderTarget *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGRenderTarget::QSGRenderTarget(const QSGRenderTarget &other)
extern "C" Q_DECL_EXPORT
QSGRenderTarget *ritual_ZN15QSGRenderTargetC1ERKS_(
    const QSGRenderTarget *other) {
  return new QSGRenderTarget(*other);
}

//  reads the data member QRhiRenderTarget * QSGRenderTarget::rt
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_get_15QSGRenderTarget2rt(QSGRenderTarget *self) {
  return self->rt;
}

//  writes the data member QRhiRenderTarget * QSGRenderTarget::rt
extern "C" Q_DECL_EXPORT
void ritual_set_15QSGRenderTarget2rt(
    QSGRenderTarget *self,
    QRhiRenderTarget *value) {
  self->rt = value;
}

//  reads the data member QRhiRenderPassDescriptor * QSGRenderTarget::rpDesc
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_15QSGRenderTarget6rpDesc(
    QSGRenderTarget *self) {
  return self->rpDesc;
}

//  writes the data member QRhiRenderPassDescriptor * QSGRenderTarget::rpDesc
extern "C" Q_DECL_EXPORT
void ritual_set_15QSGRenderTarget6rpDesc(
    QSGRenderTarget *self,
    QRhiRenderPassDescriptor *value) {
  self->rpDesc = value;
}

//  reads the data member QRhiCommandBuffer * QSGRenderTarget::cb
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_get_15QSGRenderTarget2cb(QSGRenderTarget *self) {
  return self->cb;
}

//  writes the data member QRhiCommandBuffer * QSGRenderTarget::cb
extern "C" Q_DECL_EXPORT
void ritual_set_15QSGRenderTarget2cb(
    QSGRenderTarget *self,
    QRhiCommandBuffer *value) {
  self->cb = value;
}

//  reads the data member QPaintDevice * QSGRenderTarget::paintDevice
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_get_15QSGRenderTarget11paintDevice(
    QSGRenderTarget *self) {
  return self->paintDevice;
}

//  writes the data member QPaintDevice * QSGRenderTarget::paintDevice
extern "C" Q_DECL_EXPORT
void ritual_set_15QSGRenderTarget11paintDevice(
    QSGRenderTarget *self,
    QPaintDevice *value) {
  self->paintDevice = value;
}

//  reads the data member int QSGRenderTarget::multiViewCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QSGRenderTarget14multiViewCount(QSGRenderTarget *self) {
  return self->multiViewCount;
}

//  writes the data member int QSGRenderTarget::multiViewCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QSGRenderTarget14multiViewCount(
    QSGRenderTarget *self,
    int value) {
  self->multiViewCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGRenderTarget, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRenderTarget() {
  return new QMetaType(QMetaType::fromType<QSGRenderTarget>());
}
