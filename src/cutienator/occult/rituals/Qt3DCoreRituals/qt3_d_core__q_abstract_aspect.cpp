//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/qabstractaspect.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  added by hand, instances of templates of the class: 6. Kept as it is when
//  the generator runs again. Edited by hand on 2026-12-06:
//  ritual_cute_share_backend_node_mapper and
//  ritual_cute_drop_backend_node_mapper, for
//  QAbstractAspect.registerBackendType. Edited by hand on 2026-12-06:
//  ritual_cute_aspect_job_vector_size and ritual_cute_aspect_job_vector_at,
//  for QAbstractAspect.jobsToExecute.
#include <Qt3DCore/qabstractaspect.h>
#include <QtCore/qstring.h>
#include <Qt3DCore/qnodeid.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <vector>
#include <Qt3DCore/Qt3DCore>
#include <Qt3DCore/qbackendnode.h>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/qentity.h>
#include <Qt3DCore/qcomponent.h>

//  A Qt3DCore::QAbstractAspect that Python can take functions over in. Every Qt3DCore::QAbstractAspect
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QString> * (*CuteQt3DCore_QAbstractAspectCall0)(const void *, int *);
typedef const QVariant * (*CuteQt3DCore_QAbstractAspectCall1)(const void *, const QList<QString> *, int *);
typedef void (*CuteQt3DCore_QAbstractAspectCall2)(const void *, int *);
typedef void (*CuteQt3DCore_QAbstractAspectCall3)(const void *, int *);
typedef void (*CuteQt3DCore_QAbstractAspectCall4)(const void *, int *);
typedef void (*CuteQt3DCore_QAbstractAspectCall5)(const void *, int *);
typedef void (*CuteQt3DCore_QAbstractAspectCall6)(const void *, int *);
typedef void (*CuteQt3DCore_QAbstractAspectCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QAbstractAspectCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QAbstractAspectCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAbstractAspectCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAbstractAspectCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAbstractAspectCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAbstractAspectCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QAbstractAspectCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DCore_QAbstractAspect : public Qt3DCore::QAbstractAspect {
public:
  using Qt3DCore::QAbstractAspect::QAbstractAspect;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8Qt3DCore15QAbstractAspect12dependenciesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect14executeCommandERK5QListI7QStringE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect12onRegisteredEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect14onUnregisteredEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect15onEngineStartupEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect16onEngineShutdownEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect8jobsDoneEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect9frameDoneEv")) {
      taken[7] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QStringList Qt3DCore::QAbstractAspect::dependencies() const
  QStringList dependencies() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall0 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall0>(taken[0]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DCore::QAbstractAspect::dependencies();
  }

  //  QVariant Qt3DCore::QAbstractAspect::executeCommand(const QStringList
  //      &args)
  QVariant executeCommand(const QStringList &args) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall1 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall1>(taken[1]);
      const QVariant * cuteGiven = cuteCall(this, &args, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DCore::QAbstractAspect::executeCommand(args);
  }

  //  void Qt3DCore::QAbstractAspect::onRegistered()
  void onRegistered() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall2 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAbstractAspect::onRegistered();
  }

  //  void Qt3DCore::QAbstractAspect::onUnregistered()
  void onUnregistered() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall3 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAbstractAspect::onUnregistered();
  }

  //  void Qt3DCore::QAbstractAspect::onEngineStartup()
  void onEngineStartup() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall4 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAbstractAspect::onEngineStartup();
  }

  //  void Qt3DCore::QAbstractAspect::onEngineShutdown()
  void onEngineShutdown() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall5 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAbstractAspect::onEngineShutdown();
  }

  //  void Qt3DCore::QAbstractAspect::jobsDone()
  void jobsDone() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall6 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAbstractAspect::jobsDone();
  }

  //  void Qt3DCore::QAbstractAspect::frameDone()
  void frameDone() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall7 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAbstractAspect::frameDone();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall8 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall9 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall10 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall11 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall12 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall13 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall13>(taken[13]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQt3DCore_QAbstractAspectCall14 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractAspectCall14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DCore::QAbstractAspect::metaObject();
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
    return Qt3DCore::QAbstractAspect::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DCore::QAbstractAspect::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Qt3DCore15QAbstractAspect10metaObjectEv(
    const Qt3DCore::QAbstractAspect *self) {
  return self->metaObject();
}

//  void *Qt3DCore::QAbstractAspect::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore15QAbstractAspect11qt_metacastEPKc(
    Qt3DCore::QAbstractAspect *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DCore::QAbstractAspect::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore15QAbstractAspect11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DCore::QAbstractAspect *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DCore::QAbstractAspect::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore15QAbstractAspect2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DCore::QAbstractAspect::tr(s, c, n));
}

