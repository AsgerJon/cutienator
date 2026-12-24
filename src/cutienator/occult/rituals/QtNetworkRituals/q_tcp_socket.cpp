//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qtcpsocket.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQTcpSocket', 'CutePlacedQTcpSocket',
//  'ritual_cute_placed_size_QTcpSocket', 'ritual_cute_place_QTcpSocket',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtNetwork/qtcpsocket.h>
#include <QtCore/qstring.h>
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QTcpSocket that Python can take functions over in. Every QTcpSocket
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQTcpSocketCall0)(const void *, int *);
typedef bool (*CuteQTcpSocketCall1)(const void *, const QHostAddress *, quint16, int, int *);
typedef void (*CuteQTcpSocketCall2)(const void *, const QString *, quint16, int, int, int *);
typedef void (*CuteQTcpSocketCall3)(const void *, int *);
typedef qint64 (*CuteQTcpSocketCall4)(const void *, int *);
typedef qint64 (*CuteQTcpSocketCall5)(const void *, int *);
typedef void (*CuteQTcpSocketCall6)(const void *, qint64, int *);
typedef qintptr (*CuteQTcpSocketCall7)(const void *, int *);
typedef bool (*CuteQTcpSocketCall8)(const void *, qintptr, int, int, int *);
typedef void (*CuteQTcpSocketCall9)(const void *, int, const QVariant *, int *);
typedef const QVariant * (*CuteQTcpSocketCall10)(const void *, int, int *);
typedef void (*CuteQTcpSocketCall11)(const void *, int *);
typedef bool (*CuteQTcpSocketCall12)(const void *, int *);
typedef bool (*CuteQTcpSocketCall13)(const void *, int, int *);
typedef bool (*CuteQTcpSocketCall14)(const void *, int, int *);
typedef bool (*CuteQTcpSocketCall15)(const void *, int, int *);
typedef bool (*CuteQTcpSocketCall16)(const void *, int, int *);
typedef qint64 (*CuteQTcpSocketCall17)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQTcpSocketCall18)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQTcpSocketCall19)(const void *, qint64, int *);
typedef qint64 (*CuteQTcpSocketCall20)(const void *, const char *, qint64, int *);
typedef bool (*CuteQTcpSocketCall21)(const void *, int, int *);
typedef qint64 (*CuteQTcpSocketCall22)(const void *, int *);
typedef qint64 (*CuteQTcpSocketCall23)(const void *, int *);
typedef bool (*CuteQTcpSocketCall24)(const void *, qint64, int *);
typedef bool (*CuteQTcpSocketCall25)(const void *, int *);
typedef bool (*CuteQTcpSocketCall26)(const void *, int *);
typedef bool (*CuteQTcpSocketCall27)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTcpSocketCall28)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTcpSocketCall29)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpSocketCall30)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpSocketCall31)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpSocketCall32)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpSocketCall33)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTcpSocketCall34)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTcpSocket : public QTcpSocket {
public:
  using QTcpSocket::QTcpSocket;
  void *taken[35] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QAbstractSocket6resumeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket4bindERK12QHostAddresst6QFlagsINS_8BindFlagEE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket13connectToHostERK7QStringt6QFlagsIN13QIODeviceBase12OpenModeFlagEENS_20NetworkLayerProtocolE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket18disconnectFromHostEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket17setReadBufferSizeEx")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QAbstractSocket16socketDescriptorEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket19setSocketDescriptorExNS_11SocketStateE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket15setSocketOptionENS_12SocketOptionERK8QVariant")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket12socketOptionENS_12SocketOptionE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket16waitForConnectedEi")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket19waitForDisconnectedEi")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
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

  //  void QAbstractSocket::resume()
  void resume() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall0 cuteCall = reinterpret_cast<CuteQTcpSocketCall0>(taken[0]);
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
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall1 cuteCall = reinterpret_cast<CuteQTcpSocketCall1>(taken[1]);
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
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall2 cuteCall = reinterpret_cast<CuteQTcpSocketCall2>(taken[2]);
      cuteCall(this, &hostName, port, static_cast<int>(mode.toInt()), static_cast<int>(protocol), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::connectToHost(hostName, port, mode, protocol);
  }

  //  void QAbstractSocket::disconnectFromHost()
  void disconnectFromHost() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall3 cuteCall = reinterpret_cast<CuteQTcpSocketCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::disconnectFromHost();
  }

  //  qint64 QAbstractSocket::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall4 cuteCall = reinterpret_cast<CuteQTcpSocketCall4>(taken[4]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bytesAvailable();
  }

  //  qint64 QAbstractSocket::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall5 cuteCall = reinterpret_cast<CuteQTcpSocketCall5>(taken[5]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bytesToWrite();
  }

  //  void QAbstractSocket::setReadBufferSize(qint64 size)
  void setReadBufferSize(qint64 size) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall6 cuteCall = reinterpret_cast<CuteQTcpSocketCall6>(taken[6]);
      cuteCall(this, size, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::setReadBufferSize(size);
  }

  //  qintptr QAbstractSocket::socketDescriptor() const
  qintptr socketDescriptor() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall7 cuteCall = reinterpret_cast<CuteQTcpSocketCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall8 cuteCall = reinterpret_cast<CuteQTcpSocketCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall9 cuteCall = reinterpret_cast<CuteQTcpSocketCall9>(taken[9]);
      cuteCall(this, static_cast<int>(option), &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::setSocketOption(option, value);
  }

  //  QVariant QAbstractSocket::socketOption(QAbstractSocket::SocketOption
  //      option)
  QVariant socketOption(QAbstractSocket::SocketOption option) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall10 cuteCall = reinterpret_cast<CuteQTcpSocketCall10>(taken[10]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(option), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSocket::socketOption(option);
  }

  //  void QAbstractSocket::close()
  void close() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall11 cuteCall = reinterpret_cast<CuteQTcpSocketCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::close();
  }

  //  bool QAbstractSocket::isSequential() const
  bool isSequential() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall12 cuteCall = reinterpret_cast<CuteQTcpSocketCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::isSequential();
  }

  //  bool QAbstractSocket::waitForConnected(int msecs)
  bool waitForConnected(int msecs) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall13 cuteCall = reinterpret_cast<CuteQTcpSocketCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForConnected(msecs);
  }

  //  bool QAbstractSocket::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall14 cuteCall = reinterpret_cast<CuteQTcpSocketCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForReadyRead(msecs);
  }

  //  bool QAbstractSocket::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall15 cuteCall = reinterpret_cast<CuteQTcpSocketCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForBytesWritten(msecs);
  }

  //  bool QAbstractSocket::waitForDisconnected(int msecs)
  bool waitForDisconnected(int msecs) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall16 cuteCall = reinterpret_cast<CuteQTcpSocketCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForDisconnected(msecs);
  }

  //  qint64 QAbstractSocket::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall17 cuteCall = reinterpret_cast<CuteQTcpSocketCall17>(taken[17]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::readData(data, maxlen);
  }

  //  qint64 QAbstractSocket::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall18 cuteCall = reinterpret_cast<CuteQTcpSocketCall18>(taken[18]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::readLineData(data, maxlen);
  }

  //  qint64 QAbstractSocket::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall19 cuteCall = reinterpret_cast<CuteQTcpSocketCall19>(taken[19]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::skipData(maxSize);
  }

  //  qint64 QAbstractSocket::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall20 cuteCall = reinterpret_cast<CuteQTcpSocketCall20>(taken[20]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::writeData(data, len);
  }

  //  bool QIODevice::open(QIODeviceBase::OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall21 cuteCall = reinterpret_cast<CuteQTcpSocketCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::open(mode);
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall22 cuteCall = reinterpret_cast<CuteQTcpSocketCall22>(taken[22]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall23 cuteCall = reinterpret_cast<CuteQTcpSocketCall23>(taken[23]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall24 cuteCall = reinterpret_cast<CuteQTcpSocketCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall25 cuteCall = reinterpret_cast<CuteQTcpSocketCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall26 cuteCall = reinterpret_cast<CuteQTcpSocketCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQTcpSocketCall27 cuteCall = reinterpret_cast<CuteQTcpSocketCall27>(taken[27]);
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
      CuteQTcpSocketCall28 cuteCall = reinterpret_cast<CuteQTcpSocketCall28>(taken[28]);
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
      CuteQTcpSocketCall29 cuteCall = reinterpret_cast<CuteQTcpSocketCall29>(taken[29]);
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
      CuteQTcpSocketCall30 cuteCall = reinterpret_cast<CuteQTcpSocketCall30>(taken[30]);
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
      CuteQTcpSocketCall31 cuteCall = reinterpret_cast<CuteQTcpSocketCall31>(taken[31]);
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
      CuteQTcpSocketCall32 cuteCall = reinterpret_cast<CuteQTcpSocketCall32>(taken[32]);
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
      CuteQTcpSocketCall33 cuteCall = reinterpret_cast<CuteQTcpSocketCall33>(taken[33]);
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
      CuteQTcpSocketCall34 cuteCall = reinterpret_cast<CuteQTcpSocketCall34>(taken[34]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QTcpSocket::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QTcpSocket::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTcpSocket::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QTcpSocket10metaObjectEv(
    const QTcpSocket *self) {
  return self->metaObject();
}

//  void *QTcpSocket::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QTcpSocket11qt_metacastEPKc(
    QTcpSocket *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTcpSocket::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QTcpSocket11qt_metacallEN11QMetaObject4CallEiPPv(
    QTcpSocket *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTcpSocket::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QTcpSocket2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTcpSocket::tr(s, c, n));
}

//  QTcpSocket::QTcpSocket(QObject *parent)
extern "C" Q_DECL_EXPORT
QTcpSocket *ritual_ZN10QTcpSocketC1EP7QObject(QObject *parent) {
  return new CuteQTcpSocket(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQTcpSocket final : public CuteQTcpSocket {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQTcpSocket(CuteEnd end)
      : CuteQTcpSocket(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQTcpSocket() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QTcpSocket(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQTcpSocket));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QTcpSocket *ritual_cute_place_QTcpSocket(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQTcpSocket(
      reinterpret_cast<CutePlacedQTcpSocket::CuteEnd>(end));
}

//  QTcpSocket::~QTcpSocket()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTcpSocketD1Ev(QTcpSocket *self) {
  delete self;
}

#if QT_VERSION < QT_VERSION_CHECK(7,0,0) && !defined(Q_QDOC)
//  bool QTcpSocket::bind(QHostAddress::SpecialAddress addr, quint16 port,
//      BindMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTcpSocket4bindEN12QHostAddress14SpecialAddressEt6QFlagsIN15QAbstractSocket8BindFlagEE(
    QTcpSocket *self,
    QHostAddress::SpecialAddress addr,
    quint16 port,
    int mode) {
  return self->bind(
      addr,
      port,
      QFlags<QAbstractSocket::BindFlag>::fromInt(mode));
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7,0,0) && !defined(Q_QDOC)





//  a Python function taken by a CuteQTcpSocket, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTcpSocket(QTcpSocket *self, const char *key, void *call) {
  return static_cast<CuteQTcpSocket *>(self)->take(key, call);
}

//  the method list moc wrote for QTcpSocket, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTcpSocket() {
  return &QTcpSocket::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QTcpSocket *>::QList()
extern "C" Q_DECL_EXPORT
QList<QTcpSocket *> *ritual_list_make_QTcpSocket_ptr() {
  return new QList<QTcpSocket *>();
}

//  void QList<QTcpSocket *>::append(const QTcpSocket * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTcpSocket_ptr(
    QList<QTcpSocket *> *self,
    QTcpSocket *element) {
  self->append(element);
}

//  qsizetype QList<QTcpSocket *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTcpSocket_ptr(const QList<QTcpSocket *> *self) {
  return self->size();
}

//  const QTcpSocket * &QList<QTcpSocket *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTcpSocket *ritual_list_at_QTcpSocket_ptr(
    const QList<QTcpSocket *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QTcpSocket *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTcpSocket_ptr(QList<QTcpSocket *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QTcpSocket *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTcpSocket_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QTcpSocket *>>());
}

//  the QMetaSequence of QList<QTcpSocket *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTcpSocket_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTcpSocket *>>());
}
