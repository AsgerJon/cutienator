//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qudpsocket.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQUdpSocket', 'CutePlacedQUdpSocket',
//  'ritual_cute_placed_size_QUdpSocket', 'ritual_cute_place_QUdpSocket',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtNetwork/qtnetworkglobal.h>
#if !defined(QT_NO_UDPSOCKET)
#include <QtNetwork/qudpsocket.h>
#include <QtCore/qstring.h>
#include <QtNetwork/qhostaddress.h>
#include <QtNetwork/qnetworkinterface.h>
#include <QtNetwork/qnetworkdatagram.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QUdpSocket that Python can take functions over in. Every QUdpSocket
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQUdpSocketCall0)(const void *, int *);
typedef bool (*CuteQUdpSocketCall1)(const void *, const QHostAddress *, quint16, int, int *);
typedef void (*CuteQUdpSocketCall2)(const void *, const QString *, quint16, int, int, int *);
typedef void (*CuteQUdpSocketCall3)(const void *, int *);
typedef qint64 (*CuteQUdpSocketCall4)(const void *, int *);
typedef qint64 (*CuteQUdpSocketCall5)(const void *, int *);
typedef void (*CuteQUdpSocketCall6)(const void *, qint64, int *);
typedef qintptr (*CuteQUdpSocketCall7)(const void *, int *);
typedef bool (*CuteQUdpSocketCall8)(const void *, qintptr, int, int, int *);
typedef void (*CuteQUdpSocketCall9)(const void *, int, const QVariant *, int *);
typedef const QVariant * (*CuteQUdpSocketCall10)(const void *, int, int *);
typedef void (*CuteQUdpSocketCall11)(const void *, int *);
typedef bool (*CuteQUdpSocketCall12)(const void *, int *);
typedef bool (*CuteQUdpSocketCall13)(const void *, int, int *);
typedef bool (*CuteQUdpSocketCall14)(const void *, int, int *);
typedef bool (*CuteQUdpSocketCall15)(const void *, int, int *);
typedef bool (*CuteQUdpSocketCall16)(const void *, int, int *);
typedef qint64 (*CuteQUdpSocketCall17)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQUdpSocketCall18)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQUdpSocketCall19)(const void *, qint64, int *);
typedef qint64 (*CuteQUdpSocketCall20)(const void *, const char *, qint64, int *);
typedef bool (*CuteQUdpSocketCall21)(const void *, int, int *);
typedef qint64 (*CuteQUdpSocketCall22)(const void *, int *);
typedef qint64 (*CuteQUdpSocketCall23)(const void *, int *);
typedef bool (*CuteQUdpSocketCall24)(const void *, qint64, int *);
typedef bool (*CuteQUdpSocketCall25)(const void *, int *);
typedef bool (*CuteQUdpSocketCall26)(const void *, int *);
typedef bool (*CuteQUdpSocketCall27)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQUdpSocketCall28)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQUdpSocketCall29)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUdpSocketCall30)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUdpSocketCall31)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUdpSocketCall32)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUdpSocketCall33)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUdpSocketCall34)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQUdpSocket : public QUdpSocket {
public:
  using QUdpSocket::QUdpSocket;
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
      CuteQUdpSocketCall0 cuteCall = reinterpret_cast<CuteQUdpSocketCall0>(taken[0]);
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
      CuteQUdpSocketCall1 cuteCall = reinterpret_cast<CuteQUdpSocketCall1>(taken[1]);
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
      CuteQUdpSocketCall2 cuteCall = reinterpret_cast<CuteQUdpSocketCall2>(taken[2]);
      cuteCall(this, &hostName, port, static_cast<int>(mode.toInt()), static_cast<int>(protocol), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::connectToHost(hostName, port, mode, protocol);
  }

  //  void QAbstractSocket::disconnectFromHost()
  void disconnectFromHost() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall3 cuteCall = reinterpret_cast<CuteQUdpSocketCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::disconnectFromHost();
  }

  //  qint64 QAbstractSocket::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall4 cuteCall = reinterpret_cast<CuteQUdpSocketCall4>(taken[4]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bytesAvailable();
  }

  //  qint64 QAbstractSocket::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall5 cuteCall = reinterpret_cast<CuteQUdpSocketCall5>(taken[5]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bytesToWrite();
  }

  //  void QAbstractSocket::setReadBufferSize(qint64 size)
  void setReadBufferSize(qint64 size) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall6 cuteCall = reinterpret_cast<CuteQUdpSocketCall6>(taken[6]);
      cuteCall(this, size, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::setReadBufferSize(size);
  }

  //  qintptr QAbstractSocket::socketDescriptor() const
  qintptr socketDescriptor() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall7 cuteCall = reinterpret_cast<CuteQUdpSocketCall7>(taken[7]);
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
      CuteQUdpSocketCall8 cuteCall = reinterpret_cast<CuteQUdpSocketCall8>(taken[8]);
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
      CuteQUdpSocketCall9 cuteCall = reinterpret_cast<CuteQUdpSocketCall9>(taken[9]);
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
      CuteQUdpSocketCall10 cuteCall = reinterpret_cast<CuteQUdpSocketCall10>(taken[10]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(option), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSocket::socketOption(option);
  }

  //  void QAbstractSocket::close()
  void close() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall11 cuteCall = reinterpret_cast<CuteQUdpSocketCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::close();
  }

  //  bool QAbstractSocket::isSequential() const
  bool isSequential() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall12 cuteCall = reinterpret_cast<CuteQUdpSocketCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::isSequential();
  }

  //  bool QAbstractSocket::waitForConnected(int msecs)
  bool waitForConnected(int msecs) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall13 cuteCall = reinterpret_cast<CuteQUdpSocketCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForConnected(msecs);
  }

  //  bool QAbstractSocket::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall14 cuteCall = reinterpret_cast<CuteQUdpSocketCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForReadyRead(msecs);
  }

  //  bool QAbstractSocket::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall15 cuteCall = reinterpret_cast<CuteQUdpSocketCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForBytesWritten(msecs);
  }

  //  bool QAbstractSocket::waitForDisconnected(int msecs)
  bool waitForDisconnected(int msecs) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall16 cuteCall = reinterpret_cast<CuteQUdpSocketCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForDisconnected(msecs);
  }

  //  qint64 QAbstractSocket::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall17 cuteCall = reinterpret_cast<CuteQUdpSocketCall17>(taken[17]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::readData(data, maxlen);
  }

  //  qint64 QAbstractSocket::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall18 cuteCall = reinterpret_cast<CuteQUdpSocketCall18>(taken[18]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::readLineData(data, maxlen);
  }

  //  qint64 QAbstractSocket::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall19 cuteCall = reinterpret_cast<CuteQUdpSocketCall19>(taken[19]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::skipData(maxSize);
  }

  //  qint64 QAbstractSocket::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall20 cuteCall = reinterpret_cast<CuteQUdpSocketCall20>(taken[20]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::writeData(data, len);
  }

  //  bool QIODevice::open(QIODeviceBase::OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall21 cuteCall = reinterpret_cast<CuteQUdpSocketCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::open(mode);
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall22 cuteCall = reinterpret_cast<CuteQUdpSocketCall22>(taken[22]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall23 cuteCall = reinterpret_cast<CuteQUdpSocketCall23>(taken[23]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall24 cuteCall = reinterpret_cast<CuteQUdpSocketCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall25 cuteCall = reinterpret_cast<CuteQUdpSocketCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall26 cuteCall = reinterpret_cast<CuteQUdpSocketCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQUdpSocketCall27 cuteCall = reinterpret_cast<CuteQUdpSocketCall27>(taken[27]);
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
      CuteQUdpSocketCall28 cuteCall = reinterpret_cast<CuteQUdpSocketCall28>(taken[28]);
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
      CuteQUdpSocketCall29 cuteCall = reinterpret_cast<CuteQUdpSocketCall29>(taken[29]);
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
      CuteQUdpSocketCall30 cuteCall = reinterpret_cast<CuteQUdpSocketCall30>(taken[30]);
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
      CuteQUdpSocketCall31 cuteCall = reinterpret_cast<CuteQUdpSocketCall31>(taken[31]);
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
      CuteQUdpSocketCall32 cuteCall = reinterpret_cast<CuteQUdpSocketCall32>(taken[32]);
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
      CuteQUdpSocketCall33 cuteCall = reinterpret_cast<CuteQUdpSocketCall33>(taken[33]);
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
      CuteQUdpSocketCall34 cuteCall = reinterpret_cast<CuteQUdpSocketCall34>(taken[34]);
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
    return QUdpSocket::metaObject();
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
    return QUdpSocket::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QUdpSocket::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QUdpSocket10metaObjectEv(
    const QUdpSocket *self) {
  return self->metaObject();
}

//  void *QUdpSocket::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QUdpSocket11qt_metacastEPKc(
    QUdpSocket *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QUdpSocket::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QUdpSocket11qt_metacallEN11QMetaObject4CallEiPPv(
    QUdpSocket *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QUdpSocket::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QUdpSocket2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QUdpSocket::tr(s, c, n));
}

//  QUdpSocket::QUdpSocket(QObject *parent)
extern "C" Q_DECL_EXPORT
QUdpSocket *ritual_ZN10QUdpSocketC1EP7QObject(QObject *parent) {
  return new CuteQUdpSocket(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQUdpSocket final : public CuteQUdpSocket {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQUdpSocket(CuteEnd end)
      : CuteQUdpSocket(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQUdpSocket() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QUdpSocket(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQUdpSocket));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QUdpSocket *ritual_cute_place_QUdpSocket(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQUdpSocket(
      reinterpret_cast<CutePlacedQUdpSocket::CuteEnd>(end));
}

//  QUdpSocket::~QUdpSocket()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUdpSocketD1Ev(QUdpSocket *self) {
  delete self;
}

#if QT_VERSION < QT_VERSION_CHECK(7,0,0) && !defined(Q_QDOC)
//  bool QUdpSocket::bind(QHostAddress::SpecialAddress addr, quint16 port,
//      BindMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QUdpSocket4bindEN12QHostAddress14SpecialAddressEt6QFlagsIN15QAbstractSocket8BindFlagEE(
    QUdpSocket *self,
    QHostAddress::SpecialAddress addr,
    quint16 port,
    int mode) {
  return self->bind(
      addr,
      port,
      QFlags<QAbstractSocket::BindFlag>::fromInt(mode));
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7,0,0) && !defined(Q_QDOC)

#if !defined(QT_NO_NETWORKINTERFACE)
//  bool QUdpSocket::joinMulticastGroup(const QHostAddress &groupAddress)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QUdpSocket18joinMulticastGroupERK12QHostAddress(
    QUdpSocket *self,
    const QHostAddress *groupAddress) {
  return self->joinMulticastGroup(*groupAddress);
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)

#if !defined(QT_NO_NETWORKINTERFACE)
//  bool QUdpSocket::joinMulticastGroup(const QHostAddress &groupAddress,
//      const QNetworkInterface &iface)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QUdpSocket18joinMulticastGroupERK12QHostAddressRK17QNetworkInterface(
    QUdpSocket *self,
    const QHostAddress *groupAddress,
    const QNetworkInterface *iface) {
  return self->joinMulticastGroup(*groupAddress, *iface);
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)

