//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qdecompresshelper_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the private 'setEncoding' taking a
//  'ContentEncoding' is left out, with the code taken for it, and so are the
//  lines pulling in 'zlib.h', 'brotli/decode.h' and 'zstd.h': it makes the
//  decoders of zlib, Brotli and zstd, libraries outside Qt. The
//  'setEncoding' taking a 'QByteArray', which Qt offers, stays. Edited by
//  hand on 2026-11-30: where 'brotli/decode.h' is missing but Qt was built
//  with Brotli, Brotli's own declarations of what Qt's code calls stand in
//  for it (MIT), since the shared library is there: GitHub's runner of Linux
//  refused the file's Brotli code for the header alone. Kept as it is when
//  the generator runs again.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qdecompresshelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearrayview.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qbytedatabuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qdecompresshelper_p.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qcoreapplication.h>
#include <limits>
#include <array>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/access/qdecompresshelper.cpp, line 386, as _ZN17QDecompressHelper12readInternalEPcx
inline qsizetype QDecompressHelper::readInternal(char *data, qsizetype maxSize)
{
    Q_ASSERT(isValid());

    if (maxSize <= 0)
        return 0;

    if (!hasDataInternal())
        return 0;

    qsizetype bytesRead = -1;
    switch (contentEncoding) {
    case None:
        Q_UNREACHABLE();
        break;
    case Deflate:
    case GZip:
        bytesRead = readZLib(data, maxSize);
        break;
    case Brotli:
        bytesRead = readBrotli(data, maxSize);
        break;
    case Zstandard:
        bytesRead = readZstandard(data, maxSize);
        break;
    }
    if (bytesRead == -1)
        clear();

    totalUncompressedBytes += bytesRead;
    if (isPotentialArchiveBomb()) {
        errorStr = QCoreApplication::translate(
                "QHttp",
                "The decompressed output exceeds the limits specified by "
                "QNetworkRequest::decompressedSafetyCheckThreshold()");
        return -1;
    }

    return bytesRead;
}

//  from src/network/access/qdecompresshelper.cpp, line 440, as _ZNK17QDecompressHelper22isPotentialArchiveBombEv
inline bool QDecompressHelper::isPotentialArchiveBomb() const
{
    if (totalCompressedBytes == 0)
        return false;

    if (totalUncompressedBytes <= archiveBombCheckThreshold)
        return false;

    // Some protection against malicious or corrupted compressed files that expand far more than
    // is reasonable.
    double ratio = double(totalUncompressedBytes) / double(totalCompressedBytes);
    switch (contentEncoding) {
    case None:
        Q_UNREACHABLE();
        break;
    case Deflate:
    case GZip:
        // This value is mentioned in docs for
        // QNetworkRequest::setMinimumArchiveBombSize, keep synchronized
        if (ratio > 40) {
            return true;
        }
        break;
    case Brotli:
    case Zstandard:
        // This value is mentioned in docs for
        // QNetworkRequest::setMinimumArchiveBombSize, keep synchronized
        if (ratio > 100) {
            return true;
        }
        break;
    }
    return false;
}

//  from src/network/access/qdecompresshelper.cpp, line 493, as _ZNK17QDecompressHelper15hasDataInternalEv
inline bool QDecompressHelper::hasDataInternal() const
{
    return encodedBytesAvailable() || decoderHasData;
}

//  from src/network/access/qdecompresshelper.cpp, line 498, as _ZNK17QDecompressHelper21encodedBytesAvailableEv
inline qint64 QDecompressHelper::encodedBytesAvailable() const
{
    return compressedDataBuffer.byteAmount();
}
//  -----------------------------------------------------------------------

//  QDecompressHelper::QDecompressHelper()
extern "C" Q_DECL_EXPORT
QDecompressHelper *ritual_ZN17QDecompressHelperC1Ev() {
  return new QDecompressHelper();
}

//  QDecompressHelper::~QDecompressHelper()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDecompressHelperD1Ev(QDecompressHelper *self) {
  delete self;
}

//  bool QDecompressHelper::setEncoding(QByteArrayView contentEncoding)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QDecompressHelper11setEncodingE14QByteArrayView(
    QDecompressHelper *self,
    const QByteArrayView *contentEncoding) {
  return self->setEncoding(*contentEncoding);
}

//  bool QDecompressHelper::isCountingBytes() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QDecompressHelper15isCountingBytesEv(
    const QDecompressHelper *self) {
  return self->isCountingBytes();
}

//  void QDecompressHelper::setCountingBytesEnabled(bool shouldCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDecompressHelper23setCountingBytesEnabledEb(
    QDecompressHelper *self,
    bool shouldCount) {
  self->setCountingBytesEnabled(shouldCount);
}

