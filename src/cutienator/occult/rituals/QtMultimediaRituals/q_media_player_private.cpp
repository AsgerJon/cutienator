//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmediaplayer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/qmediaplayer.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmediaplayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qmediametadata.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmultimediautils_p.h>
#include <QtMultimedia/qvideoframe.h>
#include <QtMultimedia/qvideoframeformat.h>
#include <QtCore/qdir.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qoperatingsystemversion.h>
#include <QtCore/qtemporaryfile.h>
#include <QtCore/quuid.h>
#include <cmath>
#include <QtMultimedia/private/qmediaplayer_p.h>
#include <QtMultimedia/qaudiooutput.h>
#include <QtMultimedia/qvideosink.h>
#include <QtMultimedia/private/qaudiobufferoutput_p.h>
#include <QtMultimedia/private/qmultimediautils_p.h>
#include <QtMultimedia/private/qplatformmediaintegration_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qtemporaryfile.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::Literals;
using namespace Qt::Literals;

//  from ../qtmultimedia/src/multimedia/playback/qmediaplayer.cpp, line 171, as _ZNK19QMediaPlayerPrivate13trackMetaDataEN20QPlatformMediaPlayer9TrackTypeE
inline QList<QMediaMetaData> QMediaPlayerPrivate::trackMetaData(QPlatformMediaPlayer::TrackType s) const
{
    QList<QMediaMetaData> tracks;
    if (control) {
        int count = control->trackCount(s);
        for (int i = 0; i < count; ++i) {
            tracks.append(control->trackMetaData(s, i));
        }
    }
    return tracks;
}

//  from ../qtmultimedia/src/multimedia/playback/qmediaplayer.cpp, line 91, as _ZN19QMediaPlayerPrivate8setStateEN12QMediaPlayer13PlaybackStateE
inline void QMediaPlayerPrivate::setState(QMediaPlayer::PlaybackState toState)
{
    Q_Q(QMediaPlayer);

    if (toState != state) {
        const auto fromState = std::exchange(state, toState);
        if (toState == QMediaPlayer::PlayingState || fromState == QMediaPlayer::PlayingState)
            emit q->playingChanged(toState == QMediaPlayer::PlayingState);
        emit q->playbackStateChanged(toState);
    }
}

//  from ../qtmultimedia/src/multimedia/playback/qmediaplayer.cpp, line 103, as _ZN19QMediaPlayerPrivate9setStatusEN12QMediaPlayer11MediaStatusE
inline void QMediaPlayerPrivate::setStatus(QMediaPlayer::MediaStatus s)
{
    Q_Q(QMediaPlayer);

    emit q->mediaStatusChanged(s);
}

//  from ../qtmultimedia/src/multimedia/playback/qmediaplayer.cpp, line 110, as _ZN19QMediaPlayerPrivate8setErrorEN12QMediaPlayer5ErrorERK7QString
inline void QMediaPlayerPrivate::setError(QMediaPlayer::Error error, const QString &errorString)
{
    Q_Q(QMediaPlayer);

    this->error.setAndNotify(error, errorString, *q);
}

