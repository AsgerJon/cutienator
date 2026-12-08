//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkreplyfileimpl_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkreplyfileimpl_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qsslconfiguration.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkreplyfileimpl_p.h>
#include "QtCore/qdatetime.h"
#include <QtNetwork/private/qnetworkaccessmanager_p.h>
#include <QtCore/QCoreApplication>
#include <QtCore/QFileInfo>
#include <QtCore/QThread>
#include <QtNetwork/private/qnetworkfile_p.h>
#include <QtNetwork/qnetworkrequest.h>
#include <QtNetwork/qnetworkrequest.h>
#include <QtNetwork/private/qnetworkrequest_p.h>
#include "qplatformdefs.h"
#include <QtNetwork/qnetworkcookie.h>
#include <QtNetwork/qsslconfiguration.h>
#include <QtNetwork/private/qhttpheadershelper_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/qhttp1configuration.h>
#include <QtNetwork/qhttp2configuration.h>
#include <QtNetwork/private/http2protocol_p.h>
#endif
#include "QtCore/qdatetime.h"
#include "QtCore/qlocale.h"
#include "QtCore/qshareddata.h"
#include "QtCore/qtimezone.h"
#include "QtCore/private/qduplicatetracker_p.h"
#include "QtCore/private/qtools_p.h"
#if QT_CONFIG(datestring)
# include <stdio.h>
#endif
#include <algorithm>
#include <QtCore/q20algorithm.h>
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

//  from src/network/access/qnetworkreplyfileimpl.cpp, line 159, as _ZN21QNetworkReplyFileImpl5abortEv
inline void QNetworkReplyFileImpl::abort()
{
    close();
}

//  from src/network/access/qnetworkreplyfileimpl.cpp, line 147, as _ZN21QNetworkReplyFileImpl5closeEv
inline void QNetworkReplyFileImpl::close()
{
    Q_D(QNetworkReplyFileImpl);
    QNetworkReply::close();
    if (d->realFile) {
        if (d->realFile->thread() == thread())
            d->realFile->close();
        else
            QMetaObject::invokeMethod(d->realFile, "close", Qt::QueuedConnection);
    }
}

//  from src/network/access/qnetworkreplyfileimpl.cpp, line 164, as _ZNK21QNetworkReplyFileImpl14bytesAvailableEv
inline qint64 QNetworkReplyFileImpl::bytesAvailable() const
{
    Q_D(const QNetworkReplyFileImpl);
    if (!d->isFinished || !d->realFile || !d->realFile->isOpen())
        return QNetworkReply::bytesAvailable();
    return QNetworkReply::bytesAvailable() + d->realFile->bytesAvailable();
}

//  from src/network/access/qnetworkreplyfileimpl.cpp, line 172, as _ZNK21QNetworkReplyFileImpl12isSequentialEv
inline bool QNetworkReplyFileImpl::isSequential () const
{
    return true;
}

//  from src/network/access/qnetworkreplyfileimpl.cpp, line 177, as _ZNK21QNetworkReplyFileImpl4sizeEv
inline qint64 QNetworkReplyFileImpl::size() const
{
    const auto totalSizeOpt = QNetworkHeadersPrivate::toInt(
            headers().value(QHttpHeaders::WellKnownHeader::ContentLength));
    return totalSizeOpt.value_or(0);
}

//  from src/network/access/qnetworkreplyfileimpl.cpp, line 187, as _ZN21QNetworkReplyFileImpl8readDataEPcx
inline qint64 QNetworkReplyFileImpl::readData(char *data, qint64 maxlen)
{
    Q_D(QNetworkReplyFileImpl);
    if (!d->isFinished || !d->realFile || !d->realFile->isOpen())
        return -1;
    qint64 ret = d->realFile->read(data, maxlen);
    if (bytesAvailable() == 0)
        d->realFile->close();
    if (ret == 0 && bytesAvailable() == 0)
        return -1;
    else {
        setAttribute(QNetworkRequest::HttpStatusCodeAttribute, 200);
        setAttribute(QNetworkRequest::HttpReasonPhraseAttribute, "OK"_L1);
        return ret;
    }
}

//  from src/network/access/qnetworkrequest.cpp, line 1885, as _ZN22QNetworkHeadersPrivate5toIntE14QByteArrayView
inline std::optional<qint64> QNetworkHeadersPrivate::toInt(QByteArrayView value)
{
    if (value.empty())
        return std::nullopt;

    bool ok;
    qint64 res = value.toLongLong(&ok);
    if (ok)
        return res;
    return std::nullopt;
}

//  from src/network/access/qnetworkreplyfileimpl.cpp, line 28, as _ZN21QNetworkReplyFileImplD1Ev
inline QNetworkReplyFileImpl::~QNetworkReplyFileImpl()
{
    QNetworkReplyFileImplPrivate *d = (QNetworkReplyFileImplPrivate*) d_func();
    if (d->realFile) {
        if (d->realFile->thread() == QThread::currentThread())
            delete d->realFile;
        else
            QMetaObject::invokeMethod(d->realFile, "deleteLater", Qt::QueuedConnection);
    }
}
//  -----------------------------------------------------------------------

