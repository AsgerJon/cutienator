//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qsctpsocket.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(sctp)
#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
#include <QtNetwork/qsctpsocket.h>
#include <QtCore/qstring.h>
#include <QtNetwork/qnetworkdatagram.h>
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QSctpSocket may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSctpSocket : QSctpSocket {
  using QSctpSocket::readData;
  using QSctpSocket::readLineData;
};

//  A QSctpSocket that Python can take functions over in. Every QSctpSocket
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
typedef void (*CuteQSctpSocketCall0)(const void *, int *);
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)
#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
typedef void (*CuteQSctpSocketCall1)(const void *, int *);
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)
#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
typedef qint64 (*CuteQSctpSocketCall2)(const void *, char *, qint64, int *);
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)
#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
typedef qint64 (*CuteQSctpSocketCall3)(const void *, char *, qint64, int *);
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)
typedef void (*CuteQSctpSocketCall4)(const void *, int *);
typedef bool (*CuteQSctpSocketCall5)(const void *, const QHostAddress *, quint16, int, int *);
typedef void (*CuteQSctpSocketCall6)(const void *, const QString *, quint16, int, int, int *);
typedef qint64 (*CuteQSctpSocketCall7)(const void *, int *);
typedef qint64 (*CuteQSctpSocketCall8)(const void *, int *);
typedef void (*CuteQSctpSocketCall9)(const void *, qint64, int *);
typedef qintptr (*CuteQSctpSocketCall10)(const void *, int *);
typedef bool (*CuteQSctpSocketCall11)(const void *, qintptr, int, int, int *);
typedef void (*CuteQSctpSocketCall12)(const void *, int, const QVariant *, int *);
typedef const QVariant * (*CuteQSctpSocketCall13)(const void *, int, int *);
typedef bool (*CuteQSctpSocketCall14)(const void *, int *);
typedef bool (*CuteQSctpSocketCall15)(const void *, int, int *);
typedef bool (*CuteQSctpSocketCall16)(const void *, int, int *);
typedef bool (*CuteQSctpSocketCall17)(const void *, int, int *);
typedef bool (*CuteQSctpSocketCall18)(const void *, int, int *);
typedef qint64 (*CuteQSctpSocketCall19)(const void *, qint64, int *);
typedef qint64 (*CuteQSctpSocketCall20)(const void *, const char *, qint64, int *);
typedef bool (*CuteQSctpSocketCall21)(const void *, int, int *);
typedef qint64 (*CuteQSctpSocketCall22)(const void *, int *);
typedef qint64 (*CuteQSctpSocketCall23)(const void *, int *);
typedef bool (*CuteQSctpSocketCall24)(const void *, qint64, int *);
typedef bool (*CuteQSctpSocketCall25)(const void *, int *);
typedef bool (*CuteQSctpSocketCall26)(const void *, int *);
typedef bool (*CuteQSctpSocketCall27)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSctpSocketCall28)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSctpSocketCall29)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSctpSocketCall30)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSctpSocketCall31)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSctpSocketCall32)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSctpSocketCall33)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSctpSocketCall34)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSctpSocket : public QSctpSocket {
public:
  using QSctpSocket::QSctpSocket;
  void *taken[35] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)
#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN15QAbstractSocket18disconnectFromHostEv")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)
#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)
#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN15QAbstractSocket6resumeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket4bindERK12QHostAddresst6QFlagsINS_8BindFlagEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket13connectToHostERK7QStringt6QFlagsIN13QIODeviceBase12OpenModeFlagEENS_20NetworkLayerProtocolE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket17setReadBufferSizeEx")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QAbstractSocket16socketDescriptorEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket19setSocketDescriptorExNS_11SocketStateE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket15setSocketOptionENS_12SocketOptionERK8QVariant")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QAbstractSocket12socketOptionENS_12SocketOptionE")) {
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

#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
  //  void QSctpSocket::close()
  void close() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall0 cuteCall = reinterpret_cast<CuteQSctpSocketCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSctpSocket::close();
  }
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)

#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
  //  void QSctpSocket::disconnectFromHost()
  void disconnectFromHost() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall1 cuteCall = reinterpret_cast<CuteQSctpSocketCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSctpSocket::disconnectFromHost();
  }
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)

#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
  //  qint64 QSctpSocket::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall2 cuteCall = reinterpret_cast<CuteQSctpSocketCall2>(taken[2]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSctpSocket::readData(data, maxlen);
  }
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)

#if !defined(QT_NO_SCTP) || defined(Q_QDOC)
  //  qint64 QSctpSocket::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall3 cuteCall = reinterpret_cast<CuteQSctpSocketCall3>(taken[3]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSctpSocket::readLineData(data, maxlen);
  }