//  Qt3DCore::QAbstractAspect::QAbstractAspect(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractAspect *ritual_ZN8Qt3DCore15QAbstractAspectC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DCore_QAbstractAspect(parent);
}

//  Qt3DCore::QAbstractAspect::~QAbstractAspect()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspectD1Ev(
    Qt3DCore::QAbstractAspect *self) {
  delete self;
}

//  void Qt3DCore::QAbstractAspect::scheduleSingleShotJob(const
//      Qt3DCore::QAspectJobPtr &job)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect21scheduleSingleShotJobERK14QSharedPointerINS_10QAspectJobEE(
    Qt3DCore::QAbstractAspect *self,
    const Qt3DCore::QAspectJobPtr *job) {
  self->scheduleSingleShotJob(*job);
}

//  QStringList Qt3DCore::QAbstractAspect::dependencies() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8Qt3DCore15QAbstractAspect12dependenciesEv(
    const Qt3DCore::QAbstractAspect *self) {
  return new QList<QString>(self->dependencies());
}

//  Qt3DCore::QAbstractAspect::QAbstractAspect(QAbstractAspectPrivate &dd,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractAspect *ritual_ZN8Qt3DCore15QAbstractAspectC1ERNS_22QAbstractAspectPrivateEP7QObject(
    Qt3DCore::QAbstractAspectPrivate *dd,
    QObject *parent) {
  return new CuteQt3DCore_QAbstractAspect(*dd, parent);
}

//  QNodeId Qt3DCore::QAbstractAspect::rootEntityId() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK8Qt3DCore15QAbstractAspect12rootEntityIdEv(
    const Qt3DCore::QAbstractAspect *self) {
  return new Qt3DCore::QNodeId(self->rootEntityId());
}

//  void Qt3DCore::QAbstractAspect::registerBackendType(const QMetaObject
//      &obj, const QBackendNodeMapperPtr &functor)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect19registerBackendTypeERK11QMetaObjectRK14QSharedPointerINS_18QBackendNodeMapperEE(
    Qt3DCore::QAbstractAspect *self,
    const QMetaObject *obj,
    const Qt3DCore::QBackendNodeMapperPtr *functor) {
  self->registerBackendType(*obj, *functor);
}

//  void Qt3DCore::QAbstractAspect::unregisterBackendType(const QMetaObject
//      &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect21unregisterBackendTypeERK11QMetaObject(
    Qt3DCore::QAbstractAspect *self,
    const QMetaObject *a0) {
  self->unregisterBackendType(*a0);
}

//  QVariant Qt3DCore::QAbstractAspect::executeCommand(const QStringList
//      &args)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8Qt3DCore15QAbstractAspect14executeCommandERK5QListI7QStringE(
    Qt3DCore::QAbstractAspect *self,
    const QList<QString> *args) {
  return new QVariant(self->executeCommand(*args));
}

//  std::vector<QAspectJobPtr>
//      Qt3DCore::QAbstractAspect::jobsToExecute(qint64 time)
extern "C" Q_DECL_EXPORT
std::vector<Qt3DCore::QAspectJobPtr> *ritual_ZN8Qt3DCore15QAbstractAspect13jobsToExecuteEx(
    Qt3DCore::QAbstractAspect *self,
    qint64 time) {
  return new std::vector<Qt3DCore::QAspectJobPtr>(self->jobsToExecute(time));
}

//  void Qt3DCore::QAbstractAspect::onRegistered()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect12onRegisteredEv(
    Qt3DCore::QAbstractAspect *self) {
  self->onRegistered();
}

//  void Qt3DCore::QAbstractAspect::onUnregistered()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect14onUnregisteredEv(
    Qt3DCore::QAbstractAspect *self) {
  self->onUnregistered();
}

//  void Qt3DCore::QAbstractAspect::onEngineStartup()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect15onEngineStartupEv(
    Qt3DCore::QAbstractAspect *self) {
  self->onEngineStartup();
}

//  void Qt3DCore::QAbstractAspect::onEngineShutdown()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect16onEngineShutdownEv(
    Qt3DCore::QAbstractAspect *self) {
  self->onEngineShutdown();
}

//  void Qt3DCore::QAbstractAspect::jobsDone()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect8jobsDoneEv(
    Qt3DCore::QAbstractAspect *self) {
  self->jobsDone();
}

//  void Qt3DCore::QAbstractAspect::frameDone()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect9frameDoneEv(
    Qt3DCore::QAbstractAspect *self) {
  self->frameDone();
}

//  QAbstractAspectPrivate *Qt3DCore::QAbstractAspect::d_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractAspectPrivate *ritual_ZN8Qt3DCore15QAbstractAspect6d_funcEv(
    Qt3DCore::QAbstractAspect *self) {
  return self->d_func();
}