//  qint64 QDecompressHelper::uncompressedSize() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK17QDecompressHelper16uncompressedSizeEv(
    const QDecompressHelper *self) {
  return self->uncompressedSize();
}

//  bool QDecompressHelper::hasData() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QDecompressHelper7hasDataEv(const QDecompressHelper *self) {
  return self->hasData();
}

//  void QDecompressHelper::feed(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDecompressHelper4feedERK10QByteArray(
    QDecompressHelper *self,
    const QByteArray *data) {
  self->feed(*data);
}

//  void QDecompressHelper::feed(const QByteDataBuffer &buffer)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDecompressHelper4feedERK15QByteDataBuffer(
    QDecompressHelper *self,
    const QByteDataBuffer *buffer) {
  self->feed(*buffer);
}

//  bool QDecompressHelper::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QDecompressHelper7isValidEv(const QDecompressHelper *self) {
  return self->isValid();
}

//  void QDecompressHelper::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDecompressHelper5clearEv(QDecompressHelper *self) {
  self->clear();
}

//  void QDecompressHelper::setDecompressedSafetyCheckThreshold(qint64
//      threshold)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDecompressHelper35setDecompressedSafetyCheckThresholdEx(
    QDecompressHelper *self,
    qint64 threshold) {
  self->setDecompressedSafetyCheckThreshold(threshold);
}

//  bool QDecompressHelper::isSupportedEncoding(QByteArrayView encoding)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QDecompressHelper19isSupportedEncodingE14QByteArrayView(
    const QByteArrayView *encoding) {
  return QDecompressHelper::isSupportedEncoding(*encoding);
}

//  QByteArrayList QDecompressHelper::acceptedEncoding()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN17QDecompressHelper16acceptedEncodingEv() {
  return new QList<QByteArray>(QDecompressHelper::acceptedEncoding());
}

//  QString QDecompressHelper::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QDecompressHelper11errorStringEv(
    const QDecompressHelper *self) {
  return new QString(self->errorString());
}

//  bool QDecompressHelper::isPotentialArchiveBomb() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QDecompressHelper22isPotentialArchiveBombEv(
    const QDecompressHelper *self) {
  return self->isPotentialArchiveBomb();
}

//  bool QDecompressHelper::hasDataInternal() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QDecompressHelper15hasDataInternalEv(
    const QDecompressHelper *self) {
  return self->hasDataInternal();
}

//  qint64 QDecompressHelper::encodedBytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK17QDecompressHelper21encodedBytesAvailableEv(
    const QDecompressHelper *self) {
  return self->encodedBytesAvailable();
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  reads the data member QByteDataBuffer
//      QDecompressHelper::compressedDataBuffer
extern "C" Q_DECL_EXPORT
QByteDataBuffer *ritual_get_17QDecompressHelper20compressedDataBuffer(
    QDecompressHelper *self) {
  return &self->compressedDataBuffer;
}

//  writes the data member QByteDataBuffer
//      QDecompressHelper::compressedDataBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper20compressedDataBuffer(
    QDecompressHelper *self,
    const QByteDataBuffer *value) {
  self->compressedDataBuffer = *value;
}

//  reads the data member QByteDataBuffer
//      QDecompressHelper::decompressedDataBuffer
extern "C" Q_DECL_EXPORT
QByteDataBuffer *ritual_get_17QDecompressHelper22decompressedDataBuffer(
    QDecompressHelper *self) {
  return &self->decompressedDataBuffer;
}

//  writes the data member QByteDataBuffer
//      QDecompressHelper::decompressedDataBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper22decompressedDataBuffer(
    QDecompressHelper *self,
    const QByteDataBuffer *value) {
  self->decompressedDataBuffer = *value;
}

//  reads the data member const qsizetype
//      QDecompressHelper::MaxDecompressedDataBufferSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QDecompressHelper29MaxDecompressedDataBufferSize(
    QDecompressHelper *self) {
  return self->MaxDecompressedDataBufferSize;
}

//  reads the data member bool QDecompressHelper::decoderHasData
extern "C" Q_DECL_EXPORT
bool ritual_get_17QDecompressHelper14decoderHasData(
    QDecompressHelper *self) {
  return self->decoderHasData;
}

//  writes the data member bool QDecompressHelper::decoderHasData
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper14decoderHasData(
    QDecompressHelper *self,
    bool value) {
  self->decoderHasData = value;
}

//  reads the data member bool QDecompressHelper::countDecompressed
extern "C" Q_DECL_EXPORT
bool ritual_get_17QDecompressHelper17countDecompressed(
    QDecompressHelper *self) {
  return self->countDecompressed;
}

