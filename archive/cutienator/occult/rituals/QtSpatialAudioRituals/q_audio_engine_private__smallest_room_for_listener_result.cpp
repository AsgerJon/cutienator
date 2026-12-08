//  Written by dev_tooling.RitualGenerator from the records of
//  QtSpatialAudio/6.12.0/QtSpatialAudio/private/qaudioengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtSpatialAudio/private/qtspatialaudioglobal_p.h>
#include <QtSpatialAudio/QtSpatialAudio>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSpatialAudio/private/qaudioengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAudioEnginePrivate::SmallestRoomForListenerResult::SmallestRoomForListen
//      erResult()
extern "C" Q_DECL_EXPORT
QAudioEnginePrivate::SmallestRoomForListenerResult *ritual_ZN19QAudioEnginePrivate29SmallestRoomForListenerResultC1Ev() {
  return new QAudioEnginePrivate::SmallestRoomForListenerResult();
}

//  reads the data member QAudioRoom *
//      QAudioEnginePrivate::SmallestRoomForListenerResult::room
extern "C" Q_DECL_EXPORT
QAudioRoom *ritual_get_19QAudioEnginePrivate29SmallestRoomForListenerResult4room(
    QAudioEnginePrivate::SmallestRoomForListenerResult *self) {
  return self->room;
}

//  writes the data member QAudioRoom *
//      QAudioEnginePrivate::SmallestRoomForListenerResult::room
extern "C" Q_DECL_EXPORT
void ritual_set_19QAudioEnginePrivate29SmallestRoomForListenerResult4room(
    QAudioEnginePrivate::SmallestRoomForListenerResult *self,
    QAudioRoom *value) {
  self->room = value;
}

//  reads the data member float
//      QAudioEnginePrivate::SmallestRoomForListenerResult::volume
extern "C" Q_DECL_EXPORT
float ritual_get_19QAudioEnginePrivate29SmallestRoomForListenerResult6volume(
    QAudioEnginePrivate::SmallestRoomForListenerResult *self) {
  return self->volume;
}

//  writes the data member float
//      QAudioEnginePrivate::SmallestRoomForListenerResult::volume
extern "C" Q_DECL_EXPORT
void ritual_set_19QAudioEnginePrivate29SmallestRoomForListenerResult6volume(
    QAudioEnginePrivate::SmallestRoomForListenerResult *self,
    float value) {
  self->volume = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QAudioEnginePrivate::SmallestRoomForListenerResult::~SmallestRoomForListe
//      nerResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAudioEnginePrivate29SmallestRoomForListenerResultD1Ev(
    QAudioEnginePrivate::SmallestRoomForListenerResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAudioEnginePrivate::SmallestRoomForListenerResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudioEnginePrivate_SmallestRoomForListenerResult() {
  return new QMetaType(QMetaType::fromType<QAudioEnginePrivate::SmallestRoomForListenerResult>());
}
