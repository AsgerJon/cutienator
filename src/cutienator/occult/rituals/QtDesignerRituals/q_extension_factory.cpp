//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/default_extensionfactory.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtDesigner/QtDesigner>
#include <QtDesigner/default_extensionfactory.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QExtensionFactory may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQExtensionFactory : QExtensionFactory {
  using QExtensionFactory::createExtension;
};

//  A QExtensionFactory that Python can take functions over in. Every QExtensionFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQExtensionFactoryCall0)(const void *, QObject *, const QString *, int *);
typedef void * (*CuteQExtensionFactoryCall1)(const void *, QObject *, const QString *, QObject *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQExtensionFactoryCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQExtensionFactoryCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQExtensionFactoryCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQExtensionFactoryCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQExtensionFactoryCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQExtensionFactoryCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQExtensionFactoryCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQExtensionFactory : public QExtensionFactory {
public:
  using QExtensionFactory::QExtensionFactory;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK25QAbstractExtensionFactory9extensionEP7QObjectRK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QExtensionFactory15createExtensionEP7QObjectRK7QStringS1_")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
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

  //  QObject *QExtensionFactory::extension(QObject *object, const QString
  //      &iid) const
  QObject *extension(QObject *object, const QString &iid) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQExtensionFactoryCall0 cuteCall = reinterpret_cast<CuteQExtensionFactoryCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, object, &iid, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QExtensionFactory::extension(object, iid);
  }

  //  QObject *QExtensionFactory::createExtension(QObject *object, const
  //      QString &iid, QObject *parent) const
  QObject *createExtension(
      QObject *object,
      const QString &iid,
      QObject *parent) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQExtensionFactoryCall1 cuteCall = reinterpret_cast<CuteQExtensionFactoryCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, object, &iid, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QExtensionFactory::createExtension(object, iid, parent);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQExtensionFactoryCall2 cuteCall = reinterpret_cast<CuteQExtensionFactoryCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQExtensionFactoryCall3 cuteCall = reinterpret_cast<CuteQExtensionFactoryCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQExtensionFactoryCall4 cuteCall = reinterpret_cast<CuteQExtensionFactoryCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQExtensionFactoryCall5 cuteCall = reinterpret_cast<CuteQExtensionFactoryCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQExtensionFactoryCall6 cuteCall = reinterpret_cast<CuteQExtensionFactoryCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQExtensionFactoryCall7 cuteCall = reinterpret_cast<CuteQExtensionFactoryCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQExtensionFactoryCall8 cuteCall = reinterpret_cast<CuteQExtensionFactoryCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QExtensionFactory::metaObject();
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
    return QExtensionFactory::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QExtensionFactory::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QExtensionFactory10metaObjectEv(
    const QExtensionFactory *self) {
  return self->metaObject();
}

//  void *QExtensionFactory::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QExtensionFactory11qt_metacastEPKc(
    QExtensionFactory *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QExtensionFactory::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QExtensionFactory11qt_metacallEN11QMetaObject4CallEiPPv(
    QExtensionFactory *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QExtensionFactory::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QExtensionFactory2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QExtensionFactory::tr(s, c, n));
}

//  QExtensionFactory::QExtensionFactory(QExtensionManager *parent)
extern "C" Q_DECL_EXPORT
QExtensionFactory *ritual_ZN17QExtensionFactoryC1EP17QExtensionManager(
    QExtensionManager *parent) {
  return new CuteQExtensionFactory(parent);
}

//  QObject *QExtensionFactory::extension(QObject *object, const QString
//      &iid) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK17QExtensionFactory9extensionEP7QObjectRK7QString(
    const QExtensionFactory *self,
    QObject *object,
    const QString *iid) {
  return self->extension(object, *iid);
}

//  QExtensionManager *QExtensionFactory::extensionManager() const
extern "C" Q_DECL_EXPORT
QExtensionManager *ritual_ZNK17QExtensionFactory16extensionManagerEv(
    const QExtensionFactory *self) {
  return self->extensionManager();
}

//  QObject *QExtensionFactory::createExtension(QObject *object, const
//      QString &iid, QObject *parent) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK17QExtensionFactory15createExtensionEP7QObjectRK7QStringS1_(
    const QExtensionFactory *self,
    QObject *object,
    const QString *iid,
    QObject *parent) {
  return self->createExtension(object, *iid, parent);
}

//  QExtensionFactory as the QAbstractExtensionFactory it is built on
extern "C" Q_DECL_EXPORT
QAbstractExtensionFactory *ritual_cast_QExtensionFactory_QAbstractExtensionFactory(
    QExtensionFactory *self) {
  return static_cast<QAbstractExtensionFactory *>(self);
}

//  a Python function taken by a CuteQExtensionFactory, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QExtensionFactory(
    QExtensionFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQExtensionFactory *>(self)->take(key, call);
}

//  the method list moc wrote for QExtensionFactory, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QExtensionFactory() {
  return &QExtensionFactory::staticMetaObject;
}

//  QObject *QExtensionFactory::extension(QObject *object, const QString
//      &iid) const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK17QExtensionFactory9extensionEP7QObjectRK7QString(
    const QExtensionFactory *self,
    QObject *object,
    const QString *iid) {
  return self->QExtensionFactory::extension(object, *iid);
}

//  QObject *QExtensionFactory::createExtension(QObject *object, const
//      QString &iid, QObject *parent) const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK17QExtensionFactory15createExtensionEP7QObjectRK7QStringS1_(
    const QExtensionFactory *self,
    QObject *object,
    const QString *iid,
    QObject *parent) {
  return static_cast<const OwnQExtensionFactory *>(self)->OwnQExtensionFactory::createExtension(
      object,
      *iid,
      parent);
}
