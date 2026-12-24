//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qprocess.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_process_set_child_process_modifier, written by hand on
//  2026-12-06 (its functor a struct of its own, CuteChildProcessModifier,
//  since 2026-12-12), and ritual_cute_process_child_process_modifier_is_set,
//  _key and _call, written by hand on 2026-12-12, and 'CuteQProcess',
//  'CutePlacedQProcess', 'ritual_cute_placed_size_QProcess',
//  'ritual_cute_place_QProcess', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt. Edited by hand on 2026-12-08 (Qt's
//  public API alone): the Cute++ class no longer overrides
//  setupChildProcess, Qt's private trap that forbids the old way
//  (QProcess::setChildProcessModifier is the new one); its key and typedef
//  went with it, and its slot stays, unused. The ritual removing a
//  Use_setChildProcessModifier_Instead, a private type, went too.
#include <new>
#include <QtCore/qglobal.h>
#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#include <QtCore/qprocess.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstringview.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <functional>
#include <memory>
#include <QtCore/QProcess>

//  Only a class built on QProcess may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQProcess : QProcess {
  using QProcess::readData;
  using QProcess::writeData;
};

//  A QProcess that Python can take functions over in. Every QProcess
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
typedef bool (*CuteQProcessCall0)(const void *, int, int *);
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
typedef bool (*CuteQProcessCall1)(const void *, int, int *);
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
typedef bool (*CuteQProcessCall2)(const void *, int, int *);
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
typedef qint64 (*CuteQProcessCall3)(const void *, int *);
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
typedef bool (*CuteQProcessCall4)(const void *, int *);
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
typedef void (*CuteQProcessCall5)(const void *, int *);
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
typedef qint64 (*CuteQProcessCall6)(const void *, char *, qint64, int *);
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
typedef qint64 (*CuteQProcessCall7)(const void *, const char *, qint64, int *);
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
typedef qint64 (*CuteQProcessCall9)(const void *, int *);
typedef qint64 (*CuteQProcessCall10)(const void *, int *);
typedef bool (*CuteQProcessCall11)(const void *, qint64, int *);
typedef bool (*CuteQProcessCall12)(const void *, int *);
typedef bool (*CuteQProcessCall13)(const void *, int *);
typedef qint64 (*CuteQProcessCall14)(const void *, int *);
typedef bool (*CuteQProcessCall15)(const void *, int *);
typedef qint64 (*CuteQProcessCall16)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQProcessCall17)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQProcessCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQProcessCall19)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProcessCall20)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProcessCall21)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProcessCall22)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProcessCall23)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProcessCall24)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQProcess : public QProcess {
public:
  using QProcess::QProcess;
  void *taken[25] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[17] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
  //  bool QProcess::open(OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQProcessCall0 cuteCall = reinterpret_cast<CuteQProcessCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QProcess::open(mode);
  }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
  //  bool QProcess::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQProcessCall1 cuteCall = reinterpret_cast<CuteQProcessCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QProcess::waitForReadyRead(msecs);
  }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
  //  bool QProcess::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQProcessCall2 cuteCall = reinterpret_cast<CuteQProcessCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QProcess::waitForBytesWritten(msecs);
  }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
  //  qint64 QProcess::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQProcessCall3 cuteCall = reinterpret_cast<CuteQProcessCall3>(taken[3]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QProcess::bytesToWrite();
  }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
  //  bool QProcess::isSequential() const
  bool isSequential() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQProcessCall4 cuteCall = reinterpret_cast<CuteQProcessCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QProcess::isSequential();
  }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
  //  void QProcess::close()
  void close() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQProcessCall5 cuteCall = reinterpret_cast<CuteQProcessCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QProcess::close();
  }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
  //  qint64 QProcess::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQProcessCall6 cuteCall = reinterpret_cast<CuteQProcessCall6>(taken[6]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QProcess::readData(data, maxlen);
  }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
  //  qint64 QProcess::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQProcessCall7 cuteCall = reinterpret_cast<CuteQProcessCall7>(taken[7]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QProcess::writeData(data, len);
  }
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQProcessCall9 cuteCall = reinterpret_cast<CuteQProcessCall9>(taken[9]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQProcessCall10 cuteCall = reinterpret_cast<CuteQProcessCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQProcessCall11 cuteCall = reinterpret_cast<CuteQProcessCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQProcessCall12 cuteCall = reinterpret_cast<CuteQProcessCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQProcessCall13 cuteCall = reinterpret_cast<CuteQProcessCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQProcessCall14 cuteCall = reinterpret_cast<CuteQProcessCall14>(taken[14]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesAvailable();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQProcessCall15 cuteCall = reinterpret_cast<CuteQProcessCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::canReadLine();
  }

  //  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQProcessCall16 cuteCall = reinterpret_cast<CuteQProcessCall16>(taken[16]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::readLineData(data, maxlen);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQProcessCall17 cuteCall = reinterpret_cast<CuteQProcessCall17>(taken[17]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::skipData(maxSize);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQProcessCall18 cuteCall = reinterpret_cast<CuteQProcessCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQProcessCall19 cuteCall = reinterpret_cast<CuteQProcessCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQProcessCall20 cuteCall = reinterpret_cast<CuteQProcessCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQProcessCall21 cuteCall = reinterpret_cast<CuteQProcessCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQProcessCall22 cuteCall = reinterpret_cast<CuteQProcessCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQProcessCall23 cuteCall = reinterpret_cast<CuteQProcessCall23>(taken[23]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQProcessCall24 cuteCall = reinterpret_cast<CuteQProcessCall24>(taken[24]);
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
    return QProcess::metaObject();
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
    return QProcess::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QProcess::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8QProcess10metaObjectEv(const QProcess *self) {
  return self->metaObject();
}

//  void *QProcess::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QProcess11qt_metacastEPKc(QProcess *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QProcess::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QProcess11qt_metacallEN11QMetaObject4CallEiPPv(
    QProcess *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QProcess::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8QProcess2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QProcess::tr(s, c, n));
}

