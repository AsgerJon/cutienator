//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-25: added by hand, instances of templates of the class:
//  2. Edited by hand on 2026-11-30: the getter of 'requestName' gives a copy
//  the caller owns, as the cute class takes it, not the member's address; on
//  Windows the QString in UTF-8. Kept as it is when the generator runs
//  again.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>
#include <QtCore/qlatin1stringview.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const QMetaObject *QDnsLookupRunnable::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QDnsLookupRunnable10metaObjectEv(
    const QDnsLookupRunnable *self) {
  return self->metaObject();
}

//  void *QDnsLookupRunnable::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QDnsLookupRunnable11qt_metacastEPKc(
    QDnsLookupRunnable *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDnsLookupRunnable::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QDnsLookupRunnable11qt_metacallEN11QMetaObject4CallEiPPv(
    QDnsLookupRunnable *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QDnsLookupRunnable::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDnsLookupRunnable3runEv(QDnsLookupRunnable *self) {
  self->run();
}

//  void QDnsLookupRunnable::finished(const QDnsLookupReply &reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDnsLookupRunnable8finishedERK15QDnsLookupReply(
    QDnsLookupRunnable *self,
    const QDnsLookupReply *reply) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDnsLookupRunnable")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "finished(const QDnsLookupReply &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "finished(const QDnsLookupReply &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(reply)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  QDnsLookupRunnable as the QRunnable it is built on
extern "C" Q_DECL_EXPORT
QRunnable *ritual_cast_QDnsLookupRunnable_QRunnable(
    QDnsLookupRunnable *self) {
  return static_cast<QRunnable *>(self);
}

//  QString QDnsLookupRunnable::decodeLabel<QStringView>(
//      QStringView encodedLabel)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QDnsLookupRunnable11decodeLabelI11QStringViewEE7QStringT_(
    const QString *encodedLabel) {
  return new QString(
      QDnsLookupRunnable::decodeLabel<QStringView>(
          QStringView(*encodedLabel)));
}

//  QString QDnsLookupRunnable::decodeLabel<QLatin1StringView>(
//      QLatin1StringView encodedLabel)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QDnsLookupRunnable11decodeLabelI13QLatin1StringEE7QStringT_(
    const char *encodedLabel) {
  return new QString(
      QDnsLookupRunnable::decodeLabel<QLatin1StringView>(
          QLatin1StringView(encodedLabel)));
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtCore/qbytearray.h>
#include <QtNetwork/qhostaddress.h>

//  reads the data member EncodedLabel QDnsLookupRunnable::requestName
//  Edited by hand on 2026-11-30: a copy the caller owns, as the cute
//  class takes it ('_cuteOwning'), not the member's own address; on
//  Windows, where 'EncodedLabel' is a QString, the copy is its UTF-8, as
//  the setter reads one.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QDnsLookupRunnable11requestName(
    QDnsLookupRunnable *self) {
  return new QByteArray([](const auto &member) -> QByteArray {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QString>) {
      return member.toUtf8();
    } else {
      return member;
    }
  }(self->requestName));
}

//  writes the data member EncodedLabel QDnsLookupRunnable::requestName
extern "C" Q_DECL_EXPORT
void ritual_set_18QDnsLookupRunnable11requestName(
    QDnsLookupRunnable *self,
    const QByteArray *value) {
  self->requestName = *value;
}

//  reads the data member QHostAddress QDnsLookupRunnable::nameserver
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_18QDnsLookupRunnable10nameserver(
    QDnsLookupRunnable *self) {
  return &self->nameserver;
}

//  writes the data member QHostAddress QDnsLookupRunnable::nameserver
extern "C" Q_DECL_EXPORT
void ritual_set_18QDnsLookupRunnable10nameserver(
    QDnsLookupRunnable *self,
    const QHostAddress *value) {
  self->nameserver = *value;
}

//  reads the data member QDnsLookup::Type QDnsLookupRunnable::requestType
extern "C" Q_DECL_EXPORT
QDnsLookup::Type ritual_get_18QDnsLookupRunnable11requestType(
    QDnsLookupRunnable *self) {
  return self->requestType;
}

//  writes the data member QDnsLookup::Type QDnsLookupRunnable::requestType
extern "C" Q_DECL_EXPORT
void ritual_set_18QDnsLookupRunnable11requestType(
    QDnsLookupRunnable *self,
    QDnsLookup::Type value) {
  self->requestType = value;
}

//  reads the data member quint16 QDnsLookupRunnable::port
extern "C" Q_DECL_EXPORT
quint16 ritual_get_18QDnsLookupRunnable4port(QDnsLookupRunnable *self) {
  return self->port;
}

//  writes the data member quint16 QDnsLookupRunnable::port
extern "C" Q_DECL_EXPORT
void ritual_set_18QDnsLookupRunnable4port(
    QDnsLookupRunnable *self,
    quint16 value) {
  self->port = value;
}

//  reads the data member QDnsLookup::Protocol QDnsLookupRunnable::protocol
extern "C" Q_DECL_EXPORT
QDnsLookup::Protocol ritual_get_18QDnsLookupRunnable8protocol(
    QDnsLookupRunnable *self) {
  return self->protocol;
}

//  writes the data member QDnsLookup::Protocol QDnsLookupRunnable::protocol
extern "C" Q_DECL_EXPORT
void ritual_set_18QDnsLookupRunnable8protocol(
    QDnsLookupRunnable *self,
    QDnsLookup::Protocol value) {
  self->protocol = value;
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
//      QDnsLookupRunnable::sslConfiguration
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_get_18QDnsLookupRunnable16sslConfiguration(
    QDnsLookupRunnable *self) {
  return [](std::optional<QSslConfiguration> given) -> QSslConfiguration * {
    return given ? new QSslConfiguration(std::move(*given)) : nullptr;
  }(self->sslConfiguration);
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  writes the data member std::optional<QSslConfiguration>
//      QDnsLookupRunnable::sslConfiguration
extern "C" Q_DECL_EXPORT
void ritual_set_18QDnsLookupRunnable16sslConfiguration(
    QDnsLookupRunnable *self,
    const QSslConfiguration *value) {
  self->sslConfiguration = value ? std::optional<QSslConfiguration>(*value) : std::optional<QSslConfiguration>();
}
#endif  // QT_CONFIG(ssl)

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
