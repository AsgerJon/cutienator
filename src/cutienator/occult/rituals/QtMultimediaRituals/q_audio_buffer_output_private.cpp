//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qaudiobufferoutput_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qaudiobufferoutput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qaudioformat.h>

//  QAudioBufferOutputPrivate::QAudioBufferOutputPrivate(const QAudioFormat
//      &format)
extern "C" Q_DECL_EXPORT
QAudioBufferOutputPrivate *ritual_ZN25QAudioBufferOutputPrivateC1ERK12QAudioFormat(
    const QAudioFormat *format) {
  return new QAudioBufferOutputPrivate(*format);
}

//  QMediaPlayer
//      *QAudioBufferOutputPrivate::exchangeMediaPlayer(QAudioBufferOutput
//      &output, QMediaPlayer *player)
extern "C" Q_DECL_EXPORT
QMediaPlayer *ritual_ZN25QAudioBufferOutputPrivate19exchangeMediaPlayerER18QAudioBufferOutputP12QMediaPlayer(
    QAudioBufferOutput *output,
    QMediaPlayer *player) {
  return QAudioBufferOutputPrivate::exchangeMediaPlayer(*output, player);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAudioFormat QAudioBufferOutputPrivate::format
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_get_25QAudioBufferOutputPrivate6format(
    QAudioBufferOutputPrivate *self) {
  return &self->format;
}

//  writes the data member QAudioFormat QAudioBufferOutputPrivate::format
extern "C" Q_DECL_EXPORT
void ritual_set_25QAudioBufferOutputPrivate6format(
    QAudioBufferOutputPrivate *self,
    const QAudioFormat *value) {
  self->format = *value;
}

//  reads the data member QMediaPlayer *
//      QAudioBufferOutputPrivate::mediaPlayer
extern "C" Q_DECL_EXPORT
QMediaPlayer *ritual_get_25QAudioBufferOutputPrivate11mediaPlayer(
    QAudioBufferOutputPrivate *self) {
  return self->mediaPlayer;
}

//  writes the data member QMediaPlayer *
//      QAudioBufferOutputPrivate::mediaPlayer
extern "C" Q_DECL_EXPORT
void ritual_set_25QAudioBufferOutputPrivate11mediaPlayer(
    QAudioBufferOutputPrivate *self,
    QMediaPlayer *value) {
  self->mediaPlayer = value;
}
