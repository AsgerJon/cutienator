//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qrandomaccessasyncfile_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(async_io)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qrandomaccessasyncfile_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QSpan>
#include <cstddef>

//  A QRandomAccessAsyncFile that Python can take functions over in. Every QRandomAccessAsyncFile
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRandomAccessAsyncFileCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRandomAccessAsyncFileCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRandomAccessAsyncFileCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRandomAccessAsyncFileCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRandomAccessAsyncFileCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRandomAccessAsyncFileCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRandomAccessAsyncFileCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRandomAccessAsyncFile : public QRandomAccessAsyncFile {
public:
  using QRandomAccessAsyncFile::QRandomAccessAsyncFile;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQRandomAccessAsyncFileCall0 call = reinterpret_cast<CuteQRandomAccessAsyncFileCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQRandomAccessAsyncFileCall1 call = reinterpret_cast<CuteQRandomAccessAsyncFileCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQRandomAccessAsyncFileCall2 call = reinterpret_cast<CuteQRandomAccessAsyncFileCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQRandomAccessAsyncFileCall3 call = reinterpret_cast<CuteQRandomAccessAsyncFileCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQRandomAccessAsyncFileCall4 call = reinterpret_cast<CuteQRandomAccessAsyncFileCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQRandomAccessAsyncFileCall5 call = reinterpret_cast<CuteQRandomAccessAsyncFileCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQRandomAccessAsyncFileCall6 call = reinterpret_cast<CuteQRandomAccessAsyncFileCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QRandomAccessAsyncFile::metaObject();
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
    return QRandomAccessAsyncFile::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRandomAccessAsyncFile::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QRandomAccessAsyncFile10metaObjectEv(
    const QRandomAccessAsyncFile *self) {
  return self->metaObject();
}

//  void *QRandomAccessAsyncFile::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QRandomAccessAsyncFile11qt_metacastEPKc(
    QRandomAccessAsyncFile *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRandomAccessAsyncFile::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QRandomAccessAsyncFile11qt_metacallEN11QMetaObject4CallEiPPv(
    QRandomAccessAsyncFile *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRandomAccessAsyncFile::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QRandomAccessAsyncFile2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRandomAccessAsyncFile::tr(s, c, n));
}

//  QRandomAccessAsyncFile::QRandomAccessAsyncFile(QObject *parent)
extern "C" Q_DECL_EXPORT
QRandomAccessAsyncFile *ritual_ZN22QRandomAccessAsyncFileC1EP7QObject(
    QObject *parent) {
  return new CuteQRandomAccessAsyncFile(parent);
}

//  QRandomAccessAsyncFile::~QRandomAccessAsyncFile()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRandomAccessAsyncFileD1Ev(QRandomAccessAsyncFile *self) {
  delete self;
}

//  void QRandomAccessAsyncFile::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRandomAccessAsyncFile5closeEv(
    QRandomAccessAsyncFile *self) {
  self->close();
}

//  qint64 QRandomAccessAsyncFile::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK22QRandomAccessAsyncFile4sizeEv(
    const QRandomAccessAsyncFile *self) {
  return self->size();
}

