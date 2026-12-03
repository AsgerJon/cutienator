//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/qinputaspect.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DInput/qinputaspect.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <vector>
#include <Qt3DCore/Qt3DCore>

//  A Qt3DInput::QInputAspect that Python can take functions over in. Every Qt3DInput::QInputAspect
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_QInputAspectCall0)(const void *, int *);
typedef void (*CuteQt3DInput_QInputAspectCall1)(const void *, int *);
typedef void (*CuteQt3DInput_QInputAspectCall2)(const void *, int *);
typedef void (*CuteQt3DInput_QInputAspectCall3)(const void *, int *);
typedef const QList<QString> * (*CuteQt3DInput_QInputAspectCall4)(const void *, int *);
typedef const QVariant * (*CuteQt3DInput_QInputAspectCall5)(const void *, const QList<QString> *, int *);
typedef void (*CuteQt3DInput_QInputAspectCall6)(const void *, int *);
typedef void (*CuteQt3DInput_QInputAspectCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DInput_QInputAspectCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DInput_QInputAspectCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QInputAspectCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QInputAspectCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QInputAspectCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QInputAspectCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DInput_QInputAspectCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DInput_QInputAspect : public Qt3DInput::QInputAspect {
public:
  using Qt3DInput::QInputAspect::QInputAspect;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect12onRegisteredEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect14onUnregisteredEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect15onEngineStartupEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect8jobsDoneEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8Qt3DCore15QAbstractAspect12dependenciesEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect14executeCommandERK5QListI7QStringE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect16onEngineShutdownEv")) {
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

  //  void Qt3DInput::QInputAspect::onRegistered()
  void onRegistered() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DInput_QInputAspectCall0 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DInput::QInputAspect::onRegistered();
  }

  //  void Qt3DInput::QInputAspect::onUnregistered()
  void onUnregistered() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DInput_QInputAspectCall1 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DInput::QInputAspect::onUnregistered();
  }

  //  void Qt3DInput::QInputAspect::onEngineStartup()
  void onEngineStartup() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DInput_QInputAspectCall2 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DInput::QInputAspect::onEngineStartup();
  }

  //  void Qt3DInput::QInputAspect::jobsDone()
  void jobsDone() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DInput_QInputAspectCall3 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DInput::QInputAspect::jobsDone();
  }

  //  QStringList Qt3DCore::QAbstractAspect::dependencies() const
  QStringList dependencies() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DInput_QInputAspectCall4 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall4>(taken[4]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DCore::QAbstractAspect::dependencies();
  }

  //  QVariant Qt3DCore::QAbstractAspect::executeCommand(const QStringList
  //      &args)
  QVariant executeCommand(const QStringList &args) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DInput_QInputAspectCall5 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall5>(taken[5]);
      const QVariant * cuteGiven = cuteCall(this, &args, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DCore::QAbstractAspect::executeCommand(args);
  }

  //  void Qt3DCore::QAbstractAspect::onEngineShutdown()
  void onEngineShutdown() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DInput_QInputAspectCall6 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAbstractAspect::onEngineShutdown();
  }

  //  void Qt3DCore::QAbstractAspect::frameDone()
  void frameDone() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DInput_QInputAspectCall7 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall7>(taken[7]);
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
      CuteQt3DInput_QInputAspectCall8 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall8>(taken[8]);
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
      CuteQt3DInput_QInputAspectCall9 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall9>(taken[9]);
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
      CuteQt3DInput_QInputAspectCall10 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall10>(taken[10]);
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
      CuteQt3DInput_QInputAspectCall11 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall11>(taken[11]);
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
      CuteQt3DInput_QInputAspectCall12 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall12>(taken[12]);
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
      CuteQt3DInput_QInputAspectCall13 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall13>(taken[13]);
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
      CuteQt3DInput_QInputAspectCall14 cuteCall = reinterpret_cast<CuteQt3DInput_QInputAspectCall14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DInput::QInputAspect::metaObject();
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
    return Qt3DInput::QInputAspect::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DInput::QInputAspect::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9Qt3DInput12QInputAspect10metaObjectEv(
    const Qt3DInput::QInputAspect *self) {
  return self->metaObject();
}

//  void *Qt3DInput::QInputAspect::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9Qt3DInput12QInputAspect11qt_metacastEPKc(
    Qt3DInput::QInputAspect *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DInput::QInputAspect::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9Qt3DInput12QInputAspect11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DInput::QInputAspect *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DInput::QInputAspect::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9Qt3DInput12QInputAspect2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DInput::QInputAspect::tr(s, c, n));
}

//  Qt3DInput::QInputAspect::QInputAspect(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputAspect *ritual_ZN9Qt3DInput12QInputAspectC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DInput_QInputAspect(parent);
}

