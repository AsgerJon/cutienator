//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qsoundeffectwithplayer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qsoundeffectwithplayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qaudiodevice.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtCore/qurl.h>
#include <memory>
#include <QtMultimedia/QAudioDevice>
#include <QtMultimedia/QAudioFormat>
#include <optional>

//  std::shared_ptr<QRtAudioEngine>
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::getEngineFor(cons
//      t QAudioDevice &a0, const QAudioFormat &a1)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer12getEngineForERK12QAudioDeviceRK12QAudioFormat(
    const QAudioDevice *a0,
    const QAudioFormat *a1) {
  return new std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine>(
      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::getEngineFor(
          *a0,
          *a1));
}

//  QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::QSoundEffectPrivateWi
//      thPlayer(QSoundEffect *q, QAudioDevice audioDevice)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayerC1EP12QSoundEffect12QAudioDevice(
    QSoundEffect *q,
    const QAudioDevice *audioDevice) {
  return new QtMultimediaPrivate::QSoundEffectPrivateWithPlayer(
      q,
      *audioDevice);
}

//  QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::~QSoundEffectPrivateW
//      ithPlayer()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayerD1Ev(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  delete self;
}

//  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setAudioDevice(Q
//      AudioDevice device)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer14setAudioDeviceE12QAudioDevice(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const QAudioDevice *device) {
  return self->setAudioDevice(*device);
}

//  QAudioDevice
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::audioDevice()
//      const
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer11audioDeviceEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return new QAudioDevice(self->audioDevice());
}

//  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setSource(QUrl
//      a0, QSampleCache &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer9setSourceE4QUrlR12QSampleCache(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const QUrl *a0,
    QSampleCache *a1) {
  self->setSource(*a0, *a1);
}

//  QSoundEffect::Status
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::status() const
extern "C" Q_DECL_EXPORT
QSoundEffect::Status ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer6statusEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->status();
}

//  int QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::loopCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer9loopCountEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->loopCount();
}

//  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setLoopCount(int
//      a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer12setLoopCountEi(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    int a0) {
  return self->setLoopCount(a0);
}

//  int QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::loopsRemaining()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer14loopsRemainingEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->loopsRemaining();
}

//  float QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::volume() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer6volumeEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->volume();
}

//  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setVolume(float
//      a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer9setVolumeEf(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    float a0) {
  return self->setVolume(a0);
}

//  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::muted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer5mutedEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->muted();
}

//  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setMuted(bool
//      a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8setMutedEb(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    bool a0) {
  return self->setMuted(a0);
}

//  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::play()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer4playEv(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  self->play();
}

//  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer4stopEv(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  self->stop();
}

//  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::playing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer7playingEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->playing();
}

//  const std::shared_ptr<QRtAudioEngine>
//      &QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::player() const
extern "C" Q_DECL_EXPORT
const std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer6playerEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return &(self->player());
}

//  const std::set<std::shared_ptr<QSoundEffectVoice>,
//      QRtAudioEngineVoiceCompare>
//      &QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::voices() const
extern "C" Q_DECL_EXPORT
const std::set<std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice>, QtMultimediaPrivate::QRtAudioEngineVoiceCompare> *ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer6voicesEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return &(self->voices());
}

//  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::play(std::shared
//      _ptr<QSoundEffectVoice> a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer4playESt10shared_ptrINS_17QSoundEffectVoiceEE(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice> *a0) {
  self->play(*a0);
}

//  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setStatus(QSound
//      Effect::Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer9setStatusEN12QSoundEffect6StatusE(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    QSoundEffect::Status status) {
  self->setStatus(status);
}

//  bool
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::updatePlayer(cons
//      t SharedSamplePtr &sample)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer12updatePlayerERKSt10shared_ptrI7QSampleE(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const SharedSamplePtr *sample) {
  return self->updatePlayer(*sample);
}

//  std::optional<VoiceId>
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::activeVoice()
//      const
extern "C" Q_DECL_EXPORT
std::optional<QtMultimediaPrivate::VoiceId> *ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer11activeVoiceEv(
    const QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return new std::optional<QtMultimediaPrivate::VoiceId>(
      self->activeVoice());
}

//  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::formatIsSupporte
//      d(const QAudioFormat &a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer17formatIsSupportedERK12QAudioFormat(
    const QAudioFormat *a0) {
  return QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::formatIsSupported(
      *a0);
}

//  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setResolvedAudio
//      Device(QAudioDevice device)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer22setResolvedAudioDeviceE12QAudioDevice(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const QAudioDevice *device) {
  self->setResolvedAudioDevice(*device);
}

//  void
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::resolveAudioDevic
//      e()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer18resolveAudioDeviceEv(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  self->resolveAudioDevice();
}

//  void
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setLoopsRemaining
//      (int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer17setLoopsRemainingEi(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    int a0) {
  self->setLoopsRemaining(a0);
}