//  QIOOperation *QRandomAccessAsyncFile::open(const QString &filePath,
//      QIODeviceBase::OpenMode mode)
extern "C" Q_DECL_EXPORT
QIOOperation *ritual_ZN22QRandomAccessAsyncFile4openERK7QString6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QRandomAccessAsyncFile *self,
    const QString *filePath,
    int mode) {
  return self->open(
      *filePath,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  QIOOperation *QRandomAccessAsyncFile::flush()
extern "C" Q_DECL_EXPORT
QIOOperation *ritual_ZN22QRandomAccessAsyncFile5flushEv(
    QRandomAccessAsyncFile *self) {
  return self->flush();
}

//  QIOReadOperation *QRandomAccessAsyncFile::read(qint64 offset, qint64
//      maxSize)
extern "C" Q_DECL_EXPORT
QIOReadOperation *ritual_ZN22QRandomAccessAsyncFile4readExx(
    QRandomAccessAsyncFile *self,
    qint64 offset,
    qint64 maxSize) {
  return self->read(offset, maxSize);
}

//  QIOWriteOperation *QRandomAccessAsyncFile::write(qint64 offset, const
//      QByteArray &data)
extern "C" Q_DECL_EXPORT
QIOWriteOperation *ritual_ZN22QRandomAccessAsyncFile5writeExRK10QByteArray(
    QRandomAccessAsyncFile *self,
    qint64 offset,
    const QByteArray *data) {
  return self->write(offset, *data);
}

//  QIOWriteOperation *QRandomAccessAsyncFile::write(qint64 offset,
//      QByteArray &&data)
extern "C" Q_DECL_EXPORT
QIOWriteOperation *ritual_ZN22QRandomAccessAsyncFile5writeExO10QByteArray(
    QRandomAccessAsyncFile *self,
    qint64 offset,
    QByteArray *data) {
  return self->write(offset, std::move(*data));
}

//  QIOVectoredReadOperation *QRandomAccessAsyncFile::readInto(qint64 offset,
//      QSpan<std::byte> buffer)
extern "C" Q_DECL_EXPORT
QIOVectoredReadOperation *ritual_ZN22QRandomAccessAsyncFile8readIntoEx5QSpanISt4byteLm18446744073709551615EE(
    QRandomAccessAsyncFile *self,
    qint64 offset,
    const QSpan<std::byte> *buffer) {
  return self->readInto(offset, *buffer);
}

//  QIOVectoredWriteOperation *QRandomAccessAsyncFile::writeFrom(qint64
//      offset, QSpan<const std::byte> buffer)
extern "C" Q_DECL_EXPORT
QIOVectoredWriteOperation *ritual_ZN22QRandomAccessAsyncFile9writeFromEx5QSpanIKSt4byteLm18446744073709551615EE(
    QRandomAccessAsyncFile *self,
    qint64 offset,
    const QSpan<const std::byte> *buffer) {
  return self->writeFrom(offset, *buffer);
}

//  QIOVectoredReadOperation *QRandomAccessAsyncFile::readInto(qint64 offset,
//      QSpan<const QSpan<std::byte>> buffers)
extern "C" Q_DECL_EXPORT
QIOVectoredReadOperation *ritual_ZN22QRandomAccessAsyncFile8readIntoEx5QSpanIKS0_ISt4byteLm18446744073709551615EELm18446744073709551615EE(
    QRandomAccessAsyncFile *self,
    qint64 offset,
    const QSpan<const QSpan<std::byte>> *buffers) {
  return self->readInto(offset, *buffers);
}

//  QIOVectoredWriteOperation *QRandomAccessAsyncFile::writeFrom(qint64
//      offset, QSpan<const QSpan<const std::byte>> buffers)
extern "C" Q_DECL_EXPORT
QIOVectoredWriteOperation *ritual_ZN22QRandomAccessAsyncFile9writeFromEx5QSpanIKS0_IKSt4byteLm18446744073709551615EELm18446744073709551615EE(
    QRandomAccessAsyncFile *self,
    qint64 offset,
    const QSpan<const QSpan<const std::byte>> *buffers) {
  return self->writeFrom(offset, *buffers);
}

//  QRandomAccessAsyncFilePrivate *QRandomAccessAsyncFile::d_func()
extern "C" Q_DECL_EXPORT
QRandomAccessAsyncFilePrivate *ritual_ZN22QRandomAccessAsyncFile6d_funcEv(
    QRandomAccessAsyncFile *self) {
  return self->d_func();
}

//  const QRandomAccessAsyncFilePrivate *QRandomAccessAsyncFile::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QRandomAccessAsyncFilePrivate *ritual_ZNK22QRandomAccessAsyncFile6d_funcEv(
    const QRandomAccessAsyncFile *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQRandomAccessAsyncFile, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRandomAccessAsyncFile(
    QRandomAccessAsyncFile *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRandomAccessAsyncFile *>(self)->take(key, call);
}

//  the method list moc wrote for QRandomAccessAsyncFile, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRandomAccessAsyncFile() {
  return &QRandomAccessAsyncFile::staticMetaObject;
}

#endif  // QT_CONFIG(async_io)
