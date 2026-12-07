//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmultimediautils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmultimediautils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  QtMultimediaPrivate::QrcMedia::QrcMedia()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QrcMedia *ritual_ZN19QtMultimediaPrivate8QrcMediaC1Ev() {
  return new QtMultimediaPrivate::QrcMedia();
}

//  reads the data member QUrl QtMultimediaPrivate::QrcMedia::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_19QtMultimediaPrivate8QrcMedia3url(
    QtMultimediaPrivate::QrcMedia *self) {
  return &self->url;
}

//  writes the data member QUrl QtMultimediaPrivate::QrcMedia::url
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate8QrcMedia3url(
    QtMultimediaPrivate::QrcMedia *self,
    const QUrl *value) {
  self->url = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMultimediaPrivate::QrcMedia, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_QrcMedia() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::QrcMedia>());
}
