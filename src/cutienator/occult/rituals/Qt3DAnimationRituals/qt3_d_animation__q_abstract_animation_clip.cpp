//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qabstractanimationclip.h, Qt 6.12.0. Changes made here are
//  lost.
#include <Qt3DAnimation/qabstractanimationclip.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DAnimation::QAbstractAnimationClip that Python can take functions over in. Every Qt3DAnimation::QAbstractAnimationClip
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QAbstractAnimationClipCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QAbstractAnimationClipCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationClipCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationClipCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationClipCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationClipCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationClipCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DAnimation_QAbstractAnimationClip : public Qt3DAnimation::QAbstractAnimationClip {
public:
  using Qt3DAnimation::QAbstractAnimationClip::QAbstractAnimationClip;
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
      CuteQt3DAnimation_QAbstractAnimationClipCall0 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipCall0>(taken[0]);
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
      CuteQt3DAnimation_QAbstractAnimationClipCall1 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipCall1>(taken[1]);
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
      CuteQt3DAnimation_QAbstractAnimationClipCall2 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipCall2>(taken[2]);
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
      CuteQt3DAnimation_QAbstractAnimationClipCall3 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipCall3>(taken[3]);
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
      CuteQt3DAnimation_QAbstractAnimationClipCall4 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipCall4>(taken[4]);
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
      CuteQt3DAnimation_QAbstractAnimationClipCall5 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipCall5>(taken[5]);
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
      CuteQt3DAnimation_QAbstractAnimationClipCall6 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DAnimation::QAbstractAnimationClip::metaObject();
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
    return Qt3DAnimation::QAbstractAnimationClip::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DAnimation::QAbstractAnimationClip::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13Qt3DAnimation22QAbstractAnimationClip10metaObjectEv(
    const Qt3DAnimation::QAbstractAnimationClip *self) {
  return self->metaObject();
}

//  void *Qt3DAnimation::QAbstractAnimationClip::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13Qt3DAnimation22QAbstractAnimationClip11qt_metacastEPKc(
    Qt3DAnimation::QAbstractAnimationClip *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DAnimation::QAbstractAnimationClip::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation22QAbstractAnimationClip11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DAnimation::QAbstractAnimationClip *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DAnimation::QAbstractAnimationClip::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13Qt3DAnimation22QAbstractAnimationClip2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DAnimation::QAbstractAnimationClip::tr(s, c, n));
}

//  Qt3DAnimation::QAbstractAnimationClip::~QAbstractAnimationClip()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation22QAbstractAnimationClipD1Ev(
    Qt3DAnimation::QAbstractAnimationClip *self) {
  delete self;
}

//  float Qt3DAnimation::QAbstractAnimationClip::duration() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation22QAbstractAnimationClip8durationEv(
    const Qt3DAnimation::QAbstractAnimationClip *self) {
  return self->duration();
}

//  void Qt3DAnimation::QAbstractAnimationClip::durationChanged(float
//      duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation22QAbstractAnimationClip15durationChangedEf(
    Qt3DAnimation::QAbstractAnimationClip *self,
    float duration) {
  self->durationChanged(duration);
}

//  Qt3DAnimation::QAbstractAnimationClip::QAbstractAnimationClip(QAbstractAn
//      imationClipPrivate &dd, Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractAnimationClip *ritual_ZN13Qt3DAnimation22QAbstractAnimationClipC1ERNS_29QAbstractAnimationClipPrivateEPN8Qt3DCore5QNodeE(
    Qt3DAnimation::QAbstractAnimationClipPrivate *dd,
    Qt3DCore::QNode *parent) {
  return new CuteQt3DAnimation_QAbstractAnimationClip(*dd, parent);
}

//  QAbstractAnimationClipPrivate
//      *Qt3DAnimation::QAbstractAnimationClip::d_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractAnimationClipPrivate *ritual_ZN13Qt3DAnimation22QAbstractAnimationClip6d_funcEv(
    Qt3DAnimation::QAbstractAnimationClip *self) {
  return self->d_func();
}

//  const QAbstractAnimationClipPrivate
//      *Qt3DAnimation::QAbstractAnimationClip::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QAbstractAnimationClipPrivate *ritual_ZNK13Qt3DAnimation22QAbstractAnimationClip6d_funcEv(
    const Qt3DAnimation::QAbstractAnimationClip *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DAnimation_QAbstractAnimationClip,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QAbstractAnimationClip(
    Qt3DAnimation::QAbstractAnimationClip *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QAbstractAnimationClip *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DAnimation::QAbstractAnimationClip, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DAnimation_QAbstractAnimationClip() {
  return &Qt3DAnimation::QAbstractAnimationClip::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<Qt3DAnimation::QAbstractAnimationClip *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QAbstractAnimationClip *> *ritual_list_make_Qt3DAnimation__QAbstractAnimationClip_ptr() {
  return new QList<Qt3DAnimation::QAbstractAnimationClip *>();
}

//  void QList<Qt3DAnimation::QAbstractAnimationClip *>::append(const
//      Qt3DAnimation::QAbstractAnimationClip * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__QAbstractAnimationClip_ptr(
    QList<Qt3DAnimation::QAbstractAnimationClip *> *self,
    Qt3DAnimation::QAbstractAnimationClip *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DAnimation::QAbstractAnimationClip *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__QAbstractAnimationClip_ptr(
    const QList<Qt3DAnimation::QAbstractAnimationClip *> *self) {
  return self->size();
}

//  const Qt3DAnimation::QAbstractAnimationClip *
//      &QList<Qt3DAnimation::QAbstractAnimationClip *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractAnimationClip *ritual_list_at_Qt3DAnimation__QAbstractAnimationClip_ptr(
    const QList<Qt3DAnimation::QAbstractAnimationClip *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DAnimation::QAbstractAnimationClip *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__QAbstractAnimationClip_ptr(
    QList<Qt3DAnimation::QAbstractAnimationClip *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DAnimation::QAbstractAnimationClip *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__QAbstractAnimationClip_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::QAbstractAnimationClip *>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::QAbstractAnimationClip *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__QAbstractAnimationClip_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::QAbstractAnimationClip *>>());
}
