//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeomappingmanagerengine_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeomappingmanagerengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeomaptype_p.h>
#include <QtLocation/6.12.0/QtLocation/private/qgeocameracapabilities_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlocale.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QGeoMappingManagerEngine that Python can take functions over in. Every QGeoMappingManagerEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQGeoMappingManagerEngineCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoMappingManagerEngineCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoMappingManagerEngineCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoMappingManagerEngineCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoMappingManagerEngineCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoMappingManagerEngineCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoMappingManagerEngineCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoMappingManagerEngineCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGeoMappingManagerEngine : public QGeoMappingManagerEngine {
public:
  using QGeoMappingManagerEngine::QGeoMappingManagerEngine;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24QGeoMappingManagerEngine9createMapEv")) {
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

  //  QGeoMap *QGeoMappingManagerEngine::createMap()
  QGeoMap *createMap() override {
    if (taken[0]) {
      int handled = 0;
      CuteQGeoMappingManagerEngineCall0 call = reinterpret_cast<CuteQGeoMappingManagerEngineCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QGeoMap *>(given);
    }
    return {};
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGeoMappingManagerEngineCall1 call = reinterpret_cast<CuteQGeoMappingManagerEngineCall1>(taken[1]);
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
      CuteQGeoMappingManagerEngineCall2 call = reinterpret_cast<CuteQGeoMappingManagerEngineCall2>(taken[2]);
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
      CuteQGeoMappingManagerEngineCall3 call = reinterpret_cast<CuteQGeoMappingManagerEngineCall3>(taken[3]);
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
      CuteQGeoMappingManagerEngineCall4 call = reinterpret_cast<CuteQGeoMappingManagerEngineCall4>(taken[4]);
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
      CuteQGeoMappingManagerEngineCall5 call = reinterpret_cast<CuteQGeoMappingManagerEngineCall5>(taken[5]);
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
      CuteQGeoMappingManagerEngineCall6 call = reinterpret_cast<CuteQGeoMappingManagerEngineCall6>(taken[6]);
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
      CuteQGeoMappingManagerEngineCall7 call = reinterpret_cast<CuteQGeoMappingManagerEngineCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QGeoMappingManagerEngine::metaObject();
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
    return QGeoMappingManagerEngine::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGeoMappingManagerEngine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QGeoMappingManagerEngine10metaObjectEv(
    const QGeoMappingManagerEngine *self) {
  return self->metaObject();
}

//  void *QGeoMappingManagerEngine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QGeoMappingManagerEngine11qt_metacastEPKc(
    QGeoMappingManagerEngine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGeoMappingManagerEngine::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QGeoMappingManagerEngine11qt_metacallEN11QMetaObject4CallEiPPv(
    QGeoMappingManagerEngine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGeoMappingManagerEngine::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QGeoMappingManagerEngine2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGeoMappingManagerEngine::tr(s, c, n));
}

//  QGeoMappingManagerEngine::QGeoMappingManagerEngine(QObject *parent)
extern "C" Q_DECL_EXPORT
QGeoMappingManagerEngine *ritual_ZN24QGeoMappingManagerEngineC1EP7QObject(
    QObject *parent) {
  return new CuteQGeoMappingManagerEngine(parent);
}

//  QGeoMappingManagerEngine::~QGeoMappingManagerEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoMappingManagerEngineD1Ev(
    QGeoMappingManagerEngine *self) {
  delete self;
}

//  QGeoMap *QGeoMappingManagerEngine::createMap()
extern "C" Q_DECL_EXPORT
QGeoMap *ritual_ZN24QGeoMappingManagerEngine9createMapEv(
    QGeoMappingManagerEngine *self) {
  return self->createMap();
}

//  QString QGeoMappingManagerEngine::managerName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24QGeoMappingManagerEngine11managerNameEv(
    const QGeoMappingManagerEngine *self) {
  return new QString(self->managerName());
}

//  int QGeoMappingManagerEngine::managerVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QGeoMappingManagerEngine14managerVersionEv(
    const QGeoMappingManagerEngine *self) {
  return self->managerVersion();
}

//  QList<QGeoMapType> QGeoMappingManagerEngine::supportedMapTypes() const
extern "C" Q_DECL_EXPORT
QList<QGeoMapType> *ritual_ZNK24QGeoMappingManagerEngine17supportedMapTypesEv(
    const QGeoMappingManagerEngine *self) {
  return new QList<QGeoMapType>(self->supportedMapTypes());
}