//  writes the data member bool QDecompressHelper::countDecompressed
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper17countDecompressed(
    QDecompressHelper *self,
    bool value) {
  self->countDecompressed = value;
}

//  reads the data member QString QDecompressHelper::errorStr
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QDecompressHelper8errorStr(QDecompressHelper *self) {
  return new QString(self->errorStr);
}

//  writes the data member QString QDecompressHelper::errorStr
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper8errorStr(
    QDecompressHelper *self,
    const QString *value) {
  self->errorStr = *value;
}

//  reads the data member qint64 QDecompressHelper::archiveBombCheckThreshold
extern "C" Q_DECL_EXPORT
qint64 ritual_get_17QDecompressHelper25archiveBombCheckThreshold(
    QDecompressHelper *self) {
  return self->archiveBombCheckThreshold;
}

//  writes the data member qint64
//      QDecompressHelper::archiveBombCheckThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper25archiveBombCheckThreshold(
    QDecompressHelper *self,
    qint64 value) {
  self->archiveBombCheckThreshold = value;
}

//  reads the data member qint64 QDecompressHelper::totalUncompressedBytes
extern "C" Q_DECL_EXPORT
qint64 ritual_get_17QDecompressHelper22totalUncompressedBytes(
    QDecompressHelper *self) {
  return self->totalUncompressedBytes;
}

//  writes the data member qint64 QDecompressHelper::totalUncompressedBytes
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper22totalUncompressedBytes(
    QDecompressHelper *self,
    qint64 value) {
  self->totalUncompressedBytes = value;
}

//  reads the data member qint64 QDecompressHelper::totalCompressedBytes
extern "C" Q_DECL_EXPORT
qint64 ritual_get_17QDecompressHelper20totalCompressedBytes(
    QDecompressHelper *self) {
  return self->totalCompressedBytes;
}

//  writes the data member qint64 QDecompressHelper::totalCompressedBytes
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper20totalCompressedBytes(
    QDecompressHelper *self,
    qint64 value) {
  self->totalCompressedBytes = value;
}

//  reads the data member qint64 QDecompressHelper::totalBytesRead
extern "C" Q_DECL_EXPORT
qint64 ritual_get_17QDecompressHelper14totalBytesRead(
    QDecompressHelper *self) {
  return self->totalBytesRead;
}

//  writes the data member qint64 QDecompressHelper::totalBytesRead
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper14totalBytesRead(
    QDecompressHelper *self,
    qint64 value) {
  self->totalBytesRead = value;
}

//  reads the data member ContentEncoding QDecompressHelper::contentEncoding
extern "C" Q_DECL_EXPORT
QDecompressHelper::ContentEncoding ritual_get_17QDecompressHelper15contentEncoding(
    QDecompressHelper *self) {
  return self->contentEncoding;
}

//  writes the data member ContentEncoding QDecompressHelper::contentEncoding
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper15contentEncoding(
    QDecompressHelper *self,
    QDecompressHelper::ContentEncoding value) {
  self->contentEncoding = value;
}

//  reads the data member void * QDecompressHelper::decoderPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_17QDecompressHelper14decoderPointer(
    QDecompressHelper *self) {
  return self->decoderPointer;
}

//  writes the data member void * QDecompressHelper::decoderPointer
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper14decoderPointer(
    QDecompressHelper *self,
    void *value) {
  self->decoderPointer = value;
}

#if QT_CONFIG(brotli)
//  reads the data member const uint8_t *
//      QDecompressHelper::brotliUnconsumedDataPtr
extern "C" Q_DECL_EXPORT
const uint8_t *ritual_get_17QDecompressHelper23brotliUnconsumedDataPtr(
    QDecompressHelper *self) {
  return self->brotliUnconsumedDataPtr;
}
#endif  // QT_CONFIG(brotli)

#if QT_CONFIG(brotli)
//  writes the data member const uint8_t *
//      QDecompressHelper::brotliUnconsumedDataPtr
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper23brotliUnconsumedDataPtr(
    QDecompressHelper *self,
    const uint8_t *value) {
  self->brotliUnconsumedDataPtr = value;
}
#endif  // QT_CONFIG(brotli)

#if QT_CONFIG(brotli)
//  reads the data member size_t QDecompressHelper::brotliUnconsumedAmount
extern "C" Q_DECL_EXPORT
size_t ritual_get_17QDecompressHelper22brotliUnconsumedAmount(
    QDecompressHelper *self) {
  return self->brotliUnconsumedAmount;
}
#endif  // QT_CONFIG(brotli)