//  QProcess::QProcess(QObject *parent)
extern "C" Q_DECL_EXPORT
QProcess *ritual_ZN8QProcessC1EP7QObject(QObject *parent) {
  return new CuteQProcess(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQProcess final : public CuteQProcess {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQProcess(CuteEnd end)
      : CuteQProcess(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQProcess() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QProcess(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQProcess));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QProcess *ritual_cute_place_QProcess(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQProcess(
      reinterpret_cast<CutePlacedQProcess::CuteEnd>(end));
}

//  QProcess::~QProcess()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcessD1Ev(QProcess *self) {
  delete self;
}

//  void QProcess::start(const QString &program, const QStringList
//      &arguments, OpenMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess5startERK7QStringRK5QListIS0_E6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QProcess *self,
    const QString *program,
    const QList<QString> *arguments,
    int mode) {
  self->start(
      *program,
      *arguments,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  void QProcess::start(OpenMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess5startE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QProcess *self,
    int mode) {
  self->start(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  void QProcess::startCommand(const QString &command, OpenMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess12startCommandERK7QString6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QProcess *self,
    const QString *command,
    int mode) {
  self->startCommand(
      *command,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  bool QProcess::startDetached(qint64 *pid)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QProcess13startDetachedEPx(QProcess *self, qint64 *pid) {
  return self->startDetached(pid);
}

//  bool QProcess::open(OpenMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QProcess4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QProcess *self,
    int mode) {
  return self->open(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  QString QProcess::program() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QProcess7programEv(const QProcess *self) {
  return new QString(self->program());
}

//  void QProcess::setProgram(const QString &program)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess10setProgramERK7QString(
    QProcess *self,
    const QString *program) {
  self->setProgram(*program);
}

//  QStringList QProcess::arguments() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8QProcess9argumentsEv(const QProcess *self) {
  return new QList<QString>(self->arguments());
}

//  void QProcess::setArguments(const QStringList &arguments)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess12setArgumentsERK5QListI7QStringE(
    QProcess *self,
    const QList<QString> *arguments) {
  self->setArguments(*arguments);
}

//  ProcessChannelMode QProcess::processChannelMode() const
extern "C" Q_DECL_EXPORT
QProcess::ProcessChannelMode ritual_ZNK8QProcess18processChannelModeEv(
    const QProcess *self) {
  return self->processChannelMode();
}

//  void QProcess::setProcessChannelMode(ProcessChannelMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess21setProcessChannelModeENS_18ProcessChannelModeE(
    QProcess *self,
    QProcess::ProcessChannelMode mode) {
  self->setProcessChannelMode(mode);
}

//  InputChannelMode QProcess::inputChannelMode() const
extern "C" Q_DECL_EXPORT
QProcess::InputChannelMode ritual_ZNK8QProcess16inputChannelModeEv(
    const QProcess *self) {
  return self->inputChannelMode();
}

//  void QProcess::setInputChannelMode(InputChannelMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess19setInputChannelModeENS_16InputChannelModeE(
    QProcess *self,
    QProcess::InputChannelMode mode) {
  self->setInputChannelMode(mode);
}

//  ProcessChannel QProcess::readChannel() const
extern "C" Q_DECL_EXPORT
QProcess::ProcessChannel ritual_ZNK8QProcess11readChannelEv(
    const QProcess *self) {
  return self->readChannel();
}

//  void QProcess::setReadChannel(ProcessChannel channel)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess14setReadChannelENS_14ProcessChannelE(
    QProcess *self,
    QProcess::ProcessChannel channel) {
  self->setReadChannel(channel);
}

//  void QProcess::closeReadChannel(ProcessChannel channel)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess16closeReadChannelENS_14ProcessChannelE(
    QProcess *self,
    QProcess::ProcessChannel channel) {
  self->closeReadChannel(channel);
}

//  void QProcess::closeWriteChannel()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess17closeWriteChannelEv(QProcess *self) {
  self->closeWriteChannel();
}

