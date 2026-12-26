//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgesture.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtCore/qset.h>
#include <iterator>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>
#if !defined(QT_NO_GESTURES)
#include <QtWidgets/qgesture.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QGesture that Python can take functions over in. Every QGesture
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGestureCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGestureCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGestureCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGestureCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGestureCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGestureCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGestureCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGesture : public QGesture {
public:
  using QGesture::QGesture;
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
      CuteQGestureCall0 call = reinterpret_cast<CuteQGestureCall0>(taken[0]);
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
      CuteQGestureCall1 call = reinterpret_cast<CuteQGestureCall1>(taken[1]);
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
      CuteQGestureCall2 call = reinterpret_cast<CuteQGestureCall2>(taken[2]);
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
      CuteQGestureCall3 call = reinterpret_cast<CuteQGestureCall3>(taken[3]);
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
      CuteQGestureCall4 call = reinterpret_cast<CuteQGestureCall4>(taken[4]);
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
      CuteQGestureCall5 call = reinterpret_cast<CuteQGestureCall5>(taken[5]);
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
      CuteQGestureCall6 call = reinterpret_cast<CuteQGestureCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QGesture::metaObject();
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
    return QGesture::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGesture::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8QGesture10metaObjectEv(const QGesture *self) {
  return self->metaObject();
}

//  void *QGesture::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QGesture11qt_metacastEPKc(QGesture *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGesture::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QGesture11qt_metacallEN11QMetaObject4CallEiPPv(
    QGesture *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGesture::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8QGesture2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QGesture::tr(s, c, n));
}



//  QGesture::QGesture(QObject *parent)
extern "C" Q_DECL_EXPORT
QGesture *ritual_ZN8QGestureC1EP7QObject(QObject *parent) {
  return new CuteQGesture(parent);
}

//  QGesture::~QGesture()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QGestureD1Ev(QGesture *self) {
  delete self;
}

//  Qt::GestureType QGesture::gestureType() const
extern "C" Q_DECL_EXPORT
Qt::GestureType ritual_ZNK8QGesture11gestureTypeEv(const QGesture *self) {
  return self->gestureType();
}

//  Qt::GestureState QGesture::state() const
extern "C" Q_DECL_EXPORT
Qt::GestureState ritual_ZNK8QGesture5stateEv(const QGesture *self) {
  return self->state();
}

//  QPointF QGesture::hotSpot() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK8QGesture7hotSpotEv(const QGesture *self) {
  return new QPointF(self->hotSpot());
}

//  void QGesture::setHotSpot(const QPointF &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QGesture10setHotSpotERK7QPointF(
    QGesture *self,
    const QPointF *value) {
  self->setHotSpot(*value);
}

//  bool QGesture::hasHotSpot() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QGesture10hasHotSpotEv(const QGesture *self) {
  return self->hasHotSpot();
}

//  void QGesture::unsetHotSpot()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QGesture12unsetHotSpotEv(QGesture *self) {
  self->unsetHotSpot();
}

//  void QGesture::setGestureCancelPolicy(GestureCancelPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QGesture22setGestureCancelPolicyENS_19GestureCancelPolicyE(
    QGesture *self,
    QGesture::GestureCancelPolicy policy) {
  self->setGestureCancelPolicy(policy);
}

//  GestureCancelPolicy QGesture::gestureCancelPolicy() const
extern "C" Q_DECL_EXPORT
QGesture::GestureCancelPolicy ritual_ZNK8QGesture19gestureCancelPolicyEv(
    const QGesture *self) {
  return self->gestureCancelPolicy();
}


//  a Python function taken by a CuteQGesture, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGesture(QGesture *self, const char *key, void *call) {
  return static_cast<CuteQGesture *>(self)->take(key, call);
}

//  the method list moc wrote for QGesture, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGesture() {
  return &QGesture::staticMetaObject;
}

//  QList<QGesture *>::QList()
extern "C" Q_DECL_EXPORT
QList<QGesture *> *ritual_list_make_QGesture_ptr() {
  return new QList<QGesture *>();
}

