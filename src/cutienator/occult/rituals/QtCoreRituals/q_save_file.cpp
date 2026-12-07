//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsavefile.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(temporaryfile)
#include <QtCore/qsavefile.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <filesystem>

//  Only a class built on QSaveFile may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSaveFile : QSaveFile {
  using QSaveFile::writeData;
};

//  A QSaveFile that Python can take functions over in. Every QSaveFile
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(temporaryfile)
typedef QString * (*CuteQSaveFileCall0)(const void *, int *);
#endif  // QT_CONFIG(temporaryfile)
#if QT_CONFIG(temporaryfile)
typedef bool (*CuteQSaveFileCall1)(const void *, int, int *);
#endif  // QT_CONFIG(temporaryfile)
#if QT_CONFIG(temporaryfile)
typedef qint64 (*CuteQSaveFileCall2)(const void *, const char *, qint64, int *);
#endif  // QT_CONFIG(temporaryfile)
#if QT_CONFIG(temporaryfile)
typedef void (*CuteQSaveFileCall3)(const void *, int *);
#endif  // QT_CONFIG(temporaryfile)
typedef bool (*CuteQSaveFileCall4)(const void *, int *);
typedef qint64 (*CuteQSaveFileCall5)(const void *, int *);
typedef bool (*CuteQSaveFileCall6)(const void *, qint64, int *);
typedef bool (*CuteQSaveFileCall7)(const void *, int *);
typedef qint64 (*CuteQSaveFileCall8)(const void *, int *);
typedef bool (*CuteQSaveFileCall9)(const void *, qint64, int *);
typedef int (*CuteQSaveFileCall10)(const void *, int *);
typedef bool (*CuteQSaveFileCall11)(const void *, int, int *);
typedef qint64 (*CuteQSaveFileCall12)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQSaveFileCall13)(const void *, char *, qint64, int *);
typedef bool (*CuteQSaveFileCall14)(const void *, int *);
typedef qint64 (*CuteQSaveFileCall15)(const void *, int *);
typedef qint64 (*CuteQSaveFileCall16)(const void *, int *);
typedef bool (*CuteQSaveFileCall17)(const void *, int *);
typedef bool (*CuteQSaveFileCall18)(const void *, int, int *);
typedef bool (*CuteQSaveFileCall19)(const void *, int, int *);
typedef qint64 (*CuteQSaveFileCall20)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSaveFileCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSaveFileCall22)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSaveFileCall23)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSaveFileCall24)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSaveFileCall25)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSaveFileCall26)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSaveFileCall27)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSaveFile : public QSaveFile {
public:
  using QSaveFile::QSaveFile;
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
#if QT_CONFIG(temporaryfile)
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(temporaryfile)
#if QT_CONFIG(temporaryfile)
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(temporaryfile)
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFileDevice6resizeEx")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFileDevice11permissionsEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFileDevice14setPermissionsE6QFlagsINS_10PermissionEE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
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
  //  QString QSaveFile::fileName() const
  QString fileName() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSaveFileCall0 cuteCall = reinterpret_cast<CuteQSaveFileCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QSaveFile::fileName();
  }
#endif  // QT_CONFIG(temporaryfile)

#if QT_CONFIG(temporaryfile)
  //  bool QSaveFile::open(OpenMode flags)
  bool open(QIODeviceBase::OpenMode flags) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSaveFileCall1 cuteCall = reinterpret_cast<CuteQSaveFileCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSaveFile::open(flags);
  }
#endif  // QT_CONFIG(temporaryfile)

#if QT_CONFIG(temporaryfile)
  //  qint64 QSaveFile::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSaveFileCall2 cuteCall = reinterpret_cast<CuteQSaveFileCall2>(taken[2]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSaveFile::writeData(data, len);
  }
#endif  // QT_CONFIG(temporaryfile)

#if QT_CONFIG(temporaryfile)
  //  void QSaveFile::close()
  void close() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSaveFileCall3 cuteCall = reinterpret_cast<CuteQSaveFileCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSaveFile::close();
  }
