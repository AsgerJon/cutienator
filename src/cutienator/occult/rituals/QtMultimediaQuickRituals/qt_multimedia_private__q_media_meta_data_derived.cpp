//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::QMediaMetaDataDerived::~QMediaMetaDataDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate21QMediaMetaDataDerivedD1Ev(
    QtMultimediaPrivate::QMediaMetaDataDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QMediaMetaDataDerived::QMediaMetaDataDerived()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaMetaDataDerived *ritual_ZN19QtMultimediaPrivate21QMediaMetaDataDerivedC1Ev() {
  return new QtMultimediaPrivate::QMediaMetaDataDerived();
}

//  QtMultimediaPrivate::QMediaMetaDataDerived::QMediaMetaDataDerived(const
//      QtMultimediaPrivate::QMediaMetaDataDerived &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaMetaDataDerived *ritual_ZN19QtMultimediaPrivate21QMediaMetaDataDerivedC1ERKS0_(
    const QtMultimediaPrivate::QMediaMetaDataDerived *other) {
  return new QtMultimediaPrivate::QMediaMetaDataDerived(*other);
}
