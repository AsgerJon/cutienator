//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpropertyanimation.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteWriteChecked' in both 'updateCurrentValue', written by hand on
//  2026-12-23 (the ledger's P253), and 'CuteQPropertyAnimation',
//  'CutePlacedQPropertyAnimation',
//  'ritual_cute_placed_size_QPropertyAnimation',
//  'ritual_cute_place_QPropertyAnimation', written by hand on 2026-12-24,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qpropertyanimation.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtCore/QObject>
#include <QtCore/QByteArray>

//  Only a class built on QPropertyAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
//
//  'cuteWriteChecked' of cute_slot_object.cpp writes a property the class of
//  the target looks at first, by Python, where Qt would write past it: an
//  object Qt made itself asks nobody.
bool cuteWriteChecked(QObject *object, const QByteArray &name,
                      const QVariant &value);

struct OwnQPropertyAnimation : QPropertyAnimation {
  using QPropertyAnimation::event;
  using QPropertyAnimation::updateCurrentValue;
  using QPropertyAnimation::updateState;
};

//  A QPropertyAnimation that Python can take functions over in. Every QPropertyAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef bool (*CuteQPropertyAnimationCall0)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CuteQPropertyAnimationCall1)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQPropertyAnimationCall2)(const void *, int, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef int (*CuteQPropertyAnimationCall3)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQPropertyAnimationCall4)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef const QVariant * (*CuteQPropertyAnimationCall5)(const void *, const QVariant *, const QVariant *, qreal, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQPropertyAnimationCall6)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPropertyAnimationCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPropertyAnimationCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPropertyAnimationCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPropertyAnimationCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPropertyAnimationCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPropertyAnimationCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPropertyAnimation : public QPropertyAnimation {
public:
  using QPropertyAnimation::QPropertyAnimation;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN17QVariantAnimation18updateCurrentValueERK8QVariant")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation11updateStateENS_5StateES0_")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK18QAbstractAnimation8durationEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation17updateCurrentTimeEi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK17QVariantAnimation12interpolatedERK8QVariantS2_d")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation15updateDirectionENS_9DirectionE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
  //  bool QPropertyAnimation::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall0 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPropertyAnimation::event(event);
  }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(animation)
  //  void QPropertyAnimation::updateCurrentValue(const QVariant &value)
  void updateCurrentValue(const QVariant &value) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall1 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall1>(taken[1]);
      cuteCall(this, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    if (state() != QAbstractAnimation::Stopped &&
        cuteWriteChecked(targetObject(), propertyName(), value))
      return;
    QPropertyAnimation::updateCurrentValue(value);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QPropertyAnimation::updateState(QAbstractAnimation::State
  //      newState, QAbstractAnimation::State oldState)
  void updateState(
      QAbstractAnimation::State newState,
      QAbstractAnimation::State oldState) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall2 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall2>(taken[2]);
      cuteCall(this, static_cast<int>(newState), static_cast<int>(oldState), &cuteHandled);
      if (cuteHandled) return;
    }
    QPropertyAnimation::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  int QVariantAnimation::duration() const
  int duration() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall3 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVariantAnimation::duration();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QVariantAnimation::updateCurrentTime(int a0)
  void updateCurrentTime(int a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall4 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QVariantAnimation::updateCurrentTime(a0);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  QVariant QVariantAnimation::interpolated(const QVariant &from, const
  //      QVariant &to, qreal progress) const
  QVariant interpolated(
      const QVariant &from,
      const QVariant &to,
      qreal progress) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall5 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall5>(taken[5]);
      const QVariant * cuteGiven = cuteCall(this, &from, &to, progress, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVariantAnimation::interpolated(from, to, progress);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void
  //      QAbstractAnimation::updateDirection(QAbstractAnimation::Direction
  //      direction)
  void updateDirection(QAbstractAnimation::Direction direction) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall6 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall6>(taken[6]);
      cuteCall(this, static_cast<int>(direction), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractAnimation::updateDirection(direction);
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall7 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall8 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall9 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall10 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall11 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall11>(taken[11]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPropertyAnimationCall12 cuteCall = reinterpret_cast<CuteQPropertyAnimationCall12>(taken[12]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QPropertyAnimation::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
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
    return QPropertyAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPropertyAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QPropertyAnimation10metaObjectEv(
    const QPropertyAnimation *self) {
  return self->metaObject();
}

//  void *QPropertyAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QPropertyAnimation11qt_metacastEPKc(
    QPropertyAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPropertyAnimation::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QPropertyAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QPropertyAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPropertyAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QPropertyAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPropertyAnimation::tr(s, c, n));
}

//  QPropertyAnimation::QPropertyAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
QPropertyAnimation *ritual_ZN18QPropertyAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQPropertyAnimation(parent);
}

//  QPropertyAnimation::QPropertyAnimation(QObject *target, const QByteArray
//      &propertyName, QObject *parent)
extern "C" Q_DECL_EXPORT
QPropertyAnimation *ritual_ZN18QPropertyAnimationC1EP7QObjectRK10QByteArrayS1_(
    QObject *target,
    const QByteArray *propertyName,
    QObject *parent) {
  return new CuteQPropertyAnimation(target, *propertyName, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQPropertyAnimation final : public CuteQPropertyAnimation {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQPropertyAnimation(CuteEnd end)
      : CuteQPropertyAnimation(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQPropertyAnimation() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QPropertyAnimation(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQPropertyAnimation));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QPropertyAnimation *ritual_cute_place_QPropertyAnimation(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQPropertyAnimation(
      reinterpret_cast<CutePlacedQPropertyAnimation::CuteEnd>(end));
}

//  QPropertyAnimation::~QPropertyAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPropertyAnimationD1Ev(QPropertyAnimation *self) {
  delete self;
}

//  QObject *QPropertyAnimation::targetObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK18QPropertyAnimation12targetObjectEv(
    const QPropertyAnimation *self) {
  return self->targetObject();
}

//  void QPropertyAnimation::setTargetObject(QObject *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPropertyAnimation15setTargetObjectEP7QObject(
    QPropertyAnimation *self,
    QObject *target) {
  self->setTargetObject(target);
}

//  QBindable<QObject *> QPropertyAnimation::bindableTargetObject()
extern "C" Q_DECL_EXPORT
QBindable<QObject *> *ritual_ZN18QPropertyAnimation20bindableTargetObjectEv(
    QPropertyAnimation *self) {
  return new QBindable<QObject *>(self->bindableTargetObject());
}

//  QByteArray QPropertyAnimation::propertyName() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QPropertyAnimation12propertyNameEv(
    const QPropertyAnimation *self) {
  return new QByteArray(self->propertyName());
}

//  void QPropertyAnimation::setPropertyName(const QByteArray &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPropertyAnimation15setPropertyNameERK10QByteArray(
    QPropertyAnimation *self,
    const QByteArray *propertyName) {
  self->setPropertyName(*propertyName);
}

//  QBindable<QByteArray> QPropertyAnimation::bindablePropertyName()
extern "C" Q_DECL_EXPORT
QBindable<QByteArray> *ritual_ZN18QPropertyAnimation20bindablePropertyNameEv(
    QPropertyAnimation *self) {
  return new QBindable<QByteArray>(self->bindablePropertyName());
}

//  bool QPropertyAnimation::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QPropertyAnimation5eventEP6QEvent(
    QPropertyAnimation *self,
    QEvent *event) {
  return self->event(event);
}

//  void QPropertyAnimation::updateCurrentValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPropertyAnimation18updateCurrentValueERK8QVariant(
    QPropertyAnimation *self,
    const QVariant *value) {
  self->updateCurrentValue(*value);
}

