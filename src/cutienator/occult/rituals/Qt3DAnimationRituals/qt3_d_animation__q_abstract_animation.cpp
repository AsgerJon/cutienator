//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qabstractanimation.h, Qt 6.12.0. Changes made here are
//  lost.
#include <Qt3DAnimation/qabstractanimation.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A Qt3DAnimation::QAbstractAnimation that Python can take functions over in. Every Qt3DAnimation::QAbstractAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QAbstractAnimationCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QAbstractAnimationCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAbstractAnimationCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DAnimation_QAbstractAnimation : public Qt3DAnimation::QAbstractAnimation {
public:
  using Qt3DAnimation::QAbstractAnimation::QAbstractAnimation;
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
      int cuteHandled = 0;
      CuteQt3DAnimation_QAbstractAnimationCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_QAbstractAnimationCall1 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_QAbstractAnimationCall2 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_QAbstractAnimationCall3 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_QAbstractAnimationCall4 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_QAbstractAnimationCall5 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_QAbstractAnimationCall6 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DAnimation::QAbstractAnimation::metaObject();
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
    return Qt3DAnimation::QAbstractAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DAnimation::QAbstractAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13Qt3DAnimation18QAbstractAnimation10metaObjectEv(
    const Qt3DAnimation::QAbstractAnimation *self) {
  return self->metaObject();
}

//  void *Qt3DAnimation::QAbstractAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13Qt3DAnimation18QAbstractAnimation11qt_metacastEPKc(
    Qt3DAnimation::QAbstractAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DAnimation::QAbstractAnimation::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation18QAbstractAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DAnimation::QAbstractAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DAnimation::QAbstractAnimation::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13Qt3DAnimation18QAbstractAnimation2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DAnimation::QAbstractAnimation::tr(s, c, n));
}

//  QString Qt3DAnimation::QAbstractAnimation::animationName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13Qt3DAnimation18QAbstractAnimation13animationNameEv(
    const Qt3DAnimation::QAbstractAnimation *self) {
  return new QString(self->animationName());
}

//  QAbstractAnimation::AnimationType
//      Qt3DAnimation::QAbstractAnimation::animationType() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractAnimation::AnimationType ritual_ZNK13Qt3DAnimation18QAbstractAnimation13animationTypeEv(
    const Qt3DAnimation::QAbstractAnimation *self) {
  return self->animationType();
}

//  float Qt3DAnimation::QAbstractAnimation::position() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation18QAbstractAnimation8positionEv(
    const Qt3DAnimation::QAbstractAnimation *self) {
  return self->position();
}

//  float Qt3DAnimation::QAbstractAnimation::duration() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation18QAbstractAnimation8durationEv(
    const Qt3DAnimation::QAbstractAnimation *self) {
  return self->duration();
}

//  void Qt3DAnimation::QAbstractAnimation::setAnimationName(const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAbstractAnimation16setAnimationNameERK7QString(
    Qt3DAnimation::QAbstractAnimation *self,
    const QString *name) {
  self->setAnimationName(*name);
}

//  void Qt3DAnimation::QAbstractAnimation::setPosition(float position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAbstractAnimation11setPositionEf(
    Qt3DAnimation::QAbstractAnimation *self,
    float position) {
  self->setPosition(position);
}

//  void Qt3DAnimation::QAbstractAnimation::setDuration(float duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAbstractAnimation11setDurationEf(
    Qt3DAnimation::QAbstractAnimation *self,
    float duration) {
  self->setDuration(duration);
}

//  void Qt3DAnimation::QAbstractAnimation::animationNameChanged(const
//      QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAbstractAnimation20animationNameChangedERK7QString(
    Qt3DAnimation::QAbstractAnimation *self,
    const QString *name) {
  self->animationNameChanged(*name);
}

//  void Qt3DAnimation::QAbstractAnimation::positionChanged(float position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAbstractAnimation15positionChangedEf(
    Qt3DAnimation::QAbstractAnimation *self,
    float position) {
  self->positionChanged(position);
}

//  void Qt3DAnimation::QAbstractAnimation::durationChanged(float duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAbstractAnimation15durationChangedEf(
    Qt3DAnimation::QAbstractAnimation *self,
    float duration) {
  self->durationChanged(duration);
}

//  a Python function taken by a CuteQt3DAnimation_QAbstractAnimation, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QAbstractAnimation(
    Qt3DAnimation::QAbstractAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QAbstractAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DAnimation::QAbstractAnimation, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DAnimation_QAbstractAnimation() {
  return &Qt3DAnimation::QAbstractAnimation::staticMetaObject;
}

//  QList<Qt3DAnimation::QAbstractAnimation *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QAbstractAnimation *> *ritual_list_make_Qt3DAnimation__QAbstractAnimation_ptr() {
  return new QList<Qt3DAnimation::QAbstractAnimation *>();
}

//  void QList<Qt3DAnimation::QAbstractAnimation *>::append(const
//      Qt3DAnimation::QAbstractAnimation * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__QAbstractAnimation_ptr(
    QList<Qt3DAnimation::QAbstractAnimation *> *self,
    Qt3DAnimation::QAbstractAnimation *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DAnimation::QAbstractAnimation *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__QAbstractAnimation_ptr(
    const QList<Qt3DAnimation::QAbstractAnimation *> *self) {
  return self->size();
}

//  const Qt3DAnimation::QAbstractAnimation *
//      &QList<Qt3DAnimation::QAbstractAnimation *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractAnimation *ritual_list_at_Qt3DAnimation__QAbstractAnimation_ptr(
    const QList<Qt3DAnimation::QAbstractAnimation *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DAnimation::QAbstractAnimation *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__QAbstractAnimation_ptr(
    QList<Qt3DAnimation::QAbstractAnimation *> *self) {
  delete self;
}

//  the QMetaType of QList<Qt3DAnimation::QAbstractAnimation *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__QAbstractAnimation_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::QAbstractAnimation *>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::QAbstractAnimation *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__QAbstractAnimation_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::QAbstractAnimation *>>());
}