#if QT_CONFIG(brotli)
//  writes the data member size_t QDecompressHelper::brotliUnconsumedAmount
extern "C" Q_DECL_EXPORT
void ritual_set_17QDecompressHelper22brotliUnconsumedAmount(
    QDecompressHelper *self,
    size_t value) {
  self->brotliUnconsumedAmount = value;
}
#endif  // QT_CONFIG(brotli)

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(http)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <zlib.h>
#if QT_CONFIG(brotli)
#  if __has_include(<brotli/decode.h>)
#    include <brotli/decode.h>
#  else
//  Brotli's own declarations of what Qt's code calls, taken by hand on
//  2026-11-30 from its 'brotli/decode.h' and 'brotli/types.h' (1.2):
//  a machine may have Brotli's shared library, which the summon joins
//  as Qt's own build does, without its header (GitHub's runner of
//  Linux has 'libbrotlidec.so.1' and no 'brotli/decode.h').
//  Copyright 2013 Google Inc. All Rights Reserved. Distributed under
//  the MIT license: https://opensource.org/licenses/MIT
extern "C" {
typedef void* (*brotli_alloc_func)(void* opaque, size_t size);
typedef void (*brotli_free_func)(void* opaque, void* address);
#define BROTLI_BOOL int
#define BROTLI_TRUE 1
#define BROTLI_FALSE 0
typedef struct BrotliDecoderStateStruct BrotliDecoderState;
typedef enum {
  BROTLI_DECODER_RESULT_ERROR = 0,
  BROTLI_DECODER_RESULT_SUCCESS = 1,
  BROTLI_DECODER_RESULT_NEEDS_MORE_INPUT = 2,
  BROTLI_DECODER_RESULT_NEEDS_MORE_OUTPUT = 3
} BrotliDecoderResult;
#define BROTLI_DECODER_ERROR_CODES_LIST(BROTLI_ERROR_CODE, SEPARATOR)      \
  BROTLI_ERROR_CODE(_, NO_ERROR, 0) SEPARATOR                              \
  /* Same as BrotliDecoderResult values */                                 \
  BROTLI_ERROR_CODE(_, SUCCESS, 1) SEPARATOR                               \
  BROTLI_ERROR_CODE(_, NEEDS_MORE_INPUT, 2) SEPARATOR                      \
  BROTLI_ERROR_CODE(_, NEEDS_MORE_OUTPUT, 3) SEPARATOR                     \
                                                                           \
  /* Errors caused by invalid input */                                     \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, EXUBERANT_NIBBLE, -1) SEPARATOR        \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, RESERVED, -2) SEPARATOR                \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, EXUBERANT_META_NIBBLE, -3) SEPARATOR   \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, SIMPLE_HUFFMAN_ALPHABET, -4) SEPARATOR \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, SIMPLE_HUFFMAN_SAME, -5) SEPARATOR     \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, CL_SPACE, -6) SEPARATOR                \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, HUFFMAN_SPACE, -7) SEPARATOR           \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, CONTEXT_MAP_REPEAT, -8) SEPARATOR      \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, BLOCK_LENGTH_1, -9) SEPARATOR          \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, BLOCK_LENGTH_2, -10) SEPARATOR         \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, TRANSFORM, -11) SEPARATOR              \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, DICTIONARY, -12) SEPARATOR             \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, WINDOW_BITS, -13) SEPARATOR            \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, PADDING_1, -14) SEPARATOR              \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, PADDING_2, -15) SEPARATOR              \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, DISTANCE, -16) SEPARATOR               \
  BROTLI_ERROR_CODE(_ERROR_FORMAT_, BLOCK_SWITCH, -17) SEPARATOR           \
  BROTLI_ERROR_CODE(_ERROR_, COMPOUND_DICTIONARY, -18) SEPARATOR           \
  BROTLI_ERROR_CODE(_ERROR_, DICTIONARY_NOT_SET, -19) SEPARATOR            \
  BROTLI_ERROR_CODE(_ERROR_, INVALID_ARGUMENTS, -20) SEPARATOR             \
                                                                           \
  /* Memory allocation problems */                                         \
  BROTLI_ERROR_CODE(_ERROR_ALLOC_, CONTEXT_MODES, -21) SEPARATOR           \
  /* Literal, insert and distance trees together */                        \
  BROTLI_ERROR_CODE(_ERROR_ALLOC_, TREE_GROUPS, -22) SEPARATOR             \
  /* -23..-24 codes are reserved for distinct tree groups */               \
  BROTLI_ERROR_CODE(_ERROR_ALLOC_, CONTEXT_MAP, -25) SEPARATOR             \
  BROTLI_ERROR_CODE(_ERROR_ALLOC_, RING_BUFFER_1, -26) SEPARATOR           \
  BROTLI_ERROR_CODE(_ERROR_ALLOC_, RING_BUFFER_2, -27) SEPARATOR           \
  /* -28..-29 codes are reserved for dynamic ring-buffer allocation */     \
  BROTLI_ERROR_CODE(_ERROR_ALLOC_, BLOCK_TYPE_TREES, -30) SEPARATOR        \
                                                                           \
  /* "Impossible" states */                                                \
  BROTLI_ERROR_CODE(_ERROR_, UNREACHABLE, -31)

