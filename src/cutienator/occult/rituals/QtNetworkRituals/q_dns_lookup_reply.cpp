//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qdnslookup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QDnsLookupReply::setError(QDnsLookup::Error err, QString &&msg)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDnsLookupReply8setErrorEN10QDnsLookup5ErrorEO7QString(
    QDnsLookupReply *self,
    QDnsLookup::Error err,
    QString *msg) {
  self->setError(err, std::move(*msg));
}

//  void QDnsLookupReply::makeResolverSystemError(int code)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDnsLookupReply23makeResolverSystemErrorEi(
    QDnsLookupReply *self,
    int code) {
  self->makeResolverSystemError(code);
}

//  void QDnsLookupReply::makeTimeoutError()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDnsLookupReply16makeTimeoutErrorEv(QDnsLookupReply *self) {
  self->makeTimeoutError();
}

//  void QDnsLookupReply::makeDnsRcodeError(quint8 rcode)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDnsLookupReply17makeDnsRcodeErrorEh(
    QDnsLookupReply *self,
    quint8 rcode) {
  self->makeDnsRcodeError(rcode);
}

//  void QDnsLookupReply::makeInvalidReplyError(QString &&msg)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDnsLookupReply21makeInvalidReplyErrorEO7QString(
    QDnsLookupReply *self,
    QString *msg) {
  self->makeInvalidReplyError(std::move(*msg));
}

//  bool QDnsLookupReply::allAreEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QDnsLookupReply11allAreEmptyEv(
    const QDnsLookupReply *self) {
  return self->allAreEmpty();
}

//  QDnsLookupReply::~QDnsLookupReply()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDnsLookupReplyD1Ev(QDnsLookupReply *self) {
  delete self;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtCore/qstring.h>
#include <QtNetwork/qdnslookup.h>
#include <QtCore/qlist.h>

//  QDnsLookupReply::QDnsLookupReply()
extern "C" Q_DECL_EXPORT
QDnsLookupReply *ritual_ZN15QDnsLookupReplyC1Ev() {
  return new QDnsLookupReply();
}

//  QDnsLookupReply::QDnsLookupReply(const QDnsLookupReply &other)
extern "C" Q_DECL_EXPORT
QDnsLookupReply *ritual_ZN15QDnsLookupReplyC1ERKS_(
    const QDnsLookupReply *other) {
  return new QDnsLookupReply(*other);
}

//  reads the data member QDnsLookup::Error QDnsLookupReply::error
extern "C" Q_DECL_EXPORT
QDnsLookup::Error ritual_get_15QDnsLookupReply5error(QDnsLookupReply *self) {
  return self->error;
}

//  writes the data member QDnsLookup::Error QDnsLookupReply::error
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply5error(
    QDnsLookupReply *self,
    QDnsLookup::Error value) {
  self->error = value;
}

//  reads the data member bool QDnsLookupReply::authenticData
extern "C" Q_DECL_EXPORT
bool ritual_get_15QDnsLookupReply13authenticData(QDnsLookupReply *self) {
  return self->authenticData;
}

//  writes the data member bool QDnsLookupReply::authenticData
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply13authenticData(
    QDnsLookupReply *self,
    bool value) {
  self->authenticData = value;
}

//  reads the data member QString QDnsLookupReply::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QDnsLookupReply11errorString(QDnsLookupReply *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QDnsLookupReply::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply11errorString(
    QDnsLookupReply *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member QList<QDnsDomainNameRecord>
//      QDnsLookupReply::canonicalNameRecords
extern "C" Q_DECL_EXPORT
QList<QDnsDomainNameRecord> *ritual_get_15QDnsLookupReply20canonicalNameRecords(
    QDnsLookupReply *self) {
  return &self->canonicalNameRecords;
}

//  writes the data member QList<QDnsDomainNameRecord>
//      QDnsLookupReply::canonicalNameRecords
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply20canonicalNameRecords(
    QDnsLookupReply *self,
    const QList<QDnsDomainNameRecord> *value) {
  self->canonicalNameRecords = *value;
}

//  reads the data member QList<QDnsHostAddressRecord>
//      QDnsLookupReply::hostAddressRecords
extern "C" Q_DECL_EXPORT
QList<QDnsHostAddressRecord> *ritual_get_15QDnsLookupReply18hostAddressRecords(
    QDnsLookupReply *self) {
  return &self->hostAddressRecords;
}

//  writes the data member QList<QDnsHostAddressRecord>
//      QDnsLookupReply::hostAddressRecords
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply18hostAddressRecords(
    QDnsLookupReply *self,
    const QList<QDnsHostAddressRecord> *value) {
  self->hostAddressRecords = *value;
}

