//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlibraryinfo_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlibraryinfo_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLibraryInfoPrivate::LocationInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLibraryInfoPrivate_LocationInfo() {
  return new QMetaType(QMetaType::fromType<QLibraryInfoPrivate::LocationInfo>());
}
