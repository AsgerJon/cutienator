//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qsslsocket.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_ssl_protocol_list_make, _add, _size, _at and _drop,
//  ritual_cute_implemented_class_list_make, _add, _size, _at and _drop, and
//  ritual_cute_supported_feature_list_make, _add, _size, _at and _drop,
//  written by hand on 2026-12-07 and kept by hand, at the end of the file,
//  and ritual_cute_ssl_socket_has_socket, written by hand on 2026-12-22 (the
//  ledger's P217), the last one; see bin/dev_tooling/by_hand.txt. Edited by
//  hand on 2026-12-24 (the ledger's P288): 'CuteQSslSocket',
//  'CutePlacedQSslSocket', 'ritual_cute_placed_size_QSslSocket',
//  'ritual_cute_place_QSslSocket'.
#include <new>
#include <QtNetwork/qtnetworkglobal.h>
#if !defined(QT_NO_SSL)
#include <QtNetwork/qsslsocket.h>
#include <QtNetwork/qtcpsocket.h>
#include <typeinfo>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtNetwork/qsslconfiguration.h>
#include <QtNetwork/qsslcertificate.h>
#include <QtNetwork/qsslcipher.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/qocspresponse.h>
#endif
#include <QtNetwork/qsslkey.h>
#include <QtCore/qbytearray.h>
#include <QtNetwork/qsslerror.h>
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>
#include <QtNetwork/QSsl>
#include <QtCore/QString>

//  Only a class built on QSslSocket may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSslSocket : QSslSocket {
  using QSslSocket::readData;
  using QSslSocket::skipData;
  using QSslSocket::writeData;
};

