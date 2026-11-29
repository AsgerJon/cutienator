//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeocodingmanagerengine_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeocodingmanagerengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoCodingManagerEnginePrivate::QGeoCodingManagerEnginePrivate()
extern "C" Q_DECL_EXPORT
QGeoCodingManagerEnginePrivate *ritual_ZN30QGeoCodingManagerEnginePrivateC1Ev() {
  return new QGeoCodingManagerEnginePrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlocale.h>

//  reads the data member QString QGeoCodingManagerEnginePrivate::managerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QGeoCodingManagerEnginePrivate11managerName(
    QGeoCodingManagerEnginePrivate *self) {
  return new QString(self->managerName);
}

//  writes the data member QString
//      QGeoCodingManagerEnginePrivate::managerName
extern "C" Q_DECL_EXPORT
void ritual_set_30QGeoCodingManagerEnginePrivate11managerName(
    QGeoCodingManagerEnginePrivate *self,
    const QString *value) {
  self->managerName = *value;
}

//  reads the data member QLocale QGeoCodingManagerEnginePrivate::locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_30QGeoCodingManagerEnginePrivate6locale(
    QGeoCodingManagerEnginePrivate *self) {
  return &self->locale;
}

//  writes the data member QLocale QGeoCodingManagerEnginePrivate::locale
extern "C" Q_DECL_EXPORT
void ritual_set_30QGeoCodingManagerEnginePrivate6locale(
    QGeoCodingManagerEnginePrivate *self,
    const QLocale *value) {
  self->locale = *value;
}

//  reads the data member int QGeoCodingManagerEnginePrivate::managerVersion
extern "C" Q_DECL_EXPORT
int ritual_get_30QGeoCodingManagerEnginePrivate14managerVersion(
    QGeoCodingManagerEnginePrivate *self) {
  return self->managerVersion;
}

//  writes the data member int QGeoCodingManagerEnginePrivate::managerVersion
extern "C" Q_DECL_EXPORT
void ritual_set_30QGeoCodingManagerEnginePrivate14managerVersion(
    QGeoCodingManagerEnginePrivate *self,
    int value) {
  self->managerVersion = value;
}
