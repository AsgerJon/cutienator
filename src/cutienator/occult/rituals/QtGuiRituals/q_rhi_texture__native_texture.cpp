//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiTexture::NativeTexture::~NativeTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRhiTexture13NativeTextureD1Ev(
    QRhiTexture::NativeTexture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiTexture::NativeTexture::NativeTexture()
extern "C" Q_DECL_EXPORT
QRhiTexture::NativeTexture *ritual_ZN11QRhiTexture13NativeTextureC1Ev() {
  return new QRhiTexture::NativeTexture();
}

//  QRhiTexture::NativeTexture::NativeTexture(const
//      QRhiTexture::NativeTexture &other)
extern "C" Q_DECL_EXPORT
QRhiTexture::NativeTexture *ritual_ZN11QRhiTexture13NativeTextureC1ERKS0_(
    const QRhiTexture::NativeTexture *other) {
  return new QRhiTexture::NativeTexture(*other);
}

//  reads the data member quint64 QRhiTexture::NativeTexture::object
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QRhiTexture13NativeTexture6object(
    QRhiTexture::NativeTexture *self) {
  return self->object;
}

//  writes the data member quint64 QRhiTexture::NativeTexture::object
extern "C" Q_DECL_EXPORT
void ritual_set_11QRhiTexture13NativeTexture6object(
    QRhiTexture::NativeTexture *self,
    quint64 value) {
  self->object = value;
}

//  reads the data member int QRhiTexture::NativeTexture::layout
extern "C" Q_DECL_EXPORT
int ritual_get_11QRhiTexture13NativeTexture6layout(
    QRhiTexture::NativeTexture *self) {
  return self->layout;
}

//  writes the data member int QRhiTexture::NativeTexture::layout
extern "C" Q_DECL_EXPORT
void ritual_set_11QRhiTexture13NativeTexture6layout(
    QRhiTexture::NativeTexture *self,
    int value) {
  self->layout = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiTexture::NativeTexture, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiTexture_NativeTexture() {
  return new QMetaType(QMetaType::fromType<QRhiTexture::NativeTexture>());
}
