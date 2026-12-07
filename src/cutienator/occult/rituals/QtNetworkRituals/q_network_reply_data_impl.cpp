//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkreplydataimpl_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QNetworkReplyDataImpl' is
//  pasted in, cut from what the moc of Qt 6.12.0 writes for its header: Qt's
//  library keeps it to itself; added are 2 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkreplydataimpl_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtNetwork/qnetworkrequest.h>
#include <QtNetwork/qsslconfiguration.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtNetwork/QNetworkRequest>
#include <QtNetwork/QNetworkAccessManager>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtNetwork/private/qnetworkreplydataimpl_p.h>
#include <QtCore/private/qdataurl_p.h>
#include <QtCore/QCoreApplication>
#include <QtCore/QMetaObject>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/qnetworkreply.h>
#include <QtNetwork/private/qnetworkreply_p.h>
#include <QtNetwork/qsslconfiguration.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtNetwork__QNetworkReplyDataImpl.cpp, line 1, as moc:QNetworkReplyDataImpl
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN21QNetworkReplyDataImplE_t {};
} // unnamed namespace

template <> constexpr inline auto QNetworkReplyDataImpl::qt_create_metaobjectdata<qt_meta_tag_ZN21QNetworkReplyDataImplE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QNetworkReplyDataImpl"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QNetworkReplyDataImpl, qt_meta_tag_ZN21QNetworkReplyDataImplE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QNetworkReplyDataImpl::staticMetaObject = { {
    QMetaObject::SuperData::link<QNetworkReply::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN21QNetworkReplyDataImplE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN21QNetworkReplyDataImplE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN21QNetworkReplyDataImplE_t>.metaTypes,
    nullptr
} };

void QNetworkReplyDataImpl::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QNetworkReplyDataImpl *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QNetworkReplyDataImpl::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QNetworkReplyDataImpl::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN21QNetworkReplyDataImplE_t>.strings))
        return static_cast<void*>(this);
    return QNetworkReply::qt_metacast(_clname);
}

int QNetworkReplyDataImpl::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QNetworkReply::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from src/network/access/qnetworkreplydataimpl.cpp, line 70, as _ZN21QNetworkReplyDataImpl5abortEv
inline void QNetworkReplyDataImpl::abort()
{
    QNetworkReply::close();
}

//  from src/network/access/qnetworkreplydataimpl.cpp, line 65, as _ZN21QNetworkReplyDataImpl5closeEv
inline void QNetworkReplyDataImpl::close()
{
    QNetworkReply::close();
}

//  from src/network/access/qnetworkreplydataimpl.cpp, line 95, as _ZN21QNetworkReplyDataImpl8readDataEPcx
inline qint64 QNetworkReplyDataImpl::readData(char *data, qint64 maxlen)
{
    Q_D(QNetworkReplyDataImpl);

    // TODO idea:
    // Instead of decoding the whole data into new memory, we could decode on demand.
    // Note that this might be tricky to do.

    return d->decodedData.read(data, maxlen);
}

//  from src/network/access/qnetworkreplydataimpl.cpp, line 81, as _ZNK21QNetworkReplyDataImpl12isSequentialEv
inline bool QNetworkReplyDataImpl::isSequential () const
{
    return true;
}

//  from src/network/access/qnetworkreplydataimpl.cpp, line 75, as _ZNK21QNetworkReplyDataImpl14bytesAvailableEv
inline qint64 QNetworkReplyDataImpl::bytesAvailable() const
{
    Q_D(const QNetworkReplyDataImpl);
    return QNetworkReply::bytesAvailable() + d->decodedData.bytesAvailable();
}

//  from src/network/access/qnetworkreplydataimpl.cpp, line 86, as _ZNK21QNetworkReplyDataImpl4sizeEv
inline qint64 QNetworkReplyDataImpl::size() const
{
    Q_D(const QNetworkReplyDataImpl);
    return d->decodedData.size();
}

//  from src/network/access/qnetworkreplydataimpl.cpp, line 12, as _ZN28QNetworkReplyDataImplPrivateC1Ev
inline QNetworkReplyDataImplPrivate::QNetworkReplyDataImplPrivate()
    : QNetworkReplyPrivate()
{
}

//  from src/network/access/qnetworkreply.cpp, line 17, as _ZN20QNetworkReplyPrivateC2Ev
inline QNetworkReplyPrivate::QNetworkReplyPrivate()
    : readBufferMaxSize(0),
      emitAllUploadProgressSignals(false),
      operation(QNetworkAccessManager::UnknownOperation),
      errorCode(QNetworkReply::NoError)
    , isFinished(false)
{
    // set the default attribute values
    attributes.insert(QNetworkRequest::ConnectionEncryptedAttribute, false);
}

