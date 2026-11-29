//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qarraydata.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qarraydata.h>

//  CutResult QtPrivate::QContainerImplHelper::mid(qsizetype originalLength,
//      qsizetype *_position, qsizetype *_length)
extern "C" Q_DECL_EXPORT
QtPrivate::QContainerImplHelper::CutResult ritual_ZN9QtPrivate20QContainerImplHelper3midExPxS1_(
    qsizetype originalLength,
    qsizetype *_position,
    qsizetype *_length) {
  return QtPrivate::QContainerImplHelper::mid(
      originalLength,
      _position,
      _length);
}

//  QtPrivate::QContainerImplHelper::~QContainerImplHelper()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate20QContainerImplHelperD1Ev(
    QtPrivate::QContainerImplHelper *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QContainerImplHelper::QContainerImplHelper()
extern "C" Q_DECL_EXPORT
QtPrivate::QContainerImplHelper *ritual_ZN9QtPrivate20QContainerImplHelperC1Ev() {
  return new QtPrivate::QContainerImplHelper();
}

//  QtPrivate::QContainerImplHelper::QContainerImplHelper(const
//      QtPrivate::QContainerImplHelper &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QContainerImplHelper *ritual_ZN9QtPrivate20QContainerImplHelperC1ERKS0_(
    const QtPrivate::QContainerImplHelper *other) {
  return new QtPrivate::QContainerImplHelper(*other);
}
