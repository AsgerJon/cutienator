//  Written by dev_tooling.RitualGenerator from the records of QtMultimedia/6
//  .12.0/QtMultimedia/private/qmultimedia_enum_to_string_converter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_enum_to_string_converter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::EnumName::~EnumName()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate8EnumNameD1Ev(
    QtMultimediaPrivate::EnumName *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::EnumName::EnumName()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::EnumName *ritual_ZN19QtMultimediaPrivate8EnumNameC1Ev() {
  return new QtMultimediaPrivate::EnumName();
}

//  QtMultimediaPrivate::EnumName::EnumName(const
//      QtMultimediaPrivate::EnumName &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::EnumName *ritual_ZN19QtMultimediaPrivate8EnumNameC1ERKS0_(
    const QtMultimediaPrivate::EnumName *other) {
  return new QtMultimediaPrivate::EnumName(*other);
}