#if !defined(QT_NO_NETWORKINTERFACE)
//  bool QUdpSocket::leaveMulticastGroup(const QHostAddress &groupAddress)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QUdpSocket19leaveMulticastGroupERK12QHostAddress(
    QUdpSocket *self,
    const QHostAddress *groupAddress) {
  return self->leaveMulticastGroup(*groupAddress);
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)

#if !defined(QT_NO_NETWORKINTERFACE)
//  bool QUdpSocket::leaveMulticastGroup(const QHostAddress &groupAddress,
//      const QNetworkInterface &iface)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QUdpSocket19leaveMulticastGroupERK12QHostAddressRK17QNetworkInterface(
    QUdpSocket *self,
    const QHostAddress *groupAddress,
    const QNetworkInterface *iface) {
  return self->leaveMulticastGroup(*groupAddress, *iface);
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)

#if !defined(QT_NO_NETWORKINTERFACE)
//  QNetworkInterface QUdpSocket::multicastInterface() const
extern "C" Q_DECL_EXPORT
QNetworkInterface *ritual_ZNK10QUdpSocket18multicastInterfaceEv(
    const QUdpSocket *self) {
  return new QNetworkInterface(self->multicastInterface());
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)

#if !defined(QT_NO_NETWORKINTERFACE)
//  void QUdpSocket::setMulticastInterface(const QNetworkInterface &iface)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUdpSocket21setMulticastInterfaceERK17QNetworkInterface(
    QUdpSocket *self,
    const QNetworkInterface *iface) {
  self->setMulticastInterface(*iface);
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)

