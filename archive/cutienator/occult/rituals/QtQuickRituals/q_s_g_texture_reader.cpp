//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgtexturereader_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtexturereader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtexturereader_p.h>
#include <QtGui/private/qtexturefilereader_p.h>
#include <QtQuick/private/qsgcompressedtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgtexturereader.cpp, line 11, as _ZN16QSGTextureReaderC1EP9QIODeviceRK7QString
inline QSGTextureReader::QSGTextureReader(QIODevice *device, const QString &fileName)
{
    m_reader = new QTextureFileReader(device, fileName);
}

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgtexturereader.cpp, line 16, as _ZN16QSGTextureReaderD1Ev
inline QSGTextureReader::~QSGTextureReader()
{
    delete m_reader;
}

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgtexturereader.cpp, line 21, as _ZN16QSGTextureReader4readEv
inline QQuickTextureFactory *QSGTextureReader::read()
{
    if (!m_reader)
        return nullptr;

    QTextureFileData texData = m_reader->read();
    if (!texData.isValid())
        return nullptr;

    return new QSGCompressedTextureFactory(texData);
}

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgtexturereader.cpp, line 33, as _ZN16QSGTextureReader9isTextureEv
inline bool QSGTextureReader::isTexture()
{
    return m_reader ? m_reader->canRead() : false;
}

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgtexturereader.cpp, line 38, as _ZN16QSGTextureReader20supportedFileFormatsEv
inline QList<QByteArray> QSGTextureReader::supportedFileFormats()
{
    return QTextureFileReader::supportedFileFormats();
}
//  -----------------------------------------------------------------------

//  QSGTextureReader::QSGTextureReader(QIODevice *device, const QString
//      &fileName)
extern "C" Q_DECL_EXPORT
QSGTextureReader *ritual_ZN16QSGTextureReaderC1EP9QIODeviceRK7QString(
    QIODevice *device,
    const QString *fileName) {
  return new QSGTextureReader(device, *fileName);
}

//  QSGTextureReader::~QSGTextureReader()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGTextureReaderD1Ev(QSGTextureReader *self) {
  delete self;
}

//  QQuickTextureFactory *QSGTextureReader::read()
extern "C" Q_DECL_EXPORT
QQuickTextureFactory *ritual_ZN16QSGTextureReader4readEv(
    QSGTextureReader *self) {
  return self->read();
}

//  bool QSGTextureReader::isTexture()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QSGTextureReader9isTextureEv(QSGTextureReader *self) {
  return self->isTexture();
}

//  QList<QByteArray> QSGTextureReader::supportedFileFormats()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN16QSGTextureReader20supportedFileFormatsEv() {
  return new QList<QByteArray>(QSGTextureReader::supportedFileFormats());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGTextureReader::QSGTextureReader(const QSGTextureReader &other)
extern "C" Q_DECL_EXPORT
QSGTextureReader *ritual_ZN16QSGTextureReaderC1ERKS_(
    const QSGTextureReader *other) {
  return new QSGTextureReader(*other);
}

//  reads the data member QTextureFileReader * QSGTextureReader::m_reader
extern "C" Q_DECL_EXPORT
QTextureFileReader *ritual_get_16QSGTextureReader8m_reader(
    QSGTextureReader *self) {
  return self->m_reader;
}

//  writes the data member QTextureFileReader * QSGTextureReader::m_reader
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGTextureReader8m_reader(
    QSGTextureReader *self,
    QTextureFileReader *value) {
  self->m_reader = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGTextureReader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGTextureReader() {
  return new QMetaType(QMetaType::fromType<QSGTextureReader>());
}
