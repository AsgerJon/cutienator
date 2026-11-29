//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::QAudioInputForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate18QAudioInputForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QAudioInputForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QAudioInputForeign::~QAudioInputForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate18QAudioInputForeignD1Ev(
    QtMultimediaPrivate::QAudioInputForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QAudioInputForeign::QAudioInputForeign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QAudioInputForeign *ritual_ZN19QtMultimediaPrivate18QAudioInputForeignC1Ev() {
  return new QtMultimediaPrivate::QAudioInputForeign();
}

//  QtMultimediaPrivate::QAudioInputForeign::QAudioInputForeign(const
//      QtMultimediaPrivate::QAudioInputForeign &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QAudioInputForeign *ritual_ZN19QtMultimediaPrivate18QAudioInputForeignC1ERKS0_(
    const QtMultimediaPrivate::QAudioInputForeign *other) {
  return new QtMultimediaPrivate::QAudioInputForeign(*other);
}
