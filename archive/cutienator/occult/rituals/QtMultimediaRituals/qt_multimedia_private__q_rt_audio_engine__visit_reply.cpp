//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qrtaudioengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::QRtAudioEngine::VisitReply::VisitReply()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QRtAudioEngine::VisitReply *ritual_ZN19QtMultimediaPrivate14QRtAudioEngine10VisitReplyC1Ev() {
  return new QtMultimediaPrivate::QRtAudioEngine::VisitReply();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QtMultimediaPrivate::QRtAudioEngine::VisitReply::~VisitReply()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate14QRtAudioEngine10VisitReplyD1Ev(
    QtMultimediaPrivate::QRtAudioEngine::VisitReply *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMultimediaPrivate::QRtAudioEngine::VisitReply, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_QRtAudioEngine_VisitReply() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::QRtAudioEngine::VisitReply>());
}