#endif  // QT_CONFIG(temporaryfile)

  //  bool QFileDevice::isSequential() const
  bool isSequential() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSaveFileCall4 cuteCall = reinterpret_cast<CuteQSaveFileCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::isSequential();
  }

  //  qint64 QFileDevice::pos() const
  qint64 pos() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSaveFileCall5 cuteCall = reinterpret_cast<CuteQSaveFileCall5>(taken[5]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::pos();
  }

  //  bool QFileDevice::seek(qint64 offset)
  bool seek(qint64 offset) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSaveFileCall6 cuteCall = reinterpret_cast<CuteQSaveFileCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::seek(offset);
  }

  //  bool QFileDevice::atEnd() const
  bool atEnd() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSaveFileCall7 cuteCall = reinterpret_cast<CuteQSaveFileCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::atEnd();
  }

  //  qint64 QFileDevice::size() const
  qint64 size() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSaveFileCall8 cuteCall = reinterpret_cast<CuteQSaveFileCall8>(taken[8]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::size();
  }

  //  bool QFileDevice::resize(qint64 sz)
  bool resize(qint64 sz) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSaveFileCall9 cuteCall = reinterpret_cast<CuteQSaveFileCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, sz, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::resize(sz);
  }

  //  Permissions QFileDevice::permissions() const
  QFileDevice::Permissions permissions() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSaveFileCall10 cuteCall = reinterpret_cast<CuteQSaveFileCall10>(taken[10]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QFileDevice::Permission>::fromInt(cuteGiven);
    }
    return QFileDevice::permissions();
  }

  //  bool QFileDevice::setPermissions(Permissions permissionSpec)
  bool setPermissions(QFileDevice::Permissions permissionSpec) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSaveFileCall11 cuteCall = reinterpret_cast<CuteQSaveFileCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, static_cast<int>(permissionSpec.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::setPermissions(permissionSpec);
  }

  //  qint64 QFileDevice::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSaveFileCall12 cuteCall = reinterpret_cast<CuteQSaveFileCall12>(taken[12]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::readData(data, maxlen);
  }

  //  qint64 QFileDevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSaveFileCall13 cuteCall = reinterpret_cast<CuteQSaveFileCall13>(taken[13]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::readLineData(data, maxlen);
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSaveFileCall14 cuteCall = reinterpret_cast<CuteQSaveFileCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSaveFileCall15 cuteCall = reinterpret_cast<CuteQSaveFileCall15>(taken[15]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesAvailable();
  }

  //  qint64 QIODevice::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSaveFileCall16 cuteCall = reinterpret_cast<CuteQSaveFileCall16>(taken[16]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesToWrite();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSaveFileCall17 cuteCall = reinterpret_cast<CuteQSaveFileCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::canReadLine();
  }

  //  bool QIODevice::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSaveFileCall18 cuteCall = reinterpret_cast<CuteQSaveFileCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForReadyRead(msecs);
  }

  //  bool QIODevice::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSaveFileCall19 cuteCall = reinterpret_cast<CuteQSaveFileCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForBytesWritten(msecs);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSaveFileCall20 cuteCall = reinterpret_cast<CuteQSaveFileCall20>(taken[20]);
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
      CuteQSaveFileCall21 cuteCall = reinterpret_cast<CuteQSaveFileCall21>(taken[21]);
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
      CuteQSaveFileCall22 cuteCall = reinterpret_cast<CuteQSaveFileCall22>(taken[22]);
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
      CuteQSaveFileCall23 cuteCall = reinterpret_cast<CuteQSaveFileCall23>(taken[23]);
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
      CuteQSaveFileCall24 cuteCall = reinterpret_cast<CuteQSaveFileCall24>(taken[24]);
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
      CuteQSaveFileCall25 cuteCall = reinterpret_cast<CuteQSaveFileCall25>(taken[25]);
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
      CuteQSaveFileCall26 cuteCall = reinterpret_cast<CuteQSaveFileCall26>(taken[26]);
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
      CuteQSaveFileCall27 cuteCall = reinterpret_cast<CuteQSaveFileCall27>(taken[27]);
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
    return cuteClassMeta ? cuteClassMeta : QSaveFile::metaObject();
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
    return QSaveFile::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSaveFile::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QSaveFile10metaObjectEv(
    const QSaveFile *self) {
  return self->metaObject();
}

//  void *QSaveFile::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QSaveFile11qt_metacastEPKc(QSaveFile *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSaveFile::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QSaveFile11qt_metacallEN11QMetaObject4CallEiPPv(
    QSaveFile *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSaveFile::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QSaveFile2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSaveFile::tr(s, c, n));
}

