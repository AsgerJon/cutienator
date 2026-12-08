//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpixellayout_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpixellayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPixelLayout::~QPixelLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPixelLayoutD1Ev(QPixelLayout *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPixelLayout::QPixelLayout()
extern "C" Q_DECL_EXPORT
QPixelLayout *ritual_ZN12QPixelLayoutC1Ev() {
  return new QPixelLayout();
}

//  QPixelLayout::QPixelLayout(const QPixelLayout &other)
extern "C" Q_DECL_EXPORT
QPixelLayout *ritual_ZN12QPixelLayoutC1ERKS_(const QPixelLayout *other) {
  return new QPixelLayout(*other);
}

//  reads the data member bool QPixelLayout::hasAlphaChannel
extern "C" Q_DECL_EXPORT
bool ritual_get_12QPixelLayout15hasAlphaChannel(QPixelLayout *self) {
  return self->hasAlphaChannel;
}

//  writes the data member bool QPixelLayout::hasAlphaChannel
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout15hasAlphaChannel(
    QPixelLayout *self,
    bool value) {
  self->hasAlphaChannel = value;
}

//  reads the data member bool QPixelLayout::premultiplied
extern "C" Q_DECL_EXPORT
bool ritual_get_12QPixelLayout13premultiplied(QPixelLayout *self) {
  return self->premultiplied;
}

//  writes the data member bool QPixelLayout::premultiplied
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout13premultiplied(
    QPixelLayout *self,
    bool value) {
  self->premultiplied = value;
}

//  reads the data member BPP QPixelLayout::bpp
extern "C" Q_DECL_EXPORT
QPixelLayout::BPP ritual_get_12QPixelLayout3bpp(QPixelLayout *self) {
  return self->bpp;
}

//  writes the data member BPP QPixelLayout::bpp
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout3bpp(
    QPixelLayout *self,
    QPixelLayout::BPP value) {
  self->bpp = value;
}

//  reads the data member RbSwapFunc QPixelLayout::rbSwap
extern "C" Q_DECL_EXPORT
void *ritual_get_12QPixelLayout6rbSwap(QPixelLayout *self) {
  return reinterpret_cast<void *>(self->rbSwap);
}

//  writes the data member RbSwapFunc QPixelLayout::rbSwap
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout6rbSwap(QPixelLayout *self, void *value) {
  self->rbSwap = reinterpret_cast<RbSwapFunc>(value);
}

//  reads the data member ConvertFunc QPixelLayout::convertToARGB32PM
extern "C" Q_DECL_EXPORT
void *ritual_get_12QPixelLayout17convertToARGB32PM(QPixelLayout *self) {
  return reinterpret_cast<void *>(self->convertToARGB32PM);
}

//  writes the data member ConvertFunc QPixelLayout::convertToARGB32PM
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout17convertToARGB32PM(
    QPixelLayout *self,
    void *value) {
  self->convertToARGB32PM = reinterpret_cast<ConvertFunc>(value);
}

//  reads the data member ConvertTo64Func QPixelLayout::convertToRGBA64PM
extern "C" Q_DECL_EXPORT
void *ritual_get_12QPixelLayout17convertToRGBA64PM(QPixelLayout *self) {
  return reinterpret_cast<void *>(self->convertToRGBA64PM);
}

//  writes the data member ConvertTo64Func QPixelLayout::convertToRGBA64PM
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout17convertToRGBA64PM(
    QPixelLayout *self,
    void *value) {
  self->convertToRGBA64PM = reinterpret_cast<ConvertTo64Func>(value);
}

//  reads the data member FetchAndConvertPixelsFunc
//      QPixelLayout::fetchToARGB32PM
extern "C" Q_DECL_EXPORT
void *ritual_get_12QPixelLayout15fetchToARGB32PM(QPixelLayout *self) {
  return reinterpret_cast<void *>(self->fetchToARGB32PM);
}

//  writes the data member FetchAndConvertPixelsFunc
//      QPixelLayout::fetchToARGB32PM
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout15fetchToARGB32PM(
    QPixelLayout *self,
    void *value) {
  self->fetchToARGB32PM = reinterpret_cast<FetchAndConvertPixelsFunc>(value);
}

//  reads the data member FetchAndConvertPixelsFunc64
//      QPixelLayout::fetchToRGBA64PM
extern "C" Q_DECL_EXPORT
void *ritual_get_12QPixelLayout15fetchToRGBA64PM(QPixelLayout *self) {
  return reinterpret_cast<void *>(self->fetchToRGBA64PM);
}

//  writes the data member FetchAndConvertPixelsFunc64
//      QPixelLayout::fetchToRGBA64PM
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout15fetchToRGBA64PM(
    QPixelLayout *self,
    void *value) {
  self->fetchToRGBA64PM = reinterpret_cast<FetchAndConvertPixelsFunc64>(value);
}

//  reads the data member ConvertAndStorePixelsFunc
//      QPixelLayout::storeFromARGB32PM
extern "C" Q_DECL_EXPORT
void *ritual_get_12QPixelLayout17storeFromARGB32PM(QPixelLayout *self) {
  return reinterpret_cast<void *>(self->storeFromARGB32PM);
}

//  writes the data member ConvertAndStorePixelsFunc
//      QPixelLayout::storeFromARGB32PM
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout17storeFromARGB32PM(
    QPixelLayout *self,
    void *value) {
  self->storeFromARGB32PM = reinterpret_cast<ConvertAndStorePixelsFunc>(value);
}

//  reads the data member ConvertAndStorePixelsFunc
//      QPixelLayout::storeFromRGB32
extern "C" Q_DECL_EXPORT
void *ritual_get_12QPixelLayout14storeFromRGB32(QPixelLayout *self) {
  return reinterpret_cast<void *>(self->storeFromRGB32);
}

//  writes the data member ConvertAndStorePixelsFunc
//      QPixelLayout::storeFromRGB32
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixelLayout14storeFromRGB32(
    QPixelLayout *self,
    void *value) {
  self->storeFromRGB32 = reinterpret_cast<ConvertAndStorePixelsFunc>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPixelLayout, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPixelLayout() {
  return new QMetaType(QMetaType::fromType<QPixelLayout>());
}
