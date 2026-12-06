//  Written by dev_tooling.RitualGenerator from the records of
//  QtSpatialAudio/6.12.0/QtSpatialAudio/private/qaudioengine_withplayer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtSpatialAudio/6.12.0/QtSpatialAudio/private/qtspatialaudioglobal_p.h>
#include <QtSpatialAudio/QtSpatialAudio>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSpatialAudio/6.12.0/QtSpatialAudio/private/qaudioengine_withplayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qaudiodevice.h>
#include <QtMultimedia/qaudioformat.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSpatialAudio/qaudioengine.h>
#include <QtSpatialAudio/private/qaudioengine_p.h>
#include <QtMultimedia/private/qmultimedia_ranges_p.h>
#include <QtSpatialAudio/private/qaudioengine_threaded_p.h>
#include <QtSpatialAudio/private/qaudioengine_withplayer_p.h>
#include <QtCore/qspan.h>
#include <QtMultimedia/qaudiosink.h>
#include <QtMultimedia/qmediadevices.h>
#include <QtMultimedia/private/qaudiosystem_p.h>
#include <QtMultimedia/private/qplatformaudiodevices_p.h>
#include <QtMultimedia/private/qplatformmediaintegration_p.h>
#include <QtCore/q20vector.h>
#include <QtSpatialAudio/private/qaudioengine_withplayer_p.h>
#include <QtMultimedia/qmediadevices.h>
#include <QtMultimedia/private/qmemory_resource_tlsf_p.h>
#include <QtMultimedia/private/qmultimedia_ranges_p.h>
#include <QtMultimedia/private/qrtaudioengine_p.h>
#include <QtMultimedia/private/qtmm_pmr_p.h>
#include <QtSpatialAudio/private/qambisonicdecoder_p.h>
#include <QtSpatialAudio/private/qspatialaudiosound_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/spatialaudio/qaudioengine.cpp, line 37, as _ZN19QAudioEnginePrivateD2Ev
inline QAudioEnginePrivate::~QAudioEnginePrivate() = default;

//  from ../qtmultimedia/src/spatialaudio/qaudioengine_withplayer.cpp, line 311, as _ZN22QAudioEngineWithPlayer4stopEv
inline void QAudioEngineWithPlayer::stop()
{
    if (!m_engineVoice)
        return;
    m_playbackEngine->stop(m_engineVoice);
    m_engineVoice = {};
}

//  from ../qtmultimedia/src/spatialaudio/qaudioengine_withplayer.cpp, line 335, as _ZNK22QAudioEngineWithPlayer8isPausedEv
inline bool QAudioEngineWithPlayer::isPaused() const
{
    return m_paused;
}

//  from ../qtmultimedia/src/spatialaudio/qaudioengine_withplayer.cpp, line 340, as _ZN22QAudioEngineWithPlayer15setOutputDeviceERK12QAudioDevice
inline void QAudioEngineWithPlayer::setOutputDevice(const QAudioDevice &device)
{
    if (m_device == device)
        return;
    if (m_engineVoice) {
        qWarning() << "Changing device on a running engine not implemented";
        return;
    }
    m_device = device;
    Q_Q(QAudioEngine);
    emit q->outputDeviceChanged();
}

//  from ../qtmultimedia/src/spatialaudio/qaudioengine_withplayer.cpp, line 353, as _ZNK22QAudioEngineWithPlayer12outputDeviceEv
inline QAudioDevice QAudioEngineWithPlayer::outputDevice() const
{
    return m_device;
}

//  from ../qtmultimedia/src/spatialaudio/qaudioengine_withplayer.cpp, line 421, as _ZN22QAudioEngineWithPlayer17updateRoomEffectsEv
inline void QAudioEngineWithPlayer::updateRoomEffects()
{
    for (auto [sound, key] : playbackStates)
        sound->updateRoomEffects();
}
//  -----------------------------------------------------------------------

//  void QAudioEngineWithPlayer::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAudioEngineWithPlayer4stopEv(QAudioEngineWithPlayer *self) {
  self->stop();
}

//  bool QAudioEngineWithPlayer::isPaused() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QAudioEngineWithPlayer8isPausedEv(
    const QAudioEngineWithPlayer *self) {
  return self->isPaused();
}

//  void QAudioEngineWithPlayer::setOutputDevice(const QAudioDevice &device)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAudioEngineWithPlayer15setOutputDeviceERK12QAudioDevice(
    QAudioEngineWithPlayer *self,
    const QAudioDevice *device) {
  self->setOutputDevice(*device);
}

//  QAudioDevice QAudioEngineWithPlayer::outputDevice() const
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZNK22QAudioEngineWithPlayer12outputDeviceEv(
    const QAudioEngineWithPlayer *self) {
  return new QAudioDevice(self->outputDevice());
}

//  void QAudioEngineWithPlayer::updateRoomEffects()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAudioEngineWithPlayer17updateRoomEffectsEv(
    QAudioEngineWithPlayer *self) {
  self->updateRoomEffects();
}

