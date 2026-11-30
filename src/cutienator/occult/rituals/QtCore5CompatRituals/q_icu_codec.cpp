//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qicucodec_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: 'availableCodecs' and 'aliases' are
//  left out, with the code taken for them, and so is the line pulling
//  in ICU's 'unicode/ucnv.h': they call ICU's 'ucnv_*', a library
//  outside Qt, whose names carry ICU's version, as
//  'ucnv_countAvailable_78'. Kept as it is when the generator runs
//  again.
#include <QtCore5Compat/qcore5global.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(icu) && QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/6.12.0/QtCore5Compat/private/qicucodec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qicucodec_p.h>
#include <QtCore5Compat/private/qtextcodec_p.h>
#include <QtCore5Compat/private/qutfcodec_p.h>
#include <QtCore5Compat/private/qlatincodec_p.h>
#include <QtCore5Compat/private/qsimplecodec_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qloggingcategory.h>
#if QT_CONFIG(codecs)
#include <QtCore5Compat/private/qtsciicodec_p.h>
#include <QtCore5Compat/private/qisciicodec_p.h>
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

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 712, as _ZNK9QIcuCodec4nameEv
inline QByteArray QIcuCodec::name() const
{
    return m_name;
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 538, as _ZN9QIcuCodecD1Ev
inline QIcuCodec::~QIcuCodec()
{
}
//  -----------------------------------------------------------------------

//  QByteArray QIcuCodec::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK9QIcuCodec4nameEv(const QIcuCodec *self) {
  return new QByteArray(self->name());
}

//  QIcuCodec::~QIcuCodec()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIcuCodecD1Ev(QIcuCodec *self) {
  delete self;
}

//  QByteArray QIcuCodec::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZNK9QIcuCodec4nameEv(const QIcuCodec *self) {
  return new QByteArray(self->QIcuCodec::name());
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(icu) && QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(icu) && QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)

//  reads the data member const char * QIcuCodec::m_name
extern "C" Q_DECL_EXPORT
const char *ritual_get_9QIcuCodec6m_name(QIcuCodec *self) {
  return self->m_name;
}

