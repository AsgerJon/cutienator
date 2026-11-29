//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::QMediaFormatDerived::~QMediaFormatDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate19QMediaFormatDerivedD1Ev(
    QtMultimediaPrivate::QMediaFormatDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QMediaFormatDerived::QMediaFormatDerived()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaFormatDerived *ritual_ZN19QtMultimediaPrivate19QMediaFormatDerivedC1Ev() {
  return new QtMultimediaPrivate::QMediaFormatDerived();
}

//  QtMultimediaPrivate::QMediaFormatDerived::QMediaFormatDerived(const
//      QtMultimediaPrivate::QMediaFormatDerived &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaFormatDerived *ritual_ZN19QtMultimediaPrivate19QMediaFormatDerivedC1ERKS0_(
    const QtMultimediaPrivate::QMediaFormatDerived *other) {
  return new QtMultimediaPrivate::QMediaFormatDerived(*other);
}