//  A QNetworkReplyFileImpl that Python can take functions over in. Every QNetworkReplyFileImpl
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQNetworkReplyFileImplCall0)(const void *, int *);
typedef void (*CuteQNetworkReplyFileImplCall1)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyFileImplCall2)(const void *, int *);
typedef bool (*CuteQNetworkReplyFileImplCall3)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyFileImplCall4)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyFileImplCall5)(const void *, char *, qint64, int *);
typedef void (*CuteQNetworkReplyFileImplCall6)(const void *, qint64, int *);
typedef void (*CuteQNetworkReplyFileImplCall7)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyFileImplCall8)(const void *, const char *, qint64, int *);
#if QT_CONFIG(ssl)
typedef void (*CuteQNetworkReplyFileImplCall9)(const void *, QSslConfiguration *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQNetworkReplyFileImplCall10)(const void *, const QSslConfiguration *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQNetworkReplyFileImplCall11)(const void *, const QList<QSslError> *, int *);
#endif  // QT_CONFIG(ssl)
typedef bool (*CuteQNetworkReplyFileImplCall12)(const void *, int, int *);
typedef qint64 (*CuteQNetworkReplyFileImplCall13)(const void *, int *);
typedef bool (*CuteQNetworkReplyFileImplCall14)(const void *, qint64, int *);
typedef bool (*CuteQNetworkReplyFileImplCall15)(const void *, int *);
typedef bool (*CuteQNetworkReplyFileImplCall16)(const void *, int *);
typedef qint64 (*CuteQNetworkReplyFileImplCall17)(const void *, int *);
typedef bool (*CuteQNetworkReplyFileImplCall18)(const void *, int *);
typedef bool (*CuteQNetworkReplyFileImplCall19)(const void *, int, int *);
typedef bool (*CuteQNetworkReplyFileImplCall20)(const void *, int, int *);
typedef qint64 (*CuteQNetworkReplyFileImplCall21)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQNetworkReplyFileImplCall22)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkReplyFileImplCall23)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkReplyFileImplCall24)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyFileImplCall25)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyFileImplCall26)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyFileImplCall27)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyFileImplCall28)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkReplyFileImplCall29)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNetworkReplyFileImpl : public QNetworkReplyFileImpl {
public:
  using QNetworkReplyFileImpl::QNetworkReplyFileImpl;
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

  //  void QNetworkReplyFileImpl::abort()
  void abort() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall0 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReplyFileImpl::abort();
  }

  //  void QNetworkReplyFileImpl::close()
  void close() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall1 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReplyFileImpl::close();
  }

  //  qint64 QNetworkReplyFileImpl::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall2 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall2>(taken[2]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkReplyFileImpl::bytesAvailable();
  }

  //  bool QNetworkReplyFileImpl::isSequential() const
  bool isSequential() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall3 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkReplyFileImpl::isSequential();
  }

  //  qint64 QNetworkReplyFileImpl::size() const
  qint64 size() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall4 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall4>(taken[4]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkReplyFileImpl::size();
  }

  //  qint64 QNetworkReplyFileImpl::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall5 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall5>(taken[5]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkReplyFileImpl::readData(data, maxlen);
  }

  //  void QNetworkReply::setReadBufferSize(qint64 size)
  void setReadBufferSize(qint64 size) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall6 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall6>(taken[6]);
      cuteCall(this, size, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReply::setReadBufferSize(size);
  }

  //  void QNetworkReply::ignoreSslErrors()
  void ignoreSslErrors() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall7 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkReply::ignoreSslErrors();
  }

  //  qint64 QNetworkReply::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall8 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall8>(taken[8]);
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
      CuteQNetworkReplyFileImplCall9 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall9>(taken[9]);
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
      CuteQNetworkReplyFileImplCall10 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall10>(taken[10]);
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
      CuteQNetworkReplyFileImplCall11 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall11>(taken[11]);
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
      CuteQNetworkReplyFileImplCall12 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::open(mode);
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall13 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall13>(taken[13]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall14 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall15 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall16 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall17 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall17>(taken[17]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesToWrite();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall18 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::canReadLine();
  }

  //  bool QIODevice::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall19 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForReadyRead(msecs);
  }

  //  bool QIODevice::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall20 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForBytesWritten(msecs);
  }

  //  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall21 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall21>(taken[21]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::readLineData(data, maxlen);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQNetworkReplyFileImplCall22 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall22>(taken[22]);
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
      CuteQNetworkReplyFileImplCall23 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall23>(taken[23]);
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
      CuteQNetworkReplyFileImplCall24 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall24>(taken[24]);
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
      CuteQNetworkReplyFileImplCall25 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall25>(taken[25]);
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
      CuteQNetworkReplyFileImplCall26 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall26>(taken[26]);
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
      CuteQNetworkReplyFileImplCall27 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall27>(taken[27]);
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
      CuteQNetworkReplyFileImplCall28 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall28>(taken[28]);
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
      CuteQNetworkReplyFileImplCall29 cuteCall = reinterpret_cast<CuteQNetworkReplyFileImplCall29>(taken[29]);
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
    return cuteClassMeta ? cuteClassMeta : QNetworkReplyFileImpl::metaObject();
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
    return QNetworkReplyFileImpl::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QNetworkReplyFileImpl::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QNetworkReplyFileImpl10metaObjectEv(
    const QNetworkReplyFileImpl *self) {
  return self->metaObject();
}