//  from src/network/access/qnetworkreplydataimpl.cpp, line 17, as _ZN28QNetworkReplyDataImplPrivateD1Ev
inline QNetworkReplyDataImplPrivate::~QNetworkReplyDataImplPrivate()
{
}

//  from src/network/access/qnetworkreplydataimpl.cpp, line 25, as _ZN21QNetworkReplyDataImplC1EP7QObjectRK15QNetworkRequestN21QNetworkAccessManager9OperationE
inline QNetworkReplyDataImpl::QNetworkReplyDataImpl(QObject *parent, const QNetworkRequest &req, const QNetworkAccessManager::Operation op)
    : QNetworkReply(*new QNetworkReplyDataImplPrivate(), parent)
{
    Q_D(QNetworkReplyDataImpl);
    setRequest(req);
    setUrl(req.url());
    setOperation(op);
    setFinished(true);
    QNetworkReply::open(QIODevice::ReadOnly);

    QUrl url = req.url();
    QString mimeType;
    QByteArray payload;
    if (qDecodeDataUrl(url, mimeType, payload)) {
        qint64 size = payload.size();
        auto h = headers();
        h.replaceOrAppend(QHttpHeaders::WellKnownHeader::ContentType, mimeType);
        h.replaceOrAppend(QHttpHeaders::WellKnownHeader::ContentLength, QByteArray::number(size));
        setHeaders(std::move(h));

        QMetaObject::invokeMethod(this, "metaDataChanged", Qt::QueuedConnection);

        d->decodedData.setData(payload);
        d->decodedData.open(QIODevice::ReadOnly);

        QMetaObject::invokeMethod(this, "downloadProgress", Qt::QueuedConnection,
                                  Q_ARG(qint64,size), Q_ARG(qint64, size));
        QMetaObject::invokeMethod(this, "readyRead", Qt::QueuedConnection);
        QMetaObject::invokeMethod(this, "finished", Qt::QueuedConnection);
    } else {
        // something wrong with this URI
        const QString msg = QCoreApplication::translate("QNetworkAccessDataBackend",
                                                        "Invalid URI: %1").arg(url.toString());
        setError(QNetworkReply::ProtocolFailure, msg);
        QMetaObject::invokeMethod(this, "errorOccurred", Qt::QueuedConnection,
                                  Q_ARG(QNetworkReply::NetworkError, QNetworkReply::ProtocolFailure));
        QMetaObject::invokeMethod(this, "finished", Qt::QueuedConnection);
    }
}

//  from src/network/access/qnetworkreplydataimpl.cpp, line 21, as _ZN21QNetworkReplyDataImplD1Ev
inline QNetworkReplyDataImpl::~QNetworkReplyDataImpl()
{
}
//  -----------------------------------------------------------------------

