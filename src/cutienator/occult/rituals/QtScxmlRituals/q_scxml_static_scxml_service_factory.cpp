//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlinvokableservice.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlinvokableservice.h>
#include <QtCore/qstring.h>
#include <QtScxml/qscxmlexecutablecontent.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QScxmlStaticScxmlServiceFactory that Python can take functions over in. Every QScxmlStaticScxmlServiceFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQScxmlStaticScxmlServiceFactoryCall0)(const void *, QScxmlStateMachine *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlStaticScxmlServiceFactoryCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlStaticScxmlServiceFactoryCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStaticScxmlServiceFactoryCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStaticScxmlServiceFactoryCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStaticScxmlServiceFactoryCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStaticScxmlServiceFactoryCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStaticScxmlServiceFactoryCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQScxmlStaticScxmlServiceFactory : public QScxmlStaticScxmlServiceFactory {
public:
  using QScxmlStaticScxmlServiceFactory::QScxmlStaticScxmlServiceFactory;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN29QScxmlInvokableServiceFactory6invokeEP18QScxmlStateMachine")) {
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

  //  QScxmlInvokableService
  //      *QScxmlStaticScxmlServiceFactory::invoke(QScxmlStateMachine
  //      *parentStateMachine)
  QScxmlInvokableService *invoke(
      QScxmlStateMachine *parentStateMachine) override {
    if (taken[0]) {
      int handled = 0;
      CuteQScxmlStaticScxmlServiceFactoryCall0 call = reinterpret_cast<CuteQScxmlStaticScxmlServiceFactoryCall0>(taken[0]);
      void * given = call(this, parentStateMachine, &handled);
      if (handled) return static_cast<QScxmlInvokableService *>(given);
    }
    return QScxmlStaticScxmlServiceFactory::invoke(parentStateMachine);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQScxmlStaticScxmlServiceFactoryCall1 call = reinterpret_cast<CuteQScxmlStaticScxmlServiceFactoryCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQScxmlStaticScxmlServiceFactoryCall2 call = reinterpret_cast<CuteQScxmlStaticScxmlServiceFactoryCall2>(taken[2]);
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
      CuteQScxmlStaticScxmlServiceFactoryCall3 call = reinterpret_cast<CuteQScxmlStaticScxmlServiceFactoryCall3>(taken[3]);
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
      CuteQScxmlStaticScxmlServiceFactoryCall4 call = reinterpret_cast<CuteQScxmlStaticScxmlServiceFactoryCall4>(taken[4]);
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
      CuteQScxmlStaticScxmlServiceFactoryCall5 call = reinterpret_cast<CuteQScxmlStaticScxmlServiceFactoryCall5>(taken[5]);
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
      CuteQScxmlStaticScxmlServiceFactoryCall6 call = reinterpret_cast<CuteQScxmlStaticScxmlServiceFactoryCall6>(taken[6]);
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
      CuteQScxmlStaticScxmlServiceFactoryCall7 call = reinterpret_cast<CuteQScxmlStaticScxmlServiceFactoryCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QScxmlStaticScxmlServiceFactory::metaObject();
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
    return QScxmlStaticScxmlServiceFactory::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QScxmlStaticScxmlServiceFactory::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QScxmlStaticScxmlServiceFactory10metaObjectEv(
    const QScxmlStaticScxmlServiceFactory *self) {
  return self->metaObject();
}

//  void *QScxmlStaticScxmlServiceFactory::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN31QScxmlStaticScxmlServiceFactory11qt_metacastEPKc(
    QScxmlStaticScxmlServiceFactory *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScxmlStaticScxmlServiceFactory::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN31QScxmlStaticScxmlServiceFactory11qt_metacallEN11QMetaObject4CallEiPPv(
    QScxmlStaticScxmlServiceFactory *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScxmlStaticScxmlServiceFactory::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QScxmlStaticScxmlServiceFactory2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScxmlStaticScxmlServiceFactory::tr(s, c, n));
}

//  QScxmlStaticScxmlServiceFactoryPrivate
//      *QScxmlStaticScxmlServiceFactory::d_func()
extern "C" Q_DECL_EXPORT
QScxmlStaticScxmlServiceFactoryPrivate *ritual_ZN31QScxmlStaticScxmlServiceFactory6d_funcEv(
    QScxmlStaticScxmlServiceFactory *self) {
  return self->d_func();
}

//  const QScxmlStaticScxmlServiceFactoryPrivate
//      *QScxmlStaticScxmlServiceFactory::d_func() const
extern "C" Q_DECL_EXPORT
const QScxmlStaticScxmlServiceFactoryPrivate *ritual_ZNK31QScxmlStaticScxmlServiceFactory6d_funcEv(
    const QScxmlStaticScxmlServiceFactory *self) {
  return self->d_func();
}

//  QScxmlStaticScxmlServiceFactory::QScxmlStaticScxmlServiceFactory(const
//      QMetaObject *metaObject, const QScxmlExecutableContent::InvokeInfo
//      &invokeInfo, const QList<QScxmlExecutableContent::StringId>
//      &nameList, const QList<QScxmlExecutableContent::ParameterInfo>
//      &parameters, QObject *parent)
extern "C" Q_DECL_EXPORT
QScxmlStaticScxmlServiceFactory *ritual_ZN31QScxmlStaticScxmlServiceFactoryC1EPK11QMetaObjectRKN23QScxmlExecutableContent10InvokeInfoERK5QListIiERKS7_INS3_13ParameterInfoEEP7QObject(
    const QMetaObject *metaObject,
    const QScxmlExecutableContent::InvokeInfo *invokeInfo,
    const QList<QScxmlExecutableContent::StringId> *nameList,
    const QList<QScxmlExecutableContent::ParameterInfo> *parameters,
    QObject *parent) {
  return new CuteQScxmlStaticScxmlServiceFactory(
      metaObject,
      *invokeInfo,
      *nameList,
      *parameters,
      parent);
}

//  QScxmlInvokableService
//      *QScxmlStaticScxmlServiceFactory::invoke(QScxmlStateMachine
//      *parentStateMachine)
extern "C" Q_DECL_EXPORT
QScxmlInvokableService *ritual_ZN31QScxmlStaticScxmlServiceFactory6invokeEP18QScxmlStateMachine(
    QScxmlStaticScxmlServiceFactory *self,
    QScxmlStateMachine *parentStateMachine) {
  return self->invoke(parentStateMachine);
}

//  a Python function taken by a CuteQScxmlStaticScxmlServiceFactory, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlStaticScxmlServiceFactory(
    QScxmlStaticScxmlServiceFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlStaticScxmlServiceFactory *>(self)->take(key, call);
}

//  the method list moc wrote for QScxmlStaticScxmlServiceFactory, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScxmlStaticScxmlServiceFactory() {
  return &QScxmlStaticScxmlServiceFactory::staticMetaObject;
}

//  QScxmlInvokableService
//      *QScxmlStaticScxmlServiceFactory::invoke(QScxmlStateMachine
//      *parentStateMachine)
extern "C" Q_DECL_EXPORT
QScxmlInvokableService *ritual_own_ZN31QScxmlStaticScxmlServiceFactory6invokeEP18QScxmlStateMachine(
    QScxmlStaticScxmlServiceFactory *self,
    QScxmlStateMachine *parentStateMachine) {
  return self->QScxmlStaticScxmlServiceFactory::invoke(parentStateMachine);
}