//  void *QNetworkReplyFileImpl::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QNetworkReplyFileImpl11qt_metacastEPKc(
    QNetworkReplyFileImpl *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNetworkReplyFileImpl::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QNetworkReplyFileImpl11qt_metacallEN11QMetaObject4CallEiPPv(
    QNetworkReplyFileImpl *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QNetworkReplyFileImpl::~QNetworkReplyFileImpl()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkReplyFileImplD1Ev(QNetworkReplyFileImpl *self) {
  delete self;
}

//  void QNetworkReplyFileImpl::abort()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkReplyFileImpl5abortEv(QNetworkReplyFileImpl *self) {
  self->abort();
}

//  void QNetworkReplyFileImpl::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkReplyFileImpl5closeEv(QNetworkReplyFileImpl *self) {
  self->close();
}

//  qint64 QNetworkReplyFileImpl::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK21QNetworkReplyFileImpl14bytesAvailableEv(
    const QNetworkReplyFileImpl *self) {
  return self->bytesAvailable();
}

//  bool QNetworkReplyFileImpl::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QNetworkReplyFileImpl12isSequentialEv(
    const QNetworkReplyFileImpl *self) {
  return self->isSequential();
}

//  qint64 QNetworkReplyFileImpl::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK21QNetworkReplyFileImpl4sizeEv(
    const QNetworkReplyFileImpl *self) {
  return self->size();
}

//  qint64 QNetworkReplyFileImpl::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN21QNetworkReplyFileImpl8readDataEPcx(
    QNetworkReplyFileImpl *self,
    char *data,
    qint64 maxlen) {
  return self->readData(data, maxlen);
}

//  void QNetworkReplyFileImpl::fileOpenFinished(bool isOpen)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkReplyFileImpl16fileOpenFinishedEb(
    QNetworkReplyFileImpl *self,
    bool isOpen) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNetworkReplyFileImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "fileOpenFinished(bool)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "fileOpenFinished(bool)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&isOpen)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  QNetworkReplyFileImplPrivate *QNetworkReplyFileImpl::d_func()
extern "C" Q_DECL_EXPORT
QNetworkReplyFileImplPrivate *ritual_ZN21QNetworkReplyFileImpl6d_funcEv(
    QNetworkReplyFileImpl *self) {
  return self->d_func();
}

//  const QNetworkReplyFileImplPrivate *QNetworkReplyFileImpl::d_func() const
extern "C" Q_DECL_EXPORT
const QNetworkReplyFileImplPrivate *ritual_ZNK21QNetworkReplyFileImpl6d_funcEv(
    const QNetworkReplyFileImpl *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQNetworkReplyFileImpl, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNetworkReplyFileImpl(
    QNetworkReplyFileImpl *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNetworkReplyFileImpl *>(self)->take(key, call);
}

//  the method list moc wrote for QNetworkReplyFileImpl, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNetworkReplyFileImpl() {
  return &QNetworkReplyFileImpl::staticMetaObject;
}

//  void QNetworkReplyFileImpl::abort()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QNetworkReplyFileImpl5abortEv(
    QNetworkReplyFileImpl *self) {
  self->QNetworkReplyFileImpl::abort();
}

//  void QNetworkReplyFileImpl::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QNetworkReplyFileImpl5closeEv(
    QNetworkReplyFileImpl *self) {
  self->QNetworkReplyFileImpl::close();
}

//  qint64 QNetworkReplyFileImpl::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK21QNetworkReplyFileImpl14bytesAvailableEv(
    const QNetworkReplyFileImpl *self) {
  return self->QNetworkReplyFileImpl::bytesAvailable();
}

//  bool QNetworkReplyFileImpl::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK21QNetworkReplyFileImpl12isSequentialEv(
    const QNetworkReplyFileImpl *self) {
  return self->QNetworkReplyFileImpl::isSequential();
}

//  qint64 QNetworkReplyFileImpl::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK21QNetworkReplyFileImpl4sizeEv(
    const QNetworkReplyFileImpl *self) {
  return self->QNetworkReplyFileImpl::size();
}

//  qint64 QNetworkReplyFileImpl::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN21QNetworkReplyFileImpl8readDataEPcx(
    QNetworkReplyFileImpl *self,
    char *data,
    qint64 maxlen) {
  return self->QNetworkReplyFileImpl::readData(data, maxlen);
}