//  Qt3DInput::QInputAspect::~QInputAspect()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput12QInputAspectD1Ev(Qt3DInput::QInputAspect *self) {
  delete self;
}

//  QAbstractPhysicalDevice
//      *Qt3DInput::QInputAspect::createPhysicalDevice(const QString &name)
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDevice *ritual_ZN9Qt3DInput12QInputAspect20createPhysicalDeviceERK7QString(
    Qt3DInput::QInputAspect *self,
    const QString *name) {
  return self->createPhysicalDevice(*name);
}

//  QStringList Qt3DInput::QInputAspect::availablePhysicalDevices() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK9Qt3DInput12QInputAspect24availablePhysicalDevicesEv(
    const Qt3DInput::QInputAspect *self) {
  return new QList<QString>(self->availablePhysicalDevices());
}

//  std::vector<Qt3DCore::QAspectJobPtr>
//      Qt3DInput::QInputAspect::jobsToExecute(qint64 time)
extern "C" Q_DECL_EXPORT
std::vector<Qt3DCore::QAspectJobPtr> *ritual_ZN9Qt3DInput12QInputAspect13jobsToExecuteEx(
    Qt3DInput::QInputAspect *self,
    qint64 time) {
  return new std::vector<Qt3DCore::QAspectJobPtr>(self->jobsToExecute(time));
}

//  void Qt3DInput::QInputAspect::onRegistered()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput12QInputAspect12onRegisteredEv(
    Qt3DInput::QInputAspect *self) {
  self->onRegistered();
}

//  void Qt3DInput::QInputAspect::onUnregistered()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput12QInputAspect14onUnregisteredEv(
    Qt3DInput::QInputAspect *self) {
  self->onUnregistered();
}

//  void Qt3DInput::QInputAspect::onEngineStartup()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput12QInputAspect15onEngineStartupEv(
    Qt3DInput::QInputAspect *self) {
  self->onEngineStartup();
}

//  void Qt3DInput::QInputAspect::jobsDone()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput12QInputAspect8jobsDoneEv(
    Qt3DInput::QInputAspect *self) {
  self->jobsDone();
}

//  QInputAspectPrivate *Qt3DInput::QInputAspect::d_func()
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputAspectPrivate *ritual_ZN9Qt3DInput12QInputAspect6d_funcEv(
    Qt3DInput::QInputAspect *self) {
  return self->d_func();
}

//  const QInputAspectPrivate *Qt3DInput::QInputAspect::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DInput::QInputAspectPrivate *ritual_ZNK9Qt3DInput12QInputAspect6d_funcEv(
    const Qt3DInput::QInputAspect *self) {
  return self->d_func();
}

//  Qt3DInput::QInputAspect::QInputAspect(QInputAspectPrivate &dd, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputAspect *ritual_ZN9Qt3DInput12QInputAspectC1ERNS_19QInputAspectPrivateEP7QObject(
    Qt3DInput::QInputAspectPrivate *dd,
    QObject *parent) {
  return new CuteQt3DInput_QInputAspect(*dd, parent);
}

//  a Python function taken by a CuteQt3DInput_QInputAspect, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QInputAspect(
    Qt3DInput::QInputAspect *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QInputAspect *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DInput::QInputAspect, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DInput_QInputAspect() {
  return &Qt3DInput::QInputAspect::staticMetaObject;
}

//  void Qt3DInput::QInputAspect::onRegistered()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9Qt3DInput12QInputAspect12onRegisteredEv(
    Qt3DInput::QInputAspect *self) {
  self->Qt3DInput::QInputAspect::onRegistered();
}

//  void Qt3DInput::QInputAspect::onUnregistered()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9Qt3DInput12QInputAspect14onUnregisteredEv(
    Qt3DInput::QInputAspect *self) {
  self->Qt3DInput::QInputAspect::onUnregistered();
}

//  void Qt3DInput::QInputAspect::onEngineStartup()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9Qt3DInput12QInputAspect15onEngineStartupEv(
    Qt3DInput::QInputAspect *self) {
  self->Qt3DInput::QInputAspect::onEngineStartup();
}

//  void Qt3DInput::QInputAspect::jobsDone()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9Qt3DInput12QInputAspect8jobsDoneEv(
    Qt3DInput::QInputAspect *self) {
  self->Qt3DInput::QInputAspect::jobsDone();
}

//  a std::vector<Qt3DCore::QAspectJobPtr> a ritual of
//      Qt3DInput::QInputAspect gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DInput_QInputAspect__std_vector_Qt3DCore_QAspectJobPtr(
    std::vector<Qt3DCore::QAspectJobPtr> *self) {
  delete self;
}