//  QSaveFilePrivate *QSaveFile::d_func()
extern "C" Q_DECL_EXPORT
QSaveFilePrivate *ritual_ZN9QSaveFile6d_funcEv(QSaveFile *self) {
  return self->d_func();
}

//  const QSaveFilePrivate *QSaveFile::d_func() const
extern "C" Q_DECL_EXPORT
const QSaveFilePrivate *ritual_ZNK9QSaveFile6d_funcEv(
    const QSaveFile *self) {
  return self->d_func();
}

//  QSaveFile::QSaveFile(QObject *parent)
extern "C" Q_DECL_EXPORT
QSaveFile *ritual_ZN9QSaveFileC1EP7QObject(QObject *parent) {
  return new CuteQSaveFile(parent);
}

//  QSaveFile::QSaveFile(const QString &name, QObject *parent)
extern "C" Q_DECL_EXPORT
QSaveFile *ritual_ZN9QSaveFileC1ERK7QStringP7QObject(
    const QString *name,
    QObject *parent) {
  return new CuteQSaveFile(*name, parent);
}

//  QSaveFile::~QSaveFile()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSaveFileD1Ev(QSaveFile *self) {
  delete self;
}

//  QString QSaveFile::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QSaveFile8fileNameEv(const QSaveFile *self) {
  return new QString(self->fileName());
}

//  void QSaveFile::setFileName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSaveFile11setFileNameERK7QString(
    QSaveFile *self,
    const QString *name) {
  self->setFileName(*name);
}

//  bool QSaveFile::open(OpenMode flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QSaveFile4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QSaveFile *self,
    int flags) {
  return self->open(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(flags));
}

//  bool QSaveFile::commit()
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QSaveFile6commitEv(QSaveFile *self) {
  return self->commit();
}

//  void QSaveFile::cancelWriting()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSaveFile13cancelWritingEv(QSaveFile *self) {
  self->cancelWriting();
}

//  void QSaveFile::setDirectWriteFallback(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSaveFile22setDirectWriteFallbackEb(
    QSaveFile *self,
    bool enabled) {
  self->setDirectWriteFallback(enabled);
}

//  bool QSaveFile::directWriteFallback() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QSaveFile19directWriteFallbackEv(const QSaveFile *self) {
  return self->directWriteFallback();
}

#if QT_CONFIG(cxx17_filesystem) || defined(Q_QDOC)
//  std::filesystem::path QSaveFile::filesystemFileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QSaveFile18filesystemFileNameB5cxx11Ev(
    const QSaveFile *self) {
  return new QString(QtPrivate::fromFilesystemPath(
      self->filesystemFileName()));
}
#endif  // QT_CONFIG(cxx17_filesystem) || defined(Q_QDOC)

//  qint64 QSaveFile::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QSaveFile9writeDataEPKcx(
    QSaveFile *self,
    const char *data,
    qint64 len) {
  return self->writeData(data, len);
}

//  void QSaveFile::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSaveFile5closeEv(QSaveFile *self) {
  self->close();
}

//  a Python function taken by a CuteQSaveFile, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSaveFile(QSaveFile *self, const char *key, void *call) {
  return static_cast<CuteQSaveFile *>(self)->take(key, call);
}

//  the method list moc wrote for QSaveFile, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSaveFile() {
  return &QSaveFile::staticMetaObject;
}

//  QString QSaveFile::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK9QSaveFile8fileNameEv(const QSaveFile *self) {
  return new QString(self->QSaveFile::fileName());
}

//  bool QSaveFile::open(OpenMode flags)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QSaveFile4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QSaveFile *self,
    int flags) {
  return self->QSaveFile::open(
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(flags));
}

//  void QSaveFile::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QSaveFile5closeEv(QSaveFile *self) {
  self->QSaveFile::close();
}

//  a std::filesystem::path a ritual of QSaveFile gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSaveFile__std_filesystem_path(
    std::filesystem::path *self) {
  delete self;
}

#endif  // QT_CONFIG(temporaryfile)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(temporaryfile)

//  qint64 QSaveFile::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN9QSaveFile9writeDataEPKcx(
    QSaveFile *self,
    const char *data,
    qint64 len) {
  return static_cast<OwnQSaveFile *>(self)->OwnQSaveFile::writeData(
      data,
      len);
}

#endif  // QT_CONFIG(temporaryfile)