//  A QNetworkReplyDataImpl that Python can take functions over in. Every QNetworkReplyDataImpl
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQNetworkReplyDataImplCall0)(const void *, int *);
typedef void (*CuteQNetworkReplyDataImplCall1)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyDataImplCall2)(const void *, int *);
typedef bool (*CuteQNetworkReplyDataImplCall3)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyDataImplCall4)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyDataImplCall5)(const void *, char *, qint64, int *);
typedef void (*CuteQNetworkReplyDataImplCall6)(const void *, qint64, int *);
typedef void (*CuteQNetworkReplyDataImplCall7)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyDataImplCall8)(const void *, const char *, qint64, int *);
#if QT_CONFIG(ssl)
typedef void (*CuteQNetworkReplyDataImplCall9)(const void *, QSslConfiguration *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQNetworkReplyDataImplCall10)(const void *, const QSslConfiguration *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQNetworkReplyDataImplCall11)(const void *, const QList<QSslError> *, int *);
#endif  // QT_CONFIG(ssl)
typedef bool (*CuteQNetworkReplyDataImplCall12)(const void *, int, int *);
typedef qint64 (*CuteQNetworkReplyDataImplCall13)(const void *, int *);
typedef bool (*CuteQNetworkReplyDataImplCall14)(const void *, qint64, int *);
typedef bool (*CuteQNetworkReplyDataImplCall15)(const void *, int *);
typedef bool (*CuteQNetworkReplyDataImplCall16)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyDataImplCall17)(const void *, int *);
typedef bool (*CuteQNetworkReplyDataImplCall18)(const void *, int *);
typedef bool (*CuteQNetworkReplyDataImplCall19)(const void *, int, int *);
typedef bool (*CuteQNetworkReplyDataImplCall20)(const void *, int, int *);
typedef qint64 (*CuteQNetworkReplyDataImplCall21)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQNetworkReplyDataImplCall22)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkReplyDataImplCall23)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkReplyDataImplCall24)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyDataImplCall25)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyDataImplCall26)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyDataImplCall27)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyDataImplCall28)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyDataImplCall29)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNetworkReplyDataImpl : public QNetworkReplyDataImpl {
public:
  using QNetworkReplyDataImpl::QNetworkReplyDataImpl;
  void *taken[30] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13QNetworkReply5abortEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QNetworkReply17setReadBufferSizeEx")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QNetworkReply15ignoreSslErrorsEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[8] = call;
      return true;
    }
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZNK13QNetworkReply30sslConfigurationImplementationER17QSslConfiguration")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN13QNetworkReply33setSslConfigurationImplementationERK17QSslConfiguration")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN13QNetworkReply29ignoreSslErrorsImplementationERK5QListI9QSslErrorE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[22] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QNetworkReplyDataImpl::abort()
  void abort() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall0 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReplyDataImpl::abort();
  }

  //  void QNetworkReplyDataImpl::close()
  void close() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall1 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReplyDataImpl::close();
  }

  //  qint64 QNetworkReplyDataImpl::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall2 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall2>(taken[2]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkReplyDataImpl::bytesAvailable();
  }

  //  bool QNetworkReplyDataImpl::isSequential() const
  bool isSequential() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall3 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkReplyDataImpl::isSequential();
  }

  //  qint64 QNetworkReplyDataImpl::size() const
  qint64 size() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall4 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall4>(taken[4]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkReplyDataImpl::size();
  }

  //  qint64 QNetworkReplyDataImpl::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall5 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall5>(taken[5]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkReplyDataImpl::readData(data, maxlen);
  }

  //  void QNetworkReply::setReadBufferSize(qint64 size)
  void setReadBufferSize(qint64 size) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall6 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall6>(taken[6]);
      cuteCall(this, size, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReply::setReadBufferSize(size);
  }

  //  void QNetworkReply::ignoreSslErrors()
  void ignoreSslErrors() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall7 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReply::ignoreSslErrors();
  }

  //  qint64 QNetworkReply::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall8 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall8>(taken[8]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkReply::writeData(data, len);
  }

#if QT_CONFIG(ssl)
  //  void QNetworkReply::sslConfigurationImplementation(QSslConfiguration
  //      &a0) const
  void sslConfigurationImplementation(QSslConfiguration &a0) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall9 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall9>(taken[9]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReply::sslConfigurationImplementation(a0);
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QNetworkReply::setSslConfigurationImplementation(const
  //      QSslConfiguration &a0)
  void setSslConfigurationImplementation(
      const QSslConfiguration &a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall10 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall10>(taken[10]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReply::setSslConfigurationImplementation(a0);
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QNetworkReply::ignoreSslErrorsImplementation(const
  //      QList<QSslError> &a0)
  void ignoreSslErrorsImplementation(const QList<QSslError> &a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall11 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall11>(taken[11]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReply::ignoreSslErrorsImplementation(a0);
  }
#endif  // QT_CONFIG(ssl)

  //  bool QIODevice::open(QIODeviceBase::OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall12 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::open(mode);
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall13 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall13>(taken[13]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall14 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall15 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall16 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall17 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall17>(taken[17]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesToWrite();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall18 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::canReadLine();
  }

  //  bool QIODevice::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall19 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForReadyRead(msecs);
  }

  //  bool QIODevice::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall20 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForBytesWritten(msecs);
  }

  //  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall21 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall21>(taken[21]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::readLineData(data, maxlen);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall22 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall22>(taken[22]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::skipData(maxSize);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall23 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall24 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall25 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall26 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall27 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall28 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall28>(taken[28]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQNetworkReplyDataImplCall29 cuteCall = reinterpret_cast<CuteQNetworkReplyDataImplCall29>(taken[29]);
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
    return cuteClassMeta ? cuteClassMeta : QNetworkReplyDataImpl::metaObject();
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
    return QNetworkReplyDataImpl::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QNetworkReplyDataImpl::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QNetworkReplyDataImpl10metaObjectEv(
    const QNetworkReplyDataImpl *self) {
  return self->metaObject();
}

//  void *QNetworkReplyDataImpl::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QNetworkReplyDataImpl11qt_metacastEPKc(
    QNetworkReplyDataImpl *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNetworkReplyDataImpl::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QNetworkReplyDataImpl11qt_metacallEN11QMetaObject4CallEiPPv(
    QNetworkReplyDataImpl *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNetworkReplyDataImpl::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QNetworkReplyDataImpl2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNetworkReplyDataImpl::tr(s, c, n));
}

//  QNetworkReplyDataImpl::QNetworkReplyDataImpl(QObject *parent, const
//      QNetworkRequest &req, const QNetworkAccessManager::Operation op)
extern "C" Q_DECL_EXPORT
QNetworkReplyDataImpl *ritual_ZN21QNetworkReplyDataImplC1EP7QObjectRK15QNetworkRequestN21QNetworkAccessManager9OperationE(
    QObject *parent,
    const QNetworkRequest *req,
    const QNetworkAccessManager::Operation *op) {
  return new CuteQNetworkReplyDataImpl(parent, *req, *op);
}

//  QNetworkReplyDataImpl::~QNetworkReplyDataImpl()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkReplyDataImplD1Ev(QNetworkReplyDataImpl *self) {
  delete self;
}

//  void QNetworkReplyDataImpl::abort()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkReplyDataImpl5abortEv(QNetworkReplyDataImpl *self) {
  self->abort();
}

//  void QNetworkReplyDataImpl::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkReplyDataImpl5closeEv(QNetworkReplyDataImpl *self) {
  self->close();
}

//  qint64 QNetworkReplyDataImpl::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK21QNetworkReplyDataImpl14bytesAvailableEv(
    const QNetworkReplyDataImpl *self) {
  return self->bytesAvailable();
}