//  writes the data member const char * QIcuCodec::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_9QIcuCodec6m_name(QIcuCodec *self, const char *value) {
  self->m_name = value;
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(icu) && QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(icu) && QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "unicode/ucnv.h"
#if QT_CONFIG(codecs)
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

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 25, as local:qicucodec.cpp:TextCodecListConstIt
typedef QList<QTextCodec*>::ConstIterator TextCodecListConstIt;

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 26, as local:qicucodec.cpp:ByteArrayListConstIt
typedef QList<QByteArray>::ConstIterator ByteArrayListConstIt;

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 35, as local:qicucodec.cpp:qIcuCodecStateFree
static void qIcuCodecStateFree(QTextCodec::ConverterState *state) noexcept
{
    ucnv_close(static_cast<UConverter *>(state->d[0]));
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 331, as local:qicucodec.cpp:loadQtCodec
static QTextCodec *loadQtCodec(const char *name)
{
    if (!strcmp(name, "UTF-8"))
        return new QUtf8Codec;
    if (!strcmp(name, "UTF-16"))
        return new QUtf16Codec;
    if (!strcmp(name, "ISO-8859-1"))
        return new QLatin1Codec;
    if (!strcmp(name, "UTF-16BE"))
        return new QUtf16BECodec;
    if (!strcmp(name, "UTF-16LE"))
        return new QUtf16LECodec;
    if (!strcmp(name, "UTF-32"))
        return new QUtf32Codec;
    if (!strcmp(name, "UTF-32BE"))
        return new QUtf32BECodec;
    if (!strcmp(name, "UTF-32LE"))
        return new QUtf32LECodec;
    if (!strcmp(name, "ISO-8859-16") || !strcmp(name, "latin10") || !strcmp(name, "iso-ir-226"))
        return new QSimpleTextCodec(13 /* == 8859-16*/);
#if QT_CONFIG(codecs)
    if (!strcmp(name, "TSCII"))
        return new QTsciiCodec;
    if (!qstrnicmp(name, "iscii", 5))
        return QIsciiCodec::create(name);
#endif

    return nullptr;
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 552, as local:qicucodec.cpp:customFromUnicodeSubstitutionCallback
static void customFromUnicodeSubstitutionCallback(const void *context,
                                                  UConverterFromUnicodeArgs *fromUArgs,
                                                  const UChar *codeUnits,
                                                  int32_t length,
                                                  UChar32 codePoint,
                                                  UConverterCallbackReason reason,
                                                  UErrorCode *err)
{
    auto *state = reinterpret_cast<QTextCodec::ConverterState *>(const_cast<void *>(context));
    if (state)
        state->invalidChars++;
    // Call the default callback that replaces all illegal or unrecognized
    // sequences with the substitute string
    UCNV_FROM_U_CALLBACK_SUBSTITUTE(nullptr, fromUArgs, codeUnits, length, codePoint, reason, err);
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 362, as _ZN9QIcuCodec15availableCodecsEv
inline QList<QByteArray> QIcuCodec::availableCodecs()
{
    QList<QByteArray> codecs;
    int n = ucnv_countAvailable();
    for (int i = 0; i < n; ++i) {
        const char *name = ucnv_getAvailableName(i);

        UErrorCode error = U_ZERO_ERROR;
        const char *standardName = ucnv_getStandardName(name, "MIME", &error);
        if (U_FAILURE(error) || !standardName) {
            error = U_ZERO_ERROR;
            standardName = ucnv_getStandardName(name, "IANA", &error);
        }
        if (U_FAILURE(error))
            continue;

        error = U_ZERO_ERROR;
        int ac = ucnv_countAliases(standardName, &error);
        if (U_FAILURE(error))
            continue;
        for (int j = 0; j < ac; ++j) {
            error = U_ZERO_ERROR;
            const char *alias = ucnv_getAlias(standardName, j, &error);
            if (!U_SUCCESS(error))
                continue;
            codecs += alias;
        }
    }

    // handled by Qt and not in ICU:
    codecs += "TSCII";

    return codecs;
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 568, as _ZNK9QIcuCodec12getConverterEPN20QStringConverterBase5StateE
inline UConverter *QIcuCodec::getConverter(QTextCodec::ConverterState *state) const
{
    UConverter *conv = nullptr;
    if (state) {
        if (!state->d[0]) {
            // first time
            state->clearFn = qIcuCodecStateFree;
            UErrorCode error = U_ZERO_ERROR;
            state->d[0] = ucnv_open(m_name, &error);
            ucnv_setSubstChars(static_cast<UConverter *>(state->d[0]),
                               state->flags & QTextCodec::ConvertInvalidToNull ? "\0" : "?", 1, &error);
            if (U_FAILURE(error)) {
                qDebug("getConverter(state) ucnv_open failed %s %s", m_name, u_errorName(error));
            } else {
                error = U_ZERO_ERROR;
                ucnv_setFromUCallBack(static_cast<UConverter *>(state->d[0]),
                                      customFromUnicodeSubstitutionCallback, state, nullptr,
                                      nullptr, &error);
                if (U_FAILURE(error)) {
                    qDebug("getConverter(state) failed to install custom callback. "
                           "canEncode() may report incorrect results.");
                }
            }
        }
        conv = static_cast<UConverter *>(state->d[0]);
    }
    if (!conv) {
        // stateless conversion
        UErrorCode error = U_ZERO_ERROR;
        conv = ucnv_open(m_name, &error);
        ucnv_setSubstChars(conv, "?", 1, &error);
        if (U_FAILURE(error))
            qDebug("getConverter(no state) ucnv_open failed %s %s", m_name, u_errorName(error));
    }
    return conv;
}

//  -----------------------------------------------------------------------

//  QList<QByteArray> QIcuCodec::availableCodecs()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN9QIcuCodec15availableCodecsEv() {
  return new QList<QByteArray>(QIcuCodec::availableCodecs());
}

//  QList<QByteArray> QIcuCodec::aliases() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK9QIcuCodec7aliasesEv(const QIcuCodec *self) {
  return new QList<QByteArray>(self->aliases());
}

//  int QIcuCodec::mibEnum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QIcuCodec7mibEnumEv(const QIcuCodec *self) {
  return self->mibEnum();
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(icu) && QT_CONFIG(textcodec)

//  Added by hand on 2026-11-30: the constructor, and what its table of
//  virtual functions names that this file did not have, taken from
//  qicucodec.cpp now that the summon joins the target file to ICU as
//  Qt's library is (System.readOutsideLibraries). Qt's library keeps
//  QIcuCodec to itself, so its table of virtual functions is written
//  here, from these copies made 'inline'.

#if QT_CONFIG(icu) && QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <limits>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it. Taken by hand.

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 23, as local:qicucodec.cpp:lcIcu
Q_STATIC_LOGGING_CATEGORY(lcIcu, "qt.core5compat.qtextcodec.icu");

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 28, as local:qicucodec.cpp:warnOnLongInput
Q_DECL_COLD_FUNCTION
static void warnOnLongInput()
{
    qWarning(lcIcu, "Unable to allocate an output buffer of a proper size - the input"
                    " is too long. Pass the input data in smaller chunks instead.");
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 40, as _Z19qTextCodecNameMatchPKcS0_
inline bool qTextCodecNameMatch(const char *n, const char *h)
{
    return ucnv_compareNames(n, h) == 0;
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 100, as local:qicucodec.cpp:mibToName
struct MibToName {
    short mib;
    short index;
};

static const MibToName mibToName[] = {
    { 3, 0 },
    { 4, 9 },
    { 5, 20 },
    { 6, 31 },
    { 7, 42 },
    { 8, 53 },
    { 9, 64 },
    { 10, 75 },
    { 11, 86 },
    { 12, 97 },
    { 13, 108 },
    { 16, 120 },
    { 17, 134 },
    { 18, 144 },
    { 30, 151 },
    { 36, 160 },
    { 37, 167 },
    { 38, 179 },
    { 39, 186 },
    { 40, 198 },
    { 57, 212 },
    { 81, 223 },
    { 82, 234 },
    { 84, 245 },
    { 85, 256 },
    { 104, 267 },
    { 105, 279 },
    { 106, 295 },
    { 109, 301 },
    { 110, 313 },
    { 111, 325 },
    { 113, 337 },
    { 114, 341 },
    { 1000, 349 },
    { 1001, 356 },
    { 1011, 363 },
    { 1012, 368 },
    { 1013, 374 },
    { 1014, 383 },
    { 1015, 392 },
    { 1016, 399 },
    { 1017, 406 },
    { 1018, 413 },
    { 1019, 422 },
    { 1020, 431 },
    { 2004, 438 },
    { 2005, 448 },
    { 2009, 472 },
    { 2013, 479 },
    { 2016, 486 },
    { 2024, 495 },
    { 2025, 505 },
    { 2026, 512 },
    { 2027, 517 },
    { 2028, 527 },
    { 2030, 534 },
    { 2033, 541 },
    { 2034, 548 },
    { 2035, 555 },
    { 2037, 562 },
    { 2038, 569 },
    { 2039, 576 },
    { 2040, 583 },
    { 2041, 590 },
    { 2043, 597 },
    { 2011, 604 },
    { 2044, 611 },
    { 2045, 618 },
    { 2010, 624 },
    { 2046, 631 },
    { 2047, 638 },
    { 2048, 645 },
    { 2049, 652 },
    { 2050, 659 },
    { 2051, 666 },
    { 2052, 673 },
    { 2053, 680 },
    { 2054, 687 },
    { 2055, 694 },
    { 2056, 701 },
    { 2062, 708 },
    { 2063, 715 },
    { 2084, 723 },
    { 2085, 730 },
    { 2086, 741 },
    { 2087, 748 },
    { 2088, 755 },
    { 2089, 762 },
    { 2091, 771 },
    { 2092, 780 },
    { 2093, 789 },
    { 2094, 798 },
    { 2095, 807 },
    { 2096, 816 },
    { 2097, 825 },
    { 2098, 834 },
    { 2099, 843 },
    { 2100, 852 },
    { 2101, 861 },
    { 2102, 872 },
    { 2250, 880 },
    { 2251, 893 },
    { 2252, 906 },
    { 2253, 919 },
    { 2254, 932 },
    { 2255, 945 },
    { 2256, 958 },
    { 2257, 971 },
    { 2258, 984 },
    { 2259, 997 },
};
int mibToNameSize = sizeof(mibToName)/sizeof(MibToName);

static const char mibToNameTable[] =
    "US-ASCII\0"
    "ISO-8859-1\0"
    "ISO-8859-2\0"
    "ISO-8859-3\0"
    "ISO-8859-4\0"
    "ISO-8859-5\0"
    "ISO-8859-6\0"
    "ISO-8859-7\0"
    "ISO-8859-8\0"
    "ISO-8859-9\0"
    "ISO-8859-10\0"
    "ISO-2022-JP-1\0"
    "Shift_JIS\0"
    "EUC-JP\0"
    "US-ASCII\0"
    "EUC-KR\0"
    "ISO-2022-KR\0"
    "EUC-KR\0"
    "ISO-2022-JP\0"
    "ISO-2022-JP-2\0"
    "GB_2312-80\0"
    "ISO-8859-6\0"
    "ISO-8859-6\0"
    "ISO-8859-8\0"
    "ISO-8859-8\0"
    "ISO-2022-CN\0"
    "ISO-2022-CN-EXT\0"
    "UTF-8\0"
    "ISO-8859-13\0"
    "ISO-8859-14\0"
    "ISO-8859-15\0"
    "GBK\0"
    "GB18030\0"
    "UTF-16\0"
    "UTF-32\0"
    "SCSU\0"
    "UTF-7\0"
    "UTF-16BE\0"
    "UTF-16LE\0"
    "UTF-16\0"
    "CESU-8\0"
    "UTF-32\0"
    "UTF-32BE\0"
    "UTF-32LE\0"
    "BOCU-1\0"
    "hp-roman8\0"
    "Adobe-Standard-Encoding\0"
    "IBM850\0"
    "IBM862\0"
    "IBM-Thai\0"
    "Shift_JIS\0"
    "GB2312\0"
    "Big5\0"
    "macintosh\0"
    "IBM037\0"
    "IBM273\0"
    "IBM277\0"
    "IBM278\0"
    "IBM280\0"
    "IBM284\0"
    "IBM285\0"
    "IBM290\0"
    "IBM297\0"
    "IBM420\0"
    "IBM424\0"
    "IBM437\0"
    "IBM500\0"
    "cp851\0"
    "IBM852\0"
    "IBM855\0"
    "IBM857\0"
    "IBM860\0"
    "IBM861\0"
    "IBM863\0"
    "IBM864\0"
    "IBM865\0"
    "IBM868\0"
    "IBM869\0"
    "IBM870\0"
    "IBM871\0"
    "IBM918\0"
    "IBM1026\0"
    "KOI8-R\0"
    "HZ-GB-2312\0"
    "IBM866\0"
    "IBM775\0"
    "KOI8-U\0"
    "IBM00858\0"
    "IBM01140\0"
    "IBM01141\0"
    "IBM01142\0"
    "IBM01143\0"
    "IBM01144\0"
    "IBM01145\0"
    "IBM01146\0"
    "IBM01147\0"
    "IBM01148\0"
    "IBM01149\0"
    "Big5-HKSCS\0"
    "IBM1047\0"
    "windows-1250\0"
    "windows-1251\0"
    "windows-1252\0"
    "windows-1253\0"
    "windows-1254\0"
    "windows-1255\0"
    "windows-1256\0"
    "windows-1257\0"
    "windows-1258\0"
    "TIS-620\0";

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 533, as _ZN9QIcuCodecC1EPKc
inline QIcuCodec::QIcuCodec(const char *name)
    : m_name(name)
{
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 605, as _ZNK9QIcuCodec16convertToUnicodeEPKciPN20QStringConverterBase5StateE
inline QString QIcuCodec::convertToUnicode(const char *chars, int length, QTextCodec::ConverterState *state) const
{
    UConverter *conv = getConverter(state);

    // ICU requires the input and output buffers to stay within INT_MAX bytes.
    constexpr int MaxStringSize = (std::numeric_limits<int>::max)() / sizeof(QChar);

    QString string;
    if (length > MaxStringSize - 2) {
        warnOnLongInput();
        return string;
    }

    string.resize(length + 2);

    const char *end = chars + length;
    int convertedChars = 0;
    while (1) {
        UChar *uc = (UChar *)string.data();
        UChar *ucEnd = uc + string.size();
        uc += convertedChars;
        UErrorCode error = U_ZERO_ERROR;
        ucnv_toUnicode(conv,
                       &uc, ucEnd,
                       &chars, end,
                       nullptr, false, &error);
        if (!U_SUCCESS(error) && error != U_BUFFER_OVERFLOW_ERROR) {
            qDebug("convertToUnicode failed: %s", u_errorName(error));
            break;
        }
        // flag the state if we have incomplete input
        if (error == U_TRUNCATED_CHAR_FOUND)
            state->remainingChars = 1;

        convertedChars = uc - (UChar *)string.data();
        if (chars >= end)
            break;
        // Increase the size, but keep in mind that ICU is limited by INT_MAX bytes
        if (string.size() <= MaxStringSize / 2)
            string.resize(string.size() * 2);
        else
            break;
    }
    string.resize(convertedChars);

    if (!state)
        ucnv_close(conv);
    return string;
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 656, as _ZNK9QIcuCodec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE
inline QByteArray QIcuCodec::convertFromUnicode(const QChar *unicode, int length, QTextCodec::ConverterState *state) const
{
    UConverter *conv = getConverter(state);

    QByteArray string;

    // That was UCNV_GET_MAX_BYTES_FOR_STRING, but we want to do the calculation in
    // int64, so that the result does not overflow
    qint64 requiredLength = (qint64{length} + 10) * qint64{ucnv_getMaxCharSize(conv)};

    // ICU requires the input and output buffers to stay within INT_MAX bytes.
    constexpr int MaxBufferSize = (std::numeric_limits<int>::max)();
    if (requiredLength > MaxBufferSize) {
        warnOnLongInput();
        return string;
    }

    string.resize(static_cast<QByteArray::size_type>(requiredLength));

    const UChar *uc = (const UChar *)unicode;
    const UChar *end = uc + length;
    int convertedChars = 0;
    while (1) {
        char *ch = (char *)string.data();
        char *chEnd = ch + string.size();
        ch += convertedChars;
        UErrorCode error = U_ZERO_ERROR;
        ucnv_fromUnicode(conv,
                         &ch, chEnd,
                         &uc, end,
                         nullptr, false, &error);
        if (!U_SUCCESS(error))
            qDebug("convertFromUnicode failed: %s", u_errorName(error));
        // flag the state if we have incomplete input
        if (error == U_TRUNCATED_CHAR_FOUND)
            state->remainingChars = 1;

        convertedChars = ch - string.data();
        if (uc >= end)
            break;
        // Increase the size, but keep in mind that the calculation can overflow,
        // and that ICU is limited by INT_MAX
        if (string.size() <= MaxBufferSize / 2)
            string.resize(string.size() * 2);
        else
            break;
    }
    string.resize(convertedChars);

    if (!state)
        ucnv_close(conv);

    return string;
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 718, as _ZNK9QIcuCodec7aliasesEv
inline QList<QByteArray> QIcuCodec::aliases() const
{
    UErrorCode error = U_ZERO_ERROR;

    int n = ucnv_countAliases(m_name, &error);

    QList<QByteArray> aliases;
    for (int i = 0; i < n; ++i) {
        const char *a = ucnv_getAlias(m_name, i, &error);
        // skip the canonical name
        if (!a || !qstrcmp(a, m_name))
            continue;
        aliases += a;
    }

    return aliases;
}

//  from ../qt5compat/src/core5/codecs/qicucodec.cpp, line 737, as _ZNK9QIcuCodec7mibEnumEv
inline int QIcuCodec::mibEnum() const
{
    for (int i = 0; i < mibToNameSize; ++i) {
        if (qTextCodecNameMatch(m_name, (mibToNameTable + mibToName[i].index)))
            return mibToName[i].mib;
    }

    return 0;
}

//  -----------------------------------------------------------------------

//  QIcuCodec::QIcuCodec(const char *name)
//  QIcuCodec keeps the address of its name, as Qt gives it names that
//  stay for the whole program; the name is copied for it here, and the
//  copy stays as long, as Qt's codecs do.
extern "C" Q_DECL_EXPORT
QIcuCodec *ritual_ZN9QIcuCodecC1EPKc(const char *name) {
  return new QIcuCodec(qstrdup(name));
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(icu) && QT_CONFIG(textcodec)
