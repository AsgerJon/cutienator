//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebView/6.12.0/QtWebView/private/qwebviewplugin_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtWebView/QtWebView>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebView/6.12.0/QtWebView/private/qwebviewplugin_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QWebViewPlugin that Python can take functions over in. Every QWebViewPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQWebViewPluginCall0)(const void *, const QString *, QWebView *, int, int *);
typedef void (*CuteQWebViewPluginCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWebViewPluginCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWebViewPluginCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewPluginCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewPluginCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewPluginCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewPluginCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewPluginCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWebViewPlugin : public QWebViewPlugin {
public:
  using QWebViewPlugin::QWebViewPlugin;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK14QWebViewPlugin6createERK7QStringP8QWebViewN15QWebViewFactory4HintE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWebViewPlugin7prepareEv")) {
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

  //  QWebViewPrivate *QWebViewPlugin::create(const QString &key, QWebView
  //      *view, QWebViewFactory::Hint hint) const
  QWebViewPrivate *create(
      const QString &key,
      QWebView *view,
      QWebViewFactory::Hint hint) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQWebViewPluginCall0 call = reinterpret_cast<CuteQWebViewPluginCall0>(taken[0]);
      void * given = call(this, &key, view, static_cast<int>(hint), &handled);
      if (handled) return static_cast<QWebViewPrivate *>(given);
    }
    return {};
  }

  //  void QWebViewPlugin::prepare() const
  void prepare() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQWebViewPluginCall1 call = reinterpret_cast<CuteQWebViewPluginCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QWebViewPlugin::prepare();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQWebViewPluginCall2 call = reinterpret_cast<CuteQWebViewPluginCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQWebViewPluginCall3 call = reinterpret_cast<CuteQWebViewPluginCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQWebViewPluginCall4 call = reinterpret_cast<CuteQWebViewPluginCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQWebViewPluginCall5 call = reinterpret_cast<CuteQWebViewPluginCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQWebViewPluginCall6 call = reinterpret_cast<CuteQWebViewPluginCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQWebViewPluginCall7 call = reinterpret_cast<CuteQWebViewPluginCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQWebViewPluginCall8 call = reinterpret_cast<CuteQWebViewPluginCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QWebViewPlugin::metaObject();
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
    return QWebViewPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWebViewPlugin::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QWebViewPlugin10metaObjectEv(
    const QWebViewPlugin *self) {
  return self->metaObject();
}

//  void *QWebViewPlugin::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QWebViewPlugin11qt_metacastEPKc(
    QWebViewPlugin *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWebViewPlugin::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QWebViewPlugin11qt_metacallEN11QMetaObject4CallEiPPv(
    QWebViewPlugin *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWebViewPlugin::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QWebViewPlugin2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWebViewPlugin::tr(s, c, n));
}

//  QWebViewPlugin::QWebViewPlugin(QObject *parent)
extern "C" Q_DECL_EXPORT
QWebViewPlugin *ritual_ZN14QWebViewPluginC1EP7QObject(QObject *parent) {
  return new CuteQWebViewPlugin(parent);
}

//  QWebViewPlugin::~QWebViewPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWebViewPluginD1Ev(QWebViewPlugin *self) {
  delete self;
}

//  QWebViewPrivate *QWebViewPlugin::create(const QString &key, QWebView
//      *view, QWebViewFactory::Hint hint) const
extern "C" Q_DECL_EXPORT
QWebViewPrivate *ritual_ZNK14QWebViewPlugin6createERK7QStringP8QWebViewN15QWebViewFactory4HintE(
    const QWebViewPlugin *self,
    const QString *key,
    QWebView *view,
    QWebViewFactory::Hint hint) {
  return self->create(*key, view, hint);
}

//  void QWebViewPlugin::prepare() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QWebViewPlugin7prepareEv(const QWebViewPlugin *self) {
  self->prepare();
}

//  a Python function taken by a CuteQWebViewPlugin, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWebViewPlugin(
    QWebViewPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWebViewPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for QWebViewPlugin, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWebViewPlugin() {
  return &QWebViewPlugin::staticMetaObject;
}

//  void QWebViewPlugin::prepare() const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK14QWebViewPlugin7prepareEv(const QWebViewPlugin *self) {
  self->QWebViewPlugin::prepare();
}
