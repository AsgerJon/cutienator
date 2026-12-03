//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkaccessbackend_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qnetworkaccessbackend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtNetwork/qnetworkrequest.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QNetworkAccessBackendFactory that Python can take functions over in. Every QNetworkAccessBackendFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QString> * (*CuteQNetworkAccessBackendFactoryCall0)(const void *, int *);
typedef void * (*CuteQNetworkAccessBackendFactoryCall1)(const void *, int, const QNetworkRequest *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkAccessBackendFactoryCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkAccessBackendFactoryCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendFactoryCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendFactoryCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendFactoryCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendFactoryCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendFactoryCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNetworkAccessBackendFactory : public QNetworkAccessBackendFactory {
public:
  using QNetworkAccessBackendFactory::QNetworkAccessBackendFactory;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK28QNetworkAccessBackendFactory16supportedSchemesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK28QNetworkAccessBackendFactory6createEN21QNetworkAccessManager9OperationERK15QNetworkRequest")) {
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

  //  QStringList QNetworkAccessBackendFactory::supportedSchemes() const
  QStringList supportedSchemes() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendFactoryCall0 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendFactoryCall0>(taken[0]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }

  //  QNetworkAccessBackend *QNetworkAccessBackendFactory::create(QNetworkA
  //      ccessManager::Operation op, const QNetworkRequest &request) const
  QNetworkAccessBackend *create(
      QNetworkAccessManager::Operation op,
      const QNetworkRequest &request) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendFactoryCall1 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendFactoryCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, static_cast<int>(op), &request, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkAccessBackend *>(cuteGiven);
    }
    return nullptr;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendFactoryCall2 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendFactoryCall2>(taken[2]);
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
      CuteQNetworkAccessBackendFactoryCall3 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendFactoryCall3>(taken[3]);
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
      CuteQNetworkAccessBackendFactoryCall4 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendFactoryCall4>(taken[4]);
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
      CuteQNetworkAccessBackendFactoryCall5 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendFactoryCall5>(taken[5]);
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
      CuteQNetworkAccessBackendFactoryCall6 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendFactoryCall6>(taken[6]);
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
      CuteQNetworkAccessBackendFactoryCall7 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendFactoryCall7>(taken[7]);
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
      CuteQNetworkAccessBackendFactoryCall8 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendFactoryCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QNetworkAccessBackendFactory::metaObject();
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
    return QNetworkAccessBackendFactory::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QNetworkAccessBackendFactory::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QNetworkAccessBackendFactory10metaObjectEv(
    const QNetworkAccessBackendFactory *self) {
  return self->metaObject();
}

//  void *QNetworkAccessBackendFactory::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QNetworkAccessBackendFactory11qt_metacastEPKc(
    QNetworkAccessBackendFactory *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNetworkAccessBackendFactory::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QNetworkAccessBackendFactory11qt_metacallEN11QMetaObject4CallEiPPv(
    QNetworkAccessBackendFactory *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNetworkAccessBackendFactory::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QNetworkAccessBackendFactory2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNetworkAccessBackendFactory::tr(s, c, n));
}

//  QNetworkAccessBackendFactory::~QNetworkAccessBackendFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNetworkAccessBackendFactoryD1Ev(
    QNetworkAccessBackendFactory *self) {
  delete self;
}

//  QStringList QNetworkAccessBackendFactory::supportedSchemes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK28QNetworkAccessBackendFactory16supportedSchemesEv(
    const QNetworkAccessBackendFactory *self) {
  return new QList<QString>(self->supportedSchemes());
}

//  QNetworkAccessBackend
//      *QNetworkAccessBackendFactory::create(QNetworkAccessManager::Operatio
//      n op, const QNetworkRequest &request) const
extern "C" Q_DECL_EXPORT
QNetworkAccessBackend *ritual_ZNK28QNetworkAccessBackendFactory6createEN21QNetworkAccessManager9OperationERK15QNetworkRequest(
    const QNetworkAccessBackendFactory *self,
    QNetworkAccessManager::Operation op,
    const QNetworkRequest *request) {
  return self->create(op, *request);
}

//  a Python function taken by a CuteQNetworkAccessBackendFactory, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNetworkAccessBackendFactory(
    QNetworkAccessBackendFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNetworkAccessBackendFactory *>(self)->take(key, call);
}

//  the method list moc wrote for QNetworkAccessBackendFactory, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNetworkAccessBackendFactory() {
  return &QNetworkAccessBackendFactory::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QNetworkAccessBackendFactory::QNetworkAccessBackendFactory()
extern "C" Q_DECL_EXPORT
QNetworkAccessBackendFactory *ritual_ZN28QNetworkAccessBackendFactoryC1Ev() {
  return new CuteQNetworkAccessBackendFactory();
}