//  bool QNetworkReplyDataImpl::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QNetworkReplyDataImpl12isSequentialEv(
    const QNetworkReplyDataImpl *self) {
  return self->isSequential();
}

//  qint64 QNetworkReplyDataImpl::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK21QNetworkReplyDataImpl4sizeEv(
    const QNetworkReplyDataImpl *self) {
  return self->size();
}

//  qint64 QNetworkReplyDataImpl::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN21QNetworkReplyDataImpl8readDataEPcx(
    QNetworkReplyDataImpl *self,
    char *data,
    qint64 maxlen) {
  return self->readData(data, maxlen);
}

//  QNetworkReplyDataImplPrivate *QNetworkReplyDataImpl::d_func()
extern "C" Q_DECL_EXPORT
QNetworkReplyDataImplPrivate *ritual_ZN21QNetworkReplyDataImpl6d_funcEv(
    QNetworkReplyDataImpl *self) {
  return self->d_func();
}

//  const QNetworkReplyDataImplPrivate *QNetworkReplyDataImpl::d_func() const
extern "C" Q_DECL_EXPORT
const QNetworkReplyDataImplPrivate *ritual_ZNK21QNetworkReplyDataImpl6d_funcEv(
    const QNetworkReplyDataImpl *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQNetworkReplyDataImpl, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNetworkReplyDataImpl(
    QNetworkReplyDataImpl *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNetworkReplyDataImpl *>(self)->take(key, call);
}

//  the method list moc wrote for QNetworkReplyDataImpl, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNetworkReplyDataImpl() {
  return &QNetworkReplyDataImpl::staticMetaObject;
}

//  void QNetworkReplyDataImpl::abort()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QNetworkReplyDataImpl5abortEv(
    QNetworkReplyDataImpl *self) {
  self->QNetworkReplyDataImpl::abort();
}

//  void QNetworkReplyDataImpl::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QNetworkReplyDataImpl5closeEv(
    QNetworkReplyDataImpl *self) {
  self->QNetworkReplyDataImpl::close();
}

//  qint64 QNetworkReplyDataImpl::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK21QNetworkReplyDataImpl14bytesAvailableEv(
    const QNetworkReplyDataImpl *self) {
  return self->QNetworkReplyDataImpl::bytesAvailable();
}

//  bool QNetworkReplyDataImpl::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK21QNetworkReplyDataImpl12isSequentialEv(
    const QNetworkReplyDataImpl *self) {
  return self->QNetworkReplyDataImpl::isSequential();
}

//  qint64 QNetworkReplyDataImpl::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK21QNetworkReplyDataImpl4sizeEv(
    const QNetworkReplyDataImpl *self) {
  return self->QNetworkReplyDataImpl::size();
}

//  qint64 QNetworkReplyDataImpl::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN21QNetworkReplyDataImpl8readDataEPcx(
    QNetworkReplyDataImpl *self,
    char *data,
    qint64 maxlen) {
  return self->QNetworkReplyDataImpl::readData(data, maxlen);
}
