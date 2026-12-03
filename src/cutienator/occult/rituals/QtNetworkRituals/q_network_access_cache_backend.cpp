//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkaccesscachebackend_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qnetworkaccesscachebackend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qsslconfiguration.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkaccesscachebackend_p.h>
#include <QtNetwork/qabstractnetworkcache.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qdir.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qhash.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/network/access/qnetworkaccesscachebackend.cpp, line 27, as _ZN26QNetworkAccessCacheBackend4openEv
inline void QNetworkAccessCacheBackend::open()
{
    if (operation() != QNetworkAccessManager::GetOperation || !sendCacheContents()) {
        QString msg = QCoreApplication::translate("QNetworkAccessCacheBackend", "Error opening %1")
                                                .arg(this->url().toString());
        error(QNetworkReply::ContentNotFoundError, msg);
    } else {
        setAttribute(QNetworkRequest::SourceIsFromCacheAttribute, true);
    }
    finished();
}

//  from src/network/access/qnetworkaccesscachebackend.cpp, line 104, as _ZN26QNetworkAccessCacheBackend4readEPcx
inline qint64 QNetworkAccessCacheBackend::read(char *data, qint64 maxlen)
{
    return device ? device->read(data, maxlen) : qint64(0);
}

//  from src/network/access/qnetworkaccesscachebackend.cpp, line 97, as _ZN26QNetworkAccessCacheBackend5closeEv
inline void QNetworkAccessCacheBackend::close() { }

//  from src/network/access/qnetworkaccesscachebackend.cpp, line 91, as _ZN26QNetworkAccessCacheBackend5startEv
inline bool QNetworkAccessCacheBackend::start()
{
    open();
    return true;
}

//  from src/network/access/qnetworkaccesscachebackend.cpp, line 99, as _ZNK26QNetworkAccessCacheBackend14bytesAvailableEv
inline qint64 QNetworkAccessCacheBackend::bytesAvailable() const
{
    return device ? device->bytesAvailable() : qint64(0);
}

//  from src/network/access/qnetworkaccesscachebackend.cpp, line 18, as _ZN26QNetworkAccessCacheBackendC1Ev
inline QNetworkAccessCacheBackend::QNetworkAccessCacheBackend()
    : QNetworkAccessBackend(QNetworkAccessBackend::TargetType::Local)
{
}

//  from src/network/access/qnetworkaccesscachebackend.cpp, line 23, as _ZN26QNetworkAccessCacheBackendD1Ev
inline QNetworkAccessCacheBackend::~QNetworkAccessCacheBackend()
{
}

//  from src/network/access/qnetworkaccesscachebackend.cpp, line 39, as _ZN26QNetworkAccessCacheBackend17sendCacheContentsEv
inline bool QNetworkAccessCacheBackend::sendCacheContents()
{
    setCachingEnabled(false);
    QAbstractNetworkCache *nc = networkCache();
    if (!nc)
        return false;

    QNetworkCacheMetaData item = nc->metaData(url());
    if (!item.isValid())
        return false;

    QNetworkCacheMetaData::AttributesMap attributes = item.attributes();
    setAttribute(QNetworkRequest::HttpStatusCodeAttribute,
                 attributes.value(QNetworkRequest::HttpStatusCodeAttribute));
    setAttribute(QNetworkRequest::HttpReasonPhraseAttribute,
                 attributes.value(QNetworkRequest::HttpReasonPhraseAttribute));

    // set the headers
    auto headers = item.headers();
    const auto cacheControlValue = QLatin1StringView(
            headers.value(QHttpHeaders::WellKnownHeader::CacheControl));
    // RFC 9111 Section 5.2 Cache Control
    if (cacheControlValue.contains("must-revalidate"_L1, Qt::CaseInsensitive)
        || cacheControlValue.contains("no-cache"_L1, Qt::CaseInsensitive)) {
        return false;
    }
    setHeaders(std::move(headers));

    // handle a possible redirect
    QVariant redirectionTarget = attributes.value(QNetworkRequest::RedirectionTargetAttribute);
    if (redirectionTarget.isValid()) {
        setAttribute(QNetworkRequest::RedirectionTargetAttribute, redirectionTarget);
        redirectionRequested(redirectionTarget.toUrl());
    }

    // signal we're open
    metaDataChanged();

    if (operation() == QNetworkAccessManager::GetOperation) {
        device = nc->data(url());
        if (!device)
            return false;
        device->setParent(this);
        readyRead();
    }

#if defined(QNETWORKACCESSCACHEBACKEND_DEBUG)
    qDebug() << "Successfully sent cache:" << url();
#endif
    return true;
}
//  -----------------------------------------------------------------------

