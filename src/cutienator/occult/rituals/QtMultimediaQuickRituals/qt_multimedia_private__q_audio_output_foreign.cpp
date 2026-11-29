//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::QAudioOutputForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate19QAudioOutputForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QAudioOutputForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QAudioOutputForeign::~QAudioOutputForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate19QAudioOutputForeignD1Ev(
    QtMultimediaPrivate::QAudioOutputForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QAudioOutputForeign::QAudioOutputForeign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QAudioOutputForeign *ritual_ZN19QtMultimediaPrivate19QAudioOutputForeignC1Ev() {
  return new QtMultimediaPrivate::QAudioOutputForeign();
}

//  QtMultimediaPrivate::QAudioOutputForeign::QAudioOutputForeign(const
//      QtMultimediaPrivate::QAudioOutputForeign &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QAudioOutputForeign *ritual_ZN19QtMultimediaPrivate19QAudioOutputForeignC1ERKS0_(
    const QtMultimediaPrivate::QAudioOutputForeign *other) {
  return new QtMultimediaPrivate::QAudioOutputForeign(*other);
}
