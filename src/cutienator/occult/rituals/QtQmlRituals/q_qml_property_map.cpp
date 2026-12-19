//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlpropertymap.h, Qt 6.12.0. Edited by hand on 2026-11-25: added
//  by hand, instances of templates of the class: 1. Edited by hand on
//  2026-12-19 (the ledger's P131): a map of a class of Python is made on
//  the extra method list of its class, and answers for its properties.
//  Kept as it is when the generator runs again.
#include <QtQml/QtQml>
#include <QtQml/qqmlpropertymap.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  Only a class built on QQmlPropertyMap may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQmlPropertyMap : QQmlPropertyMap {
  using QQmlPropertyMap::updateValue;
};

//  A QQmlPropertyMap that Python can take functions over in. Every QQmlPropertyMap
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QVariant * (*CuteQQmlPropertyMapCall0)(const void *, const QString *, const QVariant *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlPropertyMapCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlPropertyMapCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlPropertyMapCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlPropertyMapCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlPropertyMapCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlPropertyMapCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlPropertyMapCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  By hand on 2026-12-19 (the ledger's P131): the extra method list of
//  the class of Python a map is being made of. Qt's constructor for
//  derived classes takes the address of 'DerivedType::staticMetaObject',
//  the method list moc wrote; that of CuteMapOfClass gives this list,
//  made as the class of Python was. Set on the thread making the map,
//  just before Qt reads it.
static thread_local const QMetaObject *cuteMapClassList = nullptr;

struct CuteMapClassList {
  const QMetaObject *operator&() const { return cuteMapClassList; }
};

struct CuteMapOfClass {
  static constexpr CuteMapClassList staticMetaObject{};
};

class CuteQQmlPropertyMap : public QQmlPropertyMap {
public:
  using QQmlPropertyMap::QQmlPropertyMap;
  void *taken[8] = {};

  //  By hand on 2026-12-19 (P131): a map of a class of Python, made as
  //  a class moc wrote makes one, by Qt's constructor for derived
  //  classes: what is put into the map stands after the signals, slots
  //  and properties of the list, so a signal of a program hides none of
  //  it. 'list' is handed to that constructor as the method list of
  //  the class.
  CuteQQmlPropertyMap(const QMetaObject *list, QObject *parent)
      : QQmlPropertyMap(cuteOnList(list), parent) {
    cuteMadeOnList = true;
  }
  bool cuteMadeOnList = false;

  static CuteMapOfClass *cuteOnList(const QMetaObject *list) {
    cuteMapClassList = list;
    return nullptr;
  }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QQmlPropertyMap11updateValueERK7QStringRK8QVariant")) {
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

  //  QVariant QQmlPropertyMap::updateValue(const QString &key, const
  //      QVariant &input)
  QVariant updateValue(const QString &key, const QVariant &input) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlPropertyMapCall0 call = reinterpret_cast<CuteQQmlPropertyMapCall0>(taken[0]);
      const QVariant * given = call(this, &key, &input, &handled);
      if (handled && given) return *given;
    }
    return QQmlPropertyMap::updateValue(key, input);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlPropertyMapCall1 call = reinterpret_cast<CuteQQmlPropertyMapCall1>(taken[1]);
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
      CuteQQmlPropertyMapCall2 call = reinterpret_cast<CuteQQmlPropertyMapCall2>(taken[2]);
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
      CuteQQmlPropertyMapCall3 call = reinterpret_cast<CuteQQmlPropertyMapCall3>(taken[3]);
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
      CuteQQmlPropertyMapCall4 call = reinterpret_cast<CuteQQmlPropertyMapCall4>(taken[4]);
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
      CuteQQmlPropertyMapCall5 call = reinterpret_cast<CuteQQmlPropertyMapCall5>(taken[5]);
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
      CuteQQmlPropertyMapCall6 call = reinterpret_cast<CuteQQmlPropertyMapCall6>(taken[6]);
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
      CuteQQmlPropertyMapCall7 call = reinterpret_cast<CuteQQmlPropertyMapCall7>(taken[7]);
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
    //  By hand on 2026-12-19 (P131): a map made on the list of its class
    //  tells Qt the map's own list, built on that one.
    if (cuteMadeOnList)
      return QQmlPropertyMap::metaObject();
    return cuteClassMeta ? cuteClassMeta : QQmlPropertyMap::metaObject();
  }
  //  By hand on 2026-12-19 (P131): the function reading and writing the
  //  properties of the list (cuteMetaProperty of cute_slot_object),
  //  handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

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
    //  By hand on 2026-12-19 (P131): the function of the properties,
    //  and each read and write of one of the list handed to it; the
    //  map answers for what was put into it before asking this.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
    //  By hand on 2026-12-19 (P131): what the map adds after the list
    //  goes to Qt.
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke
        && cuteIndex < cuteClassMeta->methodCount()) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QQmlPropertyMap::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlPropertyMap::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QQmlPropertyMap10metaObjectEv(
    const QQmlPropertyMap *self) {
  return self->metaObject();
}

//  void *QQmlPropertyMap::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QQmlPropertyMap11qt_metacastEPKc(
    QQmlPropertyMap *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlPropertyMap::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QQmlPropertyMap11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlPropertyMap *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlPropertyMap::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QQmlPropertyMap2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlPropertyMap::tr(s, c, n));
}