//  void QList<QGesture *>::append(const QGesture * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGesture_ptr(
    QList<QGesture *> *self,
    QGesture *element) {
  self->append(element);
}

//  qsizetype QList<QGesture *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGesture_ptr(const QList<QGesture *> *self) {
  return self->size();
}

//  const QGesture * &QList<QGesture *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGesture *ritual_list_at_QGesture_ptr(
    const QList<QGesture *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QGesture *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGesture_ptr(QList<QGesture *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_GESTURES)

//  QSet<QGesture *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QGesture *> *ritual_qset_make_QGesture_ptr() {
  return new QSet<QGesture *>();
}

//  void QSet<QGesture *>::insert(const QGesture * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QGesture_ptr(
    QSet<QGesture *> *self,
    QGesture *element) {
  self->insert(element);
}

//  qsizetype QSet<QGesture *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QGesture_ptr(const QSet<QGesture *> *self) {
  return self->size();
}

//  const QGesture * &QSet<QGesture *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QGesture *ritual_qset_at_QGesture_ptr(
    const QSet<QGesture *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QGesture *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QGesture_ptr(QSet<QGesture *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>

#if !defined(QT_NO_GESTURES)

//  QHash<QGesture *, QObject *>: QHash<QGesture *, QObject *>()
extern "C" Q_DECL_EXPORT
QHash<QGesture *, QObject *> *ritual_map_make_QHash_QGesture_ptr_QObject_ptr() {
  return new QHash<QGesture *, QObject *>();
}

//  QHash<QGesture *, QObject *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QGesture_ptr_QObject_ptr(
    QHash<QGesture *, QObject *> *self,
    QGesture *key,
    QObject *value) {
  self->insert(key, value);
}

//  QHash<QGesture *, QObject *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QGesture_ptr_QObject_ptr(
    const QHash<QGesture *, QObject *> *self) {
  return self->size();
}

//  QHash<QGesture *, QObject *>: the key at a place
extern "C" Q_DECL_EXPORT
QGesture *ritual_map_key_QHash_QGesture_ptr_QObject_ptr(
    const QHash<QGesture *, QObject *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QGesture *, QObject *>: the value at a place
extern "C" Q_DECL_EXPORT
QObject *ritual_map_value_QHash_QGesture_ptr_QObject_ptr(
    const QHash<QGesture *, QObject *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QGesture *, QObject *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QGesture_ptr_QObject_ptr(
    const QHash<QGesture *, QObject *> *self,
    QGesture *key) {
  return self->contains(key);
}

//  QHash<QGesture *, QObject *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QObject *ritual_map_get_QHash_QGesture_ptr_QObject_ptr(
    const QHash<QGesture *, QObject *> *self,
    QGesture *key) {
  return self->value(key);
}

//  QHash<QGesture *, QObject *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QGesture_ptr_QObject_ptr(
    QHash<QGesture *, QObject *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  the QMetaType of QList<QGesture *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGesture_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QGesture *>>());
}

//  the QMetaSequence of QList<QGesture *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGesture_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGesture *>>());
}

//  the QMetaType of QSet<QGesture *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QGesture_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QGesture *>>());
}

//  the QMetaSequence of QSet<QGesture *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QGesture_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QGesture *>>());
}

//  the QMetaAssociation of QSet<QGesture *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_qset_meta_association_QGesture_ptr() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QGesture *>>());
}

//  the QMetaType of QHash<QGesture *, QObject *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QGesture_ptr_QObject_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QGesture *, QObject *>>());
}

//  the QMetaAssociation of QHash<QGesture *, QObject *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QGesture_ptr_QObject_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QGesture *, QObject *>>());
}

//  An address of a QGesture and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQGesture {
  QGesture *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQGesture &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QGesture() {
  return new QMetaType(QMetaType::fromType<CuteSaidQGesture>());
}

#endif  // !defined(QT_NO_GESTURES)
