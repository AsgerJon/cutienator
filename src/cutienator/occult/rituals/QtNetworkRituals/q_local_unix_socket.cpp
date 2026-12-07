//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qlocalsocket_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#if !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qlocalsocket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QLocalUnixSocket that Python can take functions over in. Every QLocalUnixSocket
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(localserver)
#if !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
typedef qint64 (*CuteQLocalUnixSocketCall0)(const void *, char *, qint64, int *);
#endif  // !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#if !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
typedef qint64 (*CuteQLocalUnixSocketCall1)(const void *, const char *, qint64, int *);
#endif  // !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
#endif  // QT_CONFIG(localserver)
typedef void (*CuteQLocalUnixSocketCall2)(const void *, int *);
typedef bool (*CuteQLocalUnixSocketCall3)(const void *, const QHostAddress *, quint16, int, int *);
typedef void (*CuteQLocalUnixSocketCall4)(const void *, const QString *, quint16, int, int, int *);
typedef void (*CuteQLocalUnixSocketCall5)(const void *, int *);
typedef qint64 (*CuteQLocalUnixSocketCall6)(const void *, int *);
typedef qint64 (*CuteQLocalUnixSocketCall7)(const void *, int *);
typedef void (*CuteQLocalUnixSocketCall8)(const void *, qint64, int *);
typedef qintptr (*CuteQLocalUnixSocketCall9)(const void *, int *);
typedef bool (*CuteQLocalUnixSocketCall10)(const void *, qintptr, int, int, int *);
typedef void (*CuteQLocalUnixSocketCall11)(const void *, int, const QVariant *, int *);
typedef const QVariant * (*CuteQLocalUnixSocketCall12)(const void *, int, int *);
typedef void (*CuteQLocalUnixSocketCall13)(const void *, int *);
typedef bool (*CuteQLocalUnixSocketCall14)(const void *, int *);
typedef bool (*CuteQLocalUnixSocketCall15)(const void *, int, int *);
typedef bool (*CuteQLocalUnixSocketCall16)(const void *, int, int *);
typedef bool (*CuteQLocalUnixSocketCall17)(const void *, int, int *);
typedef bool (*CuteQLocalUnixSocketCall18)(const void *, int, int *);
typedef qint64 (*CuteQLocalUnixSocketCall19)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQLocalUnixSocketCall20)(const void *, qint64, int *);
typedef bool (*CuteQLocalUnixSocketCall21)(const void *, int, int *);
typedef qint64 (*CuteQLocalUnixSocketCall22)(const void *, int *);
typedef qint64 (*CuteQLocalUnixSocketCall23)(const void *, int *);
typedef bool (*CuteQLocalUnixSocketCall24)(const void *, qint64, int *);
typedef bool (*CuteQLocalUnixSocketCall25)(const void *, int *);
typedef bool (*CuteQLocalUnixSocketCall26)(const void *, int *);
typedef bool (*CuteQLocalUnixSocketCall27)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLocalUnixSocketCall28)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLocalUnixSocketCall29)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalUnixSocketCall30)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalUnixSocketCall31)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalUnixSocketCall32)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalUnixSocketCall33)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalUnixSocketCall34)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLocalUnixSocket : public QLocalUnixSocket {
public:
  using QLocalUnixSocket::QLocalUnixSocket;
  void *taken[35] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(localserver)
#if !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#if !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
#endif  // QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN15QAbstractSocket6resumeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket4bindERK12QHostAddresst6QFlagsINS_8BindFlagEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket13connectToHostERK7QStringt6QFlagsIN13QIODeviceBase12OpenModeFlagEENS_20NetworkLayerProtocolE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket18disconnectFromHostEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket17setReadBufferSizeEx")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QAbstractSocket16socketDescriptorEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket19setSocketDescriptorExNS_11SocketStateE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket15setSocketOptionENS_12SocketOptionERK8QVariant")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket12socketOptionENS_12SocketOptionE")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket16waitForConnectedEi")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket19waitForDisconnectedEi")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[27] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[33] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[34] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(localserver)
#if !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
  //  qint64 QLocalUnixSocket::readData(char *data, qint64 maxSize)
  qint64 readData(char *data, qint64 maxSize) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall0 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall0>(taken[0]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalUnixSocket::readData(data, maxSize);
  }
#endif  // !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
#if !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
  //  qint64 QLocalUnixSocket::writeData(const char *data, qint64 maxSize)
  qint64 writeData(const char *data, qint64 maxSize) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall1 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall1>(taken[1]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalUnixSocket::writeData(data, maxSize);
  }
#endif  // !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
#endif  // QT_CONFIG(localserver)

  //  void QAbstractSocket::resume()
  void resume() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall2 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::resume();
  }

  //  bool QAbstractSocket::bind(const QHostAddress &address, quint16 port,
  //      BindMode mode)
  bool bind(
      const QHostAddress &address,
      quint16 port,
      QAbstractSocket::BindMode mode) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall3 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &address, port, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bind(address, port, mode);
  }

  //  void QAbstractSocket::connectToHost(const QString &hostName, quint16
  //      port, OpenMode mode, NetworkLayerProtocol protocol)
  void connectToHost(
      const QString &hostName,
      quint16 port,
      QIODeviceBase::OpenMode mode,
      QAbstractSocket::NetworkLayerProtocol protocol) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall4 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall4>(taken[4]);
      cuteCall(this, &hostName, port, static_cast<int>(mode.toInt()), static_cast<int>(protocol), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::connectToHost(hostName, port, mode, protocol);
  }

  //  void QAbstractSocket::disconnectFromHost()
  void disconnectFromHost() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall5 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::disconnectFromHost();
  }

  //  qint64 QAbstractSocket::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall6 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall6>(taken[6]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bytesAvailable();
  }

  //  qint64 QAbstractSocket::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall7 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall7>(taken[7]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bytesToWrite();
  }

  //  void QAbstractSocket::setReadBufferSize(qint64 size)
  void setReadBufferSize(qint64 size) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall8 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall8>(taken[8]);
      cuteCall(this, size, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::setReadBufferSize(size);
  }

  //  qintptr QAbstractSocket::socketDescriptor() const
  qintptr socketDescriptor() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall9 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall9>(taken[9]);
      qintptr cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::socketDescriptor();
  }

  //  bool QAbstractSocket::setSocketDescriptor(qintptr socketDescriptor,
  //      SocketState state, OpenMode openMode)
  bool setSocketDescriptor(
      qintptr socketDescriptor,
      QAbstractSocket::SocketState state,
      QIODeviceBase::OpenMode openMode) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall10 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, socketDescriptor, static_cast<int>(state), static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::setSocketDescriptor(socketDescriptor, state, openMode);
  }

  //  void QAbstractSocket::setSocketOption(QAbstractSocket::SocketOption
  //      option, const QVariant &value)
  void setSocketOption(
      QAbstractSocket::SocketOption option,
      const QVariant &value) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall11 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall11>(taken[11]);
      cuteCall(this, static_cast<int>(option), &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::setSocketOption(option, value);
  }

  //  QVariant QAbstractSocket::socketOption(QAbstractSocket::SocketOption
  //      option)
  QVariant socketOption(QAbstractSocket::SocketOption option) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall12 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall12>(taken[12]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(option), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSocket::socketOption(option);
  }

  //  void QAbstractSocket::close()
  void close() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall13 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::close();
  }

  //  bool QAbstractSocket::isSequential() const
  bool isSequential() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall14 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::isSequential();
  }

  //  bool QAbstractSocket::waitForConnected(int msecs)
  bool waitForConnected(int msecs) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall15 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForConnected(msecs);
  }

  //  bool QAbstractSocket::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall16 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForReadyRead(msecs);
  }

  //  bool QAbstractSocket::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall17 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForBytesWritten(msecs);
  }

  //  bool QAbstractSocket::waitForDisconnected(int msecs)
  bool waitForDisconnected(int msecs) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall18 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForDisconnected(msecs);
  }

  //  qint64 QAbstractSocket::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall19 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall19>(taken[19]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::readLineData(data, maxlen);
  }

  //  qint64 QAbstractSocket::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall20 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall20>(taken[20]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::skipData(maxSize);
  }

  //  bool QIODevice::open(QIODeviceBase::OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall21 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::open(mode);
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall22 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall22>(taken[22]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall23 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall23>(taken[23]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall24 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall25 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall26 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall27 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::canReadLine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall28 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall28>(taken[28]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall29 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall29>(taken[29]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall30 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall31 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall32 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall33 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall33>(taken[33]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQLocalUnixSocketCall34 cuteCall = reinterpret_cast<CuteQLocalUnixSocketCall34>(taken[34]);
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
    return cuteClassMeta ? cuteClassMeta : QLocalUnixSocket::metaObject();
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
    return QLocalUnixSocket::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QLocalUnixSocket::QLocalUnixSocket()
extern "C" Q_DECL_EXPORT
QLocalUnixSocket *ritual_ZN16QLocalUnixSocketC1Ev() {
  return new CuteQLocalUnixSocket();
}

//  void QLocalUnixSocket::setSocketState(QAbstractSocket::SocketState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLocalUnixSocket14setSocketStateEN15QAbstractSocket11SocketStateE(
    QLocalUnixSocket *self,
    QAbstractSocket::SocketState state) {
  self->setSocketState(state);
}

//  void QLocalUnixSocket::setErrorString(const QString &string)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLocalUnixSocket14setErrorStringERK7QString(
    QLocalUnixSocket *self,
    const QString *string) {
  self->setErrorString(*string);
}

//  void QLocalUnixSocket::setSocketError(QAbstractSocket::SocketError error)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLocalUnixSocket14setSocketErrorEN15QAbstractSocket11SocketErrorE(
    QLocalUnixSocket *self,
    QAbstractSocket::SocketError error) {
  self->setSocketError(error);
}

//  qint64 QLocalUnixSocket::readData(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QLocalUnixSocket8readDataEPcx(
    QLocalUnixSocket *self,
    char *data,
    qint64 maxSize) {
  return self->readData(data, maxSize);
}

//  qint64 QLocalUnixSocket::writeData(const char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QLocalUnixSocket9writeDataEPKcx(
    QLocalUnixSocket *self,
    const char *data,
    qint64 maxSize) {
  return self->writeData(data, maxSize);
}

//  a Python function taken by a CuteQLocalUnixSocket, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLocalUnixSocket(
    QLocalUnixSocket *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLocalUnixSocket *>(self)->take(key, call);
}

//  the method list moc wrote for QLocalUnixSocket, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLocalUnixSocket() {
  return &QLocalUnixSocket::staticMetaObject;
}

//  qint64 QLocalUnixSocket::readData(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN16QLocalUnixSocket8readDataEPcx(
    QLocalUnixSocket *self,
    char *data,
    qint64 maxSize) {
  return self->QLocalUnixSocket::readData(data, maxSize);
}

#endif  // !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#if !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)

//  qint64 QLocalUnixSocket::writeData(const char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN16QLocalUnixSocket9writeDataEPKcx(
    QLocalUnixSocket *self,
    const char *data,
    qint64 maxSize) {
  return self->QLocalUnixSocket::writeData(data, maxSize);
}

#endif  // !defined(Q_OS_WIN) || defined(QT_LOCALSOCKET_TCP)
#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)
