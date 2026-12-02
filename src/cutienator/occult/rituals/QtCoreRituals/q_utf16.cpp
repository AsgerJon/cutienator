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
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringconverter.h>
#include <QtCore/private/qstringconverter_p.h>
#include <QtCore/qendian.h>
#include <QtCore/private/qsimd_p.h>
#include <QtCore/private/qstringiterator_p.h>
#include <QtCore/private/qtools_p.h>
#include <QtCore/qbytearraymatcher.h>
#include <QtCore/qcontainertools_impl.h>
#include <QtCore/qbytearraylist.h>
#if QT_CONFIG(icu)
#include <unicode/ucnv.h>
#include <unicode/ucnv_cb.h>
#include <unicode/ucnv_err.h>
#include <unicode/ustring.h>
#elif QT_CONFIG(winsdkicu)
#include <icu.h>
#include <QtCore/private/qfunctions_win_p.h>
#endif
#ifdef Q_OS_WIN
#include <QtCore/qt_windows.h>
#ifndef QT_BOOTSTRAPPED
#include <QtCore/qvarlengtharray.h>
#include <QtCore/private/wcharhelpers_win_p.h>
#include <QtCore/q20iterator.h>
#endif
#endif
#include <array>
#if __has_include(<bit>) && __cplusplus > 201703L
#include <bit>
#endif
#include <string>
#include <QtCore/q20utility.h>
#ifndef QT_BOOTSTRAPPED
#include <QtCore/q26numeric.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/text/qstringconverter.cpp, line 64, as local:qstringconverter.cpp:Endian
enum { Endian = 0, Data = 1 };

//  from src/corelib/text/qstringconverter.cpp, line 680, as local:qstringconverter.cpp:HeaderDone
enum { HeaderDone = 1 };

//  from src/corelib/text/qstringconverter.cpp, line 1181, as _ZN6QUtf1616convertToUnicodeEP5QChar14QByteArrayViewPN20QStringConverterBase5StateE14DataEndianness
#if !defined(QT_BOOTSTRAPPED)
inline QChar *QUtf16::convertToUnicode(QChar *out, QByteArrayView in, QStringConverter::State *state, DataEndianness endian)
{
    qsizetype len = in.size();
    const char *chars = in.data();

    Q_ASSERT(state);

    if (endian == DetectEndianness)
        endian = (DataEndianness)state->state_data[Endian];

    const char *end = chars + len;

    // make sure we can decode at least one char
    if (state->remainingChars + len < 2) {
        if (len) {
            Q_ASSERT(state->remainingChars == 0 && len == 1);
            state->remainingChars = 1;
            state->state_data[Data] = *chars;
        }
        return out;
    }

    bool headerdone = state && state->internalState & HeaderDone;
    if (state->flags & QStringConverter::Flag::ConvertInitialBom)
        headerdone = true;

    if (!headerdone || state->remainingChars) {
        uchar buf;
        if (state->remainingChars)
            buf = state->state_data[Data];
        else
            buf = *chars++;

        // detect BOM, set endianness
        state->internalState |= HeaderDone;
        QChar ch(buf, *chars++);
        if (endian == DetectEndianness) {
            // someone set us up the BOM
            if (ch == QChar::ByteOrderSwapped) {
                endian = BigEndianness;
            } else if (ch == QChar::ByteOrderMark) {
                endian = LittleEndianness;
            } else {
                if (QSysInfo::ByteOrder == QSysInfo::BigEndian) {
                    endian = BigEndianness;
                } else {
                    endian = LittleEndianness;
                }
            }
        }
        if (endian == BigEndianness)
            ch = QChar::fromUcs2((ch.unicode() >> 8) | ((ch.unicode() & 0xff) << 8));
        if (headerdone || ch != QChar::ByteOrderMark)
            *out++ = ch;
    } else if (endian == DetectEndianness) {
        endian = (QSysInfo::ByteOrder == QSysInfo::BigEndian) ? BigEndianness : LittleEndianness;
    }

    qsizetype nPairs = (end - chars) >> 1;
    if (endian == BigEndianness)
        qFromBigEndian<char16_t>(chars, nPairs, out);
    else
        qFromLittleEndian<char16_t>(chars, nPairs, out);
    out += nPairs;

    state->state_data[Endian] = endian;
    state->remainingChars = 0;
    if ((end - chars) & 1) {
        if (state->flags & QStringConverter::Flag::Stateless) {
            *out++ = state->flags & QStringConverter::Flag::ConvertInvalidToNull ? QChar::Null : QChar::ReplacementCharacter;
        } else {
            state->remainingChars = 1;
            state->state_data[Data] = *(end - 1);
        }
    } else {
        state->state_data[Data] = 0;
    }

    return out;
}
#endif  // !defined(QT_BOOTSTRAPPED)

//  from src/corelib/text/qstringconverter.cpp, line 1146, as _ZN6QUtf1618convertFromUnicodeEPc11QStringViewPN20QStringConverterBase5StateE14DataEndianness
#if !defined(QT_BOOTSTRAPPED)
inline char *QUtf16::convertFromUnicode(char *out, QStringView in, QStringConverter::State *state, DataEndianness endian)
{
    Q_ASSERT(state);
    bool writeBom = !(state->internalState & HeaderDone) && state->flags & QStringConverter::Flag::WriteBom;

    if (endian == DetectEndianness)
        endian = (QSysInfo::ByteOrder == QSysInfo::BigEndian) ? BigEndianness : LittleEndianness;

    if (writeBom) {
        // set them up the BOM
        QChar bom(QChar::ByteOrderMark);
        if (endian == BigEndianness)
            qToBigEndian(bom.unicode(), out);
        else
            qToLittleEndian(bom.unicode(), out);
        out += 2;
    }
    if (endian == BigEndianness)
        qToBigEndian<char16_t>(in.data(), in.size(), out);
    else
        qToLittleEndian<char16_t>(in.data(), in.size(), out);

    state->remainingChars = 0;
    state->internalState |= HeaderDone;
    return out + 2*in.size();
}
#endif  // !defined(QT_BOOTSTRAPPED)
//  -----------------------------------------------------------------------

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
