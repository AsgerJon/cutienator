//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvaluetype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQmlGadgetPtrWrapper that Python can take functions over in. Every QQmlGadgetPtrWrapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlGadgetPtrWrapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlGadgetPtrWrapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGadgetPtrWrapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGadgetPtrWrapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGadgetPtrWrapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGadgetPtrWrapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGadgetPtrWrapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlGadgetPtrWrapper : public QQmlGadgetPtrWrapper {
public:
  using QQmlGadgetPtrWrapper::QQmlGadgetPtrWrapper;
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
      CuteQQmlGadgetPtrWrapperCall0 call = reinterpret_cast<CuteQQmlGadgetPtrWrapperCall0>(taken[0]);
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
      CuteQQmlGadgetPtrWrapperCall1 call = reinterpret_cast<CuteQQmlGadgetPtrWrapperCall1>(taken[1]);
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
      CuteQQmlGadgetPtrWrapperCall2 call = reinterpret_cast<CuteQQmlGadgetPtrWrapperCall2>(taken[2]);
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
      CuteQQmlGadgetPtrWrapperCall3 call = reinterpret_cast<CuteQQmlGadgetPtrWrapperCall3>(taken[3]);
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
      CuteQQmlGadgetPtrWrapperCall4 call = reinterpret_cast<CuteQQmlGadgetPtrWrapperCall4>(taken[4]);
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
      CuteQQmlGadgetPtrWrapperCall5 call = reinterpret_cast<CuteQQmlGadgetPtrWrapperCall5>(taken[5]);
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
      CuteQQmlGadgetPtrWrapperCall6 call = reinterpret_cast<CuteQQmlGadgetPtrWrapperCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlGadgetPtrWrapper::metaObject();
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
    return QQmlGadgetPtrWrapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlGadgetPtrWrapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQmlGadgetPtrWrapper10metaObjectEv(
    const QQmlGadgetPtrWrapper *self) {
  return self->metaObject();
}

//  void *QQmlGadgetPtrWrapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQmlGadgetPtrWrapper11qt_metacastEPKc(
    QQmlGadgetPtrWrapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlGadgetPtrWrapper::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQmlGadgetPtrWrapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlGadgetPtrWrapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlGadgetPtrWrapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQmlGadgetPtrWrapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlGadgetPtrWrapper::tr(s, c, n));
}

//  QQmlGadgetPtrWrapper *QQmlGadgetPtrWrapper::instance(QQmlEngine *engine,
//      QMetaType type)
extern "C" Q_DECL_EXPORT
QQmlGadgetPtrWrapper *ritual_ZN20QQmlGadgetPtrWrapper8instanceEP10QQmlEngine9QMetaType(
    QQmlEngine *engine,
    const QMetaType *type) {
  return QQmlGadgetPtrWrapper::instance(engine, *type);
}

//  QQmlGadgetPtrWrapper::QQmlGadgetPtrWrapper(QQmlValueType *valueType,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlGadgetPtrWrapper *ritual_ZN20QQmlGadgetPtrWrapperC1EP13QQmlValueTypeP7QObject(
    QQmlValueType *valueType,
    QObject *parent) {
  return new CuteQQmlGadgetPtrWrapper(valueType, parent);
}

//  QQmlGadgetPtrWrapper::~QQmlGadgetPtrWrapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlGadgetPtrWrapperD1Ev(QQmlGadgetPtrWrapper *self) {
  delete self;
}

//  void QQmlGadgetPtrWrapper::read(QObject *obj, int idx)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlGadgetPtrWrapper4readEP7QObjecti(
    QQmlGadgetPtrWrapper *self,
    QObject *obj,
    int idx) {
  self->read(obj, idx);
}

//  void QQmlGadgetPtrWrapper::write(QObject *obj, int idx,
//      QQmlPropertyData::WriteFlags flags, int internalIndex) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK20QQmlGadgetPtrWrapper5writeEP7QObjecti6QFlagsIN16QQmlPropertyData9WriteFlagEEi(
    const QQmlGadgetPtrWrapper *self,
    QObject *obj,
    int idx,
    int flags,
    int internalIndex) {
  self->write(
      obj,
      idx,
      QFlags<QQmlPropertyData::WriteFlag>::fromInt(flags),
      internalIndex);
}

//  QVariant QQmlGadgetPtrWrapper::value() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QQmlGadgetPtrWrapper5valueEv(
    const QQmlGadgetPtrWrapper *self) {
  return new QVariant(self->value());
}

//  void QQmlGadgetPtrWrapper::setValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlGadgetPtrWrapper8setValueERK8QVariant(
    QQmlGadgetPtrWrapper *self,
    const QVariant *value) {
  self->setValue(*value);
}

//  QMetaType QQmlGadgetPtrWrapper::metaType() const
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZNK20QQmlGadgetPtrWrapper8metaTypeEv(
    const QQmlGadgetPtrWrapper *self) {
  return new QMetaType(self->metaType());
}

//  int QQmlGadgetPtrWrapper::metaCall(QMetaObject::Call type, int id, void
//      **argv)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQmlGadgetPtrWrapper8metaCallEN11QMetaObject4CallEiPPv(
    QQmlGadgetPtrWrapper *self,
    QMetaObject::Call type,
    int id,
    void **argv) {
  return self->metaCall(type, id, argv);
}

