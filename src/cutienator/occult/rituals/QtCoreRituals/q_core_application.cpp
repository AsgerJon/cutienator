//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcoreapplication.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_request_permission, for
//  QCoreApplication.requestPermission. Edited by hand on 2026-12-14:
//  ritual_cute_send_posted_events, for 'CuteMixin._finishDeletes'.
//  Edited by hand on 2026-12-21 (his order of 2026-12-14):
//  'CuteOpenPosts', with 'notify' and 'compressEvent' of the Cute++ class and
//  the ritual of Qt's own 'compressEvent', which gives an int: a function of
//  Python that 'compressEvent' asks runs with the lock of the list open.
//  Edited by hand on 2026-12-22 (the ledger's P219):
//  ritual_cute_application_there, for 'AppGuard', at the end.
#include <QtCore/qcoreapplication.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qstring.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qpermissions.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qpointer.h>
#include <QtCore/qthread.h>
#include <QtCore/private/qthread_p.h>
#include <memory>

//  Only a class built on QCoreApplication may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQCoreApplication : QCoreApplication {
  using QCoreApplication::event;
  using QCoreApplication::compressEvent;
};

#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  By hand on 2026-12-21: what a function of Python asked by
//  'compressEvent' runs inside. Qt asks with the lock of the list of posted
//  events closed, and posting any event to an object of that thread waits for
//  the lock: a widget updated, a QObject Python lets go of, so also Python's
//  collector, would stop the program for good. So the lock is open while
//  Python runs, and closed again before Qt goes on. What may have changed
//  meanwhile is looked at before Qt reads it:
//
//  - the event may be over: Qt's own 'compressEvent', asked by the function,
//    deletes the event it compresses;
//  - the receiver may be gone, or live in another thread: the event is
//    deleted, or posted there, and Qt is told it is over;
//  - the list goes with the last object of its thread: 'anchor' lives in the
//    thread meanwhile, where that is another one than this.
struct CuteOpenPosts {
  inline static thread_local CuteOpenPosts *current = nullptr;
  inline static thread_local bool anchoring = false;

  QEvent *event;
  QPostEventList *list;
  QPointer<QObject> receiver;
  QThread *thread;
  CuteOpenPosts *before;
  QObject *anchor = nullptr;
  bool over = false;

  CuteOpenPosts(QEvent *event, QObject *receiver, QPostEventList *list)
      : event(event), list(list), receiver(receiver),
        thread(receiver->thread()), before(current) {
    current = this;
    list->mutex.unlock();
    if (thread != QThread::currentThread()) {
      //  Qt sends the anchor an event as it moves, which 'notify' below
      //  keeps from the program.
      anchoring = true;
      anchor = new QObject;
      anchor->moveToThread(thread);
      anchoring = false;
    }
  }

  //  Closes the lock again, and says whether the event is over.
  bool close(bool compressed) {
    current = before;
    if (compressed && !over) {
      delete event;
      over = true;
    }
    for (;;) {
      list->mutex.lock();
      if (receiver && receiver->thread() == thread) {
        delete anchor;
        return over;
      }
      //  The anchor stays: nothing else may hold the list now.
      if (over) return true;
      list->mutex.unlock();
      over = true;
      if (receiver) {
        QCoreApplication::postEvent(receiver, event);
      } else {
        delete event;
      }
    }
  }
};

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)

