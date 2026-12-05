//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qktxhandler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qktxhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qtexturefiledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#include <optional>
#include <QtCore/QMap>
#include <QtCore/QByteArray>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qktxhandler_p.h>
#include <QtGui/private/qtexturefiledata_p.h>
#include <QtCore/QtEndian>
#include <QtCore/QSize>
#include <QtCore/QMap>
#include <QtCore/qiodevice.h>
#ifdef KTX_DEBUG
#include <QtCore/QDebug>
#include <QtCore/QMetaEnum>
#include <QOpenGLTexture>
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

//  from src/gui/util/qktxhandler.cpp, line 23, as local:qktxhandler.cpp:KTX_IDENTIFIER_LENGTH
#define KTX_IDENTIFIER_LENGTH 12

//  from src/gui/util/qktxhandler.cpp, line 24, as local:qktxhandler.cpp:ktxIdentifier
static const char ktxIdentifier[KTX_IDENTIFIER_LENGTH] = { '\xAB', 'K', 'T', 'X', ' ', '1', '1', '\xBB', '\r', '\n', '\x1A', '\n' };

//  from src/gui/util/qktxhandler.cpp, line 87, as local:qktxhandler.cpp:safeView
static QByteArrayView safeView(QByteArrayView view, quint32 start, quint32 length)
{
    quint32 end = 0;
    if (qAddOverflow(start, length, &end) || end > quint32(view.length()))
        return {};
    return view.sliced(start, length);
}

//  from src/gui/util/qktxhandler.cpp, line 97, as _ZN11QKtxHandler7canReadERK10QByteArrayS2_
inline bool QKtxHandler::canRead(const QByteArray &suffix, const QByteArray &block)
{
    Q_UNUSED(suffix);
    return block.startsWith(ktxIdentifier);
}

//  from src/gui/util/qktxhandler.cpp, line 352, as _ZNK11QKtxHandler6decodeEj
inline quint32 QKtxHandler::decode(quint32 val) const
{
    return inverseEndian ? qbswap<quint32>(val) : val;
}

//  from src/gui/util/qktxhandler.cpp, line 25, as local:qktxhandler.cpp:platformEndianIdentifier
static const quint32 platformEndianIdentifier = 0x04030201;

//  from src/gui/util/qktxhandler.cpp, line 26, as local:qktxhandler.cpp:inversePlatformEndianIdentifier
static const quint32 inversePlatformEndianIdentifier = 0x01020304;

//  from src/gui/util/qktxhandler.cpp, line 28, as local:qktxhandler.cpp:KTXHeader
struct KTXHeader {
    quint8 identifier[KTX_IDENTIFIER_LENGTH]; // Must match ktxIdentifier
    quint32 endianness; // Either platformEndianIdentifier or inversePlatformEndianIdentifier, other values not allowed.
    quint32 glType;
    quint32 glTypeSize;
    quint32 glFormat;
    quint32 glInternalFormat;
    quint32 glBaseInternalFormat;
    quint32 pixelWidth;
    quint32 pixelHeight;
    quint32 pixelDepth;
    quint32 numberOfArrayElements;
    quint32 numberOfFaces;
    quint32 numberOfMipmapLevels;
    quint32 bytesOfKeyValueData;
};

//  from src/gui/util/qktxhandler.cpp, line 45, as local:qktxhandler.cpp:qktxh_headerSize
static constexpr quint32 qktxh_headerSize = sizeof(KTXHeader);

//  from src/gui/util/qktxhandler.cpp, line 76, as local:qktxhandler.cpp:nearestMultipleOf4
static const std::optional<quint32> nearestMultipleOf4(quint32 value)
{
    constexpr quint32 rounding = 4;
    quint32 result = 0;
    if (qAddOverflow(value, rounding - 1, &result))
        return std::nullopt;
    result &= ~(rounding - 1);
    return result;
}

