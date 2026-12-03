//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgcontextplugin_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgcontextplugin_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QSGContextPlugin that Python can take functions over in. Every QSGContextPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QString> * (*CuteQSGContextPluginCall0)(const void *, int *);
typedef void * (*CuteQSGContextPluginCall1)(const void *, const QImage *, int *);
typedef void * (*CuteQSGContextPluginCall2)(const void *, int *);
typedef void * (*CuteQSGContextPluginCall3)(const void *, const QString *, int *);
typedef int (*CuteQSGContextPluginCall4)(const void *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSGContextPluginCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSGContextPluginCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGContextPluginCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGContextPluginCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGContextPluginCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGContextPluginCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGContextPluginCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSGContextPlugin : public QSGContextPlugin {
public:
  using QSGContextPlugin::QSGContextPlugin;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK17QFactoryInterface4keysEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGContextFactoryInterface29createTextureFactoryFromImageERK6QImage")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGContextFactoryInterface19createWindowManagerEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QSGContextFactoryInterface6createERK7QString")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QSGContextFactoryInterface5flagsERK7QString")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QStringList QSGContextPlugin::keys() const
  QStringList keys() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall0 cuteCall = reinterpret_cast<CuteQSGContextPluginCall0>(taken[0]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }

  //  QQuickTextureFactory
  //      *QSGContextPlugin::createTextureFactoryFromImage(const QImage
  //      &a0)
  QQuickTextureFactory *createTextureFactoryFromImage(
      const QImage &a0) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall1 cuteCall = reinterpret_cast<CuteQSGContextPluginCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return static_cast<QQuickTextureFactory *>(cuteGiven);
    }
    return QSGContextPlugin::createTextureFactoryFromImage(a0);
  }

  //  QSGRenderLoop *QSGContextPlugin::createWindowManager()
  QSGRenderLoop *createWindowManager() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall2 cuteCall = reinterpret_cast<CuteQSGContextPluginCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGRenderLoop *>(cuteGiven);
    }
    return QSGContextPlugin::createWindowManager();
  }

  //  QSGContext *QSGContextFactoryInterface::create(const QString &key)
  //      const
  QSGContext *create(const QString &key) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall3 cuteCall = reinterpret_cast<CuteQSGContextPluginCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &key, &cuteHandled);
      if (cuteHandled) return static_cast<QSGContext *>(cuteGiven);
    }
    return nullptr;
  }

  //  Flags QSGContextFactoryInterface::flags(const QString &key) const
  QSGContextFactoryInterface::Flags flags(
      const QString &key) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall4 cuteCall = reinterpret_cast<CuteQSGContextPluginCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &key, &cuteHandled);
      if (cuteHandled) return QFlags<QSGContextFactoryInterface::Flag>::fromInt(cuteGiven);
    }
    return QSGContextFactoryInterface::Flags();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall5 cuteCall = reinterpret_cast<CuteQSGContextPluginCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall6 cuteCall = reinterpret_cast<CuteQSGContextPluginCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall7 cuteCall = reinterpret_cast<CuteQSGContextPluginCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall8 cuteCall = reinterpret_cast<CuteQSGContextPluginCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall9 cuteCall = reinterpret_cast<CuteQSGContextPluginCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall10 cuteCall = reinterpret_cast<CuteQSGContextPluginCall10>(taken[10]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSGContextPluginCall11 cuteCall = reinterpret_cast<CuteQSGContextPluginCall11>(taken[11]);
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
    return cuteClassMeta ? cuteClassMeta : QSGContextPlugin::metaObject();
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
    return QSGContextPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSGContextPlugin::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QSGContextPlugin10metaObjectEv(
    const QSGContextPlugin *self) {
  return self->metaObject();
}

//  void *QSGContextPlugin::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QSGContextPlugin11qt_metacastEPKc(
    QSGContextPlugin *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSGContextPlugin::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QSGContextPlugin11qt_metacallEN11QMetaObject4CallEiPPv(
    QSGContextPlugin *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSGContextPlugin::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QSGContextPlugin2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSGContextPlugin::tr(s, c, n));
}

//  QSGContextPlugin::~QSGContextPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGContextPluginD1Ev(QSGContextPlugin *self) {
  delete self;
}

//  QStringList QSGContextPlugin::keys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK16QSGContextPlugin4keysEv(
    const QSGContextPlugin *self) {
  return new QList<QString>(self->keys());
}

//  QQuickTextureFactory
//      *QSGContextPlugin::createTextureFactoryFromImage(const QImage &a0)
extern "C" Q_DECL_EXPORT
QQuickTextureFactory *ritual_ZN16QSGContextPlugin29createTextureFactoryFromImageERK6QImage(
    QSGContextPlugin *self,
    const QImage *a0) {
  return self->createTextureFactoryFromImage(*a0);
}

//  QSGRenderLoop *QSGContextPlugin::createWindowManager()
extern "C" Q_DECL_EXPORT
QSGRenderLoop *ritual_ZN16QSGContextPlugin19createWindowManagerEv(
    QSGContextPlugin *self) {
  return self->createWindowManager();
}

//  QSGContextPlugin as the QSGContextFactoryInterface it is built on
extern "C" Q_DECL_EXPORT
QSGContextFactoryInterface *ritual_cast_QSGContextPlugin_QSGContextFactoryInterface(
    QSGContextPlugin *self) {
  return static_cast<QSGContextFactoryInterface *>(self);
}

//  a Python function taken by a CuteQSGContextPlugin, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGContextPlugin(
    QSGContextPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGContextPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for QSGContextPlugin, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSGContextPlugin() {
  return &QSGContextPlugin::staticMetaObject;
}

//  QQuickTextureFactory
//      *QSGContextPlugin::createTextureFactoryFromImage(const QImage &a0)
extern "C" Q_DECL_EXPORT
QQuickTextureFactory *ritual_own_ZN16QSGContextPlugin29createTextureFactoryFromImageERK6QImage(
    QSGContextPlugin *self,
    const QImage *a0) {
  return self->QSGContextPlugin::createTextureFactoryFromImage(*a0);
}

//  QSGRenderLoop *QSGContextPlugin::createWindowManager()
extern "C" Q_DECL_EXPORT
QSGRenderLoop *ritual_own_ZN16QSGContextPlugin19createWindowManagerEv(
    QSGContextPlugin *self) {
  return self->QSGContextPlugin::createWindowManager();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGContextPlugin::QSGContextPlugin(QObject *parent)
extern "C" Q_DECL_EXPORT
QSGContextPlugin *ritual_ZN16QSGContextPluginC1EP7QObject(QObject *parent) {
  return new CuteQSGContextPlugin(parent);
}