//  void QProcess::setStandardInputFile(const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess20setStandardInputFileERK7QString(
    QProcess *self,
    const QString *fileName) {
  self->setStandardInputFile(*fileName);
}

//  void QProcess::setStandardOutputFile(const QString &fileName, OpenMode
//      mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess21setStandardOutputFileERK7QString6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QProcess *self,
    const QString *fileName,
    int mode) {
  self->setStandardOutputFile(
      *fileName,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  void QProcess::setStandardErrorFile(const QString &fileName, OpenMode
//      mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess20setStandardErrorFileERK7QString6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QProcess *self,
    const QString *fileName,
    int mode) {
  self->setStandardErrorFile(
      *fileName,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  void QProcess::setStandardOutputProcess(QProcess *destination)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess24setStandardOutputProcessEPS_(
    QProcess *self,
    QProcess *destination) {
  self->setStandardOutputProcess(destination);
}

#if defined(Q_OS_UNIX) || defined(Q_QDOC)
//  std::function<void ()> QProcess::childProcessModifier() const
extern "C" Q_DECL_EXPORT
std::function<void ()> *ritual_ZNK8QProcess20childProcessModifierEv(
    const QProcess *self) {
  return new std::function<void ()>(self->childProcessModifier());
}
#endif  // defined(Q_OS_UNIX) || defined(Q_QDOC)

#if defined(Q_OS_UNIX) || defined(Q_QDOC)
//  void QProcess::setChildProcessModifier(const std::function<void ()>
//      &modifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess23setChildProcessModifierERKSt8functionIFvvEE(
    QProcess *self,
    const std::function<void ()> *modifier) {
  self->setChildProcessModifier(*modifier);
}
#endif  // defined(Q_OS_UNIX) || defined(Q_QDOC)

#if defined(Q_OS_UNIX)
//  The functor ritual_cute_process_set_child_process_modifier hands Qt,
//  written by hand on 2026-12-06 as a lambda and made a struct of its own
//  on 2026-12-12, so that ritual_cute_process_child_process_modifier_key
//  tells one of these from any other std::function Qt holds, by the
//  std::function's 'target'. What it does is unchanged; see below.
struct CuteChildProcessModifier {
  QProcess *self;
  bool (*call)(void *, char *, size_t);
  std::shared_ptr<void> held;

  void operator()() const {
    char what[256] = {};
    if (call(held.get(), what, sizeof(what) - 1))
      self->failChildProcessModifier(what, 0);
  }
};

//  void QProcess::setChildProcessModifier(const std::function<void ()>
//      &modifier), written by hand on 2026-12-06, for
//  QProcess.setChildProcessModifier: Qt's function with a functor of C++
//  around two functions of C that Python hands over, or with the empty
//  std::function, which takes the modifier away, where 'call' is null.
//  Qt calls the functor in the child process, after fork() and before the
//  program starts. 'call' calls the function of Python held under 'key';
//  where that raised, it writes what it raised into 'what' and gives true,
//  and the functor ends the child by Qt's own failChildProcessModifier,
//  which Qt offers for a modifier that fails: the parent hears of it as
//  the process failing to start, with the text in its errorString. Qt
//  keeps the functor until the modifier is set again or the QProcess goes,
//  and Python its function as long: 'drop' is called with 'key' when the
//  last copy of the functor goes, as the shared pointer counts the copies
//  C++ makes on the way in. The child copies hold no count of the parent:
//  it ends by exec or _exit, and removes nothing.
extern "C" Q_DECL_EXPORT
void ritual_cute_process_set_child_process_modifier(
    QProcess *self,
    bool (*call)(void *, char *, size_t),
    void (*drop)(void *),
    void *key) {
  if (!call) {
    self->setChildProcessModifier(std::function<void ()>());
    return;
  }
  std::shared_ptr<void> held(key, drop);
  self->setChildProcessModifier(CuteChildProcessModifier{self, call, held});
}

//  explicit operator bool() const of 'std::function<void ()>', written by
//  hand on 2026-12-12, for QProcess.childProcessModifier: whether the copy
//  ritual_ZNK8QProcess20childProcessModifierEv gave of the modifier Qt
//  holds is a function at all, or the empty std::function, Qt's 'none'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_process_child_process_modifier_is_set(
    const std::function<void ()> *modifier) {
  return static_cast<bool>(*modifier);
}

//  'target<CuteChildProcessModifier>()' of 'std::function<void ()>',
//  written by hand on 2026-12-12, for QProcess.childProcessModifier: the
//  key under which Python holds the function of Python a modifier set by
//  ritual_cute_process_set_child_process_modifier calls, or null where the
//  copy ritual_ZNK8QProcess20childProcessModifierEv gave holds another
//  function of C++ or none.
extern "C" Q_DECL_EXPORT
void *ritual_cute_process_child_process_modifier_key(
    const std::function<void ()> *modifier) {
  const CuteChildProcessModifier *ours =
      modifier->target<CuteChildProcessModifier>();
  return ours ? ours->held.get() : nullptr;
}

//  void operator()() const of 'std::function<void ()>', written by hand on
//  2026-12-12, for QProcess.childProcessModifier: runs, here, a modifier
//  of C++ the copy ritual_ZNK8QProcess20childProcessModifierEv gave holds,
//  as C++ calling what childProcessModifier() gives does. Never one of
//  CuteChildProcessModifier: Python is given its function of Python.
extern "C" Q_DECL_EXPORT
void ritual_cute_process_child_process_modifier_call(
    const std::function<void ()> *modifier) {
  (*modifier)();
}
#endif  // defined(Q_OS_UNIX)

#if defined(Q_OS_UNIX) || defined(Q_QDOC)
//  void QProcess::failChildProcessModifier(const char *description, int
//      error)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess24failChildProcessModifierEPKci(
    QProcess *self,
    const char *description,
    int error) {
  self->failChildProcessModifier(description, error);
}
#endif  // defined(Q_OS_UNIX) || defined(Q_QDOC)

#if defined(Q_OS_UNIX) || defined(Q_QDOC)
//  UnixProcessParameters QProcess::unixProcessParameters() const
extern "C" Q_DECL_EXPORT
QProcess::UnixProcessParameters *ritual_ZNK8QProcess21unixProcessParametersEv(
    const QProcess *self) {
  return new QProcess::UnixProcessParameters(self->unixProcessParameters());
}
#endif  // defined(Q_OS_UNIX) || defined(Q_QDOC)

#if defined(Q_OS_UNIX) || defined(Q_QDOC)
//  void QProcess::setUnixProcessParameters(const UnixProcessParameters
//      &params)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess24setUnixProcessParametersERKNS_21UnixProcessParametersE(
    QProcess *self,
    const QProcess::UnixProcessParameters *params) {
  self->setUnixProcessParameters(*params);
}
#endif  // defined(Q_OS_UNIX) || defined(Q_QDOC)

