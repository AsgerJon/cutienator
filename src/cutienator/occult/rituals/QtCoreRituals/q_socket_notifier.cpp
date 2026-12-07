//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsocketnotifier.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qsocketnotifier.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QSocketNotifier may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSocketNotifier : QSocketNotifier {
  using QSocketNotifier::event;
};

//  A QSocketNotifier that Python can take functions over in. Every QSocketNotifier
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSocketNotifierCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSocketNotifierCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSocketNotifierCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSocketNotifierCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSocketNotifierCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSocketNotifierCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSocketNotifierCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSocketNotifier : public QSocketNotifier {
public:
  using QSocketNotifier::QSocketNotifier;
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
  //  bool QSocketNotifier::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSocketNotifierCall0 call = reinterpret_cast<CuteQSocketNotifierCall0>(taken[0]);
      bool given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QSocketNotifier::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSocketNotifierCall1 call = reinterpret_cast<CuteQSocketNotifierCall1>(taken[1]);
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
      CuteQSocketNotifierCall2 call = reinterpret_cast<CuteQSocketNotifierCall2>(taken[2]);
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
      CuteQSocketNotifierCall3 call = reinterpret_cast<CuteQSocketNotifierCall3>(taken[3]);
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
      CuteQSocketNotifierCall4 call = reinterpret_cast<CuteQSocketNotifierCall4>(taken[4]);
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
      CuteQSocketNotifierCall5 call = reinterpret_cast<CuteQSocketNotifierCall5>(taken[5]);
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
      CuteQSocketNotifierCall6 call = reinterpret_cast<CuteQSocketNotifierCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QSocketNotifier::metaObject();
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
    return QSocketNotifier::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSocketNotifier::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QSocketNotifier10metaObjectEv(
    const QSocketNotifier *self) {
  return self->metaObject();
}

//  void *QSocketNotifier::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QSocketNotifier11qt_metacastEPKc(
    QSocketNotifier *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSocketNotifier::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QSocketNotifier11qt_metacallEN11QMetaObject4CallEiPPv(
    QSocketNotifier *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSocketNotifier::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QSocketNotifier2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSocketNotifier::tr(s, c, n));
}

//  QSocketNotifierPrivate *QSocketNotifier::d_func()
extern "C" Q_DECL_EXPORT
QSocketNotifierPrivate *ritual_ZN15QSocketNotifier6d_funcEv(
    QSocketNotifier *self) {
  return self->d_func();
}

//  const QSocketNotifierPrivate *QSocketNotifier::d_func() const
extern "C" Q_DECL_EXPORT
const QSocketNotifierPrivate *ritual_ZNK15QSocketNotifier6d_funcEv(
    const QSocketNotifier *self) {
  return self->d_func();
}

//  QSocketNotifier::QSocketNotifier(Type a0, QObject *parent)
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_ZN15QSocketNotifierC1ENS_4TypeEP7QObject(
    QSocketNotifier::Type a0,
    QObject *parent) {
  return new CuteQSocketNotifier(a0, parent);
}

//  QSocketNotifier::QSocketNotifier(qintptr socket, Type a1, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_ZN15QSocketNotifierC1ExNS_4TypeEP7QObject(
    qintptr socket,
    QSocketNotifier::Type a1,
    QObject *parent) {
  return new CuteQSocketNotifier(socket, a1, parent);
}

//  QSocketNotifier::~QSocketNotifier()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSocketNotifierD1Ev(QSocketNotifier *self) {
  delete self;
}

//  void QSocketNotifier::setSocket(qintptr socket)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSocketNotifier9setSocketEx(
    QSocketNotifier *self,
    qintptr socket) {
  self->setSocket(socket);
}

//  qintptr QSocketNotifier::socket() const
extern "C" Q_DECL_EXPORT
qintptr ritual_ZNK15QSocketNotifier6socketEv(const QSocketNotifier *self) {
  return self->socket();
}

//  Type QSocketNotifier::type() const
extern "C" Q_DECL_EXPORT
QSocketNotifier::Type ritual_ZNK15QSocketNotifier4typeEv(
    const QSocketNotifier *self) {
  return self->type();
}

//  bool QSocketNotifier::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSocketNotifier7isValidEv(const QSocketNotifier *self) {
  return self->isValid();
}

//  bool QSocketNotifier::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSocketNotifier9isEnabledEv(const QSocketNotifier *self) {
  return self->isEnabled();
}

//  void QSocketNotifier::setEnabled(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSocketNotifier10setEnabledEb(
    QSocketNotifier *self,
    bool a0) {
  self->setEnabled(a0);
}

#if !(defined(Q_MOC_RUN))
//  void QSocketNotifier::activated(QSocketDescriptor socket,
//      QSocketNotifier::Type activationEvent, QPrivateSignal a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSocketNotifier9activatedE17QSocketDescriptorNS_4TypeENS_14QPrivateSignalE(
    QSocketNotifier *self,
    const QSocketDescriptor *socket,
    QSocketNotifier::Type activationEvent) {
  self->activated(
      *socket,
      activationEvent,
      QSocketNotifier::QPrivateSignal());
}
#endif  // !(defined(Q_MOC_RUN))

//  bool QSocketNotifier::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QSocketNotifier5eventEP6QEvent(
    QSocketNotifier *self,
    QEvent *a0) {
  return self->event(a0);
}

//  a Python function taken by a CuteQSocketNotifier, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSocketNotifier(
    QSocketNotifier *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSocketNotifier *>(self)->take(key, call);
}

//  the method list moc wrote for QSocketNotifier, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSocketNotifier() {
  return &QSocketNotifier::staticMetaObject;
}

//  bool QSocketNotifier::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QSocketNotifier5eventEP6QEvent(
    QSocketNotifier *self,
    QEvent *a0) {
  return static_cast<OwnQSocketNotifier *>(self)->OwnQSocketNotifier::event(
      a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QSocketNotifier *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSocketNotifier *> *ritual_list_make_QSocketNotifier_ptr() {
  return new QList<QSocketNotifier *>();
}

//  void QList<QSocketNotifier *>::append(const QSocketNotifier * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSocketNotifier_ptr(
    QList<QSocketNotifier *> *self,
    QSocketNotifier *element) {
  self->append(element);
}

//  qsizetype QList<QSocketNotifier *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSocketNotifier_ptr(
    const QList<QSocketNotifier *> *self) {
  return self->size();
}

//  const QSocketNotifier * &QList<QSocketNotifier *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_list_at_QSocketNotifier_ptr(
    const QList<QSocketNotifier *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSocketNotifier *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSocketNotifier_ptr(QList<QSocketNotifier *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QSocketNotifier *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSocketNotifier_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSocketNotifier *>>());
}

//  the QMetaSequence of QList<QSocketNotifier *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSocketNotifier_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSocketNotifier *>>());
}