typedef enum {
#define BROTLI_COMMA_ ,
#define BROTLI_ERROR_CODE_ENUM_ITEM_(PREFIX, NAME, CODE) \
    BROTLI_DECODER ## PREFIX ## NAME = CODE
  BROTLI_DECODER_ERROR_CODES_LIST(BROTLI_ERROR_CODE_ENUM_ITEM_, BROTLI_COMMA_)
} BrotliDecoderErrorCode;
BrotliDecoderState* BrotliDecoderCreateInstance(
    brotli_alloc_func alloc_func, brotli_free_func free_func, void* opaque);
void BrotliDecoderDestroyInstance(BrotliDecoderState* state);
BrotliDecoderResult BrotliDecoderDecompressStream(
  BrotliDecoderState* state, size_t* available_in, const uint8_t** next_in,
  size_t* available_out, uint8_t** next_out, size_t* total_out);
BROTLI_BOOL BrotliDecoderHasMoreOutput(const BrotliDecoderState* state);
const uint8_t* BrotliDecoderTakeOutput(BrotliDecoderState* state, size_t* size);
BrotliDecoderErrorCode BrotliDecoderGetErrorCode(const BrotliDecoderState* state);
const char* BrotliDecoderErrorString(BrotliDecoderErrorCode c);
}  // extern "C"
#  endif  // __has_include(<brotli/decode.h>)
#endif
#if QT_CONFIG(zstd)
#    include <zstd.h>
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

using namespace Qt::StringLiterals;

//  from src/network/access/qdecompresshelper.cpp, line 54, as local:qdecompresshelper.cpp:toZlibPointer
namespace {
inline z_stream *toZlibPointer(void *ptr)
{
    return static_cast<z_stream_s *>(ptr);
}
}  // namespace

//  from src/network/access/qdecompresshelper.cpp, line 60, as local:qdecompresshelper.cpp:toBrotliPointer
#if QT_CONFIG(brotli)
namespace {
inline BrotliDecoderState *toBrotliPointer(void *ptr)
{
    return static_cast<BrotliDecoderState *>(ptr);
}
}  // namespace
#endif  // QT_CONFIG(brotli)

//  from src/network/access/qdecompresshelper.cpp, line 67, as local:qdecompresshelper.cpp:toZstandardPointer
#if QT_CONFIG(zstd)
namespace {
inline ZSTD_DStream *toZstandardPointer(void *ptr)
{
    return static_cast<ZSTD_DStream *>(ptr);
}
}  // namespace
#endif  // QT_CONFIG(zstd)

//  from src/network/access/qdecompresshelper.cpp, line 295, as _ZN17QDecompressHelper13countInternalEv
inline bool QDecompressHelper::countInternal()
{
    Q_ASSERT(countDecompressed);
    while (hasDataInternal()
           && decompressedDataBuffer.byteAmount() < MaxDecompressedDataBufferSize) {
        const qsizetype toRead = 256 * 1024;
        QByteArray buffer(toRead, Qt::Uninitialized);
        qsizetype bytesRead = readInternal(buffer.data(), buffer.size());
        if (bytesRead == -1)
            return false;
        buffer.truncate(bytesRead);
        decompressedDataBuffer.append(std::move(buffer));
    }
    if (!hasDataInternal())
        return true; // handled all the data so far, just return

    while (countHelper->hasData()) {
        std::array<char, 1024> temp;
        qsizetype bytesRead = countHelper->read(temp.data(), temp.size());
        if (bytesRead == -1)
            return false;
    }
    return true;
}

//  from src/network/access/qdecompresshelper.cpp, line 324, as _ZN17QDecompressHelper13countInternalERK10QByteArray
inline bool QDecompressHelper::countInternal(const QByteArray &data)
{
    if (countDecompressed) {
        if (!countHelper) {
            countHelper = std::make_unique<QDecompressHelper>();
            countHelper->setDecompressedSafetyCheckThreshold(archiveBombCheckThreshold);
            countHelper->setEncoding(contentEncoding);
        }
        countHelper->feed(data);
        return countInternal();
    }
    return true;
}