//  A QCoreApplication that Python can take functions over in. Every QCoreApplication
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCoreApplicationCall0)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCoreApplicationCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQCoreApplicationCall2)(const void *, QEvent *, QObject *, QPostEventList *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCoreApplicationCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoreApplicationCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoreApplicationCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoreApplicationCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoreApplicationCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoreApplicationCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCoreApplication : public QCoreApplication {
public:
  using QCoreApplication::QCoreApplication;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN16QCoreApplication6notifyEP7QObjectP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN16QCoreApplication13compressEventEP6QEventP7QObjectP14QPostEventList")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QCoreApplication::notify(QObject *a0, QEvent *a1)
  bool notify(QObject *a0, QEvent *a1) override {
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (CuteOpenPosts::anchoring) return true;
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (taken[0]) {
      int handled = 0;
      CuteQCoreApplicationCall0 call = reinterpret_cast<CuteQCoreApplicationCall0>(taken[0]);
      bool given = call(this, a0, a1, &handled);
      if (handled) return given;
    }
    return QCoreApplication::notify(a0, a1);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QCoreApplication::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQCoreApplicationCall1 call = reinterpret_cast<CuteQCoreApplicationCall1>(taken[1]);
      bool given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QCoreApplication::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QCoreApplication::compressEvent(QEvent *a0, QObject *receiver,
  //      QPostEventList *a2)
  bool compressEvent(
      QEvent *a0,
      QObject *receiver,
      QPostEventList *a2) override {
    //  An object with no thread is delivered nothing: Qt's own is asked.
    if (taken[2] && receiver->thread()) {
      int handled = 0;
      CuteQCoreApplicationCall2 call = reinterpret_cast<CuteQCoreApplicationCall2>(taken[2]);
      CuteOpenPosts open(a0, receiver, a2);
      bool given = call(this, a0, receiver, a2, &handled);
      if (open.close(handled && given)) return true;
      if (handled) return false;
    }
    return QCoreApplication::compressEvent(a0, receiver, a2);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQCoreApplicationCall3 call = reinterpret_cast<CuteQCoreApplicationCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQCoreApplicationCall4 call = reinterpret_cast<CuteQCoreApplicationCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQCoreApplicationCall5 call = reinterpret_cast<CuteQCoreApplicationCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQCoreApplicationCall6 call = reinterpret_cast<CuteQCoreApplicationCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQCoreApplicationCall7 call = reinterpret_cast<CuteQCoreApplicationCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQCoreApplicationCall8 call = reinterpret_cast<CuteQCoreApplicationCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QCoreApplication::metaObject();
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
    return QCoreApplication::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

#if !defined(QT_NO_QOBJECT)
//  const QMetaObject *QCoreApplication::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QCoreApplication10metaObjectEv(
    const QCoreApplication *self) {
  return self->metaObject();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void *QCoreApplication::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QCoreApplication11qt_metacastEPKc(
    QCoreApplication *self,
    const char *a0) {
  return self->qt_metacast(a0);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  int QCoreApplication::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QCoreApplication11qt_metacallEN11QMetaObject4CallEiPPv(
    QCoreApplication *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  QString QCoreApplication::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QCoreApplication2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCoreApplication::tr(s, c, n));
}
#endif  // !defined(QT_NO_QOBJECT)



//  QCoreApplication::QCoreApplication(int &argc, char **argv, int a2)
extern "C" Q_DECL_EXPORT
QCoreApplication *ritual_ZN16QCoreApplicationC1ERiPPci(
    int *argc,
    char **argv,
    int a2) {
  return new CuteQCoreApplication(*argc, argv, a2);
}

//  QCoreApplication::~QCoreApplication()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplicationD1Ev(QCoreApplication *self) {
  delete self;
}

//  QStringList QCoreApplication::arguments()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN16QCoreApplication9argumentsEv() {
  return new QList<QString>(QCoreApplication::arguments());
}

//  void QCoreApplication::setAttribute(Qt::ApplicationAttribute attribute,
//      bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication12setAttributeEN2Qt20ApplicationAttributeEb(
    Qt::ApplicationAttribute attribute,
    bool on) {
  QCoreApplication::setAttribute(attribute, on);
}

//  bool QCoreApplication::testAttribute(Qt::ApplicationAttribute attribute)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication13testAttributeEN2Qt20ApplicationAttributeE(
    Qt::ApplicationAttribute attribute) {
  return QCoreApplication::testAttribute(attribute);
}

//  void QCoreApplication::setOrganizationDomain(const QString &orgDomain)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication21setOrganizationDomainERK7QString(
    const QString *orgDomain) {
  QCoreApplication::setOrganizationDomain(*orgDomain);
}

//  QString QCoreApplication::organizationDomain()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QCoreApplication18organizationDomainEv() {
  return new QString(QCoreApplication::organizationDomain());
}

//  void QCoreApplication::setOrganizationName(const QString &orgName)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication19setOrganizationNameERK7QString(
    const QString *orgName) {
  QCoreApplication::setOrganizationName(*orgName);
}

//  QString QCoreApplication::organizationName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QCoreApplication16organizationNameEv() {
  return new QString(QCoreApplication::organizationName());
}

//  void QCoreApplication::setApplicationName(const QString &application)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication18setApplicationNameERK7QString(
    const QString *application) {
  QCoreApplication::setApplicationName(*application);
}

//  QString QCoreApplication::applicationName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QCoreApplication15applicationNameEv() {
  return new QString(QCoreApplication::applicationName());
}

//  void QCoreApplication::setApplicationVersion(const QString &version)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication21setApplicationVersionERK7QString(
    const QString *version) {
  QCoreApplication::setApplicationVersion(*version);
}

//  QString QCoreApplication::applicationVersion()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QCoreApplication18applicationVersionEv() {
  return new QString(QCoreApplication::applicationVersion());
}