//  A QNetworkAccessCacheBackend that Python can take functions over in. Every QNetworkAccessCacheBackend
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQNetworkAccessCacheBackendCall0)(const void *, int *);
typedef void (*CuteQNetworkAccessCacheBackendCall1)(const void *, int *);
typedef bool (*CuteQNetworkAccessCacheBackendCall2)(const void *, int *);
typedef qint64 (*CuteQNetworkAccessCacheBackendCall3)(const void *, int *);
typedef qint64 (*CuteQNetworkAccessCacheBackendCall4)(const void *, char *, qint64, int *);
#if QT_CONFIG(ssl)
typedef void (*CuteQNetworkAccessCacheBackendCall5)(const void *, const QSslConfiguration *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef const QSslConfiguration * (*CuteQNetworkAccessCacheBackendCall6)(const void *, int *);
#endif  // QT_CONFIG(ssl)
typedef void (*CuteQNetworkAccessCacheBackendCall7)(const void *, int *);
typedef void (*CuteQNetworkAccessCacheBackendCall8)(const void *, const QList<QSslError> *, int *);
typedef const QByteArrayView * (*CuteQNetworkAccessCacheBackendCall9)(const void *, int *);
typedef void (*CuteQNetworkAccessCacheBackendCall10)(const void *, qint64, int *);
typedef bool (*CuteQNetworkAccessCacheBackendCall11)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkAccessCacheBackendCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkAccessCacheBackendCall13)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessCacheBackendCall14)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessCacheBackendCall15)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessCacheBackendCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessCacheBackendCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessCacheBackendCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNetworkAccessCacheBackend : public QNetworkAccessCacheBackend {
public:
  using QNetworkAccessCacheBackend::QNetworkAccessCacheBackend;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend4openEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend5closeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend5startEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QNetworkAccessBackend14bytesAvailableEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend4readEPcx")) {
      taken[4] = call;
      return true;
    }
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend19setSslConfigurationERK17QSslConfiguration")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZNK21QNetworkAccessBackend16sslConfigurationEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend15ignoreSslErrorsEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend15ignoreSslErrorsERK5QListI9QSslErrorE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend11readPointerEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend18advanceReadPointerEx")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend10wantToReadEv")) {
      taken[11] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QNetworkAccessCacheBackend::open()
  void open() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall0 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessCacheBackend::open();
  }

  //  void QNetworkAccessCacheBackend::close()
  void close() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall1 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessCacheBackend::close();
  }

  //  bool QNetworkAccessCacheBackend::start()
  bool start() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall2 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkAccessCacheBackend::start();
  }

  //  qint64 QNetworkAccessCacheBackend::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall3 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall3>(taken[3]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkAccessCacheBackend::bytesAvailable();
  }

  //  qint64 QNetworkAccessCacheBackend::read(char *data, qint64 maxlen)
  qint64 read(char *data, qint64 maxlen) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall4 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall4>(taken[4]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkAccessCacheBackend::read(data, maxlen);
  }

#if QT_CONFIG(ssl)
  //  void QNetworkAccessBackend::setSslConfiguration(const
  //      QSslConfiguration &configuration)
  void setSslConfiguration(const QSslConfiguration &configuration) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall5 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall5>(taken[5]);
      cuteCall(this, &configuration, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessBackend::setSslConfiguration(configuration);
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  QSslConfiguration QNetworkAccessBackend::sslConfiguration() const
  QSslConfiguration sslConfiguration() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall6 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall6>(taken[6]);
      const QSslConfiguration * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNetworkAccessBackend::sslConfiguration();
  }
