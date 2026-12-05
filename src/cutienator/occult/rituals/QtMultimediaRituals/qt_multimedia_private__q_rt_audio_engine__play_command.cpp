//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h>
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
