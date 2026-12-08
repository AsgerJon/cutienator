//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qrtaudioengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QtMultimediaPrivate::QRtAudioEngine::VisitCommand::~VisitCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate14QRtAudioEngine12VisitCommandD1Ev(
    QtMultimediaPrivate::QRtAudioEngine::VisitCommand *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMultimediaPrivate::QRtAudioEngine::VisitCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_QRtAudioEngine_VisitCommand() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::QRtAudioEngine::VisitCommand>());
}
