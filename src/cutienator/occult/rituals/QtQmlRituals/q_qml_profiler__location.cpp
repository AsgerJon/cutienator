//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlprofiler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlprofiler_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>

//  QQmlProfiler::Location::Location(const QQmlSourceLocation &location,
//      const QUrl &url)
extern "C" Q_DECL_EXPORT
QQmlProfiler::Location *ritual_ZN12QQmlProfiler8LocationC1ERK18QQmlSourceLocationRK4QUrl(
    const QQmlSourceLocation *location,
    const QUrl *url) {
  return new QQmlProfiler::Location(*location, *url);
}

//  QQmlProfiler::Location::~Location()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlProfiler8LocationD1Ev(QQmlProfiler::Location *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  QQmlProfiler::Location::Location(const QQmlProfiler::Location &other)
extern "C" Q_DECL_EXPORT
QQmlProfiler::Location *ritual_ZN12QQmlProfiler8LocationC1ERKS0_(
    const QQmlProfiler::Location *other) {
  return new QQmlProfiler::Location(*other);
}

//  reads the data member QQmlSourceLocation QQmlProfiler::Location::location
extern "C" Q_DECL_EXPORT
QQmlSourceLocation *ritual_get_12QQmlProfiler8Location8location(
    QQmlProfiler::Location *self) {
  return &self->location;
}

//  writes the data member QQmlSourceLocation
//      QQmlProfiler::Location::location
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlProfiler8Location8location(
    QQmlProfiler::Location *self,
    const QQmlSourceLocation *value) {
  self->location = *value;
}

//  reads the data member QUrl QQmlProfiler::Location::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_12QQmlProfiler8Location3url(QQmlProfiler::Location *self) {
  return &self->url;
}

//  writes the data member QUrl QQmlProfiler::Location::url
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlProfiler8Location3url(
    QQmlProfiler::Location *self,
    const QUrl *value) {
  self->url = *value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QQmlProfiler::Location, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlProfiler_Location() {
  return new QMetaType(QMetaType::fromType<QQmlProfiler::Location>());
}

#endif  // !(!QT_CONFIG(qml_debug))