//  from ../qtmultimedia/src/multimedia/qmultimediautils.cpp, line 193, as _ZN19QtMultimediaPrivate23qCopyQrcToTemporaryFileER5QFileRK4QUrl
namespace QtMultimediaPrivate {
using namespace Qt::Literals;
inline q23::expected<QrcMedia, QString> qCopyQrcToTemporaryFile([[maybe_unused]] QFile &qrcFile,
                                                          [[maybe_unused]] const QUrl &qrcUrl)
{
#if QT_CONFIG(temporaryfile)
    std::unique_ptr<QTemporaryFile> tempFile;

    if constexpr (QOperatingSystemVersion::currentType() == QOperatingSystemVersion::Android) {
        tempFile = std::unique_ptr<QTemporaryFile>(QTemporaryFile::createNativeFile(qrcFile));
        if (!tempFile)
            return q23::unexpected(u"Failed to establish temporary file during playback"_s);

        // Use a temp path derived from the original resource path
        const QFileInfo mediaInfo(qrcUrl.path());
        const QString targetDirPath = QDir::tempPath() + mediaInfo.path();
        if (!QDir().mkpath(targetDirPath))
            return q23::unexpected(
                    u"Could not create a temporary directory: %1"_s.arg(targetDirPath));

        // Add a random suffix to avoid collisions
        const QString baseName = mediaInfo.completeBaseName() + QLatin1Char('_')
                + QUuid::createUuid().toString(QUuid::WithoutBraces);

        // Keep extension suffix
        const QString suffix = mediaInfo.suffix();

        const QString newName = targetDirPath + QLatin1Char('/') + baseName
                + (suffix.isEmpty() ? QString() : QLatin1Char('.') + suffix);

        if (!tempFile->rename(newName))
            return q23::unexpected(u"Could not rename temporary file to: %1"_s.arg(newName));
    } else {
        tempFile = std::make_unique<QTemporaryFile>();

        // Preserve original file extension, some back ends might not load the file if it doesn't
        // have an extension.
        const QString suffix = QFileInfo(qrcFile).suffix();
        if (!suffix.isEmpty())
            tempFile->setFileTemplate(tempFile->fileTemplate() + QLatin1Char('.') + suffix);

        if (!tempFile->open())
            return q23::unexpected(tempFile->errorString());

        // Copy the qrc data into the temporary file
        char buffer[4096];
        while (true) {
            qint64 len = qrcFile.read(buffer, sizeof(buffer));
            if (len < 1)
                break;
            tempFile->write(buffer, len);
        }
        tempFile->close();
    }

    QUrl url = QUrl::fromLocalFile(tempFile->fileName());
    return QrcMedia{
        std::move(url),
        std::move(tempFile),
    };
#else
    return q23::unexpected(u"Qt was built with -no-feature-temporaryfile: playback from "
                           "resource file is not supported!"_s);
#endif
}
}  // namespace QtMultimediaPrivate

//  from ../qtmultimedia/src/multimedia/playback/qmediaplayer.cpp, line 117, as _ZN19QMediaPlayerPrivate8setMediaE4QUrlP9QIODevice
inline void QMediaPlayerPrivate::setMedia(QUrl media, QIODevice *stream)
{
    using namespace QtMultimediaPrivate;

    setError(QMediaPlayer::NoError, {});

    if (!control)
        return;

    media = m_sourceResolver->resolve(media);

    std::unique_ptr<QFile> file;

    // Some backends can't play qrc files directly.
    // If the back end supports StreamPlayback, we pass a QFile for that resource.
    // If it doesn't, we copy the data to a temporary file and pass its path.
    if (!media.isEmpty() && !stream && media.scheme() == u"qrc" && !control->canPlayQrc()) {
        qrcMedia = media;

        control->mediaStatusChanged(QMediaPlayer::LoadingMedia);

        file.reset(new QFile(QLatin1Char(':') + media.path()));
        if (!file->open(QFile::ReadOnly)) {
            file.reset();
            control->setInvalidMediaWithError(
                    QMediaPlayer::ResourceError,
                    QMediaPlayer::tr("Attempting to play invalid Qt resource"));

        } else if (control->streamPlaybackSupported()) {
            control->setMedia(media, file.get());
        } else {
            auto extractedQrcMedia = qCopyQrcToTemporaryFile(*file, media);
            if (!extractedQrcMedia) {
                control->setInvalidMediaWithError(QMediaPlayer::ResourceError,
                                                  extractedQrcMedia.error());
                return;
            }
            file = std::move(extractedQrcMedia->file);
            control->setMedia(extractedQrcMedia->url, nullptr);
        }
    } else {
        qrcMedia = QUrl();
        QUrl url = qMediaFromUserInput(media);
        if (url.scheme() == u"content" && !stream) {
            file.reset(new QFile(media.url()));
            stream = file.get();
        }

        control->setMedia(url, stream);
    }

    qrcFile.swap(file); // Cleans up any previous file
}
//  -----------------------------------------------------------------------

//  A QMediaPlayerPrivate that Python can take functions over in. Every QMediaPlayerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQMediaPlayerPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQMediaPlayerPrivate : public QMediaPlayerPrivate {
public:
  using QMediaPlayerPrivate::QMediaPlayerPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMediaPlayerPrivateCall0 cuteCall = reinterpret_cast<CuteQMediaPlayerPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QMediaPlayer *QMediaPlayerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QMediaPlayer *ritual_ZN19QMediaPlayerPrivate6q_funcEv(
    QMediaPlayerPrivate *self) {
  return self->q_func();
}