//  A QSslSocket that Python can take functions over in. Every QSslSocket
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_SSL)
typedef void (*CuteQSslSocketCall0)(const void *, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef bool (*CuteQSslSocketCall1)(const void *, qintptr, int, int, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef void (*CuteQSslSocketCall2)(const void *, const QString *, quint16, int, int, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef void (*CuteQSslSocketCall3)(const void *, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef void (*CuteQSslSocketCall4)(const void *, int, const QVariant *, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef const QVariant * (*CuteQSslSocketCall5)(const void *, int, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef qint64 (*CuteQSslSocketCall6)(const void *, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef qint64 (*CuteQSslSocketCall7)(const void *, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef bool (*CuteQSslSocketCall8)(const void *, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef void (*CuteQSslSocketCall9)(const void *, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef bool (*CuteQSslSocketCall10)(const void *, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef void (*CuteQSslSocketCall11)(const void *, qint64, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef bool (*CuteQSslSocketCall12)(const void *, int, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef bool (*CuteQSslSocketCall13)(const void *, int, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef bool (*CuteQSslSocketCall14)(const void *, int, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef bool (*CuteQSslSocketCall15)(const void *, int, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef qint64 (*CuteQSslSocketCall16)(const void *, char *, qint64, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef qint64 (*CuteQSslSocketCall17)(const void *, qint64, int *);
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
typedef qint64 (*CuteQSslSocketCall18)(const void *, const char *, qint64, int *);
#endif  // !defined(QT_NO_SSL)
typedef bool (*CuteQSslSocketCall19)(const void *, const QHostAddress *, quint16, int, int *);
typedef qintptr (*CuteQSslSocketCall20)(const void *, int *);
typedef bool (*CuteQSslSocketCall21)(const void *, int *);
typedef qint64 (*CuteQSslSocketCall22)(const void *, char *, qint64, int *);
typedef bool (*CuteQSslSocketCall23)(const void *, int, int *);
typedef qint64 (*CuteQSslSocketCall24)(const void *, int *);
typedef qint64 (*CuteQSslSocketCall25)(const void *, int *);
typedef bool (*CuteQSslSocketCall26)(const void *, qint64, int *);
typedef bool (*CuteQSslSocketCall27)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSslSocketCall28)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSslSocketCall29)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSslSocketCall30)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSslSocketCall31)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSslSocketCall32)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSslSocketCall33)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSslSocketCall34)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSslSocket : public QSslSocket {
public:
  using QSslSocket::QSslSocket;
  void *taken[35] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket6resumeEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket19setSocketDescriptorExNS_11SocketStateE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket13connectToHostERK7QStringt6QFlagsIN13QIODeviceBase12OpenModeFlagEENS_20NetworkLayerProtocolE")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket18disconnectFromHostEv")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket15setSocketOptionENS_12SocketOptionERK8QVariant")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket12socketOptionENS_12SocketOptionE")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket17setReadBufferSizeEx")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket16waitForConnectedEi")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket19waitForDisconnectedEi")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
#if !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_SSL)
    if (!std::strcmp(key, "_ZN15QAbstractSocket4bindERK12QHostAddresst6QFlagsINS_8BindFlagEE")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QAbstractSocket16socketDescriptorEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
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

#if !defined(QT_NO_SSL)
  //  void QSslSocket::resume()
  void resume() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSslSocketCall0 cuteCall = reinterpret_cast<CuteQSslSocketCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSslSocket::resume();
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  bool QSslSocket::setSocketDescriptor(qintptr socketDescriptor,
  //      SocketState state, OpenMode openMode)
  bool setSocketDescriptor(
      qintptr socketDescriptor,
      QAbstractSocket::SocketState state,
      QIODeviceBase::OpenMode openMode) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSslSocketCall1 cuteCall = reinterpret_cast<CuteQSslSocketCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, socketDescriptor, static_cast<int>(state), static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::setSocketDescriptor(socketDescriptor, state, openMode);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  void QSslSocket::connectToHost(const QString &hostName, quint16 port,
  //      OpenMode openMode, NetworkLayerProtocol protocol)
  void connectToHost(
      const QString &hostName,
      quint16 port,
      QIODeviceBase::OpenMode openMode,
      QAbstractSocket::NetworkLayerProtocol protocol) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSslSocketCall2 cuteCall = reinterpret_cast<CuteQSslSocketCall2>(taken[2]);
      cuteCall(this, &hostName, port, static_cast<int>(openMode.toInt()), static_cast<int>(protocol), &cuteHandled);
      if (cuteHandled) return;
    }
    QSslSocket::connectToHost(hostName, port, openMode, protocol);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  void QSslSocket::disconnectFromHost()
  void disconnectFromHost() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSslSocketCall3 cuteCall = reinterpret_cast<CuteQSslSocketCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSslSocket::disconnectFromHost();
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  void QSslSocket::setSocketOption(QAbstractSocket::SocketOption
  //      option, const QVariant &value)
  void setSocketOption(
      QAbstractSocket::SocketOption option,
      const QVariant &value) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSslSocketCall4 cuteCall = reinterpret_cast<CuteQSslSocketCall4>(taken[4]);
      cuteCall(this, static_cast<int>(option), &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QSslSocket::setSocketOption(option, value);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  QVariant QSslSocket::socketOption(QAbstractSocket::SocketOption
  //      option)
  QVariant socketOption(QAbstractSocket::SocketOption option) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSslSocketCall5 cuteCall = reinterpret_cast<CuteQSslSocketCall5>(taken[5]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(option), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSslSocket::socketOption(option);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  qint64 QSslSocket::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSslSocketCall6 cuteCall = reinterpret_cast<CuteQSslSocketCall6>(taken[6]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::bytesAvailable();
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  qint64 QSslSocket::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSslSocketCall7 cuteCall = reinterpret_cast<CuteQSslSocketCall7>(taken[7]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::bytesToWrite();
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  bool QSslSocket::canReadLine() const
  bool canReadLine() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSslSocketCall8 cuteCall = reinterpret_cast<CuteQSslSocketCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::canReadLine();
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  void QSslSocket::close()
  void close() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSslSocketCall9 cuteCall = reinterpret_cast<CuteQSslSocketCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSslSocket::close();
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  bool QSslSocket::atEnd() const
  bool atEnd() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSslSocketCall10 cuteCall = reinterpret_cast<CuteQSslSocketCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::atEnd();
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  void QSslSocket::setReadBufferSize(qint64 size)
  void setReadBufferSize(qint64 size) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSslSocketCall11 cuteCall = reinterpret_cast<CuteQSslSocketCall11>(taken[11]);
      cuteCall(this, size, &cuteHandled);
      if (cuteHandled) return;
    }
    QSslSocket::setReadBufferSize(size);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  bool QSslSocket::waitForConnected(int msecs)
  bool waitForConnected(int msecs) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSslSocketCall12 cuteCall = reinterpret_cast<CuteQSslSocketCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::waitForConnected(msecs);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  bool QSslSocket::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSslSocketCall13 cuteCall = reinterpret_cast<CuteQSslSocketCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::waitForReadyRead(msecs);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  bool QSslSocket::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSslSocketCall14 cuteCall = reinterpret_cast<CuteQSslSocketCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::waitForBytesWritten(msecs);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  bool QSslSocket::waitForDisconnected(int msecs)
  bool waitForDisconnected(int msecs) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSslSocketCall15 cuteCall = reinterpret_cast<CuteQSslSocketCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::waitForDisconnected(msecs);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  qint64 QSslSocket::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSslSocketCall16 cuteCall = reinterpret_cast<CuteQSslSocketCall16>(taken[16]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::readData(data, maxlen);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  qint64 QSslSocket::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSslSocketCall17 cuteCall = reinterpret_cast<CuteQSslSocketCall17>(taken[17]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::skipData(maxSize);
  }
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
  //  qint64 QSslSocket::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSslSocketCall18 cuteCall = reinterpret_cast<CuteQSslSocketCall18>(taken[18]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSslSocket::writeData(data, len);
  }
#endif  // !defined(QT_NO_SSL)

  //  bool QAbstractSocket::bind(const QHostAddress &address, quint16 port,
  //      BindMode mode)
  bool bind(
      const QHostAddress &address,
      quint16 port,
      QAbstractSocket::BindMode mode) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSslSocketCall19 cuteCall = reinterpret_cast<CuteQSslSocketCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, &address, port, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::bind(address, port, mode);
  }

  //  qintptr QAbstractSocket::socketDescriptor() const
  qintptr socketDescriptor() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSslSocketCall20 cuteCall = reinterpret_cast<CuteQSslSocketCall20>(taken[20]);
      qintptr cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::socketDescriptor();
  }

  //  bool QAbstractSocket::isSequential() const
  bool isSequential() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQSslSocketCall21 cuteCall = reinterpret_cast<CuteQSslSocketCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::isSequential();
  }

  //  qint64 QAbstractSocket::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQSslSocketCall22 cuteCall = reinterpret_cast<CuteQSslSocketCall22>(taken[22]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractSocket::readLineData(data, maxlen);
  }

  //  bool QIODevice::open(QIODeviceBase::OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQSslSocketCall23 cuteCall = reinterpret_cast<CuteQSslSocketCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::open(mode);
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQSslSocketCall24 cuteCall = reinterpret_cast<CuteQSslSocketCall24>(taken[24]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQSslSocketCall25 cuteCall = reinterpret_cast<CuteQSslSocketCall25>(taken[25]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQSslSocketCall26 cuteCall = reinterpret_cast<CuteQSslSocketCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQSslSocketCall27 cuteCall = reinterpret_cast<CuteQSslSocketCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQSslSocketCall28 cuteCall = reinterpret_cast<CuteQSslSocketCall28>(taken[28]);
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
      CuteQSslSocketCall29 cuteCall = reinterpret_cast<CuteQSslSocketCall29>(taken[29]);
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
      CuteQSslSocketCall30 cuteCall = reinterpret_cast<CuteQSslSocketCall30>(taken[30]);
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
      CuteQSslSocketCall31 cuteCall = reinterpret_cast<CuteQSslSocketCall31>(taken[31]);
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
      CuteQSslSocketCall32 cuteCall = reinterpret_cast<CuteQSslSocketCall32>(taken[32]);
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
      CuteQSslSocketCall33 cuteCall = reinterpret_cast<CuteQSslSocketCall33>(taken[33]);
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
      CuteQSslSocketCall34 cuteCall = reinterpret_cast<CuteQSslSocketCall34>(taken[34]);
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
    return QSslSocket::metaObject();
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
    return QSslSocket::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSslSocket::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QSslSocket10metaObjectEv(
    const QSslSocket *self) {
  return self->metaObject();
}

//  void *QSslSocket::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QSslSocket11qt_metacastEPKc(
    QSslSocket *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSslSocket::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QSslSocket11qt_metacallEN11QMetaObject4CallEiPPv(
    QSslSocket *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSslSocket::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QSslSocket2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSslSocket::tr(s, c, n));
}

//  QSslSocket::QSslSocket(QObject *parent)
extern "C" Q_DECL_EXPORT
QSslSocket *ritual_ZN10QSslSocketC1EP7QObject(QObject *parent) {
  return new CuteQSslSocket(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQSslSocket final : public CuteQSslSocket {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQSslSocket(CuteEnd end)
      : CuteQSslSocket(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQSslSocket() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QSslSocket(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQSslSocket));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QSslSocket *ritual_cute_place_QSslSocket(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQSslSocket(
      reinterpret_cast<CutePlacedQSslSocket::CuteEnd>(end));
}

//  QSslSocket::~QSslSocket()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocketD1Ev(QSslSocket *self) {
  delete self;
}

//  void QSslSocket::resume()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket6resumeEv(QSslSocket *self) {
  self->resume();
}

//  void QSslSocket::connectToHostEncrypted(const QString &hostName, quint16
//      port, OpenMode mode, NetworkLayerProtocol protocol)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket22connectToHostEncryptedERK7QStringt6QFlagsIN13QIODeviceBase12OpenModeFlagEEN15QAbstractSocket20NetworkLayerProtocolE(
    QSslSocket *self,
    const QString *hostName,
    quint16 port,
    int mode,
    QAbstractSocket::NetworkLayerProtocol protocol) {
  self->connectToHostEncrypted(
      *hostName,
      port,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode),
      protocol);
}

//  void QSslSocket::connectToHostEncrypted(const QString &hostName, quint16
//      port, const QString &sslPeerName, OpenMode mode, NetworkLayerProtocol
//      protocol)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket22connectToHostEncryptedERK7QStringtS2_6QFlagsIN13QIODeviceBase12OpenModeFlagEEN15QAbstractSocket20NetworkLayerProtocolE(
    QSslSocket *self,
    const QString *hostName,
    quint16 port,
    const QString *sslPeerName,
    int mode,
    QAbstractSocket::NetworkLayerProtocol protocol) {
  self->connectToHostEncrypted(
      *hostName,
      port,
      *sslPeerName,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode),
      protocol);
}

//  bool QSslSocket::setSocketDescriptor(qintptr socketDescriptor,
//      SocketState state, OpenMode openMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket19setSocketDescriptorExN15QAbstractSocket11SocketStateE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QSslSocket *self,
    qintptr socketDescriptor,
    QAbstractSocket::SocketState state,
    int openMode) {
  return self->setSocketDescriptor(
      socketDescriptor,
      state,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QSslSocket::connectToHost(const QString &hostName, quint16 port,
//      OpenMode openMode, NetworkLayerProtocol protocol)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket13connectToHostERK7QStringt6QFlagsIN13QIODeviceBase12OpenModeFlagEEN15QAbstractSocket20NetworkLayerProtocolE(
    QSslSocket *self,
    const QString *hostName,
    quint16 port,
    int openMode,
    QAbstractSocket::NetworkLayerProtocol protocol) {
  self->connectToHost(
      *hostName,
      port,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode),
      protocol);
}

//  void QSslSocket::disconnectFromHost()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket18disconnectFromHostEv(QSslSocket *self) {
  self->disconnectFromHost();
}

//  void QSslSocket::setSocketOption(QAbstractSocket::SocketOption option,
//      const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket15setSocketOptionEN15QAbstractSocket12SocketOptionERK8QVariant(
    QSslSocket *self,
    QAbstractSocket::SocketOption option,
    const QVariant *value) {
  self->setSocketOption(option, *value);
}

//  QVariant QSslSocket::socketOption(QAbstractSocket::SocketOption option)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN10QSslSocket12socketOptionEN15QAbstractSocket12SocketOptionE(
    QSslSocket *self,
    QAbstractSocket::SocketOption option) {
  return new QVariant(self->socketOption(option));
}

//  SslMode QSslSocket::mode() const
extern "C" Q_DECL_EXPORT
QSslSocket::SslMode ritual_ZNK10QSslSocket4modeEv(const QSslSocket *self) {
  return self->mode();
}

//  bool QSslSocket::isEncrypted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QSslSocket11isEncryptedEv(const QSslSocket *self) {
  return self->isEncrypted();
}

//  QSsl::SslProtocol QSslSocket::protocol() const
extern "C" Q_DECL_EXPORT
QSsl::SslProtocol ritual_ZNK10QSslSocket8protocolEv(const QSslSocket *self) {
  return self->protocol();
}

//  void QSslSocket::setProtocol(QSsl::SslProtocol protocol)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket11setProtocolEN4QSsl11SslProtocolE(
    QSslSocket *self,
    QSsl::SslProtocol protocol) {
  self->setProtocol(protocol);
}

//  QSslSocket::PeerVerifyMode QSslSocket::peerVerifyMode() const
extern "C" Q_DECL_EXPORT
QSslSocket::PeerVerifyMode ritual_ZNK10QSslSocket14peerVerifyModeEv(
    const QSslSocket *self) {
  return self->peerVerifyMode();
}

//  void QSslSocket::setPeerVerifyMode(QSslSocket::PeerVerifyMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket17setPeerVerifyModeENS_14PeerVerifyModeE(
    QSslSocket *self,
    QSslSocket::PeerVerifyMode mode) {
  self->setPeerVerifyMode(mode);
}

//  int QSslSocket::peerVerifyDepth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QSslSocket15peerVerifyDepthEv(const QSslSocket *self) {
  return self->peerVerifyDepth();
}

//  void QSslSocket::setPeerVerifyDepth(int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket18setPeerVerifyDepthEi(
    QSslSocket *self,
    int depth) {
  self->setPeerVerifyDepth(depth);
}

//  QString QSslSocket::peerVerifyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QSslSocket14peerVerifyNameEv(const QSslSocket *self) {
  return new QString(self->peerVerifyName());
}

