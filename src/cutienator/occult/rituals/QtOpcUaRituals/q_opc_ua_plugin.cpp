//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/qopcuaplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtOpcUa/qopcuaplugin.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QOpcUaPlugin that Python can take functions over in. Every QOpcUaPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQOpcUaPluginCall0)(const void *, const QMap<QString, QVariant> *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpcUaPluginCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpcUaPluginCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaPluginCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaPluginCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaPluginCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaPluginCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaPluginCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOpcUaPlugin : public QOpcUaPlugin {
public:
  using QOpcUaPlugin::QOpcUaPlugin;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QOpcUaPlugin12createClientERK4QMapI7QString8QVariantE")) {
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

  //  QOpcUaClient *QOpcUaPlugin::createClient(const QVariantMap
  //      &backendProperties)
  QOpcUaClient *createClient(const QVariantMap &backendProperties) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQOpcUaPluginCall0 cuteCall = reinterpret_cast<CuteQOpcUaPluginCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &backendProperties, &cuteHandled);
      if (cuteHandled) return static_cast<QOpcUaClient *>(cuteGiven);
    }
    return nullptr;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQOpcUaPluginCall1 cuteCall = reinterpret_cast<CuteQOpcUaPluginCall1>(taken[1]);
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
      CuteQOpcUaPluginCall2 cuteCall = reinterpret_cast<CuteQOpcUaPluginCall2>(taken[2]);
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
      CuteQOpcUaPluginCall3 cuteCall = reinterpret_cast<CuteQOpcUaPluginCall3>(taken[3]);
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
      CuteQOpcUaPluginCall4 cuteCall = reinterpret_cast<CuteQOpcUaPluginCall4>(taken[4]);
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
      CuteQOpcUaPluginCall5 cuteCall = reinterpret_cast<CuteQOpcUaPluginCall5>(taken[5]);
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
      CuteQOpcUaPluginCall6 cuteCall = reinterpret_cast<CuteQOpcUaPluginCall6>(taken[6]);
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
      CuteQOpcUaPluginCall7 cuteCall = reinterpret_cast<CuteQOpcUaPluginCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QOpcUaPlugin::metaObject();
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
    return QOpcUaPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QOpcUaPlugin::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QOpcUaPlugin10metaObjectEv(
    const QOpcUaPlugin *self) {
  return self->metaObject();
}

//  void *QOpcUaPlugin::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QOpcUaPlugin11qt_metacastEPKc(
    QOpcUaPlugin *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOpcUaPlugin::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QOpcUaPlugin11qt_metacallEN11QMetaObject4CallEiPPv(
    QOpcUaPlugin *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOpcUaPlugin::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QOpcUaPlugin2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QOpcUaPlugin::tr(s, c, n));
}

//  QOpcUaPlugin::~QOpcUaPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QOpcUaPluginD1Ev(QOpcUaPlugin *self) {
  delete self;
}

//  QOpcUaClient *QOpcUaPlugin::createClient(const QVariantMap
//      &backendProperties)
extern "C" Q_DECL_EXPORT
QOpcUaClient *ritual_ZN12QOpcUaPlugin12createClientERK4QMapI7QString8QVariantE(
    QOpcUaPlugin *self,
    const QMap<QString, QVariant> *backendProperties) {
  return self->createClient(*backendProperties);
}

//  a Python function taken by a CuteQOpcUaPlugin, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpcUaPlugin(
    QOpcUaPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpcUaPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for QOpcUaPlugin, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOpcUaPlugin() {
  return &QOpcUaPlugin::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QOpcUaPlugin::QOpcUaPlugin(QObject *parent)
extern "C" Q_DECL_EXPORT
QOpcUaPlugin *ritual_ZN12QOpcUaPluginC1EP7QObject(QObject *parent) {
  return new CuteQOpcUaPlugin(parent);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QMultiHash<QString, QOpcUaPlugin *>: QMultiHash<QString, QOpcUaPlugin
//      *>()
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QOpcUaPlugin *> *ritual_map_make_QMultiHash_QString_QOpcUaPlugin_ptr() {
  return new QMultiHash<QString, QOpcUaPlugin *>();
}

//  QMultiHash<QString, QOpcUaPlugin *>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiHash_QString_QOpcUaPlugin_ptr(
    QMultiHash<QString, QOpcUaPlugin *> *self,
    const QString *key,
    QOpcUaPlugin *value) {
  self->insert(*key, value);
}

//  QMultiHash<QString, QOpcUaPlugin *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiHash_QString_QOpcUaPlugin_ptr(
    const QMultiHash<QString, QOpcUaPlugin *> *self) {
  return self->size();
}

//  QMultiHash<QString, QOpcUaPlugin *>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMultiHash_QString_QOpcUaPlugin_ptr(
    const QMultiHash<QString, QOpcUaPlugin *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMultiHash<QString, QOpcUaPlugin *>: the value at a place
extern "C" Q_DECL_EXPORT
QOpcUaPlugin *ritual_map_value_QMultiHash_QString_QOpcUaPlugin_ptr(
    const QMultiHash<QString, QOpcUaPlugin *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMultiHash<QString, QOpcUaPlugin *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiHash_QString_QOpcUaPlugin_ptr(
    const QMultiHash<QString, QOpcUaPlugin *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMultiHash<QString, QOpcUaPlugin *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QOpcUaPlugin *ritual_map_get_QMultiHash_QString_QOpcUaPlugin_ptr(
    const QMultiHash<QString, QOpcUaPlugin *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QMultiHash<QString, QOpcUaPlugin *>: ~QMultiHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiHash_QString_QOpcUaPlugin_ptr(
    QMultiHash<QString, QOpcUaPlugin *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMultiHash<QString, QOpcUaPlugin *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiHash_QString_QOpcUaPlugin_ptr() {
  return new QMetaType(QMetaType::fromType<QMultiHash<QString, QOpcUaPlugin *>>());
}

//  the QMetaAssociation of QMultiHash<QString, QOpcUaPlugin *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiHash_QString_QOpcUaPlugin_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiHash<QString, QOpcUaPlugin *>>());
}
