//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qaudiobufferoutput_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qaudiobufferoutput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qaudioformat.h>
#include <cstring>

//  A QAudioBufferOutputPrivate that Python can take functions over in. Every QAudioBufferOutputPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAudioBufferOutputPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAudioBufferOutputPrivate : public QAudioBufferOutputPrivate {
public:
  using QAudioBufferOutputPrivate::QAudioBufferOutputPrivate;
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
      CuteQAudioBufferOutputPrivateCall0 cuteCall = reinterpret_cast<CuteQAudioBufferOutputPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAudioBufferOutputPrivate::QAudioBufferOutputPrivate(const QAudioFormat
//      &format)
extern "C" Q_DECL_EXPORT
QAudioBufferOutputPrivate *ritual_ZN25QAudioBufferOutputPrivateC1ERK12QAudioFormat(
    const QAudioFormat *format) {
  return new CuteQAudioBufferOutputPrivate(*format);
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQAudioBufferOutputPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAudioBufferOutputPrivate(
    QAudioBufferOutputPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAudioBufferOutputPrivate *>(self)->take(key, call);
}

//  the QMetaType of QAudioBufferOutputPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudioBufferOutputPrivate() {
  return new QMetaType(QMetaType::fromType<QAudioBufferOutputPrivate>());
}
