//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qbmphandler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_IMAGEFORMAT_BMP)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qbmphandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  BMP_INFOHDR::~BMP_INFOHDR()
extern "C" Q_DECL_EXPORT
void ritual_ZN11BMP_INFOHDRD1Ev(BMP_INFOHDR *self) {
  delete self;
}

#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_IMAGEFORMAT_BMP)

//  BMP_INFOHDR::BMP_INFOHDR()
extern "C" Q_DECL_EXPORT
BMP_INFOHDR *ritual_ZN11BMP_INFOHDRC1Ev() {
  return new BMP_INFOHDR();
}

//  BMP_INFOHDR::BMP_INFOHDR(const BMP_INFOHDR &other)
extern "C" Q_DECL_EXPORT
BMP_INFOHDR *ritual_ZN11BMP_INFOHDRC1ERKS_(const BMP_INFOHDR *other) {
  return new BMP_INFOHDR(*other);
}

//  reads the data member qint32 BMP_INFOHDR::biSize
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR6biSize(BMP_INFOHDR *self) {
  return self->biSize;
}

//  writes the data member qint32 BMP_INFOHDR::biSize
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR6biSize(BMP_INFOHDR *self, qint32 value) {
  self->biSize = value;
}

//  reads the data member qint32 BMP_INFOHDR::biWidth
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR7biWidth(BMP_INFOHDR *self) {
  return self->biWidth;
}

//  writes the data member qint32 BMP_INFOHDR::biWidth
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR7biWidth(BMP_INFOHDR *self, qint32 value) {
  self->biWidth = value;
}

//  reads the data member qint32 BMP_INFOHDR::biHeight
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR8biHeight(BMP_INFOHDR *self) {
  return self->biHeight;
}

//  writes the data member qint32 BMP_INFOHDR::biHeight
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR8biHeight(BMP_INFOHDR *self, qint32 value) {
  self->biHeight = value;
}

//  reads the data member qint16 BMP_INFOHDR::biPlanes
extern "C" Q_DECL_EXPORT
qint16 ritual_get_11BMP_INFOHDR8biPlanes(BMP_INFOHDR *self) {
  return self->biPlanes;
}

//  writes the data member qint16 BMP_INFOHDR::biPlanes
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR8biPlanes(BMP_INFOHDR *self, qint16 value) {
  self->biPlanes = value;
}

//  reads the data member qint16 BMP_INFOHDR::biBitCount
extern "C" Q_DECL_EXPORT
qint16 ritual_get_11BMP_INFOHDR10biBitCount(BMP_INFOHDR *self) {
  return self->biBitCount;
}

//  writes the data member qint16 BMP_INFOHDR::biBitCount
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR10biBitCount(BMP_INFOHDR *self, qint16 value) {
  self->biBitCount = value;
}

//  reads the data member qint32 BMP_INFOHDR::biCompression
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR13biCompression(BMP_INFOHDR *self) {
  return self->biCompression;
}

//  writes the data member qint32 BMP_INFOHDR::biCompression
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR13biCompression(
    BMP_INFOHDR *self,
    qint32 value) {
  self->biCompression = value;
}

//  reads the data member qint32 BMP_INFOHDR::biSizeImage
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR11biSizeImage(BMP_INFOHDR *self) {
  return self->biSizeImage;
}

//  writes the data member qint32 BMP_INFOHDR::biSizeImage
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR11biSizeImage(BMP_INFOHDR *self, qint32 value) {
  self->biSizeImage = value;
}

//  reads the data member qint32 BMP_INFOHDR::biXPelsPerMeter
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR15biXPelsPerMeter(BMP_INFOHDR *self) {
  return self->biXPelsPerMeter;
}

//  writes the data member qint32 BMP_INFOHDR::biXPelsPerMeter
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR15biXPelsPerMeter(
    BMP_INFOHDR *self,
    qint32 value) {
  self->biXPelsPerMeter = value;
}

//  reads the data member qint32 BMP_INFOHDR::biYPelsPerMeter
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR15biYPelsPerMeter(BMP_INFOHDR *self) {
  return self->biYPelsPerMeter;
}

//  writes the data member qint32 BMP_INFOHDR::biYPelsPerMeter
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR15biYPelsPerMeter(
    BMP_INFOHDR *self,
    qint32 value) {
  self->biYPelsPerMeter = value;
}

//  reads the data member qint32 BMP_INFOHDR::biClrUsed
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR9biClrUsed(BMP_INFOHDR *self) {
  return self->biClrUsed;
}

//  writes the data member qint32 BMP_INFOHDR::biClrUsed
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR9biClrUsed(BMP_INFOHDR *self, qint32 value) {
  self->biClrUsed = value;
}

//  reads the data member qint32 BMP_INFOHDR::biClrImportant
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR14biClrImportant(BMP_INFOHDR *self) {
  return self->biClrImportant;
}

