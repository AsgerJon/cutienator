//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlibraryinfo_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qlibraryinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLibraryInfoPrivate::LocationInfo::~LocationInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLibraryInfoPrivate12LocationInfoD1Ev(
    QLibraryInfoPrivate::LocationInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QLibraryInfoPrivate::LocationInfo::LocationInfo()
extern "C" Q_DECL_EXPORT
QLibraryInfoPrivate::LocationInfo *ritual_ZN19QLibraryInfoPrivate12LocationInfoC1Ev() {
  return new QLibraryInfoPrivate::LocationInfo();
}

//  QLibraryInfoPrivate::LocationInfo::LocationInfo(const
//      QLibraryInfoPrivate::LocationInfo &other)
extern "C" Q_DECL_EXPORT
QLibraryInfoPrivate::LocationInfo *ritual_ZN19QLibraryInfoPrivate12LocationInfoC1ERKS0_(
    const QLibraryInfoPrivate::LocationInfo *other) {
  return new QLibraryInfoPrivate::LocationInfo(*other);
}

//  reads the data member QString QLibraryInfoPrivate::LocationInfo::key
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLibraryInfoPrivate12LocationInfo3key(
    QLibraryInfoPrivate::LocationInfo *self) {
  return new QString(self->key);
}

//  writes the data member QString QLibraryInfoPrivate::LocationInfo::key
extern "C" Q_DECL_EXPORT
void ritual_set_19QLibraryInfoPrivate12LocationInfo3key(
    QLibraryInfoPrivate::LocationInfo *self,
    const QString *value) {
  self->key = *value;
}

//  reads the data member QString
//      QLibraryInfoPrivate::LocationInfo::defaultValue
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLibraryInfoPrivate12LocationInfo12defaultValue(
    QLibraryInfoPrivate::LocationInfo *self) {
  return new QString(self->defaultValue);
}

//  writes the data member QString
//      QLibraryInfoPrivate::LocationInfo::defaultValue
extern "C" Q_DECL_EXPORT
void ritual_set_19QLibraryInfoPrivate12LocationInfo12defaultValue(
    QLibraryInfoPrivate::LocationInfo *self,
    const QString *value) {
  self->defaultValue = *value;
}

//  reads the data member QString
//      QLibraryInfoPrivate::LocationInfo::fallbackKey
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLibraryInfoPrivate12LocationInfo11fallbackKey(
    QLibraryInfoPrivate::LocationInfo *self) {
  return new QString(self->fallbackKey);
}

//  writes the data member QString
//      QLibraryInfoPrivate::LocationInfo::fallbackKey
extern "C" Q_DECL_EXPORT
void ritual_set_19QLibraryInfoPrivate12LocationInfo11fallbackKey(
    QLibraryInfoPrivate::LocationInfo *self,
    const QString *value) {
  self->fallbackKey = *value;
}