#endif  // QT_CONFIG(ssl)

  //  void QNetworkAccessBackend::ignoreSslErrors()
  void ignoreSslErrors() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall7 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessBackend::ignoreSslErrors();
  }

  //  void QNetworkAccessBackend::ignoreSslErrors(const QList<QSslError>
  //      &errors)
  void ignoreSslErrors(const QList<QSslError> &errors) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall8 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall8>(taken[8]);
      cuteCall(this, &errors, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessBackend::ignoreSslErrors(errors);
  }

  //  QByteArrayView QNetworkAccessBackend::readPointer()
  QByteArrayView readPointer() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall9 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall9>(taken[9]);
      const QByteArrayView * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNetworkAccessBackend::readPointer();
  }

  //  void QNetworkAccessBackend::advanceReadPointer(qint64 distance)
  void advanceReadPointer(qint64 distance) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall10 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall10>(taken[10]);
      cuteCall(this, distance, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessBackend::advanceReadPointer(distance);
  }

  //  bool QNetworkAccessBackend::wantToRead()
  bool wantToRead() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall11 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkAccessBackend::wantToRead();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall12 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall13 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall14 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall15 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall16 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall17 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall17>(taken[17]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQNetworkAccessCacheBackendCall18 cuteCall = reinterpret_cast<CuteQNetworkAccessCacheBackendCall18>(taken[18]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QNetworkAccessCacheBackend::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QNetworkAccessCacheBackend::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QNetworkAccessCacheBackend::QNetworkAccessCacheBackend()
extern "C" Q_DECL_EXPORT
QNetworkAccessCacheBackend *ritual_ZN26QNetworkAccessCacheBackendC1Ev() {
  return new CuteQNetworkAccessCacheBackend();
}

//  QNetworkAccessCacheBackend::~QNetworkAccessCacheBackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QNetworkAccessCacheBackendD1Ev(
    QNetworkAccessCacheBackend *self) {
  delete self;
}

//  void QNetworkAccessCacheBackend::open()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QNetworkAccessCacheBackend4openEv(
    QNetworkAccessCacheBackend *self) {
  self->open();
}

//  void QNetworkAccessCacheBackend::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QNetworkAccessCacheBackend5closeEv(
    QNetworkAccessCacheBackend *self) {
  self->close();
}

//  bool QNetworkAccessCacheBackend::start()
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QNetworkAccessCacheBackend5startEv(
    QNetworkAccessCacheBackend *self) {
  return self->start();
}

//  qint64 QNetworkAccessCacheBackend::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK26QNetworkAccessCacheBackend14bytesAvailableEv(
    const QNetworkAccessCacheBackend *self) {
  return self->bytesAvailable();
}

//  qint64 QNetworkAccessCacheBackend::read(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN26QNetworkAccessCacheBackend4readEPcx(
    QNetworkAccessCacheBackend *self,
    char *data,
    qint64 maxlen) {
  return self->read(data, maxlen);
}

//  bool QNetworkAccessCacheBackend::sendCacheContents()
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QNetworkAccessCacheBackend17sendCacheContentsEv(
    QNetworkAccessCacheBackend *self) {
  return self->sendCacheContents();
}

//  a Python function taken by a CuteQNetworkAccessCacheBackend, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNetworkAccessCacheBackend(
    QNetworkAccessCacheBackend *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNetworkAccessCacheBackend *>(self)->take(key, call);
}

//  the method list moc wrote for QNetworkAccessCacheBackend, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNetworkAccessCacheBackend() {
  return &QNetworkAccessCacheBackend::staticMetaObject;
}

//  void QNetworkAccessCacheBackend::open()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QNetworkAccessCacheBackend4openEv(
    QNetworkAccessCacheBackend *self) {
  self->QNetworkAccessCacheBackend::open();
}

//  void QNetworkAccessCacheBackend::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QNetworkAccessCacheBackend5closeEv(
    QNetworkAccessCacheBackend *self) {
  self->QNetworkAccessCacheBackend::close();
}

//  bool QNetworkAccessCacheBackend::start()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN26QNetworkAccessCacheBackend5startEv(
    QNetworkAccessCacheBackend *self) {
  return self->QNetworkAccessCacheBackend::start();
}

//  qint64 QNetworkAccessCacheBackend::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK26QNetworkAccessCacheBackend14bytesAvailableEv(
    const QNetworkAccessCacheBackend *self) {
  return self->QNetworkAccessCacheBackend::bytesAvailable();
}

//  qint64 QNetworkAccessCacheBackend::read(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN26QNetworkAccessCacheBackend4readEPcx(
    QNetworkAccessCacheBackend *self,
    char *data,
    qint64 maxlen) {
  return self->QNetworkAccessCacheBackend::read(data, maxlen);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QIODevice * QNetworkAccessCacheBackend::device
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_26QNetworkAccessCacheBackend6device(
    QNetworkAccessCacheBackend *self) {
  return self->device;
}

//  writes the data member QIODevice * QNetworkAccessCacheBackend::device
extern "C" Q_DECL_EXPORT
void ritual_set_26QNetworkAccessCacheBackend6device(
    QNetworkAccessCacheBackend *self,
    QIODevice *value) {
  self->device = value;
}
