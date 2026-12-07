//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystemwatcher_win_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the code taken from Qt's source for 'run'
//  is left out, with the ritual of Qt's own 'run', which calls that code,
//  because the code uses the macro 'DEBUG' and the function
//  'msgFindNextFailed', which only Qt's 'qfilesystemwatcher_win.cpp'
//  defines, so it compiles on no system. 'tr' and the constructor are taken
//  out too, with the code taken for the constructor: Qt's library offers
//  nothing of this class, and 'tr' needs its 'staticMetaObject', while a
//  Cute object made by the constructor needs its table of virtual functions,
//  Qt's 'run' among them. Edited by hand on 2026-11-30: the copies of the
//  destructor, stop and wakeup are taken out: the ritual file of
//  QWindowsFileSystemWatcherEngine now carries the whole of
//  qfilesystemwatcher_win.cpp, the one definition of each. Kept as it is
//  when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystemwatcher_win_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfilesystemwatcher.h>
#include <QtCore/private/qfilesystemwatcher_win_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qset.h>
#include <QtCore/qscopeguard.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdir.h>
#include <QtCore/qtextstream.h>
#include <QtCore/private/qlocking_p.h>
#include <QtCore/qt_windows.h>
#  include <QtCore/qabstractnativeeventfilter.h>
#  include <QtCore/qcoreapplication.h>
#  include <QtCore/qdir.h>
#  include <QtCore/private/qeventdispatcher_win_p.h>
#  include <QtCore/private/qthread_p.h>
#  include <dbt.h>
#  include <algorithm>
#  include <vector>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfilesystemwatcher.h>
#include <QtCore/private/qfilesystemwatcher_win_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qset.h>
#include <QtCore/qscopeguard.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdir.h>
#include <QtCore/qtextstream.h>
#include <QtCore/private/qlocking_p.h>
#include <QtCore/qt_windows.h>
#  include <QtCore/qabstractnativeeventfilter.h>
#  include <QtCore/qcoreapplication.h>
#  include <QtCore/qdir.h>
#  include <QtCore/private/qeventdispatcher_win_p.h>
#  include <QtCore/private/qthread_p.h>
#  include <dbt.h>
#  include <algorithm>
#  include <vector>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER



//  A QWindowsFileSystemWatcherEngineThread that Python can take functions over in. Every QWindowsFileSystemWatcherEngineThread
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWindowsFileSystemWatcherEngineThreadCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWindowsFileSystemWatcherEngineThreadCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWindowsFileSystemWatcherEngineThreadCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsFileSystemWatcherEngineThreadCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsFileSystemWatcherEngineThreadCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsFileSystemWatcherEngineThreadCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsFileSystemWatcherEngineThreadCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsFileSystemWatcherEngineThreadCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWindowsFileSystemWatcherEngineThread : public QWindowsFileSystemWatcherEngineThread {
public:
  using QWindowsFileSystemWatcherEngineThread::QWindowsFileSystemWatcherEngineThread;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QThread3runEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QWindowsFileSystemWatcherEngineThread::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQWindowsFileSystemWatcherEngineThreadCall0 call = reinterpret_cast<CuteQWindowsFileSystemWatcherEngineThreadCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QWindowsFileSystemWatcherEngineThread::run();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QThread::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQWindowsFileSystemWatcherEngineThreadCall1 call = reinterpret_cast<CuteQWindowsFileSystemWatcherEngineThreadCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QThread::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQWindowsFileSystemWatcherEngineThreadCall2 call = reinterpret_cast<CuteQWindowsFileSystemWatcherEngineThreadCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQWindowsFileSystemWatcherEngineThreadCall3 call = reinterpret_cast<CuteQWindowsFileSystemWatcherEngineThreadCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQWindowsFileSystemWatcherEngineThreadCall4 call = reinterpret_cast<CuteQWindowsFileSystemWatcherEngineThreadCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQWindowsFileSystemWatcherEngineThreadCall5 call = reinterpret_cast<CuteQWindowsFileSystemWatcherEngineThreadCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQWindowsFileSystemWatcherEngineThreadCall6 call = reinterpret_cast<CuteQWindowsFileSystemWatcherEngineThreadCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQWindowsFileSystemWatcherEngineThreadCall7 call = reinterpret_cast<CuteQWindowsFileSystemWatcherEngineThreadCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QWindowsFileSystemWatcherEngineThread::metaObject();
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
    return QWindowsFileSystemWatcherEngineThread::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWindowsFileSystemWatcherEngineThread::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK37QWindowsFileSystemWatcherEngineThread10metaObjectEv(
    const QWindowsFileSystemWatcherEngineThread *self) {
  return self->metaObject();
}

//  QWindowsFileSystemWatcherEngineThread::~QWindowsFileSystemWatcherEngineTh
//      read()
extern "C" Q_DECL_EXPORT
void ritual_ZN37QWindowsFileSystemWatcherEngineThreadD1Ev(
    QWindowsFileSystemWatcherEngineThread *self) {
  delete self;
}

//  void QWindowsFileSystemWatcherEngineThread::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN37QWindowsFileSystemWatcherEngineThread3runEv(
    QWindowsFileSystemWatcherEngineThread *self) {
  self->run();
}

//  void QWindowsFileSystemWatcherEngineThread::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN37QWindowsFileSystemWatcherEngineThread4stopEv(
    QWindowsFileSystemWatcherEngineThread *self) {
  self->stop();
}

//  void QWindowsFileSystemWatcherEngineThread::wakeup()
extern "C" Q_DECL_EXPORT
void ritual_ZN37QWindowsFileSystemWatcherEngineThread6wakeupEv(
    QWindowsFileSystemWatcherEngineThread *self) {
  self->wakeup();
}

