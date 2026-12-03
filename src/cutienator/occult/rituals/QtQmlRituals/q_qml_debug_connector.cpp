//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldebugconnector_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmldebugconnector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QQmlDebugConnector that Python can take functions over in. Every QQmlDebugConnector
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugConnectorCall0)(const void *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void * (*CuteQQmlDebugConnectorCall1)(const void *, const QString *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlDebugConnectorCall2)(const void *, QJSEngine *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlDebugConnectorCall3)(const void *, QJSEngine *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugConnectorCall4)(const void *, QJSEngine *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugConnectorCall5)(const void *, const QString *, QQmlDebugService *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugConnectorCall6)(const void *, const QString *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugConnectorCall7)(const void *, const QHash<QString, QVariant> *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlDebugConnectorCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlDebugConnectorCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugConnectorCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugConnectorCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugConnectorCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugConnectorCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDebugConnectorCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlDebugConnector : public QQmlDebugConnector {
public:
  using QQmlDebugConnector::QQmlDebugConnector;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZNK18QQmlDebugConnector12blockingModeEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZNK18QQmlDebugConnector7serviceERK7QString")) {
      taken[1] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector9addEngineEP9QJSEngine")) {
      taken[2] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector12removeEngineEP9QJSEngine")) {
      taken[3] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZNK18QQmlDebugConnector9hasEngineEP9QJSEngine")) {
      taken[4] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector10addServiceERK7QStringP16QQmlDebugService")) {
      taken[5] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector13removeServiceERK7QString")) {
      taken[6] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN18QQmlDebugConnector4openERK5QHashI7QString8QVariantE")) {
      taken[7] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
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

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::blockingMode() const
  bool blockingMode() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlDebugConnectorCall0 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  QQmlDebugService *QQmlDebugConnector::service(const QString &name)
  //      const
  QQmlDebugService *service(const QString &name) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlDebugConnectorCall1 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return static_cast<QQmlDebugService *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlDebugConnector::addEngine(QJSEngine *engine)
  void addEngine(QJSEngine *engine) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlDebugConnectorCall2 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall2>(taken[2]);
      cuteCall(this, engine, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlDebugConnector::removeEngine(QJSEngine *engine)
  void removeEngine(QJSEngine *engine) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlDebugConnectorCall3 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall3>(taken[3]);
      cuteCall(this, engine, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::hasEngine(QJSEngine *engine) const
  bool hasEngine(QJSEngine *engine) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlDebugConnectorCall4 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, engine, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::addService(const QString &name,
  //      QQmlDebugService *service)
  bool addService(const QString &name, QQmlDebugService *service) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlDebugConnectorCall5 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &name, service, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::removeService(const QString &name)
  bool removeService(const QString &name) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlDebugConnectorCall6 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugConnector::open(const QVariantHash &configuration)
  bool open(const QVariantHash &configuration) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlDebugConnectorCall7 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &configuration, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQmlDebugConnectorCall8 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall8>(taken[8]);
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
      CuteQQmlDebugConnectorCall9 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall9>(taken[9]);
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
      CuteQQmlDebugConnectorCall10 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall10>(taken[10]);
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
      CuteQQmlDebugConnectorCall11 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall11>(taken[11]);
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
      CuteQQmlDebugConnectorCall12 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall12>(taken[12]);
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
      CuteQQmlDebugConnectorCall13 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall13>(taken[13]);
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
      CuteQQmlDebugConnectorCall14 cuteCall = reinterpret_cast<CuteQQmlDebugConnectorCall14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlDebugConnector::metaObject();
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
    return QQmlDebugConnector::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlDebugConnector::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QQmlDebugConnector10metaObjectEv(
    const QQmlDebugConnector *self) {
  return self->metaObject();
}

//  void *QQmlDebugConnector::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QQmlDebugConnector11qt_metacastEPKc(
    QQmlDebugConnector *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlDebugConnector::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQmlDebugConnector11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlDebugConnector *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlDebugConnector::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQmlDebugConnector2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlDebugConnector::tr(s, c, n));
}

//  void QQmlDebugConnector::setPluginKey(const QString &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDebugConnector12setPluginKeyERK7QString(
    const QString *key) {
  QQmlDebugConnector::setPluginKey(*key);
}

//  void QQmlDebugConnector::setServices(const QStringList &services)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDebugConnector11setServicesERK5QListI7QStringE(
    const QList<QString> *services) {
  QQmlDebugConnector::setServices(*services);
}

//  QQmlDebugConnector *QQmlDebugConnector::instance()
extern "C" Q_DECL_EXPORT
QQmlDebugConnector *ritual_ZN18QQmlDebugConnector8instanceEv() {
  return QQmlDebugConnector::instance();
}

//  int QQmlDebugConnector::dataStreamVersion()
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQmlDebugConnector17dataStreamVersionEv() {
  return QQmlDebugConnector::dataStreamVersion();
}

//  bool QQmlDebugConnector::blockingMode() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlDebugConnector12blockingModeEv(
    const QQmlDebugConnector *self) {
  return self->blockingMode();
}

//  QQmlDebugService *QQmlDebugConnector::service(const QString &name) const
extern "C" Q_DECL_EXPORT
QQmlDebugService *ritual_ZNK18QQmlDebugConnector7serviceERK7QString(
    const QQmlDebugConnector *self,
    const QString *name) {
  return self->service(*name);
}

//  void QQmlDebugConnector::addEngine(QJSEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDebugConnector9addEngineEP9QJSEngine(
    QQmlDebugConnector *self,
    QJSEngine *engine) {
  self->addEngine(engine);
}

//  void QQmlDebugConnector::removeEngine(QJSEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDebugConnector12removeEngineEP9QJSEngine(
    QQmlDebugConnector *self,
    QJSEngine *engine) {
  self->removeEngine(engine);
}

//  bool QQmlDebugConnector::hasEngine(QJSEngine *engine) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlDebugConnector9hasEngineEP9QJSEngine(
    const QQmlDebugConnector *self,
    QJSEngine *engine) {
  return self->hasEngine(engine);
}

//  bool QQmlDebugConnector::addService(const QString &name, QQmlDebugService
//      *service)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QQmlDebugConnector10addServiceERK7QStringP16QQmlDebugService(
    QQmlDebugConnector *self,
    const QString *name,
    QQmlDebugService *service) {
  return self->addService(*name, service);
}

//  bool QQmlDebugConnector::removeService(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QQmlDebugConnector13removeServiceERK7QString(
    QQmlDebugConnector *self,
    const QString *name) {
  return self->removeService(*name);
}

//  bool QQmlDebugConnector::open(const QVariantHash &configuration)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QQmlDebugConnector4openERK5QHashI7QString8QVariantE(
    QQmlDebugConnector *self,
    const QHash<QString, QVariant> *configuration) {
  return self->open(*configuration);
}

//  QString QQmlDebugConnector::commandLineArguments()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQmlDebugConnector20commandLineArgumentsEv() {
  return new QString(QQmlDebugConnector::commandLineArguments());
}

//  a Python function taken by a CuteQQmlDebugConnector, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlDebugConnector(
    QQmlDebugConnector *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlDebugConnector *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlDebugConnector, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlDebugConnector() {
  return &QQmlDebugConnector::staticMetaObject;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !(!QT_CONFIG(qml_debug))

//  QQmlDebugConnector::QQmlDebugConnector()
extern "C" Q_DECL_EXPORT
QQmlDebugConnector *ritual_ZN18QQmlDebugConnectorC1Ev() {
  return new CuteQQmlDebugConnector();
}

#endif  // !(!QT_CONFIG(qml_debug))
