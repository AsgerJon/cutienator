//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkdiskcache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(networkdiskcache)
#if QT_CONFIG(networkdiskcache)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkdiskcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qnetworkdiskcache.h>
#include <QtNetwork/private/qnetworkdiskcache_p.h>
#include <QtCore/qfile.h>
#include <QtCore/qdir.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdirlisting.h>
#include <QtCore/qurl.h>
#include <QtCore/qcryptographichash.h>
#include <QtCore/qdebug.h>
#include <QtCore/private/qtools_p.h>
#include <memory>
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

//  from src/network/access/qnetworkdiskcache.cpp, line 25, as local:qnetworkdiskcache.cpp:CACHE_VERSION
#define CACHE_VERSION 9

//  from src/network/access/qnetworkdiskcache.cpp, line 28, as local:qnetworkdiskcache.cpp:MAX_COMPRESSION_SIZE
#define MAX_COMPRESSION_SIZE (1024 * 1024 * 3)

//  from src/network/access/qnetworkdiskcache.cpp, line 649, as local:qnetworkdiskcache.cpp:CacheMagic
enum
{
    CacheMagic = 0xe8,
    CurrentCacheVersion = CACHE_VERSION
};

//  from src/network/access/qnetworkdiskcache.cpp, line 655, as _ZNK10QCacheItem11writeHeaderEP11QFileDevice
inline void QCacheItem::writeHeader(QFileDevice *device) const
{
    QDataStream out(device);

    out << qint32(CacheMagic);
    out << qint32(CurrentCacheVersion);
    out << static_cast<qint32>(out.version());
    out << metaData;
    bool compressed = canCompress();
    out << compressed;
}

//  from src/network/access/qnetworkdiskcache.cpp, line 667, as _ZNK10QCacheItem19writeCompressedDataEP11QFileDevice
inline void QCacheItem::writeCompressedData(QFileDevice *device) const
{
    QDataStream out(device);

    out << qCompress(data.data());
}

//  from src/network/access/qnetworkdiskcache.cpp, line 624, as _ZNK10QCacheItem11canCompressEv
inline bool QCacheItem::canCompress() const
{
    const auto h = metaData.headers();

    const auto sizeValue = h.value(QHttpHeaders::WellKnownHeader::ContentLength);
    if (sizeValue.empty())
        return false;

    qint64 size = sizeValue.toLongLong();
    if (size > MAX_COMPRESSION_SIZE)
        return false;

    const auto type = h.value(QHttpHeaders::WellKnownHeader::ContentType);
    if (!type.empty())
        return false;

    if (!type.startsWith("text/")
        && !(type.startsWith("application/")
            && (type.endsWith("javascript") || type.endsWith("ecmascript")))) {
        return false;
    }

    return true;
}

//  from src/network/access/qnetworkdiskcache.cpp, line 24, as local:qnetworkdiskcache.cpp:CACHE_POSTFIX
#define CACHE_POSTFIX ".d"_L1

//  from src/network/access/qnetworkdiskcache.cpp, line 588, as _ZN24QNetworkDiskCachePrivate14uniqueFileNameERK4QUrl
inline QString QNetworkDiskCachePrivate::uniqueFileName(const QUrl &url)
{
    QUrl cleanUrl = url;
    cleanUrl.setPassword(QString());
    cleanUrl.setFragment(QString());

    const QByteArray hash = QCryptographicHash::hash(cleanUrl.toEncoded(), QCryptographicHash::Sha1);
    // convert sha1 to base36 form and return first 8 bytes for use as string
    const QByteArray id = QByteArray::number(*(qlonglong*)hash.data(), 36).left(8);
    // generates <one-char subdir>/<8-char filename.d>
    uint code = (uint)id.at(id.size()-1) % 16;
    QString pathFragment = QString::number(code, 16) + u'/' + QLatin1StringView(id) + CACHE_POSTFIX;

    return pathFragment;
}

//  from src/network/access/qnetworkdiskcache.cpp, line 678, as _ZN10QCacheItem4readEP11QFileDeviceb
inline bool QCacheItem::read(QFileDevice *device, bool readData)
{
    reset();

    QDataStream in(device);

    qint32 marker;
    qint32 v;
    in >> marker;
    in >> v;
    if (marker != CacheMagic)
        return true;

    // If the cache magic is correct, but the version is not we should remove it
    if (v != CurrentCacheVersion)
        return false;

    qint32 streamVersion;
    in >> streamVersion;
    // Default stream version is also the highest we can handle
    if (streamVersion > in.version())
        return false;
    in.setVersion(streamVersion);

    bool compressed;
    QByteArray dataBA;
    in >> metaData;
    in >> compressed;
    if (readData && compressed) {
        in >> dataBA;
        data.setData(qUncompress(dataBA));
        data.open(QBuffer::ReadOnly);
    }

    // quick and dirty check if metadata's URL field and the file's name are in synch
    QString expectedFilename = QNetworkDiskCachePrivate::uniqueFileName(metaData.url());
    if (!device->fileName().endsWith(expectedFilename))
        return false;

    return metaData.isValid() && !metaData.headers().isEmpty();
}
//  -----------------------------------------------------------------------

//  QCacheItem::QCacheItem()
extern "C" Q_DECL_EXPORT
QCacheItem *ritual_ZN10QCacheItemC1Ev() {
  return new QCacheItem();
}