//  QAudioFormat QAudioEngineWithPlayer::audioFormat() const
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_ZNK22QAudioEngineWithPlayer11audioFormatEv(
    const QAudioEngineWithPlayer *self) {
  return new QAudioFormat(self->audioFormat());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAudioDevice QAudioEngineWithPlayer::m_device
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_get_22QAudioEngineWithPlayer8m_device(
    QAudioEngineWithPlayer *self) {
  return &self->m_device;
}

//  writes the data member QAudioDevice QAudioEngineWithPlayer::m_device
extern "C" Q_DECL_EXPORT
void ritual_set_22QAudioEngineWithPlayer8m_device(
    QAudioEngineWithPlayer *self,
    const QAudioDevice *value) {
  self->m_device = *value;
}

//  reads the data member QAudioFormat QAudioEngineWithPlayer::m_format
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_get_22QAudioEngineWithPlayer8m_format(
    QAudioEngineWithPlayer *self) {
  return &self->m_format;
}

//  writes the data member QAudioFormat QAudioEngineWithPlayer::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_22QAudioEngineWithPlayer8m_format(
    QAudioEngineWithPlayer *self,
    const QAudioFormat *value) {
  self->m_format = *value;
}

//  reads the data member bool QAudioEngineWithPlayer::m_paused
extern "C" Q_DECL_EXPORT
bool ritual_get_22QAudioEngineWithPlayer8m_paused(
    QAudioEngineWithPlayer *self) {
  return self->m_paused;
}

//  writes the data member bool QAudioEngineWithPlayer::m_paused
extern "C" Q_DECL_EXPORT
void ritual_set_22QAudioEngineWithPlayer8m_paused(
    QAudioEngineWithPlayer *self,
    bool value) {
  self->m_paused = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtMultimedia/QtMultimedia>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h>
#include <QtSpatialAudio/6.12.0/QtSpatialAudio/private/qspatialaudiosound_p.h>

//  reads the data member std::shared_ptr<QRtAudioEngine>
//      QAudioEngineWithPlayer::m_playbackEngine
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *ritual_get_22QAudioEngineWithPlayer16m_playbackEngine(
    QAudioEngineWithPlayer *self) {
  return new std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine>(self->m_playbackEngine);
}

//  writes the data member std::shared_ptr<QRtAudioEngine>
//      QAudioEngineWithPlayer::m_playbackEngine
extern "C" Q_DECL_EXPORT
void ritual_set_22QAudioEngineWithPlayer16m_playbackEngine(
    QAudioEngineWithPlayer *self,
    const std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *value) {
  self->m_playbackEngine = value ? *value : std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine>();
}

//  reads the data member std::shared_ptr<QRtAudioEngineVoice>
//      QAudioEngineWithPlayer::m_engineVoice
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *ritual_get_22QAudioEngineWithPlayer13m_engineVoice(
    QAudioEngineWithPlayer *self) {
  return new std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice>(self->m_engineVoice);
}

//  writes the data member std::shared_ptr<QRtAudioEngineVoice>
//      QAudioEngineWithPlayer::m_engineVoice
extern "C" Q_DECL_EXPORT
void ritual_set_22QAudioEngineWithPlayer13m_engineVoice(
    QAudioEngineWithPlayer *self,
    const std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *value) {
  self->m_engineVoice = value ? *value : std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice>();
}

//  a std::shared_ptr<QSpatialAudioPrivate::QSpatialAudioPlaybackState>
//      Python holds (get)
extern "C" Q_DECL_EXPORT
QSpatialAudioPrivate::QSpatialAudioPlaybackState *ritual_get_QAudioEngineWithPlayer__ssp_QSpatialAudioPrivate_QSpatialAudioPlaybackState(
    std::shared_ptr<QSpatialAudioPrivate::QSpatialAudioPlaybackState> *self) {
  return self->get();
}

//  a std::shared_ptr<QSpatialAudioPrivate::QSpatialAudioPlaybackState>
//      Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSpatialAudioPrivate::QSpatialAudioPlaybackState> *ritual_share_QAudioEngineWithPlayer__ssp_QSpatialAudioPrivate_QSpatialAudioPlaybackState(
    QSpatialAudioPrivate::QSpatialAudioPlaybackState *self) {
  return new std::shared_ptr<QSpatialAudioPrivate::QSpatialAudioPlaybackState>(self);
}

//  a std::shared_ptr<QSpatialAudioPrivate::QSpatialAudioPlaybackState>
//      Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QAudioEngineWithPlayer__ssp_QSpatialAudioPrivate_QSpatialAudioPlaybackState(
    std::shared_ptr<QSpatialAudioPrivate::QSpatialAudioPlaybackState> *self) {
  delete self;
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> Python holds (get)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QRtAudioEngine *ritual_get_QAudioEngineWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngine(
    std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *self) {
  return self->get();
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *ritual_share_QAudioEngineWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngine(
    QtMultimediaPrivate::QRtAudioEngine *self) {
  return new std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine>(self);
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QAudioEngineWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngine(
    std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *self) {
  delete self;
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QRtAudioEngineVoice *ritual_get_QAudioEngineWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngineVoice(
    std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *self) {
  return self->get();
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *ritual_share_QAudioEngineWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngineVoice(
    QtMultimediaPrivate::QRtAudioEngineVoice *self) {
  return new std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice>(self);
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QAudioEngineWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngineVoice(
    std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *self) {
  delete self;
}