//  void QPropertyAnimation::updateState(QAbstractAnimation::State newState,
//      QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPropertyAnimation11updateStateEN18QAbstractAnimation5StateES1_(
    QPropertyAnimation *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  self->updateState(newState, oldState);
}

//  a Python function taken by a CuteQPropertyAnimation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPropertyAnimation(
    QPropertyAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPropertyAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QPropertyAnimation, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPropertyAnimation() {
  return &QPropertyAnimation::staticMetaObject;
}

//  bool QPropertyAnimation::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QPropertyAnimation5eventEP6QEvent(
    QPropertyAnimation *self,
    QEvent *event) {
  return static_cast<OwnQPropertyAnimation *>(self)->OwnQPropertyAnimation::event(
      event);
}

//  void QPropertyAnimation::updateCurrentValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QPropertyAnimation18updateCurrentValueERK8QVariant(
    QPropertyAnimation *self,
    const QVariant *value) {
  if (self->state() != QAbstractAnimation::Stopped &&
      cuteWriteChecked(self->targetObject(), self->propertyName(), *value))
    return;
  static_cast<OwnQPropertyAnimation *>(self)->OwnQPropertyAnimation::updateCurrentValue(
      *value);
}

//  void QPropertyAnimation::updateState(QAbstractAnimation::State newState,
//      QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QPropertyAnimation11updateStateEN18QAbstractAnimation5StateES1_(
    QPropertyAnimation *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  static_cast<OwnQPropertyAnimation *>(self)->OwnQPropertyAnimation::updateState(
      newState,
      oldState);
}

//  a QBindable<QObject *> a ritual of QPropertyAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPropertyAnimation__QBindable_QObject(
    QBindable<QObject *> *self) {
  delete self;
}

//  a QBindable<QByteArray> a ritual of QPropertyAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPropertyAnimation__QBindable_QByteArray(
    QBindable<QByteArray> *self) {
  delete self;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