//  void QSslSocket::setPeerVerifyName(const QString &hostName)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket17setPeerVerifyNameERK7QString(
    QSslSocket *self,
    const QString *hostName) {
  self->setPeerVerifyName(*hostName);
}

//  qint64 QSslSocket::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK10QSslSocket14bytesAvailableEv(const QSslSocket *self) {
  return self->bytesAvailable();
}

//  qint64 QSslSocket::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK10QSslSocket12bytesToWriteEv(const QSslSocket *self) {
  return self->bytesToWrite();
}

//  bool QSslSocket::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QSslSocket11canReadLineEv(const QSslSocket *self) {
  return self->canReadLine();
}

//  void QSslSocket::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket5closeEv(QSslSocket *self) {
  self->close();
}

//  bool QSslSocket::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QSslSocket5atEndEv(const QSslSocket *self) {
  return self->atEnd();
}

//  void QSslSocket::setReadBufferSize(qint64 size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket17setReadBufferSizeEx(
    QSslSocket *self,
    qint64 size) {
  self->setReadBufferSize(size);
}

//  qint64 QSslSocket::encryptedBytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK10QSslSocket23encryptedBytesAvailableEv(
    const QSslSocket *self) {
  return self->encryptedBytesAvailable();
}

//  qint64 QSslSocket::encryptedBytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK10QSslSocket21encryptedBytesToWriteEv(
    const QSslSocket *self) {
  return self->encryptedBytesToWrite();
}

