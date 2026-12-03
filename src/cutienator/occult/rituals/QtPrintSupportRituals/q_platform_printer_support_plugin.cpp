//  Written by dev_tooling.RitualGenerator from the records of
//  QtPrintSupport/6.12.0/QtPrintSupport/qpa/qplatformprintplugin.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPrintSupport/qtprintsupportglobal.h>
#include <QtPrintSupport/6.12.0/QtPrintSupport/private/qtprintsupportglobal_p.h>
#if !defined(QT_NO_PRINTER)
#include <QtPrintSupport/6.12.0/QtPrintSupport/private/qtprintsupportglobal_p.h>
#include <QtPrintSupport/QtPrintSupport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/6.12.0/QtPrintSupport/qpa/qplatformprintplugin.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPlatformPrinterSupportPlugin that Python can take functions over in. Every QPlatformPrinterSupportPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_PRINTER)
typedef void * (*CuteQPlatformPrinterSupportPluginCall0)(const void *, const QString *, int *);
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformPrinterSupportPluginCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformPrinterSupportPluginCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformPrinterSupportPluginCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformPrinterSupportPluginCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformPrinterSupportPluginCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformPrinterSupportPluginCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformPrinterSupportPluginCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPlatformPrinterSupportPlugin : public QPlatformPrinterSupportPlugin {
public:
  using QPlatformPrinterSupportPlugin::QPlatformPrinterSupportPlugin;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_PRINTER)
    if (!std::strcmp(key, "_ZN29QPlatformPrinterSupportPlugin6createERK7QString")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_PRINTER)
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

#if !defined(QT_NO_PRINTER)
  //  QPlatformPrinterSupport *QPlatformPrinterSupportPlugin::create(const
  //      QString &key)
  QPlatformPrinterSupport *create(const QString &key) override {
    if (taken[0]) {
      int handled = 0;
      CuteQPlatformPrinterSupportPluginCall0 call = reinterpret_cast<CuteQPlatformPrinterSupportPluginCall0>(taken[0]);
      void * given = call(this, &key, &handled);
      if (handled) return static_cast<QPlatformPrinterSupport *>(given);
    }
    return {};
  }
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQPlatformPrinterSupportPluginCall1 call = reinterpret_cast<CuteQPlatformPrinterSupportPluginCall1>(taken[1]);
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
      CuteQPlatformPrinterSupportPluginCall2 call = reinterpret_cast<CuteQPlatformPrinterSupportPluginCall2>(taken[2]);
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
      CuteQPlatformPrinterSupportPluginCall3 call = reinterpret_cast<CuteQPlatformPrinterSupportPluginCall3>(taken[3]);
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
      CuteQPlatformPrinterSupportPluginCall4 call = reinterpret_cast<CuteQPlatformPrinterSupportPluginCall4>(taken[4]);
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
      CuteQPlatformPrinterSupportPluginCall5 call = reinterpret_cast<CuteQPlatformPrinterSupportPluginCall5>(taken[5]);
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
      CuteQPlatformPrinterSupportPluginCall6 call = reinterpret_cast<CuteQPlatformPrinterSupportPluginCall6>(taken[6]);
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
      CuteQPlatformPrinterSupportPluginCall7 call = reinterpret_cast<CuteQPlatformPrinterSupportPluginCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QPlatformPrinterSupportPlugin::metaObject();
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
    return QPlatformPrinterSupportPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPlatformPrinterSupportPlugin::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK29QPlatformPrinterSupportPlugin10metaObjectEv(
    const QPlatformPrinterSupportPlugin *self) {
  return self->metaObject();
}

//  void *QPlatformPrinterSupportPlugin::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN29QPlatformPrinterSupportPlugin11qt_metacastEPKc(
    QPlatformPrinterSupportPlugin *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPlatformPrinterSupportPlugin::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN29QPlatformPrinterSupportPlugin11qt_metacallEN11QMetaObject4CallEiPPv(
    QPlatformPrinterSupportPlugin *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPlatformPrinterSupportPlugin::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN29QPlatformPrinterSupportPlugin2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformPrinterSupportPlugin::tr(s, c, n));
}

//  QPlatformPrinterSupportPlugin::QPlatformPrinterSupportPlugin(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QPlatformPrinterSupportPlugin *ritual_ZN29QPlatformPrinterSupportPluginC1EP7QObject(
    QObject *parent) {
  return new CuteQPlatformPrinterSupportPlugin(parent);
}

//  QPlatformPrinterSupportPlugin::~QPlatformPrinterSupportPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QPlatformPrinterSupportPluginD1Ev(
    QPlatformPrinterSupportPlugin *self) {
  delete self;
}

//  QPlatformPrinterSupport *QPlatformPrinterSupportPlugin::create(const
//      QString &key)
extern "C" Q_DECL_EXPORT
QPlatformPrinterSupport *ritual_ZN29QPlatformPrinterSupportPlugin6createERK7QString(
    QPlatformPrinterSupportPlugin *self,
    const QString *key) {
  return self->create(*key);
}

//  QPlatformPrinterSupport *QPlatformPrinterSupportPlugin::get()
extern "C" Q_DECL_EXPORT
QPlatformPrinterSupport *ritual_ZN29QPlatformPrinterSupportPlugin3getEv() {
  return QPlatformPrinterSupportPlugin::get();
}

//  a Python function taken by a CuteQPlatformPrinterSupportPlugin, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformPrinterSupportPlugin(
    QPlatformPrinterSupportPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformPrinterSupportPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for QPlatformPrinterSupportPlugin, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformPrinterSupportPlugin() {
  return &QPlatformPrinterSupportPlugin::staticMetaObject;
}

#endif  // !defined(QT_NO_PRINTER)