//  QGeoCameraCapabilities QGeoMappingManagerEngine::cameraCapabilities(int
//      mapId) const
extern "C" Q_DECL_EXPORT
QGeoCameraCapabilities *ritual_ZNK24QGeoMappingManagerEngine18cameraCapabilitiesEi(
    const QGeoMappingManagerEngine *self,
    int mapId) {
  return new QGeoCameraCapabilities(self->cameraCapabilities(mapId));
}

//  void QGeoMappingManagerEngine::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoMappingManagerEngine9setLocaleERK7QLocale(
    QGeoMappingManagerEngine *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  QLocale QGeoMappingManagerEngine::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK24QGeoMappingManagerEngine6localeEv(
    const QGeoMappingManagerEngine *self) {
  return new QLocale(self->locale());
}

//  bool QGeoMappingManagerEngine::isInitialized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QGeoMappingManagerEngine13isInitializedEv(
    const QGeoMappingManagerEngine *self) {
  return self->isInitialized();
}

//  void QGeoMappingManagerEngine::initialized()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoMappingManagerEngine11initializedEv(
    QGeoMappingManagerEngine *self) {
  self->initialized();
}

//  void QGeoMappingManagerEngine::supportedMapTypesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoMappingManagerEngine24supportedMapTypesChangedEv(
    QGeoMappingManagerEngine *self) {
  self->supportedMapTypesChanged();
}

//  void QGeoMappingManagerEngine::setSupportedMapTypes(const
//      QList<QGeoMapType> &supportedMapTypes)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoMappingManagerEngine20setSupportedMapTypesERK5QListI11QGeoMapTypeE(
    QGeoMappingManagerEngine *self,
    const QList<QGeoMapType> *supportedMapTypes) {
  self->setSupportedMapTypes(*supportedMapTypes);
}

//  void QGeoMappingManagerEngine::setCameraCapabilities(const
//      QGeoCameraCapabilities &capabilities)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoMappingManagerEngine21setCameraCapabilitiesERK22QGeoCameraCapabilities(
    QGeoMappingManagerEngine *self,
    const QGeoCameraCapabilities *capabilities) {
  self->setCameraCapabilities(*capabilities);
}

//  void QGeoMappingManagerEngine::engineInitialized()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoMappingManagerEngine17engineInitializedEv(
    QGeoMappingManagerEngine *self) {
  self->engineInitialized();
}

//  void QGeoMappingManagerEngine::setManagerName(const QString &managerName)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoMappingManagerEngine14setManagerNameERK7QString(
    QGeoMappingManagerEngine *self,
    const QString *managerName) {
  self->setManagerName(*managerName);
}

//  void QGeoMappingManagerEngine::setManagerVersion(int managerVersion)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoMappingManagerEngine17setManagerVersionEi(
    QGeoMappingManagerEngine *self,
    int managerVersion) {
  self->setManagerVersion(managerVersion);
}

//  QGeoMappingManagerEnginePrivate *QGeoMappingManagerEngine::d_func()
extern "C" Q_DECL_EXPORT
QGeoMappingManagerEnginePrivate *ritual_ZN24QGeoMappingManagerEngine6d_funcEv(
    QGeoMappingManagerEngine *self) {
  return self->d_func();
}

//  const QGeoMappingManagerEnginePrivate *QGeoMappingManagerEngine::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QGeoMappingManagerEnginePrivate *ritual_ZNK24QGeoMappingManagerEngine6d_funcEv(
    const QGeoMappingManagerEngine *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGeoMappingManagerEngine, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoMappingManagerEngine(
    QGeoMappingManagerEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoMappingManagerEngine *>(self)->take(key, call);
}

//  the method list moc wrote for QGeoMappingManagerEngine, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoMappingManagerEngine() {
  return &QGeoMappingManagerEngine::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QGeoMappingManagerEnginePrivate *
//      QGeoMappingManagerEngine::d_ptr
extern "C" Q_DECL_EXPORT
QGeoMappingManagerEnginePrivate *ritual_get_24QGeoMappingManagerEngine5d_ptr(
    QGeoMappingManagerEngine *self) {
  return self->d_ptr;
}

//  writes the data member QGeoMappingManagerEnginePrivate *
//      QGeoMappingManagerEngine::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoMappingManagerEngine5d_ptr(
    QGeoMappingManagerEngine *self,
    QGeoMappingManagerEnginePrivate *value) {
  self->d_ptr = value;
}