#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)

  //  void QAbstractSocket::resume()
  void resume() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall4 cuteCall = reinterpret_cast<CuteQSctpSocketCall4>(taken[4]);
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
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall5 cuteCall = reinterpret_cast<CuteQSctpSocketCall5>(taken[5]);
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
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall6 cuteCall = reinterpret_cast<CuteQSctpSocketCall6>(taken[6]);
      cuteCall(this, &hostName, port, static_cast<int>(mode.toInt()), static_cast<int>(protocol), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::connectToHost(hostName, port, mode, protocol);
  }

  //  qint64 QAbstractSocket::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall7 cuteCall = reinterpret_cast<CuteQSctpSocketCall7>(taken[7]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bytesAvailable();
  }

  //  qint64 QAbstractSocket::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall8 cuteCall = reinterpret_cast<CuteQSctpSocketCall8>(taken[8]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bytesToWrite();
  }

  //  void QAbstractSocket::setReadBufferSize(qint64 size)
  void setReadBufferSize(qint64 size) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall9 cuteCall = reinterpret_cast<CuteQSctpSocketCall9>(taken[9]);
      cuteCall(this, size, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::setReadBufferSize(size);
  }

  //  qintptr QAbstractSocket::socketDescriptor() const
  qintptr socketDescriptor() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall10 cuteCall = reinterpret_cast<CuteQSctpSocketCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall11 cuteCall = reinterpret_cast<CuteQSctpSocketCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall12 cuteCall = reinterpret_cast<CuteQSctpSocketCall12>(taken[12]);
      cuteCall(this, static_cast<int>(option), &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSocket::setSocketOption(option, value);
  }

  //  QVariant QAbstractSocket::socketOption(QAbstractSocket::SocketOption
  //      option)
  QVariant socketOption(QAbstractSocket::SocketOption option) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall13 cuteCall = reinterpret_cast<CuteQSctpSocketCall13>(taken[13]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(option), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSocket::socketOption(option);
  }

  //  bool QAbstractSocket::isSequential() const
  bool isSequential() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall14 cuteCall = reinterpret_cast<CuteQSctpSocketCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::isSequential();
  }

  //  bool QAbstractSocket::waitForConnected(int msecs)
  bool waitForConnected(int msecs) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall15 cuteCall = reinterpret_cast<CuteQSctpSocketCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForConnected(msecs);
  }

  //  bool QAbstractSocket::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall16 cuteCall = reinterpret_cast<CuteQSctpSocketCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForReadyRead(msecs);
  }

  //  bool QAbstractSocket::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall17 cuteCall = reinterpret_cast<CuteQSctpSocketCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForBytesWritten(msecs);
  }

  //  bool QAbstractSocket::waitForDisconnected(int msecs)
  bool waitForDisconnected(int msecs) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall18 cuteCall = reinterpret_cast<CuteQSctpSocketCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::waitForDisconnected(msecs);
  }

  //  qint64 QAbstractSocket::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall19 cuteCall = reinterpret_cast<CuteQSctpSocketCall19>(taken[19]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::skipData(maxSize);
  }

  //  qint64 QAbstractSocket::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall20 cuteCall = reinterpret_cast<CuteQSctpSocketCall20>(taken[20]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::writeData(data, len);
  }

  //  bool QIODevice::open(QIODeviceBase::OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall21 cuteCall = reinterpret_cast<CuteQSctpSocketCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::open(mode);
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall22 cuteCall = reinterpret_cast<CuteQSctpSocketCall22>(taken[22]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall23 cuteCall = reinterpret_cast<CuteQSctpSocketCall23>(taken[23]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall24 cuteCall = reinterpret_cast<CuteQSctpSocketCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall25 cuteCall = reinterpret_cast<CuteQSctpSocketCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall26 cuteCall = reinterpret_cast<CuteQSctpSocketCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQSctpSocketCall27 cuteCall = reinterpret_cast<CuteQSctpSocketCall27>(taken[27]);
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
      CuteQSctpSocketCall28 cuteCall = reinterpret_cast<CuteQSctpSocketCall28>(taken[28]);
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
      CuteQSctpSocketCall29 cuteCall = reinterpret_cast<CuteQSctpSocketCall29>(taken[29]);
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
      CuteQSctpSocketCall30 cuteCall = reinterpret_cast<CuteQSctpSocketCall30>(taken[30]);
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
      CuteQSctpSocketCall31 cuteCall = reinterpret_cast<CuteQSctpSocketCall31>(taken[31]);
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
      CuteQSctpSocketCall32 cuteCall = reinterpret_cast<CuteQSctpSocketCall32>(taken[32]);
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
      CuteQSctpSocketCall33 cuteCall = reinterpret_cast<CuteQSctpSocketCall33>(taken[33]);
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
      CuteQSctpSocketCall34 cuteCall = reinterpret_cast<CuteQSctpSocketCall34>(taken[34]);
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
    return cuteClassMeta ? cuteClassMeta : QSctpSocket::metaObject();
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
    return QSctpSocket::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSctpSocket::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QSctpSocket10metaObjectEv(
    const QSctpSocket *self) {
  return self->metaObject();
}

//  void *QSctpSocket::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QSctpSocket11qt_metacastEPKc(
    QSctpSocket *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSctpSocket::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QSctpSocket11qt_metacallEN11QMetaObject4CallEiPPv(
    QSctpSocket *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSctpSocket::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QSctpSocket2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSctpSocket::tr(s, c, n));
}

//  QSctpSocket::QSctpSocket(QObject *parent)
extern "C" Q_DECL_EXPORT
QSctpSocket *ritual_ZN11QSctpSocketC1EP7QObject(QObject *parent) {
  return new CuteQSctpSocket(parent);
}

//  QSctpSocket::~QSctpSocket()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSctpSocketD1Ev(QSctpSocket *self) {
  delete self;
}