//  bool QUdpSocket::hasPendingDatagrams() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QUdpSocket19hasPendingDatagramsEv(const QUdpSocket *self) {
  return self->hasPendingDatagrams();
}

//  qint64 QUdpSocket::pendingDatagramSize() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK10QUdpSocket19pendingDatagramSizeEv(
    const QUdpSocket *self) {
  return self->pendingDatagramSize();
}

//  QNetworkDatagram QUdpSocket::receiveDatagram(qint64 maxSize)
extern "C" Q_DECL_EXPORT
QNetworkDatagram *ritual_ZN10QUdpSocket15receiveDatagramEx(
    QUdpSocket *self,
    qint64 maxSize) {
  return new QNetworkDatagram(self->receiveDatagram(maxSize));
}

//  qint64 QUdpSocket::readDatagram(char *data, qint64 maxlen, QHostAddress
//      *host, quint16 *port)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN10QUdpSocket12readDatagramEPcxP12QHostAddressPt(
    QUdpSocket *self,
    char *data,
    qint64 maxlen,
    QHostAddress *host,
    quint16 *port) {
  return self->readDatagram(data, maxlen, host, port);
}

//  qint64 QUdpSocket::writeDatagram(const QNetworkDatagram &datagram)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN10QUdpSocket13writeDatagramERK16QNetworkDatagram(
    QUdpSocket *self,
    const QNetworkDatagram *datagram) {
  return self->writeDatagram(*datagram);
}

//  qint64 QUdpSocket::writeDatagram(const char *data, qint64 len, const
//      QHostAddress &host, quint16 port)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN10QUdpSocket13writeDatagramEPKcxRK12QHostAddresst(
    QUdpSocket *self,
    const char *data,
    qint64 len,
    const QHostAddress *host,
    quint16 port) {
  return self->writeDatagram(data, len, *host, port);
}

//  qint64 QUdpSocket::writeDatagram(const QByteArray &datagram, const
//      QHostAddress &host, quint16 port)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN10QUdpSocket13writeDatagramERK10QByteArrayRK12QHostAddresst(
    QUdpSocket *self,
    const QByteArray *datagram,
    const QHostAddress *host,
    quint16 port) {
  return self->writeDatagram(*datagram, *host, port);
}

//  a Python function taken by a CuteQUdpSocket, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QUdpSocket(QUdpSocket *self, const char *key, void *call) {
  return static_cast<CuteQUdpSocket *>(self)->take(key, call);
}

//  the method list moc wrote for QUdpSocket, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QUdpSocket() {
  return &QUdpSocket::staticMetaObject;
}

#endif  // !defined(QT_NO_UDPSOCKET)
