//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtemporaryfile.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(temporaryfile)
#include <QtCore/qtemporaryfile.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QTemporaryFile may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQTemporaryFile : QTemporaryFile {
  using QTemporaryFile::open;
};

//  A QTemporaryFile that Python can take functions over in. Every QTemporaryFile
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(temporaryfile)
typedef QString * (*CuteQTemporaryFileCall0)(const void *, int *);
#endif  // QT_CONFIG(temporaryfile)
#if QT_CONFIG(temporaryfile)
typedef bool (*CuteQTemporaryFileCall1)(const void *, int, int *);
#endif  // QT_CONFIG(temporaryfile)
typedef qint64 (*CuteQTemporaryFileCall2)(const void *, int *);
typedef bool (*CuteQTemporaryFileCall3)(const void *, qint64, int *);
typedef int (*CuteQTemporaryFileCall4)(const void *, int *);
typedef bool (*CuteQTemporaryFileCall5)(const void *, int, int *);
typedef void (*CuteQTemporaryFileCall6)(const void *, int *);
typedef bool (*CuteQTemporaryFileCall7)(const void *, int *);
typedef qint64 (*CuteQTemporaryFileCall8)(const void *, int *);
typedef bool (*CuteQTemporaryFileCall9)(const void *, qint64, int *);
typedef bool (*CuteQTemporaryFileCall10)(const void *, int *);
typedef qint64 (*CuteQTemporaryFileCall11)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQTemporaryFileCall12)(const void *, const char *, qint64, int *);
typedef qint64 (*CuteQTemporaryFileCall13)(const void *, char *, qint64, int *);
typedef bool (*CuteQTemporaryFileCall14)(const void *, int *);
typedef qint64 (*CuteQTemporaryFileCall15)(const void *, int *);
typedef qint64 (*CuteQTemporaryFileCall16)(const void *, int *);
typedef bool (*CuteQTemporaryFileCall17)(const void *, int *);
typedef bool (*CuteQTemporaryFileCall18)(const void *, int, int *);
typedef bool (*CuteQTemporaryFileCall19)(const void *, int, int *);
typedef qint64 (*CuteQTemporaryFileCall20)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTemporaryFileCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTemporaryFileCall22)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTemporaryFileCall23)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTemporaryFileCall24)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTemporaryFileCall25)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTemporaryFileCall26)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTemporaryFileCall27)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTemporaryFile : public QTemporaryFile {
public:
  using QTemporaryFile::QTemporaryFile;
  void *taken[28] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(temporaryfile)
    if (!std::strcmp(key, "_ZNK11QFileDevice8fileNameEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(temporaryfile)
#if QT_CONFIG(temporaryfile)
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(temporaryfile)
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFileDevice6resizeEx")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFileDevice11permissionsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFileDevice14setPermissionsE6QFlagsINS_10PermissionEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[20] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(temporaryfile)
  //  QString QTemporaryFile::fileName() const
  QString fileName() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall0 cuteCall = reinterpret_cast<CuteQTemporaryFileCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QTemporaryFile::fileName();
  }
#endif  // QT_CONFIG(temporaryfile)

#if QT_CONFIG(temporaryfile)
  //  bool QTemporaryFile::open(OpenMode flags)
  bool open(QIODeviceBase::OpenMode flags) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall1 cuteCall = reinterpret_cast<CuteQTemporaryFileCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTemporaryFile::open(flags);
  }
#endif  // QT_CONFIG(temporaryfile)

  //  qint64 QFile::size() const
  qint64 size() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall2 cuteCall = reinterpret_cast<CuteQTemporaryFileCall2>(taken[2]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFile::size();
  }

  //  bool QFile::resize(qint64 sz)
  bool resize(qint64 sz) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall3 cuteCall = reinterpret_cast<CuteQTemporaryFileCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, sz, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFile::resize(sz);
  }

  //  Permissions QFile::permissions() const
  QFileDevice::Permissions permissions() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall4 cuteCall = reinterpret_cast<CuteQTemporaryFileCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QFileDevice::Permission>::fromInt(cuteGiven);
    }
    return QFile::permissions();
  }

  //  bool QFile::setPermissions(Permissions permissionSpec)
  bool setPermissions(QFileDevice::Permissions permissionSpec) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall5 cuteCall = reinterpret_cast<CuteQTemporaryFileCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, static_cast<int>(permissionSpec.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFile::setPermissions(permissionSpec);
  }

  //  void QFileDevice::close()
  void close() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall6 cuteCall = reinterpret_cast<CuteQTemporaryFileCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QFileDevice::close();
  }

  //  bool QFileDevice::isSequential() const
  bool isSequential() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall7 cuteCall = reinterpret_cast<CuteQTemporaryFileCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::isSequential();
  }

  //  qint64 QFileDevice::pos() const
  qint64 pos() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall8 cuteCall = reinterpret_cast<CuteQTemporaryFileCall8>(taken[8]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::pos();
  }

  //  bool QFileDevice::seek(qint64 offset)
  bool seek(qint64 offset) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall9 cuteCall = reinterpret_cast<CuteQTemporaryFileCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::seek(offset);
  }

  //  bool QFileDevice::atEnd() const
  bool atEnd() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall10 cuteCall = reinterpret_cast<CuteQTemporaryFileCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::atEnd();
  }

  //  qint64 QFileDevice::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall11 cuteCall = reinterpret_cast<CuteQTemporaryFileCall11>(taken[11]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::readData(data, maxlen);
  }

  //  qint64 QFileDevice::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall12 cuteCall = reinterpret_cast<CuteQTemporaryFileCall12>(taken[12]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::writeData(data, len);
  }

  //  qint64 QFileDevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall13 cuteCall = reinterpret_cast<CuteQTemporaryFileCall13>(taken[13]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::readLineData(data, maxlen);
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall14 cuteCall = reinterpret_cast<CuteQTemporaryFileCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall15 cuteCall = reinterpret_cast<CuteQTemporaryFileCall15>(taken[15]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesAvailable();
  }

  //  qint64 QIODevice::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall16 cuteCall = reinterpret_cast<CuteQTemporaryFileCall16>(taken[16]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesToWrite();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall17 cuteCall = reinterpret_cast<CuteQTemporaryFileCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::canReadLine();
  }

  //  bool QIODevice::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall18 cuteCall = reinterpret_cast<CuteQTemporaryFileCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForReadyRead(msecs);
  }

  //  bool QIODevice::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall19 cuteCall = reinterpret_cast<CuteQTemporaryFileCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForBytesWritten(msecs);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall20 cuteCall = reinterpret_cast<CuteQTemporaryFileCall20>(taken[20]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::skipData(maxSize);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall21 cuteCall = reinterpret_cast<CuteQTemporaryFileCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall22 cuteCall = reinterpret_cast<CuteQTemporaryFileCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall23 cuteCall = reinterpret_cast<CuteQTemporaryFileCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall24 cuteCall = reinterpret_cast<CuteQTemporaryFileCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall25 cuteCall = reinterpret_cast<CuteQTemporaryFileCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall26 cuteCall = reinterpret_cast<CuteQTemporaryFileCall26>(taken[26]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQTemporaryFileCall27 cuteCall = reinterpret_cast<CuteQTemporaryFileCall27>(taken[27]);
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
    return cuteClassMeta ? cuteClassMeta : QTemporaryFile::metaObject();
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
    return QTemporaryFile::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