//  void QSctpSocket::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSctpSocket5closeEv(QSctpSocket *self) {
  self->close();
}

//  void QSctpSocket::disconnectFromHost()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSctpSocket18disconnectFromHostEv(QSctpSocket *self) {
  self->disconnectFromHost();
}

//  void QSctpSocket::setMaximumChannelCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSctpSocket22setMaximumChannelCountEi(
    QSctpSocket *self,
    int count) {
  self->setMaximumChannelCount(count);
}

//  int QSctpSocket::maximumChannelCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSctpSocket19maximumChannelCountEv(const QSctpSocket *self) {
  return self->maximumChannelCount();
}

//  bool QSctpSocket::isInDatagramMode() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSctpSocket16isInDatagramModeEv(const QSctpSocket *self) {
  return self->isInDatagramMode();
}

//  QNetworkDatagram QSctpSocket::readDatagram()
extern "C" Q_DECL_EXPORT
QNetworkDatagram *ritual_ZN11QSctpSocket12readDatagramEv(QSctpSocket *self) {
  return new QNetworkDatagram(self->readDatagram());
}

//  bool QSctpSocket::writeDatagram(const QNetworkDatagram &datagram)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSctpSocket13writeDatagramERK16QNetworkDatagram(
    QSctpSocket *self,
    const QNetworkDatagram *datagram) {
  return self->writeDatagram(*datagram);
}

//  qint64 QSctpSocket::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN11QSctpSocket8readDataEPcx(
    QSctpSocket *self,
    char *data,
    qint64 maxlen) {
  return self->readData(data, maxlen);
}

//  qint64 QSctpSocket::readLineData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN11QSctpSocket12readLineDataEPcx(
    QSctpSocket *self,
    char *data,
    qint64 maxlen) {
  return self->readLineData(data, maxlen);
}

//  QSctpSocketPrivate *QSctpSocket::d_func()
extern "C" Q_DECL_EXPORT
QSctpSocketPrivate *ritual_ZN11QSctpSocket6d_funcEv(QSctpSocket *self) {
  return self->d_func();
}

//  const QSctpSocketPrivate *QSctpSocket::d_func() const
extern "C" Q_DECL_EXPORT
const QSctpSocketPrivate *ritual_ZNK11QSctpSocket6d_funcEv(
    const QSctpSocket *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQSctpSocket, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSctpSocket(
    QSctpSocket *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSctpSocket *>(self)->take(key, call);
}

//  the method list moc wrote for QSctpSocket, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSctpSocket() {
  return &QSctpSocket::staticMetaObject;
}

//  void QSctpSocket::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QSctpSocket5closeEv(QSctpSocket *self) {
  self->QSctpSocket::close();
}

//  void QSctpSocket::disconnectFromHost()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QSctpSocket18disconnectFromHostEv(QSctpSocket *self) {
  self->QSctpSocket::disconnectFromHost();
}

//  qint64 QSctpSocket::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN11QSctpSocket8readDataEPcx(
    QSctpSocket *self,
    char *data,
    qint64 maxlen) {
  return static_cast<OwnQSctpSocket *>(self)->OwnQSctpSocket::readData(
      data,
      maxlen);
}

//  qint64 QSctpSocket::readLineData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN11QSctpSocket12readLineDataEPcx(
    QSctpSocket *self,
    char *data,
    qint64 maxlen) {
  return static_cast<OwnQSctpSocket *>(self)->OwnQSctpSocket::readLineData(
      data,
      maxlen);
}

#endif  // !defined(QT_NO_SCTP) || defined(Q_QDOC)
#endif  // QT_CONFIG(sctp)