//  const QMediaPlayer *QMediaPlayerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QMediaPlayer *ritual_ZNK19QMediaPlayerPrivate6q_funcEv(
    const QMediaPlayerPrivate *self) {
  return self->q_func();
}

//  QMediaPlayerPrivate *QMediaPlayerPrivate::get(QMediaPlayer *session)
extern "C" Q_DECL_EXPORT
QMediaPlayerPrivate *ritual_ZN19QMediaPlayerPrivate3getEP12QMediaPlayer(
    QMediaPlayer *session) {
  return QMediaPlayerPrivate::get(session);
}

//  QMediaPlayerPrivate::QMediaPlayerPrivate()
extern "C" Q_DECL_EXPORT
QMediaPlayerPrivate *ritual_ZN19QMediaPlayerPrivateC1Ev() {
  return new CuteQMediaPlayerPrivate();
}

//  QList<QMediaMetaData>
//      QMediaPlayerPrivate::trackMetaData(QPlatformMediaPlayer::TrackType s)
//      const
extern "C" Q_DECL_EXPORT
QList<QMediaMetaData> *ritual_ZNK19QMediaPlayerPrivate13trackMetaDataEN20QPlatformMediaPlayer9TrackTypeE(
    const QMediaPlayerPrivate *self,
    QPlatformMediaPlayer::TrackType s) {
  return new QList<QMediaMetaData>(self->trackMetaData(s));
}

//  void QMediaPlayerPrivate::setState(QMediaPlayer::PlaybackState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMediaPlayerPrivate8setStateEN12QMediaPlayer13PlaybackStateE(
    QMediaPlayerPrivate *self,
    QMediaPlayer::PlaybackState state) {
  self->setState(state);
}

//  void QMediaPlayerPrivate::setStatus(QMediaPlayer::MediaStatus status)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMediaPlayerPrivate9setStatusEN12QMediaPlayer11MediaStatusE(
    QMediaPlayerPrivate *self,
    QMediaPlayer::MediaStatus status) {
  self->setStatus(status);
}

//  void QMediaPlayerPrivate::setError(QMediaPlayer::Error error, const
//      QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMediaPlayerPrivate8setErrorEN12QMediaPlayer5ErrorERK7QString(
    QMediaPlayerPrivate *self,
    QMediaPlayer::Error error,
    const QString *errorString) {
  self->setError(error, *errorString);
}

//  void QMediaPlayerPrivate::setVideoSink(QVideoSink *sink)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMediaPlayerPrivate12setVideoSinkEP10QVideoSink(
    QMediaPlayerPrivate *self,
    QVideoSink *sink) {
  self->setVideoSink(sink);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtMultimedia/qplaybackoptions.h>

//  reads the data member QPlatformMediaPlayer * QMediaPlayerPrivate::control
extern "C" Q_DECL_EXPORT
QPlatformMediaPlayer *ritual_get_19QMediaPlayerPrivate7control(
    QMediaPlayerPrivate *self) {
  return self->control;
}

//  writes the data member QPlatformMediaPlayer *
//      QMediaPlayerPrivate::control
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate7control(
    QMediaPlayerPrivate *self,
    QPlatformMediaPlayer *value) {
  self->control = value;
}

//  reads the data member QUrl QMediaPlayerPrivate::qrcMedia
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_19QMediaPlayerPrivate8qrcMedia(QMediaPlayerPrivate *self) {
  return &self->qrcMedia;
}

//  writes the data member QUrl QMediaPlayerPrivate::qrcMedia
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate8qrcMedia(
    QMediaPlayerPrivate *self,
    const QUrl *value) {
  self->qrcMedia = *value;
}

//  reads the data member QUrl QMediaPlayerPrivate::source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_19QMediaPlayerPrivate6source(QMediaPlayerPrivate *self) {
  return &self->source;
}

//  writes the data member QUrl QMediaPlayerPrivate::source
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate6source(
    QMediaPlayerPrivate *self,
    const QUrl *value) {
  self->source = *value;
}

//  reads the data member QIODevice * QMediaPlayerPrivate::stream
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_19QMediaPlayerPrivate6stream(
    QMediaPlayerPrivate *self) {
  return self->stream;
}

//  writes the data member QIODevice * QMediaPlayerPrivate::stream
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate6stream(
    QMediaPlayerPrivate *self,
    QIODevice *value) {
  self->stream = value;
}

