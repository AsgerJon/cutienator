//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterrhirenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCRHITexture::~QCRHITexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCRHITextureD1Ev(QCRHITexture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCRHITexture::QCRHITexture()
extern "C" Q_DECL_EXPORT
QCRHITexture *ritual_ZN12QCRHITextureC1Ev() {
  return new QCRHITexture();
}

//  QCRHITexture::QCRHITexture(const QCRHITexture &other)
extern "C" Q_DECL_EXPORT
QCRHITexture *ritual_ZN12QCRHITextureC1ERKS_(const QCRHITexture *other) {
  return new QCRHITexture(*other);
}

//  reads the data member QRhiTexture * QCRHITexture::tex
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_12QCRHITexture3tex(QCRHITexture *self) {
  return self->tex;
}

//  writes the data member QRhiTexture * QCRHITexture::tex
extern "C" Q_DECL_EXPORT
void ritual_set_12QCRHITexture3tex(QCRHITexture *self, QRhiTexture *value) {
  self->tex = value;
}

//  reads the data member int QCRHITexture::id
extern "C" Q_DECL_EXPORT
int ritual_get_12QCRHITexture2id(QCRHITexture *self) {
  return self->id;
}

//  writes the data member int QCRHITexture::id
extern "C" Q_DECL_EXPORT
void ritual_set_12QCRHITexture2id(QCRHITexture *self, int value) {
  self->id = value;
}

//  reads the data member int QCRHITexture::width
extern "C" Q_DECL_EXPORT
int ritual_get_12QCRHITexture5width(QCRHITexture *self) {
  return self->width;
}

//  writes the data member int QCRHITexture::width
extern "C" Q_DECL_EXPORT
void ritual_set_12QCRHITexture5width(QCRHITexture *self, int value) {
  self->width = value;
}

//  reads the data member int QCRHITexture::height
extern "C" Q_DECL_EXPORT
int ritual_get_12QCRHITexture6height(QCRHITexture *self) {
  return self->height;
}

//  writes the data member int QCRHITexture::height
extern "C" Q_DECL_EXPORT
void ritual_set_12QCRHITexture6height(QCRHITexture *self, int value) {
  self->height = value;
}

//  reads the data member QCanvasPainter::ImageFlags QCRHITexture::flags
extern "C" Q_DECL_EXPORT
int ritual_get_12QCRHITexture5flags(QCRHITexture *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QCanvasPainter::ImageFlags QCRHITexture::flags
extern "C" Q_DECL_EXPORT
void ritual_set_12QCRHITexture5flags(QCRHITexture *self, int value) {
  self->flags = QFlags<QCanvasPainter::ImageFlag>::fromInt(value);
}

//  reads the data member bool QCRHITexture::own
extern "C" Q_DECL_EXPORT
bool ritual_get_12QCRHITexture3own(QCRHITexture *self) {
  return self->own;
}

//  writes the data member bool QCRHITexture::own
extern "C" Q_DECL_EXPORT
void ritual_set_12QCRHITexture3own(QCRHITexture *self, bool value) {
  self->own = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRHITexture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRHITexture() {
  return new QMetaType(QMetaType::fromType<QCRHITexture>());
}