//  from src/network/access/qdecompresshelper.cpp, line 342, as _ZN17QDecompressHelper13countInternalERK15QByteDataBuffer
inline bool QDecompressHelper::countInternal(const QByteDataBuffer &buffer)
{
    if (countDecompressed) {
        if (!countHelper) {
            countHelper = std::make_unique<QDecompressHelper>();
            countHelper->setDecompressedSafetyCheckThreshold(archiveBombCheckThreshold);
            countHelper->setEncoding(contentEncoding);
        }
        countHelper->feed(buffer);
        return countInternal();
    }
    return true;
}

//  from src/network/access/qdecompresshelper.cpp, line 112, as _ZN17QDecompressHelper11setEncodingENS_15ContentEncodingE
inline bool QDecompressHelper::setEncoding(ContentEncoding ce)
{
    Q_ASSERT(contentEncoding == None);
    contentEncoding = ce;
    switch (contentEncoding) {
    case None:
        Q_UNREACHABLE();
        break;
    case Deflate:
    case GZip: {
        z_stream *inflateStream = new z_stream;
        memset(inflateStream, 0, sizeof(z_stream));
        // "windowBits can also be greater than 15 for optional gzip decoding.
        // Add 32 to windowBits to enable zlib and gzip decoding with automatic header detection"
        // http://www.zlib.net/manual.html
        if (inflateInit2(inflateStream, MAX_WBITS + 32) != Z_OK) {
            delete inflateStream;
            inflateStream = nullptr;
        }
        decoderPointer = inflateStream;
        break;
    }
    case Brotli:
#if QT_CONFIG(brotli)
        decoderPointer = BrotliDecoderCreateInstance(nullptr, nullptr, nullptr);
#else
        Q_UNREACHABLE();
#endif
        break;
    case Zstandard:
#if QT_CONFIG(zstd)
        decoderPointer = ZSTD_createDStream();
#else
        Q_UNREACHABLE();
#endif
        break;
    }
    if (!decoderPointer) {
        errorStr = QCoreApplication::translate("QHttp",
                                               "Failed to initialize the compression decoder.");
        contentEncoding = QDecompressHelper::None;
        return false;
    }
    return true;
}

//  from src/network/access/qdecompresshelper.cpp, line 570, as _ZN17QDecompressHelper8readZLibEPcx
inline qsizetype QDecompressHelper::readZLib(char *data, const qsizetype maxSize)
{
    bool triedRawDeflate = false;

    z_stream *inflateStream = toZlibPointer(decoderPointer);
    static const size_t zlibMaxSize =
            size_t(std::numeric_limits<decltype(inflateStream->avail_in)>::max());

    QByteArrayView input = compressedDataBuffer.readPointer();
    if (size_t(input.size()) > zlibMaxSize)
        input = input.sliced(zlibMaxSize);

    inflateStream->avail_in = input.size();
    inflateStream->next_in = reinterpret_cast<Bytef *>(const_cast<char *>(input.data()));

    bool bigMaxSize = (zlibMaxSize < size_t(maxSize));
    qsizetype adjustedAvailableOut = bigMaxSize ? qsizetype(zlibMaxSize) : maxSize;
    inflateStream->avail_out = adjustedAvailableOut;
    inflateStream->next_out = reinterpret_cast<Bytef *>(data);

    qsizetype bytesDecoded = 0;
    do {
        auto previous_avail_out = inflateStream->avail_out;
        int ret = inflate(inflateStream, Z_NO_FLUSH);
        // All negative return codes are errors, in the context of HTTP compression, Z_NEED_DICT is
        // also an error.
        // in the case where we get Z_DATA_ERROR this could be because we received raw deflate
        // compressed data.
        if (ret == Z_DATA_ERROR && !triedRawDeflate) { Q_UNLIKELY_BRANCH
            inflateEnd(inflateStream);
            triedRawDeflate = true;
            inflateStream->zalloc = Z_NULL;
            inflateStream->zfree = Z_NULL;
            inflateStream->opaque = Z_NULL;
            inflateStream->avail_in = 0;
            inflateStream->next_in = Z_NULL;
            int ret = inflateInit2(inflateStream, -MAX_WBITS);
            if (ret != Z_OK) {
                return -1;
            } else {
                inflateStream->avail_in = input.size();
                inflateStream->next_in =
                        reinterpret_cast<Bytef *>(const_cast<char *>(input.data()));
                continue;
            }
        } else if (ret < 0 || ret == Z_NEED_DICT) {
            return -1;
        }
        bytesDecoded += qsizetype(previous_avail_out - inflateStream->avail_out);
        if (ret == Z_STREAM_END) {

            // If there's more data after the stream then this is probably composed of multiple
            // streams.
            if (inflateStream->avail_in != 0) {
                inflateEnd(inflateStream);
                Bytef *next_in = inflateStream->next_in;
                uInt avail_in = inflateStream->avail_in;
                inflateStream->zalloc = Z_NULL;
                inflateStream->zfree = Z_NULL;
                inflateStream->opaque = Z_NULL;
                if (inflateInit2(inflateStream, MAX_WBITS + 32) != Z_OK) {
                    delete inflateStream;
                    decoderPointer = nullptr;
                    // Failed to reinitialize, so we'll just return what we have
                    compressedDataBuffer.advanceReadPointer(input.size() - avail_in);
                    return bytesDecoded;
                } else {
                    inflateStream->next_in = next_in;
                    inflateStream->avail_in = avail_in;
                    // Keep going to handle the other cases below
                }
            } else {
                // No extra data, stream is at the end. We're done.
                compressedDataBuffer.advanceReadPointer(input.size());
                return bytesDecoded;
            }
        }

        if (bigMaxSize && inflateStream->avail_out == 0) {
            // Need to adjust the next_out and avail_out parameters since we reached the end
            // of the current range
            bigMaxSize = (zlibMaxSize < size_t(maxSize - bytesDecoded));
            inflateStream->avail_out = bigMaxSize ? qsizetype(zlibMaxSize) : maxSize - bytesDecoded;
            inflateStream->next_out = reinterpret_cast<Bytef *>(data + bytesDecoded);
        }

        if (inflateStream->avail_in == 0 && inflateStream->avail_out > 0) {
            // Grab the next input!
            compressedDataBuffer.advanceReadPointer(input.size());
            input = compressedDataBuffer.readPointer();
            if (size_t(input.size()) > zlibMaxSize)
                input = input.sliced(zlibMaxSize);
            inflateStream->avail_in = input.size();
            inflateStream->next_in =
                    reinterpret_cast<Bytef *>(const_cast<char *>(input.data()));
        }
    } while (inflateStream->avail_out > 0 && inflateStream->avail_in > 0);

    compressedDataBuffer.advanceReadPointer(input.size() - inflateStream->avail_in);

    return bytesDecoded;
}