#if defined(Q_OS_UNIX) || defined(Q_QDOC)
//  void QProcess::setUnixProcessParameters(UnixProcessFlags flagsOnly)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess24setUnixProcessParametersE6QFlagsINS_15UnixProcessFlagEE(
    QProcess *self,
    int flagsOnly) {
  self->setUnixProcessParameters(
      QFlags<QProcess::UnixProcessFlag>::fromInt(flagsOnly));
}
#endif  // defined(Q_OS_UNIX) || defined(Q_QDOC)

//  QString QProcess::workingDirectory() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QProcess16workingDirectoryEv(const QProcess *self) {
  return new QString(self->workingDirectory());
}

//  void QProcess::setWorkingDirectory(const QString &dir)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess19setWorkingDirectoryERK7QString(
    QProcess *self,
    const QString *dir) {
  self->setWorkingDirectory(*dir);
}

//  void QProcess::setEnvironment(const QStringList &environment)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess14setEnvironmentERK5QListI7QStringE(
    QProcess *self,
    const QList<QString> *environment) {
  self->setEnvironment(*environment);
}

//  QStringList QProcess::environment() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8QProcess11environmentEv(const QProcess *self) {
  return new QList<QString>(self->environment());
}

//  void QProcess::setProcessEnvironment(const QProcessEnvironment
//      &environment)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess21setProcessEnvironmentERK19QProcessEnvironment(
    QProcess *self,
    const QProcessEnvironment *environment) {
  self->setProcessEnvironment(*environment);
}