//  a Python function taken by a CuteQWindowsFileSystemWatcherEngineThread,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWindowsFileSystemWatcherEngineThread(
    QWindowsFileSystemWatcherEngineThread *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWindowsFileSystemWatcherEngineThread *>(self)->take(key, call);
}

//  the method list moc wrote for QWindowsFileSystemWatcherEngineThread, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWindowsFileSystemWatcherEngineThread() {
  return &QWindowsFileSystemWatcherEngineThread::staticMetaObject;
}


//  Written by hand on 2026-11-30, now that the code of the class is in
//  the target file: the constructor, tr, run as Qt's own and the two signals.

//  QWindowsFileSystemWatcherEngineThread::QWindowsFileSystemWatcherEngineThread()
extern "C" Q_DECL_EXPORT
QWindowsFileSystemWatcherEngineThread *ritual_ZN37QWindowsFileSystemWatcherEngineThreadC1Ev() {
  return new CuteQWindowsFileSystemWatcherEngineThread();
}

//  QString QWindowsFileSystemWatcherEngineThread::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN37QWindowsFileSystemWatcherEngineThread2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWindowsFileSystemWatcherEngineThread::tr(s, c, n));
}

//  void QWindowsFileSystemWatcherEngineThread::run(), as Qt's own, for a
//      Python function taken over it
extern "C" Q_DECL_EXPORT
void ritual_own_ZN37QWindowsFileSystemWatcherEngineThread3runEv(
    QWindowsFileSystemWatcherEngineThread *self) {
  self->QWindowsFileSystemWatcherEngineThread::run();
}

//  void QWindowsFileSystemWatcherEngineThread::fileChanged(QString,bool)
extern "C" Q_DECL_EXPORT
void ritual_ZN37QWindowsFileSystemWatcherEngineThread11fileChangedERK7QStringb(
    QWindowsFileSystemWatcherEngineThread *self,
    const QString * path,
    bool removed) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QWindowsFileSystemWatcherEngineThread")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "fileChanged(QString,bool)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "fileChanged(QString,bool)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(path)),
      const_cast<void *>(static_cast<const void *>(&removed)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QWindowsFileSystemWatcherEngineThread::directoryChanged(QString,bool)
extern "C" Q_DECL_EXPORT
void ritual_ZN37QWindowsFileSystemWatcherEngineThread16directoryChangedERK7QStringb(
    QWindowsFileSystemWatcherEngineThread *self,
    const QString * path,
    bool removed) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QWindowsFileSystemWatcherEngineThread")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "directoryChanged(QString,bool)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "directoryChanged(QString,bool)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(path)),
      const_cast<void *>(static_cast<const void *>(&removed)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

#endif  // QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)
#include <QtCore/qlist.h>

//  reads the data member int QWindowsFileSystemWatcherEngineThread::msg
extern "C" Q_DECL_EXPORT
int ritual_get_37QWindowsFileSystemWatcherEngineThread3msg(
    QWindowsFileSystemWatcherEngineThread *self) {
  return self->msg;
}

//  writes the data member int QWindowsFileSystemWatcherEngineThread::msg
extern "C" Q_DECL_EXPORT
void ritual_set_37QWindowsFileSystemWatcherEngineThread3msg(
    QWindowsFileSystemWatcherEngineThread *self,
    int value) {
  self->msg = value;
}

//  QList<QWindowsFileSystemWatcherEngineThread *>::QList()
extern "C" Q_DECL_EXPORT
QList<QWindowsFileSystemWatcherEngineThread *> *ritual_list_make_QWindowsFileSystemWatcherEngineThread_ptr() {
  return new QList<QWindowsFileSystemWatcherEngineThread *>();
}

//  void QList<QWindowsFileSystemWatcherEngineThread *>::append(const
//      QWindowsFileSystemWatcherEngineThread * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWindowsFileSystemWatcherEngineThread_ptr(
    QList<QWindowsFileSystemWatcherEngineThread *> *self,
    QWindowsFileSystemWatcherEngineThread *element) {
  self->append(element);
}

//  qsizetype QList<QWindowsFileSystemWatcherEngineThread *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWindowsFileSystemWatcherEngineThread_ptr(
    const QList<QWindowsFileSystemWatcherEngineThread *> *self) {
  return self->size();
}

//  const QWindowsFileSystemWatcherEngineThread *
//      &QList<QWindowsFileSystemWatcherEngineThread *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QWindowsFileSystemWatcherEngineThread *ritual_list_at_QWindowsFileSystemWatcherEngineThread_ptr(
    const QList<QWindowsFileSystemWatcherEngineThread *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QWindowsFileSystemWatcherEngineThread *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWindowsFileSystemWatcherEngineThread_ptr(
    QList<QWindowsFileSystemWatcherEngineThread *> *self) {
  delete self;
}

#endif  // QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  void *QWindowsFileSystemWatcherEngineThread::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN37QWindowsFileSystemWatcherEngineThread11qt_metacastEPKc(
    QWindowsFileSystemWatcherEngineThread *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWindowsFileSystemWatcherEngineThread::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN37QWindowsFileSystemWatcherEngineThread11qt_metacallEN11QMetaObject4CallEiPPv(
    QWindowsFileSystemWatcherEngineThread *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

#endif  // QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  the QMetaType of QList<QWindowsFileSystemWatcherEngineThread *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWindowsFileSystemWatcherEngineThread_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QWindowsFileSystemWatcherEngineThread *>>());
}

//  the QMetaSequence of QList<QWindowsFileSystemWatcherEngineThread *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWindowsFileSystemWatcherEngineThread_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWindowsFileSystemWatcherEngineThread *>>());
}

#endif  // QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)