#if !defined(QT_NO_QOBJECT)
//  const QMetaObject *QTemporaryFile::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QTemporaryFile10metaObjectEv(
    const QTemporaryFile *self) {
  return self->metaObject();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void *QTemporaryFile::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QTemporaryFile11qt_metacastEPKc(
    QTemporaryFile *self,
    const char *a0) {
  return self->qt_metacast(a0);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  int QTemporaryFile::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QTemporaryFile11qt_metacallEN11QMetaObject4CallEiPPv(
    QTemporaryFile *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  QString QTemporaryFile::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QTemporaryFile2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTemporaryFile::tr(s, c, n));
}
#endif  // !defined(QT_NO_QOBJECT)

//  QTemporaryFilePrivate *QTemporaryFile::d_func()
extern "C" Q_DECL_EXPORT
QTemporaryFilePrivate *ritual_ZN14QTemporaryFile6d_funcEv(
    QTemporaryFile *self) {
  return self->d_func();
}

//  const QTemporaryFilePrivate *QTemporaryFile::d_func() const
extern "C" Q_DECL_EXPORT
const QTemporaryFilePrivate *ritual_ZNK14QTemporaryFile6d_funcEv(
    const QTemporaryFile *self) {
  return self->d_func();
}

//  QTemporaryFile::QTemporaryFile()
extern "C" Q_DECL_EXPORT
QTemporaryFile *ritual_ZN14QTemporaryFileC1Ev() {
  return new CuteQTemporaryFile();
}

//  QTemporaryFile::QTemporaryFile(const QString &templateName)
extern "C" Q_DECL_EXPORT
QTemporaryFile *ritual_ZN14QTemporaryFileC1ERK7QString(
    const QString *templateName) {
  return new CuteQTemporaryFile(*templateName);
}

#if !defined(QT_NO_QOBJECT)
//  QTemporaryFile::QTemporaryFile(QObject *parent)
extern "C" Q_DECL_EXPORT
QTemporaryFile *ritual_ZN14QTemporaryFileC1EP7QObject(QObject *parent) {
  return new CuteQTemporaryFile(parent);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  QTemporaryFile::QTemporaryFile(const QString &templateName, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QTemporaryFile *ritual_ZN14QTemporaryFileC1ERK7QStringP7QObject(
    const QString *templateName,
    QObject *parent) {
  return new CuteQTemporaryFile(*templateName, parent);
}
#endif  // !defined(QT_NO_QOBJECT)

//  QTemporaryFile::~QTemporaryFile()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTemporaryFileD1Ev(QTemporaryFile *self) {
  delete self;
}

//  bool QTemporaryFile::autoRemove() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QTemporaryFile10autoRemoveEv(const QTemporaryFile *self) {
  return self->autoRemove();
}

//  void QTemporaryFile::setAutoRemove(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTemporaryFile13setAutoRemoveEb(
    QTemporaryFile *self,
    bool b) {
  self->setAutoRemove(b);
}