//  reads the data member QList<QDnsMailExchangeRecord>
//      QDnsLookupReply::mailExchangeRecords
extern "C" Q_DECL_EXPORT
QList<QDnsMailExchangeRecord> *ritual_get_15QDnsLookupReply19mailExchangeRecords(
    QDnsLookupReply *self) {
  return &self->mailExchangeRecords;
}

//  writes the data member QList<QDnsMailExchangeRecord>
//      QDnsLookupReply::mailExchangeRecords
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply19mailExchangeRecords(
    QDnsLookupReply *self,
    const QList<QDnsMailExchangeRecord> *value) {
  self->mailExchangeRecords = *value;
}

//  reads the data member QList<QDnsDomainNameRecord>
//      QDnsLookupReply::nameServerRecords
extern "C" Q_DECL_EXPORT
QList<QDnsDomainNameRecord> *ritual_get_15QDnsLookupReply17nameServerRecords(
    QDnsLookupReply *self) {
  return &self->nameServerRecords;
}

//  writes the data member QList<QDnsDomainNameRecord>
//      QDnsLookupReply::nameServerRecords
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply17nameServerRecords(
    QDnsLookupReply *self,
    const QList<QDnsDomainNameRecord> *value) {
  self->nameServerRecords = *value;
}

//  reads the data member QList<QDnsDomainNameRecord>
//      QDnsLookupReply::pointerRecords
extern "C" Q_DECL_EXPORT
QList<QDnsDomainNameRecord> *ritual_get_15QDnsLookupReply14pointerRecords(
    QDnsLookupReply *self) {
  return &self->pointerRecords;
}

//  writes the data member QList<QDnsDomainNameRecord>
//      QDnsLookupReply::pointerRecords
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply14pointerRecords(
    QDnsLookupReply *self,
    const QList<QDnsDomainNameRecord> *value) {
  self->pointerRecords = *value;
}

//  reads the data member QList<QDnsServiceRecord>
//      QDnsLookupReply::serviceRecords
extern "C" Q_DECL_EXPORT
QList<QDnsServiceRecord> *ritual_get_15QDnsLookupReply14serviceRecords(
    QDnsLookupReply *self) {
  return &self->serviceRecords;
}

//  writes the data member QList<QDnsServiceRecord>
//      QDnsLookupReply::serviceRecords
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply14serviceRecords(
    QDnsLookupReply *self,
    const QList<QDnsServiceRecord> *value) {
  self->serviceRecords = *value;
}

//  reads the data member QList<QDnsTlsAssociationRecord>
//      QDnsLookupReply::tlsAssociationRecords
extern "C" Q_DECL_EXPORT
QList<QDnsTlsAssociationRecord> *ritual_get_15QDnsLookupReply21tlsAssociationRecords(
    QDnsLookupReply *self) {
  return &self->tlsAssociationRecords;
}

//  writes the data member QList<QDnsTlsAssociationRecord>
//      QDnsLookupReply::tlsAssociationRecords
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply21tlsAssociationRecords(
    QDnsLookupReply *self,
    const QList<QDnsTlsAssociationRecord> *value) {
  self->tlsAssociationRecords = *value;
}

//  reads the data member QList<QDnsTextRecord> QDnsLookupReply::textRecords
extern "C" Q_DECL_EXPORT
QList<QDnsTextRecord> *ritual_get_15QDnsLookupReply11textRecords(
    QDnsLookupReply *self) {
  return &self->textRecords;
}

//  writes the data member QList<QDnsTextRecord> QDnsLookupReply::textRecords
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply11textRecords(
    QDnsLookupReply *self,
    const QList<QDnsTextRecord> *value) {
  self->textRecords = *value;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtNetwork/qsslconfiguration.h>

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)

#if QT_CONFIG(ssl)
//  reads the data member std::optional<QSslConfiguration>
//      QDnsLookupReply::sslConfiguration
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_get_15QDnsLookupReply16sslConfiguration(
    QDnsLookupReply *self) {
  return [](std::optional<QSslConfiguration> given) -> QSslConfiguration * {
    return given ? new QSslConfiguration(std::move(*given)) : nullptr;
  }(self->sslConfiguration);
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  writes the data member std::optional<QSslConfiguration>
//      QDnsLookupReply::sslConfiguration
extern "C" Q_DECL_EXPORT
void ritual_set_15QDnsLookupReply16sslConfiguration(
    QDnsLookupReply *self,
    const QSslConfiguration *value) {
  self->sslConfiguration = value ? std::optional<QSslConfiguration>(*value) : std::optional<QSslConfiguration>();
}
#endif  // QT_CONFIG(ssl)

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)

//  the QMetaType of QDnsLookupReply, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDnsLookupReply() {
  return new QMetaType(QMetaType::fromType<QDnsLookupReply>());
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