//  QProcessEnvironment QProcess::processEnvironment() const
extern "C" Q_DECL_EXPORT
QProcessEnvironment *ritual_ZNK8QProcess18processEnvironmentEv(
    const QProcess *self) {
  return new QProcessEnvironment(self->processEnvironment());
}

//  QProcess::ProcessError QProcess::error() const
extern "C" Q_DECL_EXPORT
QProcess::ProcessError ritual_ZNK8QProcess5errorEv(const QProcess *self) {
  return self->error();
}

//  QProcess::ProcessState QProcess::state() const
extern "C" Q_DECL_EXPORT
QProcess::ProcessState ritual_ZNK8QProcess5stateEv(const QProcess *self) {
  return self->state();
}

//  qint64 QProcess::processId() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK8QProcess9processIdEv(const QProcess *self) {
  return self->processId();
}

//  bool QProcess::waitForStarted(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QProcess14waitForStartedEi(QProcess *self, int msecs) {
  return self->waitForStarted(msecs);
}

//  bool QProcess::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QProcess16waitForReadyReadEi(QProcess *self, int msecs) {
  return self->waitForReadyRead(msecs);
}

//  bool QProcess::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QProcess19waitForBytesWrittenEi(QProcess *self, int msecs) {
  return self->waitForBytesWritten(msecs);
}

//  bool QProcess::waitForFinished(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QProcess15waitForFinishedEi(QProcess *self, int msecs) {
  return self->waitForFinished(msecs);
}

//  QByteArray QProcess::readAllStandardOutput()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN8QProcess21readAllStandardOutputEv(QProcess *self) {
  return new QByteArray(self->readAllStandardOutput());
}

//  QByteArray QProcess::readAllStandardError()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN8QProcess20readAllStandardErrorEv(QProcess *self) {
  return new QByteArray(self->readAllStandardError());
}

//  int QProcess::exitCode() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QProcess8exitCodeEv(const QProcess *self) {
  return self->exitCode();
}

//  QProcess::ExitStatus QProcess::exitStatus() const
extern "C" Q_DECL_EXPORT
QProcess::ExitStatus ritual_ZNK8QProcess10exitStatusEv(
    const QProcess *self) {
  return self->exitStatus();
}

//  qint64 QProcess::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK8QProcess12bytesToWriteEv(const QProcess *self) {
  return self->bytesToWrite();
}

//  bool QProcess::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QProcess12isSequentialEv(const QProcess *self) {
  return self->isSequential();
}

//  void QProcess::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess5closeEv(QProcess *self) {
  self->close();
}

//  int QProcess::execute(const QString &program, const QStringList
//      &arguments)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QProcess7executeERK7QStringRK5QListIS0_E(
    const QString *program,
    const QList<QString> *arguments) {
  return QProcess::execute(*program, *arguments);
}