//  bool QTemporaryFile::open()
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QTemporaryFile4openEv(QTemporaryFile *self) {
  return self->open();
}

//  QString QTemporaryFile::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QTemporaryFile8fileNameEv(const QTemporaryFile *self) {
  return new QString(self->fileName());
}

//  QString QTemporaryFile::fileTemplate() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QTemporaryFile12fileTemplateEv(
    const QTemporaryFile *self) {
  return new QString(self->fileTemplate());
}

//  void QTemporaryFile::setFileTemplate(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTemporaryFile15setFileTemplateERK7QString(
    QTemporaryFile *self,
    const QString *name) {
  self->setFileTemplate(*name);
}

//  bool QTemporaryFile::rename(const QString &newName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QTemporaryFile6renameERK7QString(
    QTemporaryFile *self,
    const QString *newName) {
  return self->rename(*newName);
}

//  bool QTemporaryFile::renameOverwrite(const QString &newName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QTemporaryFile15renameOverwriteERK7QString(
    QTemporaryFile *self,
    const QString *newName) {
  return self->renameOverwrite(*newName);
}

//  QTemporaryFile *QTemporaryFile::createNativeFile(const QString &fileName)
extern "C" Q_DECL_EXPORT
QTemporaryFile *ritual_ZN14QTemporaryFile16createNativeFileERK7QString(
    const QString *fileName) {
  return QTemporaryFile::createNativeFile(*fileName);
}

//  QTemporaryFile *QTemporaryFile::createNativeFile(QFile &file)
extern "C" Q_DECL_EXPORT
QTemporaryFile *ritual_ZN14QTemporaryFile16createNativeFileER5QFile(
    QFile *file) {
  return QTemporaryFile::createNativeFile(*file);
}

//  bool QTemporaryFile::open(OpenMode flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QTemporaryFile4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QTemporaryFile *self,
    int flags) {
  return self->open(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(flags));
}

//  a Python function taken by a CuteQTemporaryFile, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTemporaryFile(
    QTemporaryFile *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTemporaryFile *>(self)->take(key, call);
}

//  the method list moc wrote for QTemporaryFile, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTemporaryFile() {
  return &QTemporaryFile::staticMetaObject;
}

//  QString QTemporaryFile::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK14QTemporaryFile8fileNameEv(
    const QTemporaryFile *self) {
  return new QString(self->QTemporaryFile::fileName());
}

//  bool QTemporaryFile::open(OpenMode flags)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN14QTemporaryFile4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QTemporaryFile *self,
    int flags) {
  return static_cast<OwnQTemporaryFile *>(self)->OwnQTemporaryFile::open(
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(flags));
}

#endif  // QT_CONFIG(temporaryfile)
