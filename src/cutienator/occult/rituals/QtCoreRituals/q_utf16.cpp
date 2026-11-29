//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qstringconverter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qstringconverter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearrayview.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>
#include <QtCore/qbytearray.h>

//  QString QUtf16::convertToUnicode(QByteArrayView a0,
//      QStringConverter::State *a1, DataEndianness a2)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6QUtf1616convertToUnicodeE14QByteArrayViewPN20QStringConverterBase5StateE14DataEndianness(
    const QByteArrayView *a0,
    QStringConverter::State *a1,
    DataEndianness a2) {
  return new QString(QUtf16::convertToUnicode(*a0, a1, a2));
}

//  QByteArray QUtf16::convertFromUnicode(QStringView a0,
//      QStringConverter::State *a1, DataEndianness a2)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN6QUtf1618convertFromUnicodeE11QStringViewPN20QStringConverterBase5StateE14DataEndianness(
    const QString *a0,
    QStringConverter::State *a1,
    DataEndianness a2) {
  return new QByteArray(
      QUtf16::convertFromUnicode(
          QStringView(*a0),
          a1,
          a2));
}

//  QUtf16::~QUtf16()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QUtf16D1Ev(QUtf16 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUtf16::QUtf16()
extern "C" Q_DECL_EXPORT
QUtf16 *ritual_ZN6QUtf16C1Ev() {
  return new QUtf16();
}

//  QUtf16::QUtf16(const QUtf16 &other)
extern "C" Q_DECL_EXPORT
QUtf16 *ritual_ZN6QUtf16C1ERKS_(const QUtf16 *other) {
  return new QUtf16(*other);
}
