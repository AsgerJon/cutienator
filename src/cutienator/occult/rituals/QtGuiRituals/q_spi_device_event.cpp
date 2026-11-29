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

//  QSpiDeviceEvent::~QSpiDeviceEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpiDeviceEventD1Ev(QSpiDeviceEvent *self) {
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

//  QSpiDeviceEvent::QSpiDeviceEvent()
extern "C" Q_DECL_EXPORT
QSpiDeviceEvent *ritual_ZN15QSpiDeviceEventC1Ev() {
  return new QSpiDeviceEvent();
}

//  QSpiDeviceEvent::QSpiDeviceEvent(const QSpiDeviceEvent &other)
extern "C" Q_DECL_EXPORT
QSpiDeviceEvent *ritual_ZN15QSpiDeviceEventC1ERKS_(
    const QSpiDeviceEvent *other) {
  return new QSpiDeviceEvent(*other);
}

//  reads the data member unsigned int QSpiDeviceEvent::type
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_15QSpiDeviceEvent4type(QSpiDeviceEvent *self) {
  return self->type;
}

//  writes the data member unsigned int QSpiDeviceEvent::type
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpiDeviceEvent4type(
    QSpiDeviceEvent *self,
    unsigned int value) {
  self->type = value;
}

//  reads the data member int QSpiDeviceEvent::id
extern "C" Q_DECL_EXPORT
int ritual_get_15QSpiDeviceEvent2id(QSpiDeviceEvent *self) {
  return self->id;
}

//  writes the data member int QSpiDeviceEvent::id
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpiDeviceEvent2id(QSpiDeviceEvent *self, int value) {
  self->id = value;
}

//  reads the data member int QSpiDeviceEvent::hardwareCode
extern "C" Q_DECL_EXPORT
int ritual_get_15QSpiDeviceEvent12hardwareCode(QSpiDeviceEvent *self) {
  return self->hardwareCode;
}

//  writes the data member int QSpiDeviceEvent::hardwareCode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpiDeviceEvent12hardwareCode(
    QSpiDeviceEvent *self,
    int value) {
  self->hardwareCode = value;
}

//  reads the data member int QSpiDeviceEvent::modifiers
extern "C" Q_DECL_EXPORT
int ritual_get_15QSpiDeviceEvent9modifiers(QSpiDeviceEvent *self) {
  return self->modifiers;
}

//  writes the data member int QSpiDeviceEvent::modifiers
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpiDeviceEvent9modifiers(
    QSpiDeviceEvent *self,
    int value) {
  self->modifiers = value;
}

//  reads the data member int QSpiDeviceEvent::timestamp
extern "C" Q_DECL_EXPORT
int ritual_get_15QSpiDeviceEvent9timestamp(QSpiDeviceEvent *self) {
  return self->timestamp;
}

//  writes the data member int QSpiDeviceEvent::timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpiDeviceEvent9timestamp(
    QSpiDeviceEvent *self,
    int value) {
  self->timestamp = value;
}

//  reads the data member QString QSpiDeviceEvent::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QSpiDeviceEvent4text(QSpiDeviceEvent *self) {
  return new QString(self->text);
}

//  writes the data member QString QSpiDeviceEvent::text
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpiDeviceEvent4text(
    QSpiDeviceEvent *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member bool QSpiDeviceEvent::isText
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSpiDeviceEvent6isText(QSpiDeviceEvent *self) {
  return self->isText;
}

//  writes the data member bool QSpiDeviceEvent::isText
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpiDeviceEvent6isText(QSpiDeviceEvent *self, bool value) {
  self->isText = value;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
