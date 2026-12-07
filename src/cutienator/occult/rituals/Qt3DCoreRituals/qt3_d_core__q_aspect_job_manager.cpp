//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qaspectjobmanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qaspectjobmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DCore::QAspectJobManager that Python can take functions over in. Every Qt3DCore::QAspectJobManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QAspectJobManagerCall0)(const void *, int *);
typedef void (*CuteQt3DCore_QAspectJobManagerCall1)(const void *, const std::vector<Qt3DCore::QAspectJobPtr> *, int *);
typedef int (*CuteQt3DCore_QAspectJobManagerCall2)(const void *, int *);
typedef void (*CuteQt3DCore_QAspectJobManagerCall3)(const void *, void *, void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QAspectJobManagerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QAspectJobManagerCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectJobManagerCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectJobManagerCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectJobManagerCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectJobManagerCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAspectJobManagerCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DCore_QAspectJobManager : public Qt3DCore::QAspectJobManager {
public:
  using Qt3DCore::QAspectJobManager::QAspectJobManager;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore25QAbstractAspectJobManager10initializeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore25QAbstractAspectJobManager11enqueueJobsERKSt6vectorI14QSharedPointerINS_10QAspectJobEESaIS4_EE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore25QAbstractAspectJobManager14waitForAllJobsEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore25QAbstractAspectJobManager24waitForPerThreadFunctionEPFvPvES1_")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void Qt3DCore::QAspectJobManager::initialize()
  void initialize() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall0 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAspectJobManager::initialize();
  }

  //  void Qt3DCore::QAspectJobManager::enqueueJobs(const
  //      std::vector<QAspectJobPtr> &jobQueue)
  void enqueueJobs(
      const std::vector<Qt3DCore::QAspectJobPtr> &jobQueue) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall1 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall1>(taken[1]);
      cuteCall(this, &jobQueue, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAspectJobManager::enqueueJobs(jobQueue);
  }

  //  int Qt3DCore::QAspectJobManager::waitForAllJobs()
  int waitForAllJobs() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall2 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Qt3DCore::QAspectJobManager::waitForAllJobs();
  }

  //  void
  //      Qt3DCore::QAspectJobManager::waitForPerThreadFunction(JobFunction
  //      func, void *arg)
  void waitForPerThreadFunction(
      Qt3DCore::QAbstractAspectJobManager::JobFunction func,
      void *arg) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall3 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall3>(taken[3]);
      cuteCall(this, reinterpret_cast<void *>(func), arg, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAspectJobManager::waitForPerThreadFunction(func, arg);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall4 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall5 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall6 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall7 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall8 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall9 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall9>(taken[9]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAspectJobManagerCall10 cuteCall = reinterpret_cast<CuteQt3DCore_QAspectJobManagerCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DCore::QAspectJobManager::metaObject();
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
    return Qt3DCore::QAspectJobManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DCore::QAspectJobManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Qt3DCore17QAspectJobManager10metaObjectEv(
    const Qt3DCore::QAspectJobManager *self) {
  return self->metaObject();
}

//  void *Qt3DCore::QAspectJobManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore17QAspectJobManager11qt_metacastEPKc(
    Qt3DCore::QAspectJobManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DCore::QAspectJobManager::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore17QAspectJobManager11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DCore::QAspectJobManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DCore::QAspectJobManager::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore17QAspectJobManager2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DCore::QAspectJobManager::tr(s, c, n));
}

//  Qt3DCore::QAspectJobManager::QAspectJobManager(QAspectManager *parent)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectJobManager *ritual_ZN8Qt3DCore17QAspectJobManagerC1EPNS_14QAspectManagerE(
    Qt3DCore::QAspectManager *parent) {
  return new CuteQt3DCore_QAspectJobManager(parent);
}

//  Qt3DCore::QAspectJobManager::~QAspectJobManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QAspectJobManagerD1Ev(
    Qt3DCore::QAspectJobManager *self) {
  delete self;
}

//  void Qt3DCore::QAspectJobManager::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QAspectJobManager10initializeEv(
    Qt3DCore::QAspectJobManager *self) {
  self->initialize();
}

