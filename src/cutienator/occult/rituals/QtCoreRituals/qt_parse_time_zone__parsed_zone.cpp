//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtparsetimezone_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtparsetimezone_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDateTime::TransitionResolution
//      QtParseTimeZone::ParsedZone::resolveType() const
extern "C" Q_DECL_EXPORT
QDateTime::TransitionResolution ritual_ZNK15QtParseTimeZone10ParsedZone11resolveTypeEv(
    const QtParseTimeZone::ParsedZone *self) {
  return self->resolveType();
}

//  QtParseTimeZone::ParsedZone::~ParsedZone()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QtParseTimeZone10ParsedZoneD1Ev(
    QtParseTimeZone::ParsedZone *self) {
  delete self;
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)
#include <QtCore/qtimezone.h>

//  QtParseTimeZone::ParsedZone::ParsedZone()
extern "C" Q_DECL_EXPORT
QtParseTimeZone::ParsedZone *ritual_ZN15QtParseTimeZone10ParsedZoneC1Ev() {
  return new QtParseTimeZone::ParsedZone();
}

//  QtParseTimeZone::ParsedZone::ParsedZone(const QtParseTimeZone::ParsedZone
//      &other)
extern "C" Q_DECL_EXPORT
QtParseTimeZone::ParsedZone *ritual_ZN15QtParseTimeZone10ParsedZoneC1ERKS0_(
    const QtParseTimeZone::ParsedZone *other) {
  return new QtParseTimeZone::ParsedZone(*other);
}

//  reads the data member QTimeZone QtParseTimeZone::ParsedZone::zone
extern "C" Q_DECL_EXPORT
QTimeZone *ritual_get_15QtParseTimeZone10ParsedZone4zone(
    QtParseTimeZone::ParsedZone *self) {
  return &self->zone;
}

//  writes the data member QTimeZone QtParseTimeZone::ParsedZone::zone
extern "C" Q_DECL_EXPORT
void ritual_set_15QtParseTimeZone10ParsedZone4zone(
    QtParseTimeZone::ParsedZone *self,
    const QTimeZone *value) {
  self->zone = *value;
}

//  reads the data member QDateTimePrivate::DaylightStatus
//      QtParseTimeZone::ParsedZone::timeType
extern "C" Q_DECL_EXPORT
QDateTimePrivate::DaylightStatus ritual_get_15QtParseTimeZone10ParsedZone8timeType(
    QtParseTimeZone::ParsedZone *self) {
  return self->timeType;
}

//  writes the data member QDateTimePrivate::DaylightStatus
//      QtParseTimeZone::ParsedZone::timeType
extern "C" Q_DECL_EXPORT
void ritual_set_15QtParseTimeZone10ParsedZone8timeType(
    QtParseTimeZone::ParsedZone *self,
    QDateTimePrivate::DaylightStatus value) {
  self->timeType = value;
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)

//  the QMetaType of QtParseTimeZone::ParsedZone, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtParseTimeZone_ParsedZone() {
  return new QMetaType(QMetaType::fromType<QtParseTimeZone::ParsedZone>());
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)
