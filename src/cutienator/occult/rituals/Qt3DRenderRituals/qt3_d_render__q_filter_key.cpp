//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qfilterkey.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qfilterkey.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DRender::QFilterKey that Python can take functions over in. Every Qt3DRender::QFilterKey
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QFilterKeyCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QFilterKeyCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QFilterKeyCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QFilterKeyCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QFilterKeyCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QFilterKeyCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QFilterKeyCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QFilterKey : public Qt3DRender::QFilterKey {
public:
  using Qt3DRender::QFilterKey::QFilterKey;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QFilterKeyCall0 call = reinterpret_cast<CuteQt3DRender_QFilterKeyCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QFilterKeyCall1 call = reinterpret_cast<CuteQt3DRender_QFilterKeyCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QFilterKeyCall2 call = reinterpret_cast<CuteQt3DRender_QFilterKeyCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_QFilterKeyCall3 call = reinterpret_cast<CuteQt3DRender_QFilterKeyCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DRender_QFilterKeyCall4 call = reinterpret_cast<CuteQt3DRender_QFilterKeyCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DRender_QFilterKeyCall5 call = reinterpret_cast<CuteQt3DRender_QFilterKeyCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DRender_QFilterKeyCall6 call = reinterpret_cast<CuteQt3DRender_QFilterKeyCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QFilterKey::metaObject();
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
    return Qt3DRender::QFilterKey::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QFilterKey::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender10QFilterKey10metaObjectEv(
    const Qt3DRender::QFilterKey *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QFilterKey::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender10QFilterKey11qt_metacastEPKc(
    Qt3DRender::QFilterKey *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QFilterKey::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender10QFilterKey11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QFilterKey *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QFilterKey::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender10QFilterKey2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QFilterKey::tr(s, c, n));
}

//  Qt3DRender::QFilterKey::QFilterKey(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QFilterKey *ritual_ZN10Qt3DRender10QFilterKeyC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QFilterKey(parent);
}

//  Qt3DRender::QFilterKey::~QFilterKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QFilterKeyD1Ev(Qt3DRender::QFilterKey *self) {
  delete self;
}

//  QVariant Qt3DRender::QFilterKey::value() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK10Qt3DRender10QFilterKey5valueEv(
    const Qt3DRender::QFilterKey *self) {
  return new QVariant(self->value());
}

//  QString Qt3DRender::QFilterKey::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender10QFilterKey4nameEv(
    const Qt3DRender::QFilterKey *self) {
  return new QString(self->name());
}

//  void Qt3DRender::QFilterKey::setValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QFilterKey8setValueERK8QVariant(
    Qt3DRender::QFilterKey *self,
    const QVariant *value) {
  self->setValue(*value);
}

//  void Qt3DRender::QFilterKey::setName(const QString &customType)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QFilterKey7setNameERK7QString(
    Qt3DRender::QFilterKey *self,
    const QString *customType) {
  self->setName(*customType);
}

//  void Qt3DRender::QFilterKey::nameChanged(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QFilterKey11nameChangedERK7QString(
    Qt3DRender::QFilterKey *self,
    const QString *name) {
  self->nameChanged(*name);
}

//  void Qt3DRender::QFilterKey::valueChanged(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QFilterKey12valueChangedERK8QVariant(
    Qt3DRender::QFilterKey *self,
    const QVariant *value) {
  self->valueChanged(*value);
}

//  QFilterKeyPrivate *Qt3DRender::QFilterKey::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QFilterKeyPrivate *ritual_ZN10Qt3DRender10QFilterKey6d_funcEv(
    Qt3DRender::QFilterKey *self) {
  return self->d_func();
}

//  const QFilterKeyPrivate *Qt3DRender::QFilterKey::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QFilterKeyPrivate *ritual_ZNK10Qt3DRender10QFilterKey6d_funcEv(
    const Qt3DRender::QFilterKey *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DRender_QFilterKey, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QFilterKey(
    Qt3DRender::QFilterKey *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QFilterKey *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QFilterKey, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QFilterKey() {
  return &Qt3DRender::QFilterKey::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<Qt3DRender::QFilterKey *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QFilterKey *> *ritual_list_make_Qt3DRender__QFilterKey_ptr() {
  return new QList<Qt3DRender::QFilterKey *>();
}

//  void QList<Qt3DRender::QFilterKey *>::append(const Qt3DRender::QFilterKey
//      * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QFilterKey_ptr(
    QList<Qt3DRender::QFilterKey *> *self,
    Qt3DRender::QFilterKey *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DRender::QFilterKey *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QFilterKey_ptr(
    const QList<Qt3DRender::QFilterKey *> *self) {
  return self->size();
}

//  const Qt3DRender::QFilterKey * &QList<Qt3DRender::QFilterKey
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QFilterKey *ritual_list_at_Qt3DRender__QFilterKey_ptr(
    const QList<Qt3DRender::QFilterKey *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DRender::QFilterKey *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QFilterKey_ptr(
    QList<Qt3DRender::QFilterKey *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DRender::QFilterKey *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QFilterKey_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QFilterKey *>>());
}

//  the QMetaSequence of QList<Qt3DRender::QFilterKey *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QFilterKey_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QFilterKey *>>());
}