//  const QAbstractAspectPrivate *Qt3DCore::QAbstractAspect::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QAbstractAspectPrivate *ritual_ZNK8Qt3DCore15QAbstractAspect6d_funcEv(
    const Qt3DCore::QAbstractAspect *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DCore_QAbstractAspect, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QAbstractAspect(
    Qt3DCore::QAbstractAspect *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QAbstractAspect *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DCore::QAbstractAspect, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_QAbstractAspect() {
  return &Qt3DCore::QAbstractAspect::staticMetaObject;
}

//  void Qt3DCore::QAbstractAspect::onRegistered()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore15QAbstractAspect12onRegisteredEv(
    Qt3DCore::QAbstractAspect *self) {
  self->Qt3DCore::QAbstractAspect::onRegistered();
}

//  void Qt3DCore::QAbstractAspect::onUnregistered()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore15QAbstractAspect14onUnregisteredEv(
    Qt3DCore::QAbstractAspect *self) {
  self->Qt3DCore::QAbstractAspect::onUnregistered();
}

//  void Qt3DCore::QAbstractAspect::onEngineStartup()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore15QAbstractAspect15onEngineStartupEv(
    Qt3DCore::QAbstractAspect *self) {
  self->Qt3DCore::QAbstractAspect::onEngineStartup();
}

//  void Qt3DCore::QAbstractAspect::onEngineShutdown()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore15QAbstractAspect16onEngineShutdownEv(
    Qt3DCore::QAbstractAspect *self) {
  self->Qt3DCore::QAbstractAspect::onEngineShutdown();
}

//  void Qt3DCore::QAbstractAspect::jobsDone()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore15QAbstractAspect8jobsDoneEv(
    Qt3DCore::QAbstractAspect *self) {
  self->Qt3DCore::QAbstractAspect::jobsDone();
}

//  void Qt3DCore::QAbstractAspect::frameDone()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore15QAbstractAspect9frameDoneEv(
    Qt3DCore::QAbstractAspect *self) {
  self->Qt3DCore::QAbstractAspect::frameDone();
}

//  a std::vector<Qt3DCore::QAspectJobPtr> a ritual of
//      Qt3DCore::QAbstractAspect gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QAbstractAspect__std_vector_Qt3DCore_QAspectJobPtr(
    std::vector<Qt3DCore::QAspectJobPtr> *self) {
  delete self;
}

//  void Qt3DCore::QAbstractAspect::registerBackendType<Qt3DCore::QNode>(
//      const QBackendNodeMapperPtr &functor)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect19registerBackendTypeINS_5QNodeEEEvRK14QSharedPointerINS_18QBackendNodeMapperEE(
    Qt3DCore::QAbstractAspect *self,
    const QSharedPointer<Qt3DCore::QBackendNodeMapper> *functor) {
  self->registerBackendType<Qt3DCore::QNode>(*functor);
}

//  void Qt3DCore::QAbstractAspect::unregisterBackendType<Qt3DCore::QNode>()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect21unregisterBackendTypeINS_5QNodeEEEvv(
    Qt3DCore::QAbstractAspect *self) {
  self->unregisterBackendType<Qt3DCore::QNode>();
}

//  void Qt3DCore::QAbstractAspect::registerBackendType<Qt3DCore::QEntity>(
//      const QBackendNodeMapperPtr &functor)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect19registerBackendTypeINS_7QEntityEEEvRK14QSharedPointerINS_18QBackendNodeMapperEE(
    Qt3DCore::QAbstractAspect *self,
    const QSharedPointer<Qt3DCore::QBackendNodeMapper> *functor) {
  self->registerBackendType<Qt3DCore::QEntity>(*functor);
}

//  void
//      Qt3DCore::QAbstractAspect::unregisterBackendType<Qt3DCore::QEntity>()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect21unregisterBackendTypeINS_7QEntityEEEvv(
    Qt3DCore::QAbstractAspect *self) {
  self->unregisterBackendType<Qt3DCore::QEntity>();
}

//  void
//      Qt3DCore::QAbstractAspect::registerBackendType<Qt3DCore::QComponent>(
//      const QBackendNodeMapperPtr &functor)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect19registerBackendTypeINS_10QComponentEEEvRK14QSharedPointerINS_18QBackendNodeMapperEE(
    Qt3DCore::QAbstractAspect *self,
    const QSharedPointer<Qt3DCore::QBackendNodeMapper> *functor) {
  self->registerBackendType<Qt3DCore::QComponent>(*functor);
}