//  void Qt3DCore::QAspectJobManager::enqueueJobs(const
//      std::vector<QAspectJobPtr> &jobQueue)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QAspectJobManager11enqueueJobsERKSt6vectorI14QSharedPointerINS_10QAspectJobEESaIS4_EE(
    Qt3DCore::QAspectJobManager *self,
    const std::vector<Qt3DCore::QAspectJobPtr> *jobQueue) {
  self->enqueueJobs(*jobQueue);
}

//  int Qt3DCore::QAspectJobManager::waitForAllJobs()
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore17QAspectJobManager14waitForAllJobsEv(
    Qt3DCore::QAspectJobManager *self) {
  return self->waitForAllJobs();
}

//  void Qt3DCore::QAspectJobManager::waitForPerThreadFunction(JobFunction
//      func, void *arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QAspectJobManager24waitForPerThreadFunctionEPFvPvES1_(
    Qt3DCore::QAspectJobManager *self,
    void *func,
    void *arg) {
  self->waitForPerThreadFunction(
      reinterpret_cast<Qt3DCore::QAbstractAspectJobManager::JobFunction>(func),
      arg);
}

//  int Qt3DCore::QAspectJobManager::idealThreadCount()
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore17QAspectJobManager16idealThreadCountEv() {
  return Qt3DCore::QAspectJobManager::idealThreadCount();
}

//  a Python function taken by a CuteQt3DCore_QAspectJobManager, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QAspectJobManager(
    Qt3DCore::QAspectJobManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QAspectJobManager *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DCore::QAspectJobManager, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_QAspectJobManager() {
  return &Qt3DCore::QAspectJobManager::staticMetaObject;
}

//  void Qt3DCore::QAspectJobManager::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore17QAspectJobManager10initializeEv(
    Qt3DCore::QAspectJobManager *self) {
  self->Qt3DCore::QAspectJobManager::initialize();
}

//  int Qt3DCore::QAspectJobManager::waitForAllJobs()
extern "C" Q_DECL_EXPORT
int ritual_own_ZN8Qt3DCore17QAspectJobManager14waitForAllJobsEv(
    Qt3DCore::QAspectJobManager *self) {
  return self->Qt3DCore::QAspectJobManager::waitForAllJobs();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QThreadPooler *
//      Qt3DCore::QAspectJobManager::m_threadPooler
extern "C" Q_DECL_EXPORT
Qt3DCore::QThreadPooler *ritual_get_8Qt3DCore17QAspectJobManager14m_threadPooler(
    Qt3DCore::QAspectJobManager *self) {
  return self->m_threadPooler;
}

//  writes the data member QThreadPooler *
//      Qt3DCore::QAspectJobManager::m_threadPooler
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAspectJobManager14m_threadPooler(
    Qt3DCore::QAspectJobManager *self,
    Qt3DCore::QThreadPooler *value) {
  self->m_threadPooler = value;
}

//  reads the data member QAspectManager *
//      Qt3DCore::QAspectJobManager::m_aspectManager
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectManager *ritual_get_8Qt3DCore17QAspectJobManager15m_aspectManager(
    Qt3DCore::QAspectJobManager *self) {
  return self->m_aspectManager;
}

//  writes the data member QAspectManager *
//      Qt3DCore::QAspectJobManager::m_aspectManager
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAspectJobManager15m_aspectManager(
    Qt3DCore::QAspectJobManager *self,
    Qt3DCore::QAspectManager *value) {
  self->m_aspectManager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DCore::QAspectJobManager::enqueueJobs(const
//      std::vector<QAspectJobPtr> &jobQueue)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore17QAspectJobManager11enqueueJobsERKSt6vectorI14QSharedPointerINS_10QAspectJobEESaIS4_EE(
    Qt3DCore::QAspectJobManager *self,
    const std::vector<Qt3DCore::QAspectJobPtr> *jobQueue) {
  self->Qt3DCore::QAspectJobManager::enqueueJobs(*jobQueue);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DCore::QAspectJobManager::waitForPerThreadFunction(JobFunction
//      func, void *arg)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore17QAspectJobManager24waitForPerThreadFunctionEPFvPvES1_(
    Qt3DCore::QAspectJobManager *self,
    void *func,
    void *arg) {
  self->Qt3DCore::QAspectJobManager::waitForPerThreadFunction(
      reinterpret_cast<Qt3DCore::QAbstractAspectJobManager::JobFunction>(func),
      arg);
}
