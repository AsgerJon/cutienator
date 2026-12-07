//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhinull_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhinull_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QNullRenderTargetData::QNullRenderTargetData(QRhiImplementation *a0)
extern "C" Q_DECL_EXPORT
QNullRenderTargetData *ritual_ZN21QNullRenderTargetDataC1EP18QRhiImplementation(
    QRhiImplementation *a0) {
  return new QNullRenderTargetData(a0);
}

//  QNullRenderTargetData::~QNullRenderTargetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNullRenderTargetDataD1Ev(QNullRenderTargetData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  QNullRenderTargetData::QNullRenderTargetData(const QNullRenderTargetData
//      &other)
extern "C" Q_DECL_EXPORT
QNullRenderTargetData *ritual_ZN21QNullRenderTargetDataC1ERKS_(
    const QNullRenderTargetData *other) {
  return new QNullRenderTargetData(*other);
}

//  reads the data member QNullRenderPassDescriptor *
//      QNullRenderTargetData::rp
extern "C" Q_DECL_EXPORT
QNullRenderPassDescriptor *ritual_get_21QNullRenderTargetData2rp(
    QNullRenderTargetData *self) {
  return self->rp;
}

//  writes the data member QNullRenderPassDescriptor *
//      QNullRenderTargetData::rp
extern "C" Q_DECL_EXPORT
void ritual_set_21QNullRenderTargetData2rp(
    QNullRenderTargetData *self,
    QNullRenderPassDescriptor *value) {
  self->rp = value;
}

//  reads the data member QSize QNullRenderTargetData::pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_21QNullRenderTargetData9pixelSize(
    QNullRenderTargetData *self) {
  return &self->pixelSize;
}

//  writes the data member QSize QNullRenderTargetData::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_21QNullRenderTargetData9pixelSize(
    QNullRenderTargetData *self,
    const QSize *value) {
  self->pixelSize = *value;
}

//  reads the data member float QNullRenderTargetData::dpr
extern "C" Q_DECL_EXPORT
float ritual_get_21QNullRenderTargetData3dpr(QNullRenderTargetData *self) {
  return self->dpr;
}

//  writes the data member float QNullRenderTargetData::dpr
extern "C" Q_DECL_EXPORT
void ritual_set_21QNullRenderTargetData3dpr(
    QNullRenderTargetData *self,
    float value) {
  self->dpr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNullRenderTargetData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNullRenderTargetData() {
  return new QMetaType(QMetaType::fromType<QNullRenderTargetData>());
}