//  from src/network/access/qdecompresshelper.cpp, line 673, as _ZN17QDecompressHelper10readBrotliEPcx
inline qsizetype QDecompressHelper::readBrotli(char *data, const qsizetype maxSize)
{
#if !QT_CONFIG(brotli)
    Q_UNUSED(data);
    Q_UNUSED(maxSize);
    Q_UNREACHABLE();
#else
    qint64 bytesDecoded = 0;

    BrotliDecoderState *brotliDecoderState = toBrotliPointer(decoderPointer);

    while (decoderHasData && bytesDecoded < maxSize) {
        Q_ASSERT(brotliUnconsumedDataPtr || BrotliDecoderHasMoreOutput(brotliDecoderState));
        if (brotliUnconsumedDataPtr) {
            Q_ASSERT(brotliUnconsumedAmount);
            size_t toRead = std::min(size_t(maxSize - bytesDecoded), brotliUnconsumedAmount);
            memcpy(data + bytesDecoded, brotliUnconsumedDataPtr, toRead);
            bytesDecoded += toRead;
            brotliUnconsumedAmount -= toRead;
            brotliUnconsumedDataPtr += toRead;
            if (brotliUnconsumedAmount == 0) {
                brotliUnconsumedDataPtr = nullptr;
                decoderHasData = false;
            }
        }
        if (BrotliDecoderHasMoreOutput(brotliDecoderState) == BROTLI_TRUE) {
            brotliUnconsumedDataPtr =
                    BrotliDecoderTakeOutput(brotliDecoderState, &brotliUnconsumedAmount);
            decoderHasData = true;
        }
    }
    if (bytesDecoded == maxSize)
        return bytesDecoded;
    Q_ASSERT(bytesDecoded < maxSize);

    QByteArrayView input = compressedDataBuffer.readPointer();
    const uint8_t *encodedPtr = reinterpret_cast<const uint8_t *>(input.data());
    size_t encodedBytesRemaining = input.size();

    uint8_t *decodedPtr = reinterpret_cast<uint8_t *>(data + bytesDecoded);
    size_t unusedDecodedSize = size_t(maxSize - bytesDecoded);
    while (unusedDecodedSize > 0) {
        auto previousUnusedDecodedSize = unusedDecodedSize;
        BrotliDecoderResult result = BrotliDecoderDecompressStream(
                brotliDecoderState, &encodedBytesRemaining, &encodedPtr, &unusedDecodedSize,
                &decodedPtr, nullptr);
        bytesDecoded += previousUnusedDecodedSize - unusedDecodedSize;

        switch (result) {
        Q_UNLIKELY_BRANCH
        case BROTLI_DECODER_RESULT_ERROR:
            //: Brotli (compression algorithm) decoding error, e.g. corrupted input or memory allocation problem.
            errorStr = QCoreApplication::translate("QHttp", "Brotli error: %1")
                           .arg(QUtf8StringView{BrotliDecoderErrorString(
                               BrotliDecoderGetErrorCode(brotliDecoderState))});
            return -1;
        case BROTLI_DECODER_RESULT_SUCCESS:
            BrotliDecoderDestroyInstance(brotliDecoderState);
            decoderPointer = nullptr;
            compressedDataBuffer.clear();
            return bytesDecoded;
        case BROTLI_DECODER_RESULT_NEEDS_MORE_INPUT:
            compressedDataBuffer.advanceReadPointer(input.size());
            input = compressedDataBuffer.readPointer();
            if (!input.isEmpty()) {
                encodedPtr = reinterpret_cast<const uint8_t *>(input.constData());
                encodedBytesRemaining = input.size();
                break;
            }
            return bytesDecoded;
        case BROTLI_DECODER_RESULT_NEEDS_MORE_OUTPUT:
            // Some data is leftover inside the brotli decoder, remember for next time
            decoderHasData = BrotliDecoderHasMoreOutput(brotliDecoderState);
            Q_ASSERT(unusedDecodedSize == 0);
            break;
        }
    }
    compressedDataBuffer.advanceReadPointer(input.size() - encodedBytesRemaining);
    return bytesDecoded;
#endif
}