//  QCacheItem::~QCacheItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCacheItemD1Ev(QCacheItem *self) {
  delete self;
}

//  qint64 QCacheItem::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK10QCacheItem4sizeEv(const QCacheItem *self) {
  return self->size();
}

//  void QCacheItem::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCacheItem5resetEv(QCacheItem *self) {
  self->reset();
}

//  void QCacheItem::writeHeader(QFileDevice *device) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QCacheItem11writeHeaderEP11QFileDevice(
    const QCacheItem *self,
    QFileDevice *device) {
  self->writeHeader(device);
}

//  void QCacheItem::writeCompressedData(QFileDevice *device) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QCacheItem19writeCompressedDataEP11QFileDevice(
    const QCacheItem *self,
    QFileDevice *device) {
  self->writeCompressedData(device);
}

//  bool QCacheItem::canCompress() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QCacheItem11canCompressEv(const QCacheItem *self) {
  return self->canCompress();
}

#endif  // QT_CONFIG(networkdiskcache)
#endif  // QT_CONFIG(networkdiskcache)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(networkdiskcache)
#if QT_CONFIG(networkdiskcache)
#include <QtNetwork/qabstractnetworkcache.h>

//  reads the data member QNetworkCacheMetaData QCacheItem::metaData
extern "C" Q_DECL_EXPORT
QNetworkCacheMetaData *ritual_get_10QCacheItem8metaData(QCacheItem *self) {
  return &self->metaData;
}

//  writes the data member QNetworkCacheMetaData QCacheItem::metaData
extern "C" Q_DECL_EXPORT
void ritual_set_10QCacheItem8metaData(
    QCacheItem *self,
    const QNetworkCacheMetaData *value) {
  self->metaData = *value;
}

//  reads the data member QSaveFile * QCacheItem::file
extern "C" Q_DECL_EXPORT
QSaveFile *ritual_get_10QCacheItem4file(QCacheItem *self) {
  return self->file;
}

//  writes the data member QSaveFile * QCacheItem::file
extern "C" Q_DECL_EXPORT
void ritual_set_10QCacheItem4file(QCacheItem *self, QSaveFile *value) {
  self->file = value;
}

#endif  // QT_CONFIG(networkdiskcache)
#endif  // QT_CONFIG(networkdiskcache)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(networkdiskcache)
#if QT_CONFIG(networkdiskcache)

//  bool QCacheItem::read(QFileDevice *device, bool readData)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QCacheItem4readEP11QFileDeviceb(
    QCacheItem *self,
    QFileDevice *device,
    bool readData) {
  return self->read(device, readData);
}

//  QHash<QIODevice *, QCacheItem *>: QHash<QIODevice *, QCacheItem *>()
extern "C" Q_DECL_EXPORT
QHash<QIODevice *, QCacheItem *> *ritual_map_make_QHash_QIODevice_ptr_QCacheItem_ptr() {
  return new QHash<QIODevice *, QCacheItem *>();
}

//  QHash<QIODevice *, QCacheItem *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QIODevice_ptr_QCacheItem_ptr(
    QHash<QIODevice *, QCacheItem *> *self,
    QIODevice *key,
    QCacheItem *value) {
  self->insert(key, value);
}

//  QHash<QIODevice *, QCacheItem *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QIODevice_ptr_QCacheItem_ptr(
    const QHash<QIODevice *, QCacheItem *> *self) {
  return self->size();
}

//  QHash<QIODevice *, QCacheItem *>: the key at a place
extern "C" Q_DECL_EXPORT
QIODevice *ritual_map_key_QHash_QIODevice_ptr_QCacheItem_ptr(
    const QHash<QIODevice *, QCacheItem *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QIODevice *, QCacheItem *>: the value at a place
extern "C" Q_DECL_EXPORT
QCacheItem *ritual_map_value_QHash_QIODevice_ptr_QCacheItem_ptr(
    const QHash<QIODevice *, QCacheItem *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QIODevice *, QCacheItem *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QIODevice_ptr_QCacheItem_ptr(
    const QHash<QIODevice *, QCacheItem *> *self,
    QIODevice *key) {
  return self->contains(key);
}

//  QHash<QIODevice *, QCacheItem *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QCacheItem *ritual_map_get_QHash_QIODevice_ptr_QCacheItem_ptr(
    const QHash<QIODevice *, QCacheItem *> *self,
    QIODevice *key) {
  return self->value(key);
}

//  QHash<QIODevice *, QCacheItem *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QIODevice_ptr_QCacheItem_ptr(
    QHash<QIODevice *, QCacheItem *> *self) {
  delete self;
}

#endif  // QT_CONFIG(networkdiskcache)
#endif  // QT_CONFIG(networkdiskcache)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(networkdiskcache)
#if QT_CONFIG(networkdiskcache)

//  the QMetaType of QCacheItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCacheItem() {
  return new QMetaType(QMetaType::fromType<QCacheItem>());
}

//  the QMetaType of QHash<QIODevice *, QCacheItem *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QIODevice_ptr_QCacheItem_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QIODevice *, QCacheItem *>>());
}

//  the QMetaAssociation of QHash<QIODevice *, QCacheItem *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QIODevice_ptr_QCacheItem_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QIODevice *, QCacheItem *>>());
}

#endif  // QT_CONFIG(networkdiskcache)
#endif  // QT_CONFIG(networkdiskcache)
