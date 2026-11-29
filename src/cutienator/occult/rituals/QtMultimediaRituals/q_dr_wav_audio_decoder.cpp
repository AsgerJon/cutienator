//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qdrawavaudiodecoder_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qdrawavaudiodecoder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtMultimedia/qaudiobuffer.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qdrawavaudiodecoder_p.h>
#include <QtMultimedia/qaudiodecoder.h>
#include <QtMultimedia/qaudiobuffer.h>
#include <QtCore/qdebug.h>
#include <QtCore/qeventloop.h>
#include <QtCore/qfile.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qthreadpool.h>
#if QT_CONFIG(network)
#  include <QtNetwork/qnetworkaccessmanager.h>
#  include <QtNetwork/qnetworkreply.h>
#  include <QtNetwork/qnetworkrequest.h>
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

//  from ../qtmultimedia/src/multimedia/audio/qdrawavaudiodecoder.cpp, line 34, as local:qdrawavaudiodecoder.cpp:makeResourceError
namespace QtMultimediaPrivate {
static QDrWavDecodeResult makeResourceError(const QString &message)
{
    return q23::unexpected(std::pair(QAudioDecoder::ResourceError, message));
}
}  // namespace QtMultimediaPrivate

//  from ../qtmultimedia/src/multimedia/audio/qdrawavaudiodecoder.cpp, line 197, as _ZN18QDrWavAudioDecoder14setAudioFormatERK12QAudioFormat
inline void QDrWavAudioDecoder::setAudioFormat(const QAudioFormat &format)
{
    if (isDecoding())
        return;
    m_audioFormat = format;
}

//  from ../qtmultimedia/src/multimedia/audio/qdrawavaudiodecoder.cpp, line 250, as _ZN18QDrWavAudioDecoder4readEv
inline QAudioBuffer QDrWavAudioDecoder::read()
{
    if (m_buffer.isValid()) {
        QAudioBuffer buffer = std::exchange(m_buffer, QAudioBuffer());
        positionChanged(duration());
        bufferAvailableChanged(false);
        return buffer;
    }
    return QAudioBuffer();
}

//  from ../qtmultimedia/src/multimedia/audio/qdrawavaudiodecoder.cpp, line 347, as _ZN18QDrWavAudioDecoder16onDecodeFinishedEN3q238expectedI12QAudioBufferSt4pairIN13QAudioDecoder5ErrorE7QStringEEERKSt6atomicIbE
inline void QDrWavAudioDecoder::onDecodeFinished(QDrWavDecodeResult result,
                                          const std::atomic_bool &decodingStopped)
{
    using namespace std::chrono;
    if (!result.has_value()) {
        auto [errorCode, errorString] = result.error();
        error(errorCode, errorString);
        setIsDecoding(false);
        return;
    }

    m_buffer = std::move(*result);
    // QAudioBuffer::duration() is in microseconds; convert to milliseconds
    durationChanged(duration_cast<milliseconds>(microseconds{ m_buffer.duration() }));
    positionChanged(0ms);

    bufferAvailableChanged(true);
    bufferReady();
    if (decodingStopped)
        return;

    finished();
}
//  -----------------------------------------------------------------------

//  QUrl QDrWavAudioDecoder::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK18QDrWavAudioDecoder6sourceEv(
    const QDrWavAudioDecoder *self) {
  return new QUrl(self->source());
}

//  QIODevice *QDrWavAudioDecoder::sourceDevice() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK18QDrWavAudioDecoder12sourceDeviceEv(
    const QDrWavAudioDecoder *self) {
  return self->sourceDevice();
}

//  QAudioFormat QDrWavAudioDecoder::audioFormat() const
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_ZNK18QDrWavAudioDecoder11audioFormatEv(
    const QDrWavAudioDecoder *self) {
  return new QAudioFormat(self->audioFormat());
}

//  void QDrWavAudioDecoder::setAudioFormat(const QAudioFormat &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDrWavAudioDecoder14setAudioFormatERK12QAudioFormat(
    QDrWavAudioDecoder *self,
    const QAudioFormat *a0) {
  self->setAudioFormat(*a0);
}

//  QAudioBuffer QDrWavAudioDecoder::read()
extern "C" Q_DECL_EXPORT
QAudioBuffer *ritual_ZN18QDrWavAudioDecoder4readEv(
    QDrWavAudioDecoder *self) {
  return new QAudioBuffer(self->read());
}

//  bool QDrWavAudioDecoder::canReadQrc() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDrWavAudioDecoder10canReadQrcEv(
    const QDrWavAudioDecoder *self) {
  return self->canReadQrc();
}

//  void QDrWavAudioDecoder::onDecodeFinished(QDrWavDecodeResult a0, const
//      std::atomic_bool &decodingStopped)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDrWavAudioDecoder16onDecodeFinishedEN3q238expectedI12QAudioBufferSt4pairIN13QAudioDecoder5ErrorE7QStringEEERKSt6atomicIbE(
    QDrWavAudioDecoder *self,
    const QDrWavAudioDecoder::QDrWavDecodeResult *a0,
    const std::atomic_bool *decodingStopped) {
  self->onDecodeFinished(*a0, *decodingStopped);
}

//  a QDrWavAudioDecoder::QDrWavDecodeResult a ritual of QDrWavAudioDecoder
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDrWavAudioDecoder__QDrWavAudioDecoder_QDrWavDecodeResult(
    QDrWavAudioDecoder::QDrWavDecodeResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QUrl QDrWavAudioDecoder::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_18QDrWavAudioDecoder8m_source(QDrWavAudioDecoder *self) {
  return &self->m_source;
}

//  writes the data member QUrl QDrWavAudioDecoder::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_18QDrWavAudioDecoder8m_source(
    QDrWavAudioDecoder *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member QIODevice * QDrWavAudioDecoder::m_sourceDevice
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_18QDrWavAudioDecoder14m_sourceDevice(
    QDrWavAudioDecoder *self) {
  return self->m_sourceDevice;
}

//  writes the data member QIODevice * QDrWavAudioDecoder::m_sourceDevice
extern "C" Q_DECL_EXPORT
void ritual_set_18QDrWavAudioDecoder14m_sourceDevice(
    QDrWavAudioDecoder *self,
    QIODevice *value) {
  self->m_sourceDevice = value;
}

//  reads the data member QAudioFormat QDrWavAudioDecoder::m_audioFormat
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_get_18QDrWavAudioDecoder13m_audioFormat(
    QDrWavAudioDecoder *self) {
  return &self->m_audioFormat;
}

//  writes the data member QAudioFormat QDrWavAudioDecoder::m_audioFormat
extern "C" Q_DECL_EXPORT
void ritual_set_18QDrWavAudioDecoder13m_audioFormat(
    QDrWavAudioDecoder *self,
    const QAudioFormat *value) {
  self->m_audioFormat = *value;
}

//  reads the data member QAudioBuffer QDrWavAudioDecoder::m_buffer
extern "C" Q_DECL_EXPORT
QAudioBuffer *ritual_get_18QDrWavAudioDecoder8m_buffer(
    QDrWavAudioDecoder *self) {
  return &self->m_buffer;
}

//  writes the data member QAudioBuffer QDrWavAudioDecoder::m_buffer
extern "C" Q_DECL_EXPORT
void ritual_set_18QDrWavAudioDecoder8m_buffer(
    QDrWavAudioDecoder *self,
    const QAudioBuffer *value) {
  self->m_buffer = *value;
}
