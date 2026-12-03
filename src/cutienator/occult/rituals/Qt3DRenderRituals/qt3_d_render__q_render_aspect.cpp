//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qrenderaspect.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qrenderaspect.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <vector>
#include <Qt3DCore/Qt3DCore>

//  A Qt3DRender::QRenderAspect that Python can take functions over in. Every Qt3DRender::QRenderAspect
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QVariant * (*CuteQt3DRender_QRenderAspectCall0)(const void *, const QList<QString> *, int *);
typedef void (*CuteQt3DRender_QRenderAspectCall1)(const void *, int *);
typedef void (*CuteQt3DRender_QRenderAspectCall2)(const void *, int *);
typedef void (*CuteQt3DRender_QRenderAspectCall3)(const void *, int *);
typedef const QList<QString> * (*CuteQt3DRender_QRenderAspectCall4)(const void *, int *);
typedef void (*CuteQt3DRender_QRenderAspectCall5)(const void *, int *);
typedef void (*CuteQt3DRender_QRenderAspectCall6)(const void *, int *);
typedef void (*CuteQt3DRender_QRenderAspectCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QRenderAspectCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QRenderAspectCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderAspectCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderAspectCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderAspectCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderAspectCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderAspectCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QRenderAspect : public Qt3DRender::QRenderAspect {
public:
  using Qt3DRender::QRenderAspect::QRenderAspect;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect14executeCommandERK5QListI7QStringE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect12onRegisteredEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect14onUnregisteredEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore15QAbstractAspect15onEngineStartupEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8Qt3DCore15QAbstractAspect12dependenciesEv")) {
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

  //  QVariant Qt3DRender::QRenderAspect::executeCommand(const QStringList
  //      &args)
  QVariant executeCommand(const QStringList &args) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderAspectCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall0>(taken[0]);
      const QVariant * cuteGiven = cuteCall(this, &args, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DRender::QRenderAspect::executeCommand(args);
  }

  //  void Qt3DRender::QRenderAspect::onRegistered()
  void onRegistered() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderAspectCall1 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DRender::QRenderAspect::onRegistered();
  }

  //  void Qt3DRender::QRenderAspect::onUnregistered()
  void onUnregistered() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderAspectCall2 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DRender::QRenderAspect::onUnregistered();
  }

  //  void Qt3DRender::QRenderAspect::onEngineStartup()
  void onEngineStartup() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderAspectCall3 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DRender::QRenderAspect::onEngineStartup();
  }

  //  QStringList Qt3DRender::QRenderAspect::dependencies() const
  QStringList dependencies() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderAspectCall4 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall4>(taken[4]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Qt3DRender::QRenderAspect::dependencies();
  }

  //  void Qt3DCore::QAbstractAspect::onEngineShutdown()
  void onEngineShutdown() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderAspectCall5 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAbstractAspect::onEngineShutdown();
  }

  //  void Qt3DCore::QAbstractAspect::jobsDone()
  void jobsDone() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderAspectCall6 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QAbstractAspect::jobsDone();
  }

  //  void Qt3DCore::QAbstractAspect::frameDone()
  void frameDone() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderAspectCall7 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall7>(taken[7]);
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
      CuteQt3DRender_QRenderAspectCall8 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall8>(taken[8]);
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
      CuteQt3DRender_QRenderAspectCall9 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall9>(taken[9]);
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
      CuteQt3DRender_QRenderAspectCall10 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall10>(taken[10]);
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
      CuteQt3DRender_QRenderAspectCall11 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall11>(taken[11]);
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
      CuteQt3DRender_QRenderAspectCall12 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall12>(taken[12]);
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
      CuteQt3DRender_QRenderAspectCall13 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall13>(taken[13]);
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
      CuteQt3DRender_QRenderAspectCall14 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderAspectCall14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QRenderAspect::metaObject();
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
    return Qt3DRender::QRenderAspect::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QRenderAspect::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender13QRenderAspect10metaObjectEv(
    const Qt3DRender::QRenderAspect *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QRenderAspect::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender13QRenderAspect11qt_metacastEPKc(
    Qt3DRender::QRenderAspect *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QRenderAspect::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender13QRenderAspect11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QRenderAspect *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QRenderAspect::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender13QRenderAspect2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QRenderAspect::tr(s, c, n));
}

//  Qt3DRender::QRenderAspect::QRenderAspect(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect *ritual_ZN10Qt3DRender13QRenderAspectC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DRender_QRenderAspect(parent);
}

//  Qt3DRender::QRenderAspect::QRenderAspect(SubmissionType submissionType,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect *ritual_ZN10Qt3DRender13QRenderAspectC1ENS0_14SubmissionTypeEP7QObject(
    Qt3DRender::QRenderAspect::SubmissionType submissionType,
    QObject *parent) {
  return new CuteQt3DRender_QRenderAspect(submissionType, parent);
}