#if QT_DEPRECATED_SINCE(6, 11)
//  QQmlPropertyMap::QQmlPropertyMap(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlPropertyMap *ritual_ZN15QQmlPropertyMapC1EP7QObject(QObject *parent) {
  return new CuteQQmlPropertyMap(parent);
}
#endif  // QT_DEPRECATED_SINCE(6, 11)

//  QQmlPropertyMap *QQmlPropertyMap::create(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlPropertyMap *ritual_ZN15QQmlPropertyMap6createEP7QObject(
    QObject *parent) {
  return QQmlPropertyMap::create(parent);
}

//  QQmlPropertyMap::~QQmlPropertyMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlPropertyMapD1Ev(QQmlPropertyMap *self) {
  delete self;
}

//  QVariant QQmlPropertyMap::value(const QString &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QQmlPropertyMap5valueERK7QString(
    const QQmlPropertyMap *self,
    const QString *key) {
  return new QVariant(self->value(*key));
}

//  void QQmlPropertyMap::insert(const QString &key, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlPropertyMap6insertERK7QStringRK8QVariant(
    QQmlPropertyMap *self,
    const QString *key,
    const QVariant *value) {
  self->insert(*key, *value);
}

//  void QQmlPropertyMap::insert(const QVariantHash &values)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlPropertyMap6insertERK5QHashI7QString8QVariantE(
    QQmlPropertyMap *self,
    const QHash<QString, QVariant> *values) {
  self->insert(*values);
}

//  void QQmlPropertyMap::clear(const QString &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlPropertyMap5clearERK7QString(
    QQmlPropertyMap *self,
    const QString *key) {
  self->clear(*key);
}

//  void QQmlPropertyMap::freeze()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlPropertyMap6freezeEv(QQmlPropertyMap *self) {
  self->freeze();
}

//  QStringList QQmlPropertyMap::keys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QQmlPropertyMap4keysEv(
    const QQmlPropertyMap *self) {
  return new QList<QString>(self->keys());
}

//  int QQmlPropertyMap::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlPropertyMap5countEv(const QQmlPropertyMap *self) {
  return self->count();
}

//  int QQmlPropertyMap::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlPropertyMap4sizeEv(const QQmlPropertyMap *self) {
  return self->size();
}

//  bool QQmlPropertyMap::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlPropertyMap7isEmptyEv(const QQmlPropertyMap *self) {
  return self->isEmpty();
}

//  bool QQmlPropertyMap::contains(const QString &key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlPropertyMap8containsERK7QString(
    const QQmlPropertyMap *self,
    const QString *key) {
  return self->contains(*key);
}

//  QVariant &QQmlPropertyMap::operator[](const QString &key)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN15QQmlPropertyMapixERK7QString(
    QQmlPropertyMap *self,
    const QString *key) {
  return &(self->operator[](*key));
}

//  QVariant QQmlPropertyMap::operator[](const QString &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QQmlPropertyMapixERK7QString(
    const QQmlPropertyMap *self,
    const QString *key) {
  return new QVariant(self->operator[](*key));
}

//  void QQmlPropertyMap::valueChanged(const QString &key, const QVariant
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlPropertyMap12valueChangedERK7QStringRK8QVariant(
    QQmlPropertyMap *self,
    const QString *key,
    const QVariant *value) {
  self->valueChanged(*key, *value);
}

//  QVariant QQmlPropertyMap::updateValue(const QString &key, const QVariant
//      &input)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN15QQmlPropertyMap11updateValueERK7QStringRK8QVariant(
    QQmlPropertyMap *self,
    const QString *key,
    const QVariant *input) {
  return new QVariant(self->updateValue(*key, *input));
}




//  a Python function taken by a CuteQQmlPropertyMap, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlPropertyMap(
    QQmlPropertyMap *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlPropertyMap *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlPropertyMap, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlPropertyMap() {
  return &QQmlPropertyMap::staticMetaObject;
}

//  By hand on 2026-12-19 (the ledger's P131): a map of a class of
//  Python, made on 'list', the extra method list of that class, as Qt's
//  constructor for derived classes makes one; see CuteQQmlPropertyMap.
extern "C" Q_DECL_EXPORT
QQmlPropertyMap *ritual_cute_qml_property_map_of_class(
    const QMetaObject *list,
    QObject *parent) {
  return new CuteQQmlPropertyMap(list, parent);
}

//  QVariant QQmlPropertyMap::updateValue(const QString &key, const QVariant
//      &input)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN15QQmlPropertyMap11updateValueERK7QStringRK8QVariant(
    QQmlPropertyMap *self,
    const QString *key,
    const QVariant *input) {
  return new QVariant(
      static_cast<OwnQQmlPropertyMap *>(self)->OwnQQmlPropertyMap::updateValue(
          *key,
          *input));
}

//  QQmlPropertyMap::QQmlPropertyMap<QQmlPropertyMap>(QQmlPropertyMap
//      *derived, QObject *parentObj)
extern "C" Q_DECL_EXPORT
QQmlPropertyMap * ritual_ZN15QQmlPropertyMapC2IS_EEPT_P7QObject(
    QQmlPropertyMap *derived,
    QObject *parentObj) {
  return new QQmlPropertyMap(derived, parentObj);
}