//  void QCoreApplication::setSetuidAllowed(bool allow)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication16setSetuidAllowedEb(bool allow) {
  QCoreApplication::setSetuidAllowed(allow);
}

//  bool QCoreApplication::isSetuidAllowed()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication15isSetuidAllowedEv() {
  return QCoreApplication::isSetuidAllowed();
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
#if !(defined(__cpp_lib_atomic_ref))
//  QCoreApplication *QCoreApplication::instance()
extern "C" Q_DECL_EXPORT
QCoreApplication *ritual_ZN16QCoreApplication8instanceEv() {
  return QCoreApplication::instance();
}
#endif  // !(defined(__cpp_lib_atomic_ref))
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  bool QCoreApplication::instanceExists()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication14instanceExistsEv() {
  return QCoreApplication::instanceExists();
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

#if !defined(QT_NO_QOBJECT)
//  int QCoreApplication::exec()
extern "C" Q_DECL_EXPORT
int ritual_ZN16QCoreApplication4execEv() {
  return QCoreApplication::exec();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::processEvents(QEventLoop::ProcessEventsFlags
//      flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication13processEventsE6QFlagsIN10QEventLoop17ProcessEventsFlagEE(
    int flags) {
  QCoreApplication::processEvents(
      QFlags<QEventLoop::ProcessEventsFlag>::fromInt(flags));
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::processEvents(QEventLoop::ProcessEventsFlags
//      flags, int maxtime)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication13processEventsE6QFlagsIN10QEventLoop17ProcessEventsFlagEEi(
    int flags,
    int maxtime) {
  QCoreApplication::processEvents(
      QFlags<QEventLoop::ProcessEventsFlag>::fromInt(flags),
      maxtime);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::processEvents(QEventLoop::ProcessEventsFlags
//      flags, QDeadlineTimer deadline)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication13processEventsE6QFlagsIN10QEventLoop17ProcessEventsFlagEE14QDeadlineTimer(
    int flags,
    const QDeadlineTimer *deadline) {
  QCoreApplication::processEvents(
      QFlags<QEventLoop::ProcessEventsFlag>::fromInt(flags),
      *deadline);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  bool QCoreApplication::sendEvent(QObject *receiver, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication9sendEventEP7QObjectP6QEvent(
    QObject *receiver,
    QEvent *event) {
  return QCoreApplication::sendEvent(receiver, event);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::postEvent(QObject *receiver, QEvent *event, int
//      priority)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication9postEventEP7QObjectP6QEventi(
    QObject *receiver,
    QEvent *event,
    int priority) {
  QCoreApplication::postEvent(receiver, event, priority);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::sendPostedEvents(QObject *receiver, int
//      event_type)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication16sendPostedEventsEP7QObjecti(
    QObject *receiver,
    int event_type) {
  QCoreApplication::sendPostedEvents(receiver, event_type);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::removePostedEvents(QObject *receiver, int
//      eventType)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication18removePostedEventsEP7QObjecti(
    QObject *receiver,
    int eventType) {
  QCoreApplication::removePostedEvents(receiver, eventType);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  QAbstractEventDispatcher *QCoreApplication::eventDispatcher()
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher *ritual_ZN16QCoreApplication15eventDispatcherEv() {
  return QCoreApplication::eventDispatcher();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::setEventDispatcher(QAbstractEventDispatcher
//      *eventDispatcher)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication18setEventDispatcherEP24QAbstractEventDispatcher(
    QAbstractEventDispatcher *eventDispatcher) {
  QCoreApplication::setEventDispatcher(eventDispatcher);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  bool QCoreApplication::notify(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication6notifyEP7QObjectP6QEvent(
    QCoreApplication *self,
    QObject *a0,
    QEvent *a1) {
  return self->notify(a0, a1);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  bool QCoreApplication::startingUp()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication10startingUpEv() {
  return QCoreApplication::startingUp();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  bool QCoreApplication::closingDown()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication11closingDownEv() {
  return QCoreApplication::closingDown();
}
#endif  // !defined(QT_NO_QOBJECT)

//  QString QCoreApplication::applicationDirPath()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QCoreApplication18applicationDirPathEv() {
  return new QString(QCoreApplication::applicationDirPath());
}

//  QString QCoreApplication::applicationFilePath()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QCoreApplication19applicationFilePathEv() {
  return new QString(QCoreApplication::applicationFilePath());
}

//  qint64 QCoreApplication::applicationPid()
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QCoreApplication14applicationPidEv() {
  return QCoreApplication::applicationPid();
}

#if QT_CONFIG(permissions) || defined(Q_QDOC)
//  Qt::PermissionStatus QCoreApplication::checkPermission(const QPermission
//      &permission)
extern "C" Q_DECL_EXPORT
Qt::PermissionStatus ritual_ZN16QCoreApplication15checkPermissionERK11QPermission(
    QCoreApplication *self,
    const QPermission *permission) {
  return self->checkPermission(*permission);
}
#endif  // QT_CONFIG(permissions) || defined(Q_QDOC)

#if QT_CONFIG(library)
//  void QCoreApplication::setLibraryPaths(const QStringList &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication15setLibraryPathsERK5QListI7QStringE(
    const QList<QString> *a0) {
  QCoreApplication::setLibraryPaths(*a0);
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  QStringList QCoreApplication::libraryPaths()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN16QCoreApplication12libraryPathsEv() {
  return new QList<QString>(QCoreApplication::libraryPaths());
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  void QCoreApplication::addLibraryPath(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication14addLibraryPathERK7QString(
    const QString *a0) {
  QCoreApplication::addLibraryPath(*a0);
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  void QCoreApplication::removeLibraryPath(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication17removeLibraryPathERK7QString(
    const QString *a0) {
  QCoreApplication::removeLibraryPath(*a0);
}
#endif  // QT_CONFIG(library)

#if !defined(QT_NO_TRANSLATION)
//  bool QCoreApplication::installTranslator(QTranslator *messageFile)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication17installTranslatorEP11QTranslator(
    QTranslator *messageFile) {
  return QCoreApplication::installTranslator(messageFile);
}
#endif  // !defined(QT_NO_TRANSLATION)

#if !defined(QT_NO_TRANSLATION)
//  bool QCoreApplication::removeTranslator(QTranslator *messageFile)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication16removeTranslatorEP11QTranslator(
    QTranslator *messageFile) {
  return QCoreApplication::removeTranslator(messageFile);
}
#endif  // !defined(QT_NO_TRANSLATION)

//  QString QCoreApplication::translate(const char *context, const char *key,
//      const char *disambiguation, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QCoreApplication9translateEPKcS1_S1_i(
    const char *context,
    const char *key,
    const char *disambiguation,
    int n) {
  return new QString(
      QCoreApplication::translate(
          context,
          key,
          disambiguation,
          n));
}

//  void *QCoreApplication::resolveInterface(const char *name, int revision)
//      const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK16QCoreApplication16resolveInterfaceEPKci(
    const QCoreApplication *self,
    const char *name,
    int revision) {
  return self->resolveInterface(name, revision);
}

#if !defined(QT_NO_QOBJECT)
//  void
//      QCoreApplication::installNativeEventFilter(QAbstractNativeEventFilter
//      *filterObj)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication24installNativeEventFilterEP26QAbstractNativeEventFilter(
    QCoreApplication *self,
    QAbstractNativeEventFilter *filterObj) {
  self->installNativeEventFilter(filterObj);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::removeNativeEventFilter(QAbstractNativeEventFilter
//      *filterObj)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication23removeNativeEventFilterEP26QAbstractNativeEventFilter(
    QCoreApplication *self,
    QAbstractNativeEventFilter *filterObj) {
  self->removeNativeEventFilter(filterObj);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  bool QCoreApplication::isQuitLockEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication17isQuitLockEnabledEv() {
  return QCoreApplication::isQuitLockEnabled();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::setQuitLockEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication18setQuitLockEnabledEb(bool enabled) {
  QCoreApplication::setQuitLockEnabled(enabled);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::quit()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication4quitEv() {
  QCoreApplication::quit();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::exit(int retcode)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication4exitEi(int retcode) {
  QCoreApplication::exit(retcode);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::organizationNameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication23organizationNameChangedEv(
    QCoreApplication *self) {
  self->organizationNameChanged();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::organizationDomainChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication25organizationDomainChangedEv(
    QCoreApplication *self) {
  self->organizationDomainChanged();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::applicationNameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication22applicationNameChangedEv(
    QCoreApplication *self) {
  self->applicationNameChanged();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QCoreApplication::applicationVersionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCoreApplication25applicationVersionChangedEv(
    QCoreApplication *self) {
  self->applicationVersionChanged();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  bool QCoreApplication::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QCoreApplication5eventEP6QEvent(
    QCoreApplication *self,
    QEvent *a0) {
  return self->event(a0);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)


#if !defined(QT_NO_QOBJECT)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#endif  // !defined(QT_NO_QOBJECT)

//  a Python function taken by a CuteQCoreApplication, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCoreApplication(
    QCoreApplication *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCoreApplication *>(self)->take(key, call);
}

//  the method list moc wrote for QCoreApplication, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCoreApplication() {
  return &QCoreApplication::staticMetaObject;
}

#if !defined(QT_NO_QOBJECT)
//  bool QCoreApplication::notify(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QCoreApplication6notifyEP7QObjectP6QEvent(
    QCoreApplication *self,
    QObject *a0,
    QEvent *a1) {
  return self->QCoreApplication::notify(a0, a1);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  bool QCoreApplication::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QCoreApplication5eventEP6QEvent(
    QCoreApplication *self,
    QEvent *a0) {
  return static_cast<OwnQCoreApplication *>(self)->OwnQCoreApplication::event(
      a0);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  bool QCoreApplication::compressEvent(QEvent *a0, QObject *receiver,
//      QPostEventList *a2)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN16QCoreApplication13compressEventEP6QEventP7QObjectP14QPostEventList(
    QCoreApplication *self,
    QEvent *,
    QObject *receiver,
    QPostEventList *a2) {
  //  Asked by the function of Python 'compressEvent' asked, of the event it
  //  was asked about: 1 where Qt compressed and deleted it, 0 where not, and
  //  2 where this thread is not asked about this list, or the event is over.
  CuteOpenPosts *open = CuteOpenPosts::current;
  if (!open || open->list != a2 || open->over) return 2;
  a2->mutex.lock();
  const bool given = static_cast<OwnQCoreApplication *>(self)->OwnQCoreApplication::compressEvent(
      open->event,
      receiver,
      a2);
  a2->mutex.unlock();
  open->over = given;
  return given ? 1 : 0;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(permissions) || defined(Q_QDOC)
//  QCoreApplication::requestPermission<Functor>(const QPermission
//  &permission, const QObject *context, Functor &&functor), written by hand
//  on 2026-12-06, for QCoreApplication.requestPermission: Qt's template
//  with a functor of C++ around two functions of C that Python hands over.
//  Once the request is answered Qt calls the functor with the permission,
//  in the thread of the context: 'call' gets 'key' and the address of that
//  QPermission, which is Qt's own and good for the call alone. 'context'
//  may be no object, as in Qt's form without one. Qt keeps the functor in
//  a slot object until then, and Python its function as long: 'drop' is
//  called with 'key' when the last copy of the functor goes, answered or
//  not. The shared pointer counts the copies, as C++ copies and moves a
//  functor on its way in.
extern "C" Q_DECL_EXPORT
void ritual_cute_request_permission(
    QCoreApplication *self,
    const QPermission *permission,
    const QObject *context,
    void (*call)(void *, const QPermission *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  self->requestPermission(
      *permission, context,
      [call, held](const QPermission &given) { call(held.get(), &given); });
}
#endif  // QT_CONFIG(permissions) || defined(Q_QDOC)

//  Added by hand on 2026-12-14 (the ledger's P6), for
//  'CuteMixin._finishDeletes': Qt's 'void
//  QCoreApplication::sendPostedEvents(QObject *receiver, int event_type)',
//  which gives nothing, with how many events of that type it handed out,
//  counted by a filter the application has for the time of the call. So
//  Python can go on having Qt run the removals 'deleteLater' posted until
//  Qt has none left: those Qt posts itself as it removes an object are
//  among them, as that of the render aspect of a Qt3DWindow, which Qt
//  would otherwise run as the program ends, after what the aspect needs
//  is gone.
namespace {
class CutePostedCounter : public QObject {
public:
  explicit CutePostedCounter(int type) : m_type(type) {}
  bool eventFilter(QObject *, QEvent *event) override {
    if (event->type() == m_type)
      ++m_seen;
    return false;
  }
  int m_type;
  int m_seen = 0;
};
}  // namespace

extern "C" Q_DECL_EXPORT
int ritual_cute_send_posted_events(QObject *receiver, int event_type) {
  QCoreApplication *application = QCoreApplication::instance();
  if (!application)
    return 0;
  CutePostedCounter counter(event_type);
  application->installEventFilter(&counter);
  QCoreApplication::sendPostedEvents(receiver, event_type);
  application->removeEventFilter(&counter);
  return counter.m_seen;
}

//  Which application there is: 0 for none, 1 for a QCoreApplication, 2 for a
//  QGuiApplication, 3 for a QApplication. QtCore knows neither of the last
//  two, so their names are asked for.
extern "C" Q_DECL_EXPORT
int ritual_cute_application_there() {
  const QCoreApplication *app = QCoreApplication::instance();
  if (!app) return 0;
  if (app->inherits("QApplication")) return 3;
  return app->inherits("QGuiApplication") ? 2 : 1;
}