//  Qt3DRender::QRenderAspect::~QRenderAspect()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QRenderAspectD1Ev(
    Qt3DRender::QRenderAspect *self) {
  delete self;
}

//  Qt3DRender::QRenderAspect::QRenderAspect(QRenderAspectPrivate &dd,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect *ritual_ZN10Qt3DRender13QRenderAspectC1ERNS_20QRenderAspectPrivateEP7QObject(
    Qt3DRender::QRenderAspectPrivate *dd,
    QObject *parent) {
  return new CuteQt3DRender_QRenderAspect(*dd, parent);
}

//  QRenderAspectPrivate *Qt3DRender::QRenderAspect::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspectPrivate *ritual_ZN10Qt3DRender13QRenderAspect6d_funcEv(
    Qt3DRender::QRenderAspect *self) {
  return self->d_func();
}

//  const QRenderAspectPrivate *Qt3DRender::QRenderAspect::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderAspectPrivate *ritual_ZNK10Qt3DRender13QRenderAspect6d_funcEv(
    const Qt3DRender::QRenderAspect *self) {
  return self->d_func();
}

//  std::vector<Qt3DCore::QAspectJobPtr>
//      Qt3DRender::QRenderAspect::jobsToExecute(qint64 time)
extern "C" Q_DECL_EXPORT
std::vector<Qt3DCore::QAspectJobPtr> *ritual_ZN10Qt3DRender13QRenderAspect13jobsToExecuteEx(
    Qt3DRender::QRenderAspect *self,
    qint64 time) {
  return new std::vector<Qt3DCore::QAspectJobPtr>(self->jobsToExecute(time));
}

//  QVariant Qt3DRender::QRenderAspect::executeCommand(const QStringList
//      &args)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN10Qt3DRender13QRenderAspect14executeCommandERK5QListI7QStringE(
    Qt3DRender::QRenderAspect *self,
    const QList<QString> *args) {
  return new QVariant(self->executeCommand(*args));
}

//  void Qt3DRender::QRenderAspect::onRegistered()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QRenderAspect12onRegisteredEv(
    Qt3DRender::QRenderAspect *self) {
  self->onRegistered();
}

//  void Qt3DRender::QRenderAspect::onUnregistered()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QRenderAspect14onUnregisteredEv(
    Qt3DRender::QRenderAspect *self) {
  self->onUnregistered();
}

//  void Qt3DRender::QRenderAspect::onEngineStartup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QRenderAspect15onEngineStartupEv(
    Qt3DRender::QRenderAspect *self) {
  self->onEngineStartup();
}

//  QStringList Qt3DRender::QRenderAspect::dependencies() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10Qt3DRender13QRenderAspect12dependenciesEv(
    const Qt3DRender::QRenderAspect *self) {
  return new QList<QString>(self->dependencies());
}

//  a Python function taken by a CuteQt3DRender_QRenderAspect, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QRenderAspect(
    Qt3DRender::QRenderAspect *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QRenderAspect *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QRenderAspect, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QRenderAspect() {
  return &Qt3DRender::QRenderAspect::staticMetaObject;
}

//  void Qt3DRender::QRenderAspect::onRegistered()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender13QRenderAspect12onRegisteredEv(
    Qt3DRender::QRenderAspect *self) {
  self->Qt3DRender::QRenderAspect::onRegistered();
}

//  void Qt3DRender::QRenderAspect::onUnregistered()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender13QRenderAspect14onUnregisteredEv(
    Qt3DRender::QRenderAspect *self) {
  self->Qt3DRender::QRenderAspect::onUnregistered();
}

//  void Qt3DRender::QRenderAspect::onEngineStartup()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender13QRenderAspect15onEngineStartupEv(
    Qt3DRender::QRenderAspect *self) {
  self->Qt3DRender::QRenderAspect::onEngineStartup();
}

//  a std::vector<Qt3DCore::QAspectJobPtr> a ritual of
//      Qt3DRender::QRenderAspect gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderAspect__std_vector_Qt3DCore_QAspectJobPtr(
    std::vector<Qt3DCore::QAspectJobPtr> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QVariant Qt3DRender::QRenderAspect::executeCommand(const QStringList
//      &args)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN10Qt3DRender13QRenderAspect14executeCommandERK5QListI7QStringE(
    Qt3DRender::QRenderAspect *self,
    const QList<QString> *args) {
  return new QVariant(
      self->Qt3DRender::QRenderAspect::executeCommand(
          *args));
}

//  QStringList Qt3DRender::QRenderAspect::dependencies() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK10Qt3DRender13QRenderAspect12dependenciesEv(
    const Qt3DRender::QRenderAspect *self) {
  return new QList<QString>(self->Qt3DRender::QRenderAspect::dependencies());
}