//  from src/network/access/qdecompresshelper.cpp, line 755, as _ZN17QDecompressHelper13readZstandardEPcx
inline qsizetype QDecompressHelper::readZstandard(char *data, const qsizetype maxSize)
{
#if !QT_CONFIG(zstd)
    Q_UNUSED(data);
    Q_UNUSED(maxSize);
    Q_UNREACHABLE();
#else
    ZSTD_DStream *zstdStream = toZstandardPointer(decoderPointer);

    QByteArrayView input = compressedDataBuffer.readPointer();
    ZSTD_inBuffer inBuf { input.data(), size_t(input.size()), 0 };

    ZSTD_outBuffer outBuf { data, size_t(maxSize), 0 };

    qsizetype bytesDecoded = 0;
    while (outBuf.pos < outBuf.size && (inBuf.pos < inBuf.size || decoderHasData)) {
        size_t retValue = ZSTD_decompressStream(zstdStream, &outBuf, &inBuf);
        if (ZSTD_isError(retValue)) { Q_UNLIKELY_BRANCH
            errorStr = QCoreApplication::translate("QHttp", "ZStandard error: %1")
                            .arg(QUtf8StringView{ZSTD_getErrorName(retValue)});
                return -1;
        }
        decoderHasData = false;
        bytesDecoded = outBuf.pos;
        // if pos == size then there may be data left over in internal buffers
        if (outBuf.pos == outBuf.size) {
            decoderHasData = true;
        } else if (inBuf.pos == inBuf.size) {
            compressedDataBuffer.advanceReadPointer(input.size());
            input = compressedDataBuffer.readPointer();
            inBuf = { input.constData(), size_t(input.size()), 0 };
        }
    }
    compressedDataBuffer.advanceReadPointer(inBuf.pos);
    return bytesDecoded;
#endif
}

//  -----------------------------------------------------------------------

//  bool QDecompressHelper::countInternal()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QDecompressHelper13countInternalEv(QDecompressHelper *self) {
  return self->countInternal();
}

//  bool QDecompressHelper::countInternal(const QByteArray &data)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QDecompressHelper13countInternalERK10QByteArray(
    QDecompressHelper *self,
    const QByteArray *data) {
  return self->countInternal(*data);
}

//  bool QDecompressHelper::countInternal(const QByteDataBuffer &buffer)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QDecompressHelper13countInternalERK15QByteDataBuffer(
    QDecompressHelper *self,
    const QByteDataBuffer *buffer) {
  return self->countInternal(*buffer);
}

//  bool QDecompressHelper::setEncoding(ContentEncoding ce)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QDecompressHelper11setEncodingENS_15ContentEncodingE(
    QDecompressHelper *self,
    QDecompressHelper::ContentEncoding ce) {
  return self->setEncoding(ce);
}

#endif  // QT_CONFIG(http)
