//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::QRtAudioEngine::StopNotification::StopNotification()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QRtAudioEngine::StopNotification *ritual_ZN19QtMultimediaPrivate14QRtAudioEngine16StopNotificationC1Ev() {
  return new QtMultimediaPrivate::QRtAudioEngine::StopNotification();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QtMultimediaPrivate::QRtAudioEngine::StopNotification::~StopNotification(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate14QRtAudioEngine16StopNotificationD1Ev(
    QtMultimediaPrivate::QRtAudioEngine::StopNotification *self) {
  delete self;
}
