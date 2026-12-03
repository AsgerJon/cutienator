//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qgeometryloaderfactory_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qgeometryloaderfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DRender::QGeometryLoaderFactory that Python can take functions over in. Every Qt3DRender::QGeometryLoaderFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQt3DRender_QGeometryLoaderFactoryCall0)(const void *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QGeometryLoaderFactoryCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QGeometryLoaderFactoryCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryLoaderFactoryCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryLoaderFactoryCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryLoaderFactoryCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryLoaderFactoryCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryLoaderFactoryCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef const QList<QString> * (*CuteQt3DRender_QGeometryLoaderFactoryCall8)(const void *, int *);
class CuteQt3DRender_QGeometryLoaderFactory : public Qt3DRender::QGeometryLoaderFactory {
public:
  using Qt3DRender::QGeometryLoaderFactory::QGeometryLoaderFactory;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender22QGeometryLoaderFactory6createERK7QString")) {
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
    if (!std::strcmp(key, "_ZNK17QFactoryInterface4keysEv")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  QGeometryLoaderInterface
  //      *Qt3DRender::QGeometryLoaderFactory::create(const QString &ext)
  Qt3DRender::QGeometryLoaderInterface *create(const QString &ext) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryLoaderFactoryCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryLoaderFactoryCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &ext, &cuteHandled);
      if (cuteHandled) return static_cast<Qt3DRender::QGeometryLoaderInterface *>(cuteGiven);
    }
    return nullptr;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryLoaderFactoryCall1 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryLoaderFactoryCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryLoaderFactoryCall2 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryLoaderFactoryCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryLoaderFactoryCall3 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryLoaderFactoryCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryLoaderFactoryCall4 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryLoaderFactoryCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryLoaderFactoryCall5 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryLoaderFactoryCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryLoaderFactoryCall6 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryLoaderFactoryCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryLoaderFactoryCall7 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryLoaderFactoryCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  QStringList QFactoryInterface::keys() const
  QStringList keys() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryLoaderFactoryCall8 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryLoaderFactoryCall8>(taken[8]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }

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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QGeometryLoaderFactory::metaObject();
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
    return Qt3DRender::QGeometryLoaderFactory::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QGeometryLoaderFactory::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender22QGeometryLoaderFactory10metaObjectEv(
    const Qt3DRender::QGeometryLoaderFactory *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QGeometryLoaderFactory::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender22QGeometryLoaderFactory11qt_metacastEPKc(
    Qt3DRender::QGeometryLoaderFactory *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QGeometryLoaderFactory::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender22QGeometryLoaderFactory11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QGeometryLoaderFactory *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QGeometryLoaderFactory::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender22QGeometryLoaderFactory2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QGeometryLoaderFactory::tr(s, c, n));
}

//  Qt3DRender::QGeometryLoaderFactory::~QGeometryLoaderFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender22QGeometryLoaderFactoryD1Ev(
    Qt3DRender::QGeometryLoaderFactory *self) {
  delete self;
}

//  QGeometryLoaderInterface
//      *Qt3DRender::QGeometryLoaderFactory::create(const QString &ext)
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryLoaderInterface *ritual_ZN10Qt3DRender22QGeometryLoaderFactory6createERK7QString(
    Qt3DRender::QGeometryLoaderFactory *self,
    const QString *ext) {
  return self->create(*ext);
}

//  Qt3DRender::QGeometryLoaderFactory as the QFactoryInterface it is built
//      on
extern "C" Q_DECL_EXPORT
QFactoryInterface *ritual_cast_Qt3DRender_QGeometryLoaderFactory_QFactoryInterface(
    Qt3DRender::QGeometryLoaderFactory *self) {
  return static_cast<QFactoryInterface *>(self);
}

//  a Python function taken by a CuteQt3DRender_QGeometryLoaderFactory, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QGeometryLoaderFactory(
    Qt3DRender::QGeometryLoaderFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QGeometryLoaderFactory *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QGeometryLoaderFactory, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QGeometryLoaderFactory() {
  return &Qt3DRender::QGeometryLoaderFactory::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::QGeometryLoaderFactory::QGeometryLoaderFactory(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryLoaderFactory *ritual_ZN10Qt3DRender22QGeometryLoaderFactoryC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DRender_QGeometryLoaderFactory(parent);
}