//  QSslConfiguration QSslSocket::sslConfiguration() const
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_ZNK10QSslSocket16sslConfigurationEv(
    const QSslSocket *self) {
  return new QSslConfiguration(self->sslConfiguration());
}

//  void QSslSocket::setSslConfiguration(const QSslConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket19setSslConfigurationERK17QSslConfiguration(
    QSslSocket *self,
    const QSslConfiguration *config) {
  self->setSslConfiguration(*config);
}

//  void QSslSocket::setLocalCertificateChain(const QList<QSslCertificate>
//      &localChain)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket24setLocalCertificateChainERK5QListI15QSslCertificateE(
    QSslSocket *self,
    const QList<QSslCertificate> *localChain) {
  self->setLocalCertificateChain(*localChain);
}

//  QList<QSslCertificate> QSslSocket::localCertificateChain() const
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_ZNK10QSslSocket21localCertificateChainEv(
    const QSslSocket *self) {
  return new QList<QSslCertificate>(self->localCertificateChain());
}

//  void QSslSocket::setLocalCertificate(const QSslCertificate &certificate)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket19setLocalCertificateERK15QSslCertificate(
    QSslSocket *self,
    const QSslCertificate *certificate) {
  self->setLocalCertificate(*certificate);
}

//  void QSslSocket::setLocalCertificate(const QString &fileName,
//      QSsl::EncodingFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket19setLocalCertificateERK7QStringN4QSsl14EncodingFormatE(
    QSslSocket *self,
    const QString *fileName,
    QSsl::EncodingFormat format) {
  self->setLocalCertificate(*fileName, format);
}

//  QSslCertificate QSslSocket::localCertificate() const
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_ZNK10QSslSocket16localCertificateEv(
    const QSslSocket *self) {
  return new QSslCertificate(self->localCertificate());
}

//  QSslCertificate QSslSocket::peerCertificate() const
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_ZNK10QSslSocket15peerCertificateEv(
    const QSslSocket *self) {
  return new QSslCertificate(self->peerCertificate());
}

//  QList<QSslCertificate> QSslSocket::peerCertificateChain() const
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_ZNK10QSslSocket20peerCertificateChainEv(
    const QSslSocket *self) {
  return new QList<QSslCertificate>(self->peerCertificateChain());
}