//  QMetaProperty QQmlGadgetPtrWrapper::property(int index) const
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_ZNK20QQmlGadgetPtrWrapper8propertyEi(
    const QQmlGadgetPtrWrapper *self,
    int index) {
  return new QMetaProperty(self->property(index));
}

//  QVariant QQmlGadgetPtrWrapper::readOnGadget(const QMetaProperty
//      &property) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QQmlGadgetPtrWrapper12readOnGadgetERK13QMetaProperty(
    const QQmlGadgetPtrWrapper *self,
    const QMetaProperty *property) {
  return new QVariant(self->readOnGadget(*property));
}

//  void QQmlGadgetPtrWrapper::writeOnGadget(const QMetaProperty &property,
//      const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlGadgetPtrWrapper13writeOnGadgetERK13QMetaPropertyRK8QVariant(
    QQmlGadgetPtrWrapper *self,
    const QMetaProperty *property,
    const QVariant *value) {
  self->writeOnGadget(*property, *value);
}

//  void QQmlGadgetPtrWrapper::writeOnGadget(const QMetaProperty &property,
//      QVariant &&value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlGadgetPtrWrapper13writeOnGadgetERK13QMetaPropertyO8QVariant(
    QQmlGadgetPtrWrapper *self,
    const QMetaProperty *property,
    QVariant *value) {
  self->writeOnGadget(*property, std::move(*value));
}

//  const QQmlValueType *QQmlGadgetPtrWrapper::valueType() const
extern "C" Q_DECL_EXPORT
const QQmlValueType *ritual_ZNK20QQmlGadgetPtrWrapper9valueTypeEv(
    const QQmlGadgetPtrWrapper *self) {
  return self->valueType();
}

//  a Python function taken by a CuteQQmlGadgetPtrWrapper, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlGadgetPtrWrapper(
    QQmlGadgetPtrWrapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlGadgetPtrWrapper *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlGadgetPtrWrapper, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlGadgetPtrWrapper() {
  return &QQmlGadgetPtrWrapper::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member void * QQmlGadgetPtrWrapper::m_gadgetPtr
extern "C" Q_DECL_EXPORT
void *ritual_get_20QQmlGadgetPtrWrapper11m_gadgetPtr(
    QQmlGadgetPtrWrapper *self) {
  return self->m_gadgetPtr;
}

//  writes the data member void * QQmlGadgetPtrWrapper::m_gadgetPtr
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlGadgetPtrWrapper11m_gadgetPtr(
    QQmlGadgetPtrWrapper *self,
    void *value) {
  self->m_gadgetPtr = value;
}

//  Added by hand on 2026-11-30: the rituals of QHash<int,
//  QQmlGadgetPtrWrapper *>, which the cute class calls; written as the
//  generator writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QQmlGadgetPtrWrapper *>: QHash<int, QQmlGadgetPtrWrapper *>()
extern "C" Q_DECL_EXPORT
QHash<int, QQmlGadgetPtrWrapper *> *ritual_map_make_QHash_int_QQmlGadgetPtrWrapper_ptr() {
  return new QHash<int, QQmlGadgetPtrWrapper *>();
}

//  QHash<int, QQmlGadgetPtrWrapper *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QQmlGadgetPtrWrapper_ptr(
    QHash<int, QQmlGadgetPtrWrapper *> *self,
    int key,
    QQmlGadgetPtrWrapper *value) {
  self->insert(key, value);
}

//  QHash<int, QQmlGadgetPtrWrapper *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QQmlGadgetPtrWrapper_ptr(
    const QHash<int, QQmlGadgetPtrWrapper *> *self) {
  return self->size();
}

//  QHash<int, QQmlGadgetPtrWrapper *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QQmlGadgetPtrWrapper_ptr(
    const QHash<int, QQmlGadgetPtrWrapper *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QQmlGadgetPtrWrapper *>: the value at a place
extern "C" Q_DECL_EXPORT
QQmlGadgetPtrWrapper *ritual_map_value_QHash_int_QQmlGadgetPtrWrapper_ptr(
    const QHash<int, QQmlGadgetPtrWrapper *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<int, QQmlGadgetPtrWrapper *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QQmlGadgetPtrWrapper_ptr(
    const QHash<int, QQmlGadgetPtrWrapper *> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QQmlGadgetPtrWrapper *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QQmlGadgetPtrWrapper *ritual_map_get_QHash_int_QQmlGadgetPtrWrapper_ptr(
    const QHash<int, QQmlGadgetPtrWrapper *> *self,
    int key) {
  return self->value(key);
}

//  QHash<int, QQmlGadgetPtrWrapper *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QQmlGadgetPtrWrapper_ptr(QHash<int, QQmlGadgetPtrWrapper *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QHash<int, QQmlGadgetPtrWrapper *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QQmlGadgetPtrWrapper_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<int, QQmlGadgetPtrWrapper *>>());
}

//  the QMetaAssociation of QHash<int, QQmlGadgetPtrWrapper *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QQmlGadgetPtrWrapper_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QQmlGadgetPtrWrapper *>>());
}
