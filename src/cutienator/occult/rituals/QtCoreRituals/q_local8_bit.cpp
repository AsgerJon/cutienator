//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qstringconverter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qstringconverter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearrayview.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>
#include <QtCore/qbytearray.h>

#if !defined(Q_OS_WIN) || defined(QT_BOOTSTRAPPED)
//  QString QLocal8Bit::convertToUnicode(QByteArrayView in,
//      QStringConverter::State *state)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QLocal8Bit16convertToUnicodeE14QByteArrayViewPN20QStringConverterBase5StateE(
    const QByteArrayView *in,
    QStringConverter::State *state) {
  return new QString(QLocal8Bit::convertToUnicode(*in, state));
}
#endif  // !defined(Q_OS_WIN) || defined(QT_BOOTSTRAPPED)

#if !defined(Q_OS_WIN) || defined(QT_BOOTSTRAPPED)
//  QByteArray QLocal8Bit::convertFromUnicode(QStringView in,
//      QStringConverter::State *state)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QLocal8Bit18convertFromUnicodeE11QStringViewPN20QStringConverterBase5StateE(
    const QString *in,
    QStringConverter::State *state) {
  return new QByteArray(
      QLocal8Bit::convertFromUnicode(
          QStringView(*in),
          state));
}
#endif  // !defined(Q_OS_WIN) || defined(QT_BOOTSTRAPPED)

//  QLocal8Bit::~QLocal8Bit()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QLocal8BitD1Ev(QLocal8Bit *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLocal8Bit::QLocal8Bit()
extern "C" Q_DECL_EXPORT
QLocal8Bit *ritual_ZN10QLocal8BitC1Ev() {
  return new QLocal8Bit();
}

//  QLocal8Bit::QLocal8Bit(const QLocal8Bit &other)
extern "C" Q_DECL_EXPORT
QLocal8Bit *ritual_ZN10QLocal8BitC1ERKS_(const QLocal8Bit *other) {
  return new QLocal8Bit(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocal8Bit, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocal8Bit() {
  return new QMetaType(QMetaType::fromType<QLocal8Bit>());
}
