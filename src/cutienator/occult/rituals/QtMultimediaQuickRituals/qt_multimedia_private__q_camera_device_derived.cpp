//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::QCameraDeviceDerived::~QCameraDeviceDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate20QCameraDeviceDerivedD1Ev(
    QtMultimediaPrivate::QCameraDeviceDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QCameraDeviceDerived::QCameraDeviceDerived()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QCameraDeviceDerived *ritual_ZN19QtMultimediaPrivate20QCameraDeviceDerivedC1Ev() {
  return new QtMultimediaPrivate::QCameraDeviceDerived();
}

//  QtMultimediaPrivate::QCameraDeviceDerived::QCameraDeviceDerived(const
//      QtMultimediaPrivate::QCameraDeviceDerived &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QCameraDeviceDerived *ritual_ZN19QtMultimediaPrivate20QCameraDeviceDerivedC1ERKS0_(
    const QtMultimediaPrivate::QCameraDeviceDerived *other) {
  return new QtMultimediaPrivate::QCameraDeviceDerived(*other);
}