//  QSslCipher QSslSocket::sessionCipher() const
extern "C" Q_DECL_EXPORT
QSslCipher *ritual_ZNK10QSslSocket13sessionCipherEv(const QSslSocket *self) {
  return new QSslCipher(self->sessionCipher());
}

//  QSsl::SslProtocol QSslSocket::sessionProtocol() const
extern "C" Q_DECL_EXPORT
QSsl::SslProtocol ritual_ZNK10QSslSocket15sessionProtocolEv(
    const QSslSocket *self) {
  return self->sessionProtocol();
}

//  QList<QOcspResponse> QSslSocket::ocspResponses() const
extern "C" Q_DECL_EXPORT
QList<QOcspResponse> *ritual_ZNK10QSslSocket13ocspResponsesEv(
    const QSslSocket *self) {
  return new QList<QOcspResponse>(self->ocspResponses());
}

//  void QSslSocket::setPrivateKey(const QSslKey &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket13setPrivateKeyERK7QSslKey(
    QSslSocket *self,
    const QSslKey *key) {
  self->setPrivateKey(*key);
}

//  void QSslSocket::setPrivateKey(const QString &fileName,
//      QSsl::KeyAlgorithm algorithm, QSsl::EncodingFormat format, const
//      QByteArray &passPhrase)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket13setPrivateKeyERK7QStringN4QSsl12KeyAlgorithmENS3_14EncodingFormatERK10QByteArray(
    QSslSocket *self,
    const QString *fileName,
    QSsl::KeyAlgorithm algorithm,
    QSsl::EncodingFormat format,
    const QByteArray *passPhrase) {
  self->setPrivateKey(*fileName, algorithm, format, *passPhrase);
}

//  QSslKey QSslSocket::privateKey() const
extern "C" Q_DECL_EXPORT
QSslKey *ritual_ZNK10QSslSocket10privateKeyEv(const QSslSocket *self) {
  return new QSslKey(self->privateKey());
}

//  bool QSslSocket::waitForConnected(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket16waitForConnectedEi(QSslSocket *self, int msecs) {
  return self->waitForConnected(msecs);
}

//  bool QSslSocket::waitForEncrypted(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket16waitForEncryptedEi(QSslSocket *self, int msecs) {
  return self->waitForEncrypted(msecs);
}

//  bool QSslSocket::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket16waitForReadyReadEi(QSslSocket *self, int msecs) {
  return self->waitForReadyRead(msecs);
}

//  bool QSslSocket::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket19waitForBytesWrittenEi(
    QSslSocket *self,
    int msecs) {
  return self->waitForBytesWritten(msecs);
}

//  bool QSslSocket::waitForDisconnected(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket19waitForDisconnectedEi(
    QSslSocket *self,
    int msecs) {
  return self->waitForDisconnected(msecs);
}

//  QList<QSslError> QSslSocket::sslHandshakeErrors() const
extern "C" Q_DECL_EXPORT
QList<QSslError> *ritual_ZNK10QSslSocket18sslHandshakeErrorsEv(
    const QSslSocket *self) {
  return new QList<QSslError>(self->sslHandshakeErrors());
}

//  bool QSslSocket::supportsSsl()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket11supportsSslEv() {
  return QSslSocket::supportsSsl();
}

//  long QSslSocket::sslLibraryVersionNumber()
extern "C" Q_DECL_EXPORT
long ritual_ZN10QSslSocket23sslLibraryVersionNumberEv() {
  return QSslSocket::sslLibraryVersionNumber();
}

//  QString QSslSocket::sslLibraryVersionString()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QSslSocket23sslLibraryVersionStringEv() {
  return new QString(QSslSocket::sslLibraryVersionString());
}

//  long QSslSocket::sslLibraryBuildVersionNumber()
extern "C" Q_DECL_EXPORT
long ritual_ZN10QSslSocket28sslLibraryBuildVersionNumberEv() {
  return QSslSocket::sslLibraryBuildVersionNumber();
}

//  QString QSslSocket::sslLibraryBuildVersionString()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QSslSocket28sslLibraryBuildVersionStringEv() {
  return new QString(QSslSocket::sslLibraryBuildVersionString());
}

//  QList<QString> QSslSocket::availableBackends()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN10QSslSocket17availableBackendsEv() {
  return new QList<QString>(QSslSocket::availableBackends());
}

//  QString QSslSocket::activeBackend()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QSslSocket13activeBackendEv() {
  return new QString(QSslSocket::activeBackend());
}

//  bool QSslSocket::setActiveBackend(const QString &backendName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket16setActiveBackendERK7QString(
    const QString *backendName) {
  return QSslSocket::setActiveBackend(*backendName);
}

//  QList<QSsl::SslProtocol> QSslSocket::supportedProtocols(const QString
//      &backendName)
extern "C" Q_DECL_EXPORT
QList<QSsl::SslProtocol> *ritual_ZN10QSslSocket18supportedProtocolsERK7QString(
    const QString *backendName) {
  return new QList<QSsl::SslProtocol>(
      QSslSocket::supportedProtocols(
          *backendName));
}

//  bool QSslSocket::isProtocolSupported(QSsl::SslProtocol protocol, const
//      QString &backendName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket19isProtocolSupportedEN4QSsl11SslProtocolERK7QString(
    QSsl::SslProtocol protocol,
    const QString *backendName) {
  return QSslSocket::isProtocolSupported(protocol, *backendName);
}