//  writes the data member qint32 BMP_INFOHDR::biClrImportant
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR14biClrImportant(
    BMP_INFOHDR *self,
    qint32 value) {
  self->biClrImportant = value;
}

//  reads the data member quint32 BMP_INFOHDR::biRedMask
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11BMP_INFOHDR9biRedMask(BMP_INFOHDR *self) {
  return self->biRedMask;
}

//  writes the data member quint32 BMP_INFOHDR::biRedMask
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR9biRedMask(BMP_INFOHDR *self, quint32 value) {
  self->biRedMask = value;
}

//  reads the data member quint32 BMP_INFOHDR::biGreenMask
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11BMP_INFOHDR11biGreenMask(BMP_INFOHDR *self) {
  return self->biGreenMask;
}

//  writes the data member quint32 BMP_INFOHDR::biGreenMask
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR11biGreenMask(
    BMP_INFOHDR *self,
    quint32 value) {
  self->biGreenMask = value;
}

//  reads the data member quint32 BMP_INFOHDR::biBlueMask
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11BMP_INFOHDR10biBlueMask(BMP_INFOHDR *self) {
  return self->biBlueMask;
}

//  writes the data member quint32 BMP_INFOHDR::biBlueMask
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR10biBlueMask(BMP_INFOHDR *self, quint32 value) {
  self->biBlueMask = value;
}

//  reads the data member quint32 BMP_INFOHDR::biAlphaMask
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11BMP_INFOHDR11biAlphaMask(BMP_INFOHDR *self) {
  return self->biAlphaMask;
}

//  writes the data member quint32 BMP_INFOHDR::biAlphaMask
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR11biAlphaMask(
    BMP_INFOHDR *self,
    quint32 value) {
  self->biAlphaMask = value;
}

//  reads the data member qint32 BMP_INFOHDR::biCSType
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR8biCSType(BMP_INFOHDR *self) {
  return self->biCSType;
}

//  writes the data member qint32 BMP_INFOHDR::biCSType
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR8biCSType(BMP_INFOHDR *self, qint32 value) {
  self->biCSType = value;
}

//  reads the data member qint32 BMP_INFOHDR::biGammaRed
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR10biGammaRed(BMP_INFOHDR *self) {
  return self->biGammaRed;
}

//  writes the data member qint32 BMP_INFOHDR::biGammaRed
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR10biGammaRed(BMP_INFOHDR *self, qint32 value) {
  self->biGammaRed = value;
}

//  reads the data member qint32 BMP_INFOHDR::biGammaGreen
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR12biGammaGreen(BMP_INFOHDR *self) {
  return self->biGammaGreen;
}

//  writes the data member qint32 BMP_INFOHDR::biGammaGreen
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR12biGammaGreen(
    BMP_INFOHDR *self,
    qint32 value) {
  self->biGammaGreen = value;
}

//  reads the data member qint32 BMP_INFOHDR::biGammaBlue
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR11biGammaBlue(BMP_INFOHDR *self) {
  return self->biGammaBlue;
}

//  writes the data member qint32 BMP_INFOHDR::biGammaBlue
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR11biGammaBlue(BMP_INFOHDR *self, qint32 value) {
  self->biGammaBlue = value;
}

//  reads the data member qint32 BMP_INFOHDR::biIntent
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR8biIntent(BMP_INFOHDR *self) {
  return self->biIntent;
}

//  writes the data member qint32 BMP_INFOHDR::biIntent
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR8biIntent(BMP_INFOHDR *self, qint32 value) {
  self->biIntent = value;
}

//  reads the data member qint32 BMP_INFOHDR::biProfileData
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR13biProfileData(BMP_INFOHDR *self) {
  return self->biProfileData;
}

//  writes the data member qint32 BMP_INFOHDR::biProfileData
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR13biProfileData(
    BMP_INFOHDR *self,
    qint32 value) {
  self->biProfileData = value;
}

//  reads the data member qint32 BMP_INFOHDR::biProfileSize
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR13biProfileSize(BMP_INFOHDR *self) {
  return self->biProfileSize;
}

//  writes the data member qint32 BMP_INFOHDR::biProfileSize
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR13biProfileSize(
    BMP_INFOHDR *self,
    qint32 value) {
  self->biProfileSize = value;
}

//  reads the data member qint32 BMP_INFOHDR::biReserved
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_INFOHDR10biReserved(BMP_INFOHDR *self) {
  return self->biReserved;
}

//  writes the data member qint32 BMP_INFOHDR::biReserved
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_INFOHDR10biReserved(BMP_INFOHDR *self, qint32 value) {
  self->biReserved = value;
}

#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_IMAGEFORMAT_BMP)

//  the QMetaType of BMP_INFOHDR, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_BMP_INFOHDR() {
  return new QMetaType(QMetaType::fromType<BMP_INFOHDR>());
}

#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)
