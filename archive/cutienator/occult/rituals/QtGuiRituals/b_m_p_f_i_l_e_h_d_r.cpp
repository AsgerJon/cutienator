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

//  BMP_FILEHDR::~BMP_FILEHDR()
extern "C" Q_DECL_EXPORT
void ritual_ZN11BMP_FILEHDRD1Ev(BMP_FILEHDR *self) {
  delete self;
}

#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_IMAGEFORMAT_BMP)

//  BMP_FILEHDR::BMP_FILEHDR()
extern "C" Q_DECL_EXPORT
BMP_FILEHDR *ritual_ZN11BMP_FILEHDRC1Ev() {
  return new BMP_FILEHDR();
}

//  BMP_FILEHDR::BMP_FILEHDR(const BMP_FILEHDR &other)
extern "C" Q_DECL_EXPORT
BMP_FILEHDR *ritual_ZN11BMP_FILEHDRC1ERKS_(const BMP_FILEHDR *other) {
  return new BMP_FILEHDR(*other);
}

//  reads the data member qint32 BMP_FILEHDR::bfSize
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_FILEHDR6bfSize(BMP_FILEHDR *self) {
  return self->bfSize;
}

//  writes the data member qint32 BMP_FILEHDR::bfSize
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_FILEHDR6bfSize(BMP_FILEHDR *self, qint32 value) {
  self->bfSize = value;
}

//  reads the data member qint16 BMP_FILEHDR::bfReserved1
extern "C" Q_DECL_EXPORT
qint16 ritual_get_11BMP_FILEHDR11bfReserved1(BMP_FILEHDR *self) {
  return self->bfReserved1;
}

//  writes the data member qint16 BMP_FILEHDR::bfReserved1
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_FILEHDR11bfReserved1(BMP_FILEHDR *self, qint16 value) {
  self->bfReserved1 = value;
}

//  reads the data member qint16 BMP_FILEHDR::bfReserved2
extern "C" Q_DECL_EXPORT
qint16 ritual_get_11BMP_FILEHDR11bfReserved2(BMP_FILEHDR *self) {
  return self->bfReserved2;
}

//  writes the data member qint16 BMP_FILEHDR::bfReserved2
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_FILEHDR11bfReserved2(BMP_FILEHDR *self, qint16 value) {
  self->bfReserved2 = value;
}

//  reads the data member qint32 BMP_FILEHDR::bfOffBits
extern "C" Q_DECL_EXPORT
qint32 ritual_get_11BMP_FILEHDR9bfOffBits(BMP_FILEHDR *self) {
  return self->bfOffBits;
}

//  writes the data member qint32 BMP_FILEHDR::bfOffBits
extern "C" Q_DECL_EXPORT
void ritual_set_11BMP_FILEHDR9bfOffBits(BMP_FILEHDR *self, qint32 value) {
  self->bfOffBits = value;
}

#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_IMAGEFORMAT_BMP)

//  the QMetaType of BMP_FILEHDR, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_BMP_FILEHDR() {
  return new QMetaType(QMetaType::fromType<BMP_FILEHDR>());
}

#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)