//  QtMultimediaPrivate::QSoundEffectPrivateWithPlayer as the
//      QSoundEffectPrivate it is built on
extern "C" Q_DECL_EXPORT
QSoundEffectPrivate *ritual_cast_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer_QSoundEffectPrivate(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return static_cast<QSoundEffectPrivate *>(self);
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> a ritual of
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__std_shared_ptr_QtMultimediaPrivate_QRtAudioEngine(
    std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *self) {
  delete self;
}

//  a std::optional<QtMultimediaPrivate::VoiceId> a ritual of
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__std_optional_QtMultimediaPrivate_VoiceId(
    std::optional<QtMultimediaPrivate::VoiceId> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobjectdefs.h>

//  reads the data member QSoundEffect *
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::q_ptr
extern "C" Q_DECL_EXPORT
QSoundEffect *ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer5q_ptr(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->q_ptr;
}

//  writes the data member QSoundEffect *
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer5q_ptr(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    QSoundEffect *value) {
  self->q_ptr = value;
}

//  reads the data member QAudioDevice
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_audioDevice
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer13m_audioDevice(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return &self->m_audioDevice;
}

//  writes the data member QAudioDevice
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_audioDevice
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer13m_audioDevice(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const QAudioDevice *value) {
  self->m_audioDevice = *value;
}

//  reads the data member QAudioDevice
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_resolvedAudioDe
//      vice
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer21m_resolvedAudioDevice(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return &self->m_resolvedAudioDevice;
}

//  writes the data member QAudioDevice
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_resolvedAudioDe
//      vice
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer21m_resolvedAudioDevice(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const QAudioDevice *value) {
  self->m_resolvedAudioDevice = *value;
}

//  reads the data member QMetaObject::Connection QtMultimediaPrivate::QSound
//      EffectPrivateWithPlayer::m_voiceFinishedConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer25m_voiceFinishedConnection(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return &self->m_voiceFinishedConnection;
}

//  writes the data member QMetaObject::Connection QtMultimediaPrivate::QSoun
//      dEffectPrivateWithPlayer::m_voiceFinishedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer25m_voiceFinishedConnection(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const QMetaObject::Connection *value) {
  self->m_voiceFinishedConnection = *value;
}

//  reads the data member int
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopsRemaining
extern "C" Q_DECL_EXPORT
int ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer16m_loopsRemaining(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->m_loopsRemaining;
}

//  writes the data member int
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopsRemaining
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer16m_loopsRemaining(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    int value) {
  self->m_loopsRemaining = value;
}

//  reads the data member float
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_volume
extern "C" Q_DECL_EXPORT
float ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_volume(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->m_volume;
}

//  writes the data member float
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_volume
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_volume(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    float value) {
  self->m_volume = value;
}

//  reads the data member bool
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_muted
extern "C" Q_DECL_EXPORT
bool ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer7m_muted(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->m_muted;
}

//  writes the data member bool
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_muted
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer7m_muted(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    bool value) {
  self->m_muted = value;
}

//  reads the data member int
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer11m_loopCount(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->m_loopCount;
}

//  writes the data member int
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer11m_loopCount(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    int value) {
  self->m_loopCount = value;
}

//  reads the data member bool
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_playPending
extern "C" Q_DECL_EXPORT
bool ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer13m_playPending(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->m_playPending;
}

//  writes the data member bool
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_playPending
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer13m_playPending(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    bool value) {
  self->m_playPending = value;
}

//  reads the data member QSoundEffect::Status
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_status
extern "C" Q_DECL_EXPORT
QSoundEffect::Status ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_status(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return self->m_status;
}

//  writes the data member QSoundEffect::Status
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_status(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    QSoundEffect::Status value) {
  self->m_status = value;
}

//  reads the data member QAudioDevice
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_defaultAudioDev
//      ice
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer20m_defaultAudioDevice(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return &self->m_defaultAudioDevice;
}

//  writes the data member QAudioDevice
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_defaultAudioDev
//      ice
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer20m_defaultAudioDevice(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const QAudioDevice *value) {
  self->m_defaultAudioDevice = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qsamplecache_p.h>

//  reads the data member std::shared_ptr<QRtAudioEngine>
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_player
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_player(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return new std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine>(self->m_player);
}

//  writes the data member std::shared_ptr<QRtAudioEngine>
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_player
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_player(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *value) {
  self->m_player = value ? *value : std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine>();
}

//  reads the data member SharedSamplePtr
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_sample
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSample> *ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_sample(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self) {
  return new std::shared_ptr<QSample>(self->m_sample);
}

//  writes the data member SharedSamplePtr
//      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_sample
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_sample(
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer *self,
    const std::shared_ptr<QSample> *value) {
  self->m_sample = value ? *value : std::shared_ptr<QSample>();
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> Python holds (get)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QRtAudioEngine *ritual_get_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngine(
    std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *self) {
  return self->get();
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *ritual_share_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngine(
    QtMultimediaPrivate::QRtAudioEngine *self) {
  return new std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine>(self);
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngine(
    std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> *self) {
  delete self;
}

//  a std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QSoundEffectVoice *ritual_get_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMultimediaPrivate_QSoundEffectVoice(
    std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice> *self) {
  return self->get();
}

//  a std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice> *ritual_share_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMultimediaPrivate_QSoundEffectVoice(
    QtMultimediaPrivate::QSoundEffectVoice *self) {
  return new std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice>(self);
}

//  a std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMultimediaPrivate_QSoundEffectVoice(
    std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice> *self) {
  delete self;
}

//  a std::shared_ptr<QSample> Python holds (get)
extern "C" Q_DECL_EXPORT
QSample *ritual_get_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QSample(
    std::shared_ptr<QSample> *self) {
  return self->get();
}

//  a std::shared_ptr<QSample> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSample> *ritual_share_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QSample(
    QSample *self) {
  return new std::shared_ptr<QSample>(self);
}

//  a std::shared_ptr<QSample> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QSample(
    std::shared_ptr<QSample> *self) {
  delete self;
}