//  from src/gui/util/qktxhandler.cpp, line 237, as _ZN11QKtxHandler11checkHeaderERK9KTXHeader
inline bool QKtxHandler::checkHeader(const KTXHeader &header)
{
    if (header.endianness != platformEndianIdentifier && header.endianness != inversePlatformEndianIdentifier)
        return false;
    inverseEndian = (header.endianness == inversePlatformEndianIdentifier);
#ifdef KTX_DEBUG
    QMetaEnum tfme = QMetaEnum::fromType<QOpenGLTexture::TextureFormat>();
    QMetaEnum ptme = QMetaEnum::fromType<QOpenGLTexture::PixelType>();
    qDebug("Header of %s:", logName().constData());
    qDebug("  glType: 0x%x (%s)", decode(header.glType), ptme.valueToKey(decode(header.glType)));
    qDebug("  glTypeSize: %u", decode(header.glTypeSize));
    qDebug("  glFormat: 0x%x (%s)", decode(header.glFormat),
           tfme.valueToKey(decode(header.glFormat)));
    qDebug("  glInternalFormat: 0x%x (%s)", decode(header.glInternalFormat),
           tfme.valueToKey(decode(header.glInternalFormat)));
    qDebug("  glBaseInternalFormat: 0x%x (%s)", decode(header.glBaseInternalFormat),
           tfme.valueToKey(decode(header.glBaseInternalFormat)));
    qDebug("  pixelWidth: %u", decode(header.pixelWidth));
    qDebug("  pixelHeight: %u", decode(header.pixelHeight));
    qDebug("  pixelDepth: %u", decode(header.pixelDepth));
    qDebug("  numberOfArrayElements: %u", decode(header.numberOfArrayElements));
    qDebug("  numberOfFaces: %u", decode(header.numberOfFaces));
    qDebug("  numberOfMipmapLevels: %u", decode(header.numberOfMipmapLevels));
    qDebug("  bytesOfKeyValueData: %u", decode(header.bytesOfKeyValueData));
#endif
    const bool isCompressedImage = decode(header.glType) == 0 && decode(header.glFormat) == 0
            && decode(header.pixelDepth) == 0;
    const bool isCubeMap = decode(header.numberOfFaces) == 6;
    const bool is2D = decode(header.pixelDepth) == 0 && decode(header.numberOfArrayElements) == 0;

    return is2D && (isCubeMap || isCompressedImage);
}
//  -----------------------------------------------------------------------

//  A QKtxHandler that Python can take functions over in. Every QKtxHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QTextureFileData * (*CuteQKtxHandlerCall0)(const void *, int *);
class CuteQKtxHandler : public QKtxHandler {
public:
  using QKtxHandler::QKtxHandler;
  CuteQKtxHandler(const QKtxHandler & other) : QKtxHandler(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QTextureFileHandler4readEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QTextureFileData QKtxHandler::read()
  QTextureFileData read() override {
    if (taken[0]) {
      int handled = 0;
      CuteQKtxHandlerCall0 call = reinterpret_cast<CuteQKtxHandlerCall0>(taken[0]);
      const QTextureFileData * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QKtxHandler::read();
  }
};

//  QKtxHandler::~QKtxHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QKtxHandlerD1Ev(QKtxHandler *self) {
  delete self;
}

//  bool QKtxHandler::canRead(const QByteArray &suffix, const QByteArray
//      &block)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QKtxHandler7canReadERK10QByteArrayS2_(
    const QByteArray *suffix,
    const QByteArray *block) {
  return QKtxHandler::canRead(*suffix, *block);
}

//  QTextureFileData QKtxHandler::read()
extern "C" Q_DECL_EXPORT
QTextureFileData *ritual_ZN11QKtxHandler4readEv(QKtxHandler *self) {
  return new QTextureFileData(self->read());
}

//  quint32 QKtxHandler::decode(quint32 val) const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK11QKtxHandler6decodeEj(
    const QKtxHandler *self,
    quint32 val) {
  return self->decode(val);
}

//  a Python function taken by a CuteQKtxHandler, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QKtxHandler(
    QKtxHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQKtxHandler *>(self)->take(key, call);
}

//  a std::optional<QMap<QByteArray, QByteArray>> a ritual of QKtxHandler
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QKtxHandler__std_optional_QMap_QByteArray_QByteArray(
    std::optional<QMap<QByteArray, QByteArray>> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QKtxHandler::inverseEndian
extern "C" Q_DECL_EXPORT
bool ritual_get_11QKtxHandler13inverseEndian(QKtxHandler *self) {
  return self->inverseEndian;
}

//  writes the data member bool QKtxHandler::inverseEndian
extern "C" Q_DECL_EXPORT
void ritual_set_11QKtxHandler13inverseEndian(QKtxHandler *self, bool value) {
  self->inverseEndian = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QKtxHandler::checkHeader(const KTXHeader &header)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QKtxHandler11checkHeaderERK9KTXHeader(
    QKtxHandler *self,
    const KTXHeader *header) {
  return self->checkHeader(*header);
}