//  reads the data member QPlaybackOptions
//      QMediaPlayerPrivate::playbackOptions
extern "C" Q_DECL_EXPORT
QPlaybackOptions *ritual_get_19QMediaPlayerPrivate15playbackOptions(
    QMediaPlayerPrivate *self) {
  return &self->playbackOptions;
}

//  writes the data member QPlaybackOptions
//      QMediaPlayerPrivate::playbackOptions
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate15playbackOptions(
    QMediaPlayerPrivate *self,
    const QPlaybackOptions *value) {
  self->playbackOptions = *value;
}

//  reads the data member QMediaPlayer::PlaybackState
//      QMediaPlayerPrivate::state
extern "C" Q_DECL_EXPORT
QMediaPlayer::PlaybackState ritual_get_19QMediaPlayerPrivate5state(
    QMediaPlayerPrivate *self) {
  return self->state;
}

//  writes the data member QMediaPlayer::PlaybackState
//      QMediaPlayerPrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate5state(
    QMediaPlayerPrivate *self,
    QMediaPlayer::PlaybackState value) {
  self->state = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QMediaPlayerPrivate::setMedia(QUrl media, QIODevice *stream)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMediaPlayerPrivate8setMediaE4QUrlP9QIODevice(
    QMediaPlayerPrivate *self,
    const QUrl *media,
    QIODevice *stream) {
  self->setMedia(*media, stream);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtMultimedia/qaudiobufferoutput.h>
#include <QtCore/qobject.h>

//  reads the data member QPointer<QAudioBufferOutput>
//      QMediaPlayerPrivate::audioBufferOutput
extern "C" Q_DECL_EXPORT
QAudioBufferOutput *ritual_get_19QMediaPlayerPrivate17audioBufferOutput(
    QMediaPlayerPrivate *self) {
  return (self->audioBufferOutput).data();
}

//  writes the data member QPointer<QAudioBufferOutput>
//      QMediaPlayerPrivate::audioBufferOutput
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate17audioBufferOutput(
    QMediaPlayerPrivate *self,
    QAudioBufferOutput *value) {
  self->audioBufferOutput = QPointer<QAudioBufferOutput>(value);
}

//  reads the data member QPointer<QAudioOutput>
//      QMediaPlayerPrivate::audioOutput
extern "C" Q_DECL_EXPORT
QAudioOutput *ritual_get_19QMediaPlayerPrivate11audioOutput(
    QMediaPlayerPrivate *self) {
  return (self->audioOutput).data();
}

//  writes the data member QPointer<QAudioOutput>
//      QMediaPlayerPrivate::audioOutput
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate11audioOutput(
    QMediaPlayerPrivate *self,
    QAudioOutput *value) {
  self->audioOutput = QPointer<QAudioOutput>(value);
}

//  reads the data member QPointer<QVideoSink> QMediaPlayerPrivate::videoSink
extern "C" Q_DECL_EXPORT
QVideoSink *ritual_get_19QMediaPlayerPrivate9videoSink(
    QMediaPlayerPrivate *self) {
  return (self->videoSink).data();
}

//  writes the data member QPointer<QVideoSink>
//      QMediaPlayerPrivate::videoSink
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate9videoSink(
    QMediaPlayerPrivate *self,
    QVideoSink *value) {
  self->videoSink = QPointer<QVideoSink>(value);
}

//  reads the data member QPointer<QObject> QMediaPlayerPrivate::videoOutput
extern "C" Q_DECL_EXPORT
QObject *ritual_get_19QMediaPlayerPrivate11videoOutput(
    QMediaPlayerPrivate *self) {
  return (self->videoOutput).data();
}

//  writes the data member QPointer<QObject> QMediaPlayerPrivate::videoOutput
extern "C" Q_DECL_EXPORT
void ritual_set_19QMediaPlayerPrivate11videoOutput(
    QMediaPlayerPrivate *self,
    QObject *value) {
  self->videoOutput = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQMediaPlayerPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMediaPlayerPrivate(
    QMediaPlayerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMediaPlayerPrivate *>(self)->take(key, call);
}

//  the QMetaType of QMediaPlayerPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMediaPlayerPrivate() {
  return new QMetaType(QMetaType::fromType<QMediaPlayerPrivate>());
}