//  bool QProcess::startDetached(const QString &program, const QStringList
//      &arguments, const QString &workingDirectory, qint64 *pid)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QProcess13startDetachedERK7QStringRK5QListIS0_ES2_Px(
    const QString *program,
    const QList<QString> *arguments,
    const QString *workingDirectory,
    qint64 *pid) {
  return QProcess::startDetached(
      *program,
      *arguments,
      *workingDirectory,
      pid);
}

//  QStringList QProcess::systemEnvironment()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN8QProcess17systemEnvironmentEv() {
  return new QList<QString>(QProcess::systemEnvironment());
}

//  QString QProcess::nullDevice()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8QProcess10nullDeviceEv() {
  return new QString(QProcess::nullDevice());
}

//  QStringList QProcess::splitCommand(QStringView command)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN8QProcess12splitCommandE11QStringView(
    const QString *command) {
  return new QList<QString>(QProcess::splitCommand(QStringView(*command)));
}

//  void QProcess::terminate()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess9terminateEv(QProcess *self) {
  self->terminate();
}

//  void QProcess::kill()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess4killEv(QProcess *self) {
  self->kill();
}


//  void QProcess::finished(int exitCode, QProcess::ExitStatus exitStatus)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess8finishedEiNS_10ExitStatusE(
    QProcess *self,
    int exitCode,
    QProcess::ExitStatus exitStatus) {
  self->finished(exitCode, exitStatus);
}

//  void QProcess::errorOccurred(QProcess::ProcessError error)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess13errorOccurredENS_12ProcessErrorE(
    QProcess *self,
    QProcess::ProcessError error) {
  self->errorOccurred(error);
}




//  void QProcess::setProcessState(ProcessState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess15setProcessStateENS_12ProcessStateE(
    QProcess *self,
    QProcess::ProcessState state) {
  self->setProcessState(state);
}

//  qint64 QProcess::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN8QProcess8readDataEPcx(
    QProcess *self,
    char *data,
    qint64 maxlen) {
  return self->readData(data, maxlen);
}

//  qint64 QProcess::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN8QProcess9writeDataEPKcx(
    QProcess *self,
    const char *data,
    qint64 len) {
  return self->writeData(data, len);
}



#if QT_VERSION < QT_VERSION_CHECK(7,0,0)
#endif  // QT_VERSION < QT_VERSION_CHECK(7,0,0)

//  a Python function taken by a CuteQProcess, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QProcess(QProcess *self, const char *key, void *call) {
  return static_cast<CuteQProcess *>(self)->take(key, call);
}

//  the method list moc wrote for QProcess, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QProcess() {
  return &QProcess::staticMetaObject;
}

//  bool QProcess::open(OpenMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN8QProcess4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QProcess *self,
    int mode) {
  return self->QProcess::open(
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  bool QProcess::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN8QProcess16waitForReadyReadEi(QProcess *self, int msecs) {
  return self->QProcess::waitForReadyRead(msecs);
}

//  bool QProcess::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN8QProcess19waitForBytesWrittenEi(
    QProcess *self,
    int msecs) {
  return self->QProcess::waitForBytesWritten(msecs);
}

//  qint64 QProcess::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK8QProcess12bytesToWriteEv(const QProcess *self) {
  return self->QProcess::bytesToWrite();
}

//  bool QProcess::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QProcess12isSequentialEv(const QProcess *self) {
  return self->QProcess::isSequential();
}

//  void QProcess::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QProcess5closeEv(QProcess *self) {
  self->QProcess::close();
}

//  qint64 QProcess::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN8QProcess8readDataEPcx(
    QProcess *self,
    char *data,
    qint64 maxlen) {
  return static_cast<OwnQProcess *>(self)->OwnQProcess::readData(
      data,
      maxlen);
}

//  a std::function<void ()> a ritual of QProcess gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QProcess__std_function_void(std::function<void ()> *self) {
  delete self;
}

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)

#if QT_VERSION < QT_VERSION_CHECK(7,0,0)
#endif  // QT_VERSION < QT_VERSION_CHECK(7,0,0)

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)

//  qint64 QProcess::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN8QProcess9writeDataEPKcx(
    QProcess *self,
    const char *data,
    qint64 len) {
  return static_cast<OwnQProcess *>(self)->OwnQProcess::writeData(data, len);
}

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
