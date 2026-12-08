//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkinterface_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if !defined(QT_NO_NETWORKINTERFACE)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkinterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QNetworkAddressEntryPrivate::~QNetworkAddressEntryPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNetworkAddressEntryPrivateD1Ev(
    QNetworkAddressEntryPrivate *self) {
  delete self;
}

#endif  // !defined(QT_NO_NETWORKINTERFACE)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_NETWORKINTERFACE)
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtNetwork/private/qhostaddress_p.h>

//  QNetworkAddressEntryPrivate::QNetworkAddressEntryPrivate()
extern "C" Q_DECL_EXPORT
QNetworkAddressEntryPrivate *ritual_ZN27QNetworkAddressEntryPrivateC1Ev() {
  return new QNetworkAddressEntryPrivate();
}

//  QNetworkAddressEntryPrivate::QNetworkAddressEntryPrivate(const
//      QNetworkAddressEntryPrivate &other)
extern "C" Q_DECL_EXPORT
QNetworkAddressEntryPrivate *ritual_ZN27QNetworkAddressEntryPrivateC1ERKS_(
    const QNetworkAddressEntryPrivate *other) {
  return new QNetworkAddressEntryPrivate(*other);
}

//  reads the data member QHostAddress QNetworkAddressEntryPrivate::address
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_27QNetworkAddressEntryPrivate7address(
    QNetworkAddressEntryPrivate *self) {
  return &self->address;
}

//  writes the data member QHostAddress QNetworkAddressEntryPrivate::address
extern "C" Q_DECL_EXPORT
void ritual_set_27QNetworkAddressEntryPrivate7address(
    QNetworkAddressEntryPrivate *self,
    const QHostAddress *value) {
  self->address = *value;
}

//  reads the data member QHostAddress QNetworkAddressEntryPrivate::broadcast
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_27QNetworkAddressEntryPrivate9broadcast(
    QNetworkAddressEntryPrivate *self) {
  return &self->broadcast;
}

//  writes the data member QHostAddress
//      QNetworkAddressEntryPrivate::broadcast
extern "C" Q_DECL_EXPORT
void ritual_set_27QNetworkAddressEntryPrivate9broadcast(
    QNetworkAddressEntryPrivate *self,
    const QHostAddress *value) {
  self->broadcast = *value;
}

//  reads the data member QDeadlineTimer
//      QNetworkAddressEntryPrivate::preferredLifetime
extern "C" Q_DECL_EXPORT
QDeadlineTimer *ritual_get_27QNetworkAddressEntryPrivate17preferredLifetime(
    QNetworkAddressEntryPrivate *self) {
  return &self->preferredLifetime;
}

//  writes the data member QDeadlineTimer
//      QNetworkAddressEntryPrivate::preferredLifetime
extern "C" Q_DECL_EXPORT
void ritual_set_27QNetworkAddressEntryPrivate17preferredLifetime(
    QNetworkAddressEntryPrivate *self,
    const QDeadlineTimer *value) {
  self->preferredLifetime = *value;
}

//  reads the data member QDeadlineTimer
//      QNetworkAddressEntryPrivate::validityLifetime
extern "C" Q_DECL_EXPORT
QDeadlineTimer *ritual_get_27QNetworkAddressEntryPrivate16validityLifetime(
    QNetworkAddressEntryPrivate *self) {
  return &self->validityLifetime;
}

//  writes the data member QDeadlineTimer
//      QNetworkAddressEntryPrivate::validityLifetime
extern "C" Q_DECL_EXPORT
void ritual_set_27QNetworkAddressEntryPrivate16validityLifetime(
    QNetworkAddressEntryPrivate *self,
    const QDeadlineTimer *value) {
  self->validityLifetime = *value;
}

//  reads the data member QNetmask QNetworkAddressEntryPrivate::netmask
extern "C" Q_DECL_EXPORT
QNetmask *ritual_get_27QNetworkAddressEntryPrivate7netmask(
    QNetworkAddressEntryPrivate *self) {
  return &self->netmask;
}

//  writes the data member QNetmask QNetworkAddressEntryPrivate::netmask
extern "C" Q_DECL_EXPORT
void ritual_set_27QNetworkAddressEntryPrivate7netmask(
    QNetworkAddressEntryPrivate *self,
    const QNetmask *value) {
  self->netmask = *value;
}

//  reads the data member bool QNetworkAddressEntryPrivate::lifetimeKnown
extern "C" Q_DECL_EXPORT
bool ritual_get_27QNetworkAddressEntryPrivate13lifetimeKnown(
    QNetworkAddressEntryPrivate *self) {
  return self->lifetimeKnown;
}

//  writes the data member bool QNetworkAddressEntryPrivate::lifetimeKnown
extern "C" Q_DECL_EXPORT
void ritual_set_27QNetworkAddressEntryPrivate13lifetimeKnown(
    QNetworkAddressEntryPrivate *self,
    bool value) {
  self->lifetimeKnown = value;
}

//  reads the data member QNetworkAddressEntry::DnsEligibilityStatus
//      QNetworkAddressEntryPrivate::dnsEligibility
extern "C" Q_DECL_EXPORT
QNetworkAddressEntry::DnsEligibilityStatus ritual_get_27QNetworkAddressEntryPrivate14dnsEligibility(
    QNetworkAddressEntryPrivate *self) {
  return self->dnsEligibility;
}

//  writes the data member QNetworkAddressEntry::DnsEligibilityStatus
//      QNetworkAddressEntryPrivate::dnsEligibility
extern "C" Q_DECL_EXPORT
void ritual_set_27QNetworkAddressEntryPrivate14dnsEligibility(
    QNetworkAddressEntryPrivate *self,
    QNetworkAddressEntry::DnsEligibilityStatus value) {
  self->dnsEligibility = value;
}

#endif  // !defined(QT_NO_NETWORKINTERFACE)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_NETWORKINTERFACE)

//  the QMetaType of QNetworkAddressEntryPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNetworkAddressEntryPrivate() {
  return new QMetaType(QMetaType::fromType<QNetworkAddressEntryPrivate>());
}

#endif  // !defined(QT_NO_NETWORKINTERFACE)
