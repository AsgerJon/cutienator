//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlinvokableservice.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlinvokableservice.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QScxmlInvokableService that Python can take functions over in. Every QScxmlInvokableService
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQScxmlInvokableServiceCall0)(const void *, int *);
typedef QString * (*CuteQScxmlInvokableServiceCall1)(const void *, int *);
typedef QString * (*CuteQScxmlInvokableServiceCall2)(const void *, int *);
typedef void (*CuteQScxmlInvokableServiceCall3)(const void *, QScxmlEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlInvokableServiceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlInvokableServiceCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlInvokableServiceCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlInvokableServiceCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlInvokableServiceCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlInvokableServiceCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlInvokableServiceCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQScxmlInvokableService : public QScxmlInvokableService {
public:
  using QScxmlInvokableService::QScxmlInvokableService;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QScxmlInvokableService5startEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QScxmlInvokableService2idEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QScxmlInvokableService4nameEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QScxmlInvokableService9postEventEP11QScxmlEvent")) {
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

  //  bool QScxmlInvokableService::start()
  bool start() override {
    if (taken[0]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall0 call = reinterpret_cast<CuteQScxmlInvokableServiceCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  QString QScxmlInvokableService::id() const
  QString id() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall1 call = reinterpret_cast<CuteQScxmlInvokableServiceCall1>(taken[1]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return {};
  }

  //  QString QScxmlInvokableService::name() const
  QString name() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall2 call = reinterpret_cast<CuteQScxmlInvokableServiceCall2>(taken[2]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return {};
  }

  //  void QScxmlInvokableService::postEvent(QScxmlEvent *event)
  void postEvent(QScxmlEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall3 call = reinterpret_cast<CuteQScxmlInvokableServiceCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall4 call = reinterpret_cast<CuteQScxmlInvokableServiceCall4>(taken[4]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall5 call = reinterpret_cast<CuteQScxmlInvokableServiceCall5>(taken[5]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall6 call = reinterpret_cast<CuteQScxmlInvokableServiceCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall7 call = reinterpret_cast<CuteQScxmlInvokableServiceCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall8 call = reinterpret_cast<CuteQScxmlInvokableServiceCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall9 call = reinterpret_cast<CuteQScxmlInvokableServiceCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQScxmlInvokableServiceCall10 call = reinterpret_cast<CuteQScxmlInvokableServiceCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QScxmlInvokableService::metaObject();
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
    return QScxmlInvokableService::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QScxmlInvokableService::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QScxmlInvokableService10metaObjectEv(
    const QScxmlInvokableService *self) {
  return self->metaObject();
}

//  void *QScxmlInvokableService::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QScxmlInvokableService11qt_metacastEPKc(
    QScxmlInvokableService *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScxmlInvokableService::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QScxmlInvokableService11qt_metacallEN11QMetaObject4CallEiPPv(
    QScxmlInvokableService *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScxmlInvokableService::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QScxmlInvokableService2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScxmlInvokableService::tr(s, c, n));
}

//  QScxmlInvokableServicePrivate *QScxmlInvokableService::d_func()
extern "C" Q_DECL_EXPORT
QScxmlInvokableServicePrivate *ritual_ZN22QScxmlInvokableService6d_funcEv(
    QScxmlInvokableService *self) {
  return self->d_func();
}

//  const QScxmlInvokableServicePrivate *QScxmlInvokableService::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QScxmlInvokableServicePrivate *ritual_ZNK22QScxmlInvokableService6d_funcEv(
    const QScxmlInvokableService *self) {
  return self->d_func();
}

//  QScxmlInvokableService::QScxmlInvokableService(QScxmlStateMachine
//      *parentStateMachine, QScxmlInvokableServiceFactory *parent)
extern "C" Q_DECL_EXPORT
QScxmlInvokableService *ritual_ZN22QScxmlInvokableServiceC1EP18QScxmlStateMachineP29QScxmlInvokableServiceFactory(
    QScxmlStateMachine *parentStateMachine,
    QScxmlInvokableServiceFactory *parent) {
  return new CuteQScxmlInvokableService(parentStateMachine, parent);
}

//  QScxmlStateMachine *QScxmlInvokableService::parentStateMachine() const
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_ZNK22QScxmlInvokableService18parentStateMachineEv(
    const QScxmlInvokableService *self) {
  return self->parentStateMachine();
}

//  bool QScxmlInvokableService::start()
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QScxmlInvokableService5startEv(
    QScxmlInvokableService *self) {
  return self->start();
}

//  QString QScxmlInvokableService::id() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QScxmlInvokableService2idEv(
    const QScxmlInvokableService *self) {
  return new QString(self->id());
}

//  QString QScxmlInvokableService::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QScxmlInvokableService4nameEv(
    const QScxmlInvokableService *self) {
  return new QString(self->name());
}

//  void QScxmlInvokableService::postEvent(QScxmlEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QScxmlInvokableService9postEventEP11QScxmlEvent(
    QScxmlInvokableService *self,
    QScxmlEvent *event) {
  self->postEvent(event);
}

//  a Python function taken by a CuteQScxmlInvokableService, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlInvokableService(
    QScxmlInvokableService *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlInvokableService *>(self)->take(key, call);
}

//  the method list moc wrote for QScxmlInvokableService, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScxmlInvokableService() {
  return &QScxmlInvokableService::staticMetaObject;
}

//  QList<QScxmlInvokableService *>::QList()
extern "C" Q_DECL_EXPORT
QList<QScxmlInvokableService *> *ritual_list_make_QScxmlInvokableService_ptr() {
  return new QList<QScxmlInvokableService *>();
}

//  void QList<QScxmlInvokableService *>::append(const QScxmlInvokableService
//      * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScxmlInvokableService_ptr(
    QList<QScxmlInvokableService *> *self,
    QScxmlInvokableService *element) {
  self->append(element);
}

//  qsizetype QList<QScxmlInvokableService *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScxmlInvokableService_ptr(
    const QList<QScxmlInvokableService *> *self) {
  return self->size();
}

//  const QScxmlInvokableService * &QList<QScxmlInvokableService
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScxmlInvokableService *ritual_list_at_QScxmlInvokableService_ptr(
    const QList<QScxmlInvokableService *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QScxmlInvokableService *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScxmlInvokableService_ptr(
    QList<QScxmlInvokableService *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QScxmlInvokableService *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QScxmlInvokableService_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QScxmlInvokableService *>>());
}

//  the QMetaSequence of QList<QScxmlInvokableService *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QScxmlInvokableService_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QScxmlInvokableService *>>());
}
