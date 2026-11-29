//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::QAudioDeviceDerived::~QAudioDeviceDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate19QAudioDeviceDerivedD1Ev(
    QtMultimediaPrivate::QAudioDeviceDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QAudioDeviceDerived::QAudioDeviceDerived()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QAudioDeviceDerived *ritual_ZN19QtMultimediaPrivate19QAudioDeviceDerivedC1Ev() {
  return new QtMultimediaPrivate::QAudioDeviceDerived();
}

//  QtMultimediaPrivate::QAudioDeviceDerived::QAudioDeviceDerived(const
//      QtMultimediaPrivate::QAudioDeviceDerived &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QAudioDeviceDerived *ritual_ZN19QtMultimediaPrivate19QAudioDeviceDerivedC1ERKS0_(
    const QtMultimediaPrivate::QAudioDeviceDerived *other) {
  return new QtMultimediaPrivate::QAudioDeviceDerived(*other);
}
