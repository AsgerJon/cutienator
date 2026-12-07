//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qrtaudioengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::QRtAudioEngine::PlayCommand::PlayCommand()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QRtAudioEngine::PlayCommand *ritual_ZN19QtMultimediaPrivate14QRtAudioEngine11PlayCommandC1Ev() {
  return new QtMultimediaPrivate::QRtAudioEngine::PlayCommand();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QtMultimediaPrivate::QRtAudioEngine::PlayCommand::~PlayCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate14QRtAudioEngine11PlayCommandD1Ev(
    QtMultimediaPrivate::QRtAudioEngine::PlayCommand *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member SharedVoice
//      QtMultimediaPrivate::QRtAudioEngine::PlayCommand::voice
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *ritual_get_19QtMultimediaPrivate14QRtAudioEngine11PlayCommand5voice(
    QtMultimediaPrivate::QRtAudioEngine::PlayCommand *self) {
  return new std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice>(self->voice);
}

//  writes the data member SharedVoice
//      QtMultimediaPrivate::QRtAudioEngine::PlayCommand::voice
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate14QRtAudioEngine11PlayCommand5voice(
    QtMultimediaPrivate::QRtAudioEngine::PlayCommand *self,
    const std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *value) {
  self->voice = value ? *value : std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice>();
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QRtAudioEngineVoice *ritual_get_QtMultimediaPrivate_QRtAudioEngine_PlayCommand__ssp_QtMultimediaPrivate_QRtAudioEngineVoice(
    std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *self) {
  return self->get();
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *ritual_share_QtMultimediaPrivate_QRtAudioEngine_PlayCommand__ssp_QtMultimediaPrivate_QRtAudioEngineVoice(
    QtMultimediaPrivate::QRtAudioEngineVoice *self) {
  return new std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice>(self);
}

//  a std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMultimediaPrivate_QRtAudioEngine_PlayCommand__ssp_QtMultimediaPrivate_QRtAudioEngineVoice(
    std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMultimediaPrivate::QRtAudioEngine::PlayCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_QRtAudioEngine_PlayCommand() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::QRtAudioEngine::PlayCommand>());
}