//  QList<QSsl::ImplementedClass> QSslSocket::implementedClasses(const
//      QString &backendName)
extern "C" Q_DECL_EXPORT
QList<QSsl::ImplementedClass> *ritual_ZN10QSslSocket18implementedClassesERK7QString(
    const QString *backendName) {
  return new QList<QSsl::ImplementedClass>(
      QSslSocket::implementedClasses(
          *backendName));
}

//  bool QSslSocket::isClassImplemented(QSsl::ImplementedClass cl, const
//      QString &backendName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket18isClassImplementedEN4QSsl16ImplementedClassERK7QString(
    QSsl::ImplementedClass cl,
    const QString *backendName) {
  return QSslSocket::isClassImplemented(cl, *backendName);
}

//  QList<QSsl::SupportedFeature> QSslSocket::supportedFeatures(const QString
//      &backendName)
extern "C" Q_DECL_EXPORT
QList<QSsl::SupportedFeature> *ritual_ZN10QSslSocket17supportedFeaturesERK7QString(
    const QString *backendName) {
  return new QList<QSsl::SupportedFeature>(
      QSslSocket::supportedFeatures(
          *backendName));
}

//  bool QSslSocket::isFeatureSupported(QSsl::SupportedFeature feat, const
//      QString &backendName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSslSocket18isFeatureSupportedEN4QSsl16SupportedFeatureERK7QString(
    QSsl::SupportedFeature feat,
    const QString *backendName) {
  return QSslSocket::isFeatureSupported(feat, *backendName);
}

//  void QSslSocket::ignoreSslErrors(const QList<QSslError> &errors)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket15ignoreSslErrorsERK5QListI9QSslErrorE(
    QSslSocket *self,
    const QList<QSslError> *errors) {
  self->ignoreSslErrors(*errors);
}

//  void QSslSocket::continueInterruptedHandshake()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket28continueInterruptedHandshakeEv(
    QSslSocket *self) {
  self->continueInterruptedHandshake();
}

//  void QSslSocket::startClientEncryption()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket21startClientEncryptionEv(QSslSocket *self) {
  self->startClientEncryption();
}

//  void QSslSocket::startServerEncryption()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket21startServerEncryptionEv(QSslSocket *self) {
  self->startServerEncryption();
}

//  void QSslSocket::ignoreSslErrors()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket15ignoreSslErrorsEv(QSslSocket *self) {
  self->ignoreSslErrors();
}

//  void QSslSocket::encrypted()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket9encryptedEv(QSslSocket *self) {
  self->encrypted();
}

//  void QSslSocket::peerVerifyError(const QSslError &error)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket15peerVerifyErrorERK9QSslError(
    QSslSocket *self,
    const QSslError *error) {
  self->peerVerifyError(*error);
}

//  void QSslSocket::sslErrors(const QList<QSslError> &errors)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket9sslErrorsERK5QListI9QSslErrorE(
    QSslSocket *self,
    const QList<QSslError> *errors) {
  self->sslErrors(*errors);
}

//  void QSslSocket::modeChanged(QSslSocket::SslMode newMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket11modeChangedENS_7SslModeE(
    QSslSocket *self,
    QSslSocket::SslMode newMode) {
  self->modeChanged(newMode);
}

//  void QSslSocket::encryptedBytesWritten(qint64 totalBytes)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket21encryptedBytesWrittenEx(
    QSslSocket *self,
    qint64 totalBytes) {
  self->encryptedBytesWritten(totalBytes);
}

//  void QSslSocket::preSharedKeyAuthenticationRequired(QSslPreSharedKeyAuthe
//      nticator *authenticator)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket34preSharedKeyAuthenticationRequiredEP29QSslPreSharedKeyAuthenticator(
    QSslSocket *self,
    QSslPreSharedKeyAuthenticator *authenticator) {
  self->preSharedKeyAuthenticationRequired(authenticator);
}

//  void QSslSocket::newSessionTicketReceived()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket24newSessionTicketReceivedEv(QSslSocket *self) {
  self->newSessionTicketReceived();
}

//  void QSslSocket::alertSent(QSsl::AlertLevel level, QSsl::AlertType type,
//      const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket9alertSentEN4QSsl10AlertLevelENS0_9AlertTypeERK7QString(
    QSslSocket *self,
    QSsl::AlertLevel level,
    QSsl::AlertType type,
    const QString *description) {
  self->alertSent(level, type, *description);
}

//  void QSslSocket::alertReceived(QSsl::AlertLevel level, QSsl::AlertType
//      type, const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket13alertReceivedEN4QSsl10AlertLevelENS0_9AlertTypeERK7QString(
    QSslSocket *self,
    QSsl::AlertLevel level,
    QSsl::AlertType type,
    const QString *description) {
  self->alertReceived(level, type, *description);
}

//  void QSslSocket::handshakeInterruptedOnError(const QSslError &error)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSslSocket27handshakeInterruptedOnErrorERK9QSslError(
    QSslSocket *self,
    const QSslError *error) {
  self->handshakeInterruptedOnError(*error);
}

//  qint64 QSslSocket::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN10QSslSocket8readDataEPcx(
    QSslSocket *self,
    char *data,
    qint64 maxlen) {
  return self->readData(data, maxlen);
}

//  qint64 QSslSocket::skipData(qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN10QSslSocket8skipDataEx(QSslSocket *self, qint64 maxSize) {
  return self->skipData(maxSize);
}

//  qint64 QSslSocket::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN10QSslSocket9writeDataEPKcx(
    QSslSocket *self,
    const char *data,
    qint64 len) {
  return self->writeData(data, len);
}