//  void
//      Qt3DCore::QAbstractAspect::unregisterBackendType<Qt3DCore::QComponent>()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore15QAbstractAspect21unregisterBackendTypeINS_10QComponentEEEvv(
    Qt3DCore::QAbstractAspect *self) {
  self->unregisterBackendType<Qt3DCore::QComponent>();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<Qt3DCore::QAbstractAspect *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QAbstractAspect *> *ritual_list_make_Qt3DCore__QAbstractAspect_ptr() {
  return new QList<Qt3DCore::QAbstractAspect *>();
}

//  void QList<Qt3DCore::QAbstractAspect *>::append(const
//      Qt3DCore::QAbstractAspect * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DCore__QAbstractAspect_ptr(
    QList<Qt3DCore::QAbstractAspect *> *self,
    Qt3DCore::QAbstractAspect *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DCore::QAbstractAspect *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DCore__QAbstractAspect_ptr(
    const QList<Qt3DCore::QAbstractAspect *> *self) {
  return self->size();
}

//  const Qt3DCore::QAbstractAspect * &QList<Qt3DCore::QAbstractAspect
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractAspect *ritual_list_at_Qt3DCore__QAbstractAspect_ptr(
    const QList<Qt3DCore::QAbstractAspect *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DCore::QAbstractAspect *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DCore__QAbstractAspect_ptr(
    QList<Qt3DCore::QAbstractAspect *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QStringList Qt3DCore::QAbstractAspect::dependencies() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK8Qt3DCore15QAbstractAspect12dependenciesEv(
    const Qt3DCore::QAbstractAspect *self) {
  return new QList<QString>(self->Qt3DCore::QAbstractAspect::dependencies());
}

//  QVariant Qt3DCore::QAbstractAspect::executeCommand(const QStringList
//      &args)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN8Qt3DCore15QAbstractAspect14executeCommandERK5QListI7QStringE(
    Qt3DCore::QAbstractAspect *self,
    const QList<QString> *args) {
  return new QVariant(
      self->Qt3DCore::QAbstractAspect::executeCommand(
          *args));
}

//  Written by hand on 2026-12-06, for QAbstractAspect.registerBackendType:
//  a QBackendNodeMapperPtr, the QSharedPointer<QBackendNodeMapper> Qt's
//  registerBackendType takes, made of a mapper Python made, of a class of
//  the program. Its deleter removes nothing: it tells Python, by the
//  function of C 'letGo', that the last copy of this pointer is gone, so
//  Python lets go of the cute mapper it held for as long as Qt might call
//  it. The C++ mapper is not removed, as Python never removes a C++
//  QBackendNodeMapper: so two pointers made of one mapper, for two
//  aspects, never remove it twice. No mapper gives a pointer to none.
typedef void (*CuteBackendNodeMapperLetGo)(Qt3DCore::QBackendNodeMapper *);

extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNodeMapperPtr *ritual_cute_share_backend_node_mapper(
    Qt3DCore::QBackendNodeMapper *mapper,
    void *letGo) {
  if (mapper == nullptr)
    return new Qt3DCore::QBackendNodeMapperPtr();
  const CuteBackendNodeMapperLetGo call =
      reinterpret_cast<CuteBackendNodeMapperLetGo>(letGo);
  return new Qt3DCore::QBackendNodeMapperPtr(
      mapper, [call](Qt3DCore::QBackendNodeMapper *gone) { call(gone); });
}

//  Written by hand on 2026-12-06: removes the copy of a
//  QBackendNodeMapperPtr that ritual_cute_share_backend_node_mapper gave
//  Python, once Qt's registerBackendType has taken its own copy.
extern "C" Q_DECL_EXPORT
void ritual_cute_drop_backend_node_mapper(
    Qt3DCore::QBackendNodeMapperPtr *held) {
  delete held;
}

//  Written by hand on 2026-12-06, for QAbstractAspect.jobsToExecute: how
//  many QAspectJobPtr the std::vector the ritual of 'jobsToExecute' gave
//  holds.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_aspect_job_vector_size(
    const std::vector<Qt3DCore::QAspectJobPtr> *jobs) {
  return qsizetype(jobs->size());
}

//  Written by hand on 2026-12-06, for QAbstractAspect.jobsToExecute: a new
//  copy of one QAspectJobPtr of that std::vector, which Python holds, so
//  the job lives as long as Python holds it once the vector is removed.
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectJobPtr *ritual_cute_aspect_job_vector_at(
    const std::vector<Qt3DCore::QAspectJobPtr> *jobs,
    qsizetype index) {
  return new Qt3DCore::QAspectJobPtr(jobs->at(std::size_t(index)));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DCore::QAbstractAspect *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DCore__QAbstractAspect_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DCore::QAbstractAspect *>>());
}

//  the QMetaSequence of QList<Qt3DCore::QAbstractAspect *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DCore__QAbstractAspect_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DCore::QAbstractAspect *>>());
}
