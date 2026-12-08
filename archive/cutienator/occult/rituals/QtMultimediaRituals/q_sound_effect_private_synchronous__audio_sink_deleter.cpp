//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qsoundeffectsynchronous_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qsoundeffectsynchronous_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qsoundeffectsynchronous_p.h>
#include <QtMultimedia/private/qaudiosystem_p.h>
#include <QtMultimedia/private/qplatformaudiodevices_p.h>
#include <QtMultimedia/private/qplatformaudioresampler_p.h>
#include <QtMultimedia/private/qplatformmediaintegration_p.h>
#include <QtMultimedia/qmediadevices.h>
#ifdef Q_OS_WIN
#  include <QtMultimedia/private/qwindows_wasapi_warmup_client_p.h>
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

//  from ../qtmultimedia/src/multimedia/audio/qsoundeffectsynchronous.cpp, line 18, as _ZNK30QSoundEffectPrivateSynchronous16AudioSinkDeleterclEP10QAudioSink
inline void QSoundEffectPrivateSynchronous::AudioSinkDeleter::operator()(QAudioSink *sink) const
{
    sink->stop();
    // Investigate:should we just delete?
    sink->deleteLater();
}
//  -----------------------------------------------------------------------

//  void
//      QSoundEffectPrivateSynchronous::AudioSinkDeleter::operator()(QAudioSi
//      nk *sink) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK30QSoundEffectPrivateSynchronous16AudioSinkDeleterclEP10QAudioSink(
    const QSoundEffectPrivateSynchronous::AudioSinkDeleter *self,
    QAudioSink *sink) {
  self->operator()(sink);
}

//  QSoundEffectPrivateSynchronous::AudioSinkDeleter::AudioSinkDeleter()
extern "C" Q_DECL_EXPORT
QSoundEffectPrivateSynchronous::AudioSinkDeleter *ritual_ZN30QSoundEffectPrivateSynchronous16AudioSinkDeleterC1Ev() {
  return new QSoundEffectPrivateSynchronous::AudioSinkDeleter();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSoundEffectPrivateSynchronous::AudioSinkDeleter::~AudioSinkDeleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSoundEffectPrivateSynchronous16AudioSinkDeleterD1Ev(
    QSoundEffectPrivateSynchronous::AudioSinkDeleter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSoundEffectPrivateSynchronous::AudioSinkDeleter, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSoundEffectPrivateSynchronous_AudioSinkDeleter() {
  return new QMetaType(QMetaType::fromType<QSoundEffectPrivateSynchronous::AudioSinkDeleter>());
}