//  a Python function taken by a CuteQSslSocket, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSslSocket(QSslSocket *self, const char *key, void *call) {
  return static_cast<CuteQSslSocket *>(self)->take(key, call);
}

//  the method list moc wrote for QSslSocket, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSslSocket() {
  return &QSslSocket::staticMetaObject;
}

//  void QSslSocket::resume()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSslSocket6resumeEv(QSslSocket *self) {
  self->QSslSocket::resume();
}

//  bool QSslSocket::setSocketDescriptor(qintptr socketDescriptor,
//      SocketState state, OpenMode openMode)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSslSocket19setSocketDescriptorExN15QAbstractSocket11SocketStateE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QSslSocket *self,
    qintptr socketDescriptor,
    QAbstractSocket::SocketState state,
    int openMode) {
  return self->QSslSocket::setSocketDescriptor(
      socketDescriptor,
      state,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QSslSocket::connectToHost(const QString &hostName, quint16 port,
//      OpenMode openMode, NetworkLayerProtocol protocol)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSslSocket13connectToHostERK7QStringt6QFlagsIN13QIODeviceBase12OpenModeFlagEEN15QAbstractSocket20NetworkLayerProtocolE(
    QSslSocket *self,
    const QString *hostName,
    quint16 port,
    int openMode,
    QAbstractSocket::NetworkLayerProtocol protocol) {
  self->QSslSocket::connectToHost(
      *hostName,
      port,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode),
      protocol);
}

//  void QSslSocket::disconnectFromHost()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSslSocket18disconnectFromHostEv(QSslSocket *self) {
  self->QSslSocket::disconnectFromHost();
}

//  void QSslSocket::setSocketOption(QAbstractSocket::SocketOption option,
//      const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSslSocket15setSocketOptionEN15QAbstractSocket12SocketOptionERK8QVariant(
    QSslSocket *self,
    QAbstractSocket::SocketOption option,
    const QVariant *value) {
  self->QSslSocket::setSocketOption(option, *value);
}

//  QVariant QSslSocket::socketOption(QAbstractSocket::SocketOption option)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN10QSslSocket12socketOptionEN15QAbstractSocket12SocketOptionE(
    QSslSocket *self,
    QAbstractSocket::SocketOption option) {
  return new QVariant(self->QSslSocket::socketOption(option));
}

//  qint64 QSslSocket::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK10QSslSocket14bytesAvailableEv(const QSslSocket *self) {
  return self->QSslSocket::bytesAvailable();
}

//  qint64 QSslSocket::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK10QSslSocket12bytesToWriteEv(const QSslSocket *self) {
  return self->QSslSocket::bytesToWrite();
}

//  bool QSslSocket::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QSslSocket11canReadLineEv(const QSslSocket *self) {
  return self->QSslSocket::canReadLine();
}

//  void QSslSocket::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSslSocket5closeEv(QSslSocket *self) {
  self->QSslSocket::close();
}

//  bool QSslSocket::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QSslSocket5atEndEv(const QSslSocket *self) {
  return self->QSslSocket::atEnd();
}

//  void QSslSocket::setReadBufferSize(qint64 size)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSslSocket17setReadBufferSizeEx(
    QSslSocket *self,
    qint64 size) {
  self->QSslSocket::setReadBufferSize(size);
}

//  bool QSslSocket::waitForConnected(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSslSocket16waitForConnectedEi(
    QSslSocket *self,
    int msecs) {
  return self->QSslSocket::waitForConnected(msecs);
}

//  bool QSslSocket::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSslSocket16waitForReadyReadEi(
    QSslSocket *self,
    int msecs) {
  return self->QSslSocket::waitForReadyRead(msecs);
}

//  bool QSslSocket::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSslSocket19waitForBytesWrittenEi(
    QSslSocket *self,
    int msecs) {
  return self->QSslSocket::waitForBytesWritten(msecs);
}

//  bool QSslSocket::waitForDisconnected(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSslSocket19waitForDisconnectedEi(
    QSslSocket *self,
    int msecs) {
  return self->QSslSocket::waitForDisconnected(msecs);
}

//  qint64 QSslSocket::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN10QSslSocket8readDataEPcx(
    QSslSocket *self,
    char *data,
    qint64 maxlen) {
  return static_cast<OwnQSslSocket *>(self)->OwnQSslSocket::readData(
      data,
      maxlen);
}

//  qint64 QSslSocket::skipData(qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN10QSslSocket8skipDataEx(
    QSslSocket *self,
    qint64 maxSize) {
  return static_cast<OwnQSslSocket *>(self)->OwnQSslSocket::skipData(
      maxSize);
}

//  a QList<QSsl::SslProtocol> a ritual of QSslSocket gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSslSocket__QList_QSsl_SslProtocol(
    QList<QSsl::SslProtocol> *self) {
  delete self;
}

//  a QList<QSsl::ImplementedClass> a ritual of QSslSocket gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSslSocket__QList_QSsl_ImplementedClass(
    QList<QSsl::ImplementedClass> *self) {
  delete self;
}

//  a QList<QSsl::SupportedFeature> a ritual of QSslSocket gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSslSocket__QList_QSsl_SupportedFeature(
    QList<QSsl::SupportedFeature> *self) {
  delete self;
}

