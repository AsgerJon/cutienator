//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectsettingsstore.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtRemoteObjects/qremoteobjectsettingsstore.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QRemoteObjectSettingsStore that Python can take functions over in. Every QRemoteObjectSettingsStore
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRemoteObjectSettingsStoreCall0)(const void *, const QString *, const QByteArray *, const QList<QVariant> *, int *);
typedef const QList<QVariant> * (*CuteQRemoteObjectSettingsStoreCall1)(const void *, const QString *, const QByteArray *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectSettingsStoreCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectSettingsStoreCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSettingsStoreCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSettingsStoreCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSettingsStoreCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSettingsStoreCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSettingsStoreCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectSettingsStore : public QRemoteObjectSettingsStore {
public:
  using QRemoteObjectSettingsStore::QRemoteObjectSettingsStore;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN35QRemoteObjectAbstractPersistedStore14savePropertiesERK7QStringRK10QByteArrayRK5QListI8QVariantE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QRemoteObjectAbstractPersistedStore17restorePropertiesERK7QStringRK10QByteArray")) {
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

  //  void QRemoteObjectSettingsStore::saveProperties(const QString
  //      &repName, const QByteArray &repSig, const QVariantList &values)
  void saveProperties(
      const QString &repName,
      const QByteArray &repSig,
      const QVariantList &values) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRemoteObjectSettingsStoreCall0 cuteCall = reinterpret_cast<CuteQRemoteObjectSettingsStoreCall0>(taken[0]);
      cuteCall(this, &repName, &repSig, &values, &cuteHandled);
      if (cuteHandled) return;
    }
    QRemoteObjectSettingsStore::saveProperties(repName, repSig, values);
  }

  //  QVariantList QRemoteObjectSettingsStore::restoreProperties(const
  //      QString &repName, const QByteArray &repSig)
  QVariantList restoreProperties(
      const QString &repName,
      const QByteArray &repSig) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRemoteObjectSettingsStoreCall1 cuteCall = reinterpret_cast<CuteQRemoteObjectSettingsStoreCall1>(taken[1]);
      const QList<QVariant> * cuteGiven = cuteCall(this, &repName, &repSig, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRemoteObjectSettingsStore::restoreProperties(repName, repSig);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRemoteObjectSettingsStoreCall2 cuteCall = reinterpret_cast<CuteQRemoteObjectSettingsStoreCall2>(taken[2]);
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
      CuteQRemoteObjectSettingsStoreCall3 cuteCall = reinterpret_cast<CuteQRemoteObjectSettingsStoreCall3>(taken[3]);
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
      CuteQRemoteObjectSettingsStoreCall4 cuteCall = reinterpret_cast<CuteQRemoteObjectSettingsStoreCall4>(taken[4]);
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
      CuteQRemoteObjectSettingsStoreCall5 cuteCall = reinterpret_cast<CuteQRemoteObjectSettingsStoreCall5>(taken[5]);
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
      CuteQRemoteObjectSettingsStoreCall6 cuteCall = reinterpret_cast<CuteQRemoteObjectSettingsStoreCall6>(taken[6]);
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
      CuteQRemoteObjectSettingsStoreCall7 cuteCall = reinterpret_cast<CuteQRemoteObjectSettingsStoreCall7>(taken[7]);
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
      CuteQRemoteObjectSettingsStoreCall8 cuteCall = reinterpret_cast<CuteQRemoteObjectSettingsStoreCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QRemoteObjectSettingsStore::metaObject();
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
    return QRemoteObjectSettingsStore::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRemoteObjectSettingsStore::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK26QRemoteObjectSettingsStore10metaObjectEv(
    const QRemoteObjectSettingsStore *self) {
  return self->metaObject();
}

//  void *QRemoteObjectSettingsStore::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN26QRemoteObjectSettingsStore11qt_metacastEPKc(
    QRemoteObjectSettingsStore *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRemoteObjectSettingsStore::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QRemoteObjectSettingsStore11qt_metacallEN11QMetaObject4CallEiPPv(
    QRemoteObjectSettingsStore *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRemoteObjectSettingsStore::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QRemoteObjectSettingsStore2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRemoteObjectSettingsStore::tr(s, c, n));
}

//  QRemoteObjectSettingsStore::QRemoteObjectSettingsStore(QObject *parent)
extern "C" Q_DECL_EXPORT
QRemoteObjectSettingsStore *ritual_ZN26QRemoteObjectSettingsStoreC1EP7QObject(
    QObject *parent) {
  return new CuteQRemoteObjectSettingsStore(parent);
}

//  QRemoteObjectSettingsStore::~QRemoteObjectSettingsStore()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectSettingsStoreD1Ev(
    QRemoteObjectSettingsStore *self) {
  delete self;
}

//  void QRemoteObjectSettingsStore::saveProperties(const QString &repName,
//      const QByteArray &repSig, const QVariantList &values)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectSettingsStore14savePropertiesERK7QStringRK10QByteArrayRK5QListI8QVariantE(
    QRemoteObjectSettingsStore *self,
    const QString *repName,
    const QByteArray *repSig,
    const QList<QVariant> *values) {
  self->saveProperties(*repName, *repSig, *values);
}

//  QVariantList QRemoteObjectSettingsStore::restoreProperties(const QString
//      &repName, const QByteArray &repSig)
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_ZN26QRemoteObjectSettingsStore17restorePropertiesERK7QStringRK10QByteArray(
    QRemoteObjectSettingsStore *self,
    const QString *repName,
    const QByteArray *repSig) {
  return new QList<QVariant>(self->restoreProperties(*repName, *repSig));
}

//  QRemoteObjectSettingsStorePrivate *QRemoteObjectSettingsStore::d_func()
extern "C" Q_DECL_EXPORT
QRemoteObjectSettingsStorePrivate *ritual_ZN26QRemoteObjectSettingsStore6d_funcEv(
    QRemoteObjectSettingsStore *self) {
  return self->d_func();
}

//  const QRemoteObjectSettingsStorePrivate
//      *QRemoteObjectSettingsStore::d_func() const
extern "C" Q_DECL_EXPORT
const QRemoteObjectSettingsStorePrivate *ritual_ZNK26QRemoteObjectSettingsStore6d_funcEv(
    const QRemoteObjectSettingsStore *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQRemoteObjectSettingsStore, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectSettingsStore(
    QRemoteObjectSettingsStore *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectSettingsStore *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectSettingsStore, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectSettingsStore() {
  return &QRemoteObjectSettingsStore::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QRemoteObjectSettingsStore::saveProperties(const QString &repName,
//      const QByteArray &repSig, const QVariantList &values)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QRemoteObjectSettingsStore14savePropertiesERK7QStringRK10QByteArrayRK5QListI8QVariantE(
    QRemoteObjectSettingsStore *self,
    const QString *repName,
    const QByteArray *repSig,
    const QList<QVariant> *values) {
  self->QRemoteObjectSettingsStore::saveProperties(
      *repName,
      *repSig,
      *values);
}

//  QVariantList QRemoteObjectSettingsStore::restoreProperties(const QString
//      &repName, const QByteArray &repSig)
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_own_ZN26QRemoteObjectSettingsStore17restorePropertiesERK7QStringRK10QByteArray(
    QRemoteObjectSettingsStore *self,
    const QString *repName,
    const QByteArray *repSig) {
  return new QList<QVariant>(
      self->QRemoteObjectSettingsStore::restoreProperties(
          *repName,
          *repSig));
}
