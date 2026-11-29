//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSpiEventListener::~QSpiEventListener()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSpiEventListenerD1Ev(QSpiEventListener *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtCore/qstring.h>

//  QSpiEventListener::QSpiEventListener()
extern "C" Q_DECL_EXPORT
QSpiEventListener *ritual_ZN17QSpiEventListenerC1Ev() {
  return new QSpiEventListener();
}

//  QSpiEventListener::QSpiEventListener(const QSpiEventListener &other)
extern "C" Q_DECL_EXPORT
QSpiEventListener *ritual_ZN17QSpiEventListenerC1ERKS_(
    const QSpiEventListener *other) {
  return new QSpiEventListener(*other);
}

//  reads the data member QString QSpiEventListener::listenerAddress
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSpiEventListener15listenerAddress(
    QSpiEventListener *self) {
  return new QString(self->listenerAddress);
}

//  writes the data member QString QSpiEventListener::listenerAddress
extern "C" Q_DECL_EXPORT
void ritual_set_17QSpiEventListener15listenerAddress(
    QSpiEventListener *self,
    const QString *value) {
  self->listenerAddress = *value;
}

//  reads the data member QString QSpiEventListener::eventName
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSpiEventListener9eventName(QSpiEventListener *self) {
  return new QString(self->eventName);
}

//  writes the data member QString QSpiEventListener::eventName
extern "C" Q_DECL_EXPORT
void ritual_set_17QSpiEventListener9eventName(
    QSpiEventListener *self,
    const QString *value) {
  self->eventName = *value;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