//  Written by hand on 2026-12-07, for QSslSocket.supportedProtocols,
//  implementedClasses and supportedFeatures: the rituals of Qt's
//  'QList<QSsl::SslProtocol>', 'QList<QSsl::ImplementedClass>' and
//  'QList<QSsl::SupportedFeature>', the lists of three enums Qt declares
//  in its namespace 'QSsl' and no class, so that no class's ritual file
//  has them: ListExpert writes the rituals of a list of an enum into the
//  ritual file of the class declaring the enum. These are its rituals in
//  that shape, here beside the functions of QtNetwork giving such lists
//  (QSslSocket's own rituals above give them; the drops above are theirs).
//  A member crosses as its number, an 'int', which C++ keeps each of the
//  three enums in.

//  QList<QSsl::SslProtocol>::QList()
extern "C" Q_DECL_EXPORT
QList<QSsl::SslProtocol> *ritual_cute_ssl_protocol_list_make() {
  return new QList<QSsl::SslProtocol>();
}

//  the QMetaType of QList<QSsl::SslProtocol>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_ssl_protocol_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QSsl::SslProtocol>>());
}

//  the QMetaSequence of QList<QSsl::SslProtocol>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_ssl_protocol_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QSsl::SslProtocol>>());
}

//  void QList<QSsl::SslProtocol>::append(const QSsl::SslProtocol &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_ssl_protocol_list_add(
    QList<QSsl::SslProtocol> *self,
    int element) {
  self->append(static_cast<QSsl::SslProtocol>(element));
}

//  qsizetype QList<QSsl::SslProtocol>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_ssl_protocol_list_size(
    const QList<QSsl::SslProtocol> *self) {
  return self->size();
}

//  const QSsl::SslProtocol &QList<QSsl::SslProtocol>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
int ritual_cute_ssl_protocol_list_at(
    const QList<QSsl::SslProtocol> *self,
    long long index) {
  return static_cast<int>(self->at(index));
}

//  QList<QSsl::SslProtocol>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_ssl_protocol_list_drop(QList<QSsl::SslProtocol> *self) {
  delete self;
}

//  QList<QSsl::ImplementedClass>::QList()
extern "C" Q_DECL_EXPORT
QList<QSsl::ImplementedClass> *ritual_cute_implemented_class_list_make() {
  return new QList<QSsl::ImplementedClass>();
}

//  the QMetaType of QList<QSsl::ImplementedClass>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_implemented_class_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QSsl::ImplementedClass>>());
}

//  the QMetaSequence of QList<QSsl::ImplementedClass>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_implemented_class_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QSsl::ImplementedClass>>());
}

//  void QList<QSsl::ImplementedClass>::append(const QSsl::ImplementedClass
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_implemented_class_list_add(
    QList<QSsl::ImplementedClass> *self,
    int element) {
  self->append(static_cast<QSsl::ImplementedClass>(element));
}

//  qsizetype QList<QSsl::ImplementedClass>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_implemented_class_list_size(
    const QList<QSsl::ImplementedClass> *self) {
  return self->size();
}

//  const QSsl::ImplementedClass &QList<QSsl::ImplementedClass>::at(
//      qsizetype i) const
extern "C" Q_DECL_EXPORT
int ritual_cute_implemented_class_list_at(
    const QList<QSsl::ImplementedClass> *self,
    long long index) {
  return static_cast<int>(self->at(index));
}

//  QList<QSsl::ImplementedClass>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_implemented_class_list_drop(
    QList<QSsl::ImplementedClass> *self) {
  delete self;
}

//  QList<QSsl::SupportedFeature>::QList()
extern "C" Q_DECL_EXPORT
QList<QSsl::SupportedFeature> *ritual_cute_supported_feature_list_make() {
  return new QList<QSsl::SupportedFeature>();
}

//  the QMetaType of QList<QSsl::SupportedFeature>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_supported_feature_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QSsl::SupportedFeature>>());
}

//  the QMetaSequence of QList<QSsl::SupportedFeature>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_supported_feature_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QSsl::SupportedFeature>>());
}

//  void QList<QSsl::SupportedFeature>::append(const QSsl::SupportedFeature
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_supported_feature_list_add(
    QList<QSsl::SupportedFeature> *self,
    int element) {
  self->append(static_cast<QSsl::SupportedFeature>(element));
}

//  qsizetype QList<QSsl::SupportedFeature>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_supported_feature_list_size(
    const QList<QSsl::SupportedFeature> *self) {
  return self->size();
}

//  const QSsl::SupportedFeature &QList<QSsl::SupportedFeature>::at(
//      qsizetype i) const
extern "C" Q_DECL_EXPORT
int ritual_cute_supported_feature_list_at(
    const QList<QSsl::SupportedFeature> *self,
    long long index) {
  return static_cast<int>(self->at(index));
}

//  QList<QSsl::SupportedFeature>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_supported_feature_list_drop(
    QList<QSsl::SupportedFeature> *self) {
  delete self;
}

#endif  // !defined(QT_NO_SSL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_SSL)

//  qint64 QSslSocket::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN10QSslSocket9writeDataEPKcx(
    QSslSocket *self,
    const char *data,
    qint64 len) {
  return static_cast<OwnQSslSocket *>(self)->OwnQSslSocket::writeData(
      data,
      len);
}

//  Whether there is a socket under a QSslSocket, by hand on 2026-12-22 (the
//  ledger's P217). Qt reads and writes through it without a look, once the
//  QIODevice says that it is open, and has no function that tells of it. It
//  is a QTcpSocket Qt makes as a child of the QSslSocket, and one Python
//  made is of a Cute++ class.
extern "C" Q_DECL_EXPORT
bool ritual_cute_ssl_socket_has_socket(const QSslSocket *self) {
  for (const QObject *child : self->children()) {
    if (typeid(*child) == typeid(QTcpSocket))
      return true;
  }
  return false;
}

#endif  // !defined(QT_NO_SSL)
