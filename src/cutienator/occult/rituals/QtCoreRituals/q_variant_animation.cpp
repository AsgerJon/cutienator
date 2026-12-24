//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qvariantanimation.h, Qt 6.12.0. Changes made here are lost, save
//  what was added by hand on 2026-12-07, at the end of the file:
//  ritual_cute_variant_animation_key_count, _key_step, _key_value and
//  _set_key_values, for QVariantAnimation.keyValues and setKeyValues. Edited
//  by hand on 2026-12-24 (the ledger's P288): 'CuteQVariantAnimation',
//  'CutePlacedQVariantAnimation',
//  'ritual_cute_placed_size_QVariantAnimation',
//  'ritual_cute_place_QVariantAnimation'.
#include <new>
#include <QtCore/qglobal.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qvariantanimation.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#if QT_CONFIG(easingcurve)
#include <QtCore/qeasingcurve.h>
#endif
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QVariantAnimation>
#include <QtCore/QBindable>
#include <QtCore/QEasingCurve>

//  Only a class built on QVariantAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQVariantAnimation : QVariantAnimation {
  using QVariantAnimation::event;
  using QVariantAnimation::updateCurrentTime;
  using QVariantAnimation::updateState;
  using QVariantAnimation::updateCurrentValue;
  using QVariantAnimation::interpolated;
};

//  A QVariantAnimation that Python can take functions over in. Every QVariantAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(animation)
typedef int (*CuteQVariantAnimationCall0)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef bool (*CuteQVariantAnimationCall1)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CuteQVariantAnimationCall2)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQVariantAnimationCall3)(const void *, int, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQVariantAnimationCall4)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef const QVariant * (*CuteQVariantAnimationCall5)(const void *, const QVariant *, const QVariant *, qreal, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQVariantAnimationCall6)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVariantAnimationCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVariantAnimationCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVariantAnimationCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVariantAnimationCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVariantAnimationCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVariantAnimationCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVariantAnimation : public QVariantAnimation {
public:
  using QVariantAnimation::QVariantAnimation;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK18QAbstractAnimation8durationEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation17updateCurrentTimeEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation11updateStateENS_5StateES0_")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN17QVariantAnimation18updateCurrentValueERK8QVariant")) {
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

#if QT_CONFIG(animation)
  //  int QVariantAnimation::duration() const
  int duration() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQVariantAnimationCall0 call = reinterpret_cast<CuteQVariantAnimationCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QVariantAnimation::duration();
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
  //  bool QVariantAnimation::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQVariantAnimationCall1 call = reinterpret_cast<CuteQVariantAnimationCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QVariantAnimation::event(event);
  }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(animation)
  //  void QVariantAnimation::updateCurrentTime(int a0)
  void updateCurrentTime(int a0) override {
    if (taken[2]) {
      int handled = 0;
      CuteQVariantAnimationCall2 call = reinterpret_cast<CuteQVariantAnimationCall2>(taken[2]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QVariantAnimation::updateCurrentTime(a0);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QVariantAnimation::updateState(QAbstractAnimation::State
  //      newState, QAbstractAnimation::State oldState)
  void updateState(
      QAbstractAnimation::State newState,
      QAbstractAnimation::State oldState) override {
    if (taken[3]) {
      int handled = 0;
      CuteQVariantAnimationCall3 call = reinterpret_cast<CuteQVariantAnimationCall3>(taken[3]);
      call(this, static_cast<int>(newState), static_cast<int>(oldState), &handled);
      if (handled) return;
    }
    QVariantAnimation::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QVariantAnimation::updateCurrentValue(const QVariant &value)
  void updateCurrentValue(const QVariant &value) override {
    if (taken[4]) {
      int handled = 0;
      CuteQVariantAnimationCall4 call = reinterpret_cast<CuteQVariantAnimationCall4>(taken[4]);
      call(this, &value, &handled);
      if (handled) return;
    }
    QVariantAnimation::updateCurrentValue(value);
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
      int handled = 0;
      CuteQVariantAnimationCall5 call = reinterpret_cast<CuteQVariantAnimationCall5>(taken[5]);
      const QVariant * given = call(this, &from, &to, progress, &handled);
      if (handled && given) return *given;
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
      int handled = 0;
      CuteQVariantAnimationCall6 call = reinterpret_cast<CuteQVariantAnimationCall6>(taken[6]);
      call(this, static_cast<int>(direction), &handled);
      if (handled) return;
    }
    QAbstractAnimation::updateDirection(direction);
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQVariantAnimationCall7 call = reinterpret_cast<CuteQVariantAnimationCall7>(taken[7]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQVariantAnimationCall8 call = reinterpret_cast<CuteQVariantAnimationCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQVariantAnimationCall9 call = reinterpret_cast<CuteQVariantAnimationCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQVariantAnimationCall10 call = reinterpret_cast<CuteQVariantAnimationCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteQVariantAnimationCall11 call = reinterpret_cast<CuteQVariantAnimationCall11>(taken[11]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQVariantAnimationCall12 call = reinterpret_cast<CuteQVariantAnimationCall12>(taken[12]);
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
    return QVariantAnimation::metaObject();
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
    return QVariantAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVariantAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QVariantAnimation10metaObjectEv(
    const QVariantAnimation *self) {
  return self->metaObject();
}

//  void *QVariantAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QVariantAnimation11qt_metacastEPKc(
    QVariantAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVariantAnimation::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QVariantAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QVariantAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVariantAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QVariantAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVariantAnimation::tr(s, c, n));
}

//  QVariantAnimation::QVariantAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
QVariantAnimation *ritual_ZN17QVariantAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQVariantAnimation(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQVariantAnimation final : public CuteQVariantAnimation {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQVariantAnimation(CuteEnd end)
      : CuteQVariantAnimation(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQVariantAnimation() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QVariantAnimation(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQVariantAnimation));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QVariantAnimation *ritual_cute_place_QVariantAnimation(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQVariantAnimation(
      reinterpret_cast<CutePlacedQVariantAnimation::CuteEnd>(end));
}

//  QVariantAnimation::~QVariantAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimationD1Ev(QVariantAnimation *self) {
  delete self;
}

//  QVariant QVariantAnimation::startValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QVariantAnimation10startValueEv(
    const QVariantAnimation *self) {
  return new QVariant(self->startValue());
}

//  void QVariantAnimation::setStartValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation13setStartValueERK8QVariant(
    QVariantAnimation *self,
    const QVariant *value) {
  self->setStartValue(*value);
}

//  QVariant QVariantAnimation::endValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QVariantAnimation8endValueEv(
    const QVariantAnimation *self) {
  return new QVariant(self->endValue());
}

//  void QVariantAnimation::setEndValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation11setEndValueERK8QVariant(
    QVariantAnimation *self,
    const QVariant *value) {
  self->setEndValue(*value);
}

//  QVariant QVariantAnimation::keyValueAt(qreal step) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QVariantAnimation10keyValueAtEd(
    const QVariantAnimation *self,
    qreal step) {
  return new QVariant(self->keyValueAt(step));
}

//  void QVariantAnimation::setKeyValueAt(qreal step, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation13setKeyValueAtEdRK8QVariant(
    QVariantAnimation *self,
    qreal step,
    const QVariant *value) {
  self->setKeyValueAt(step, *value);
}

//  KeyValues QVariantAnimation::keyValues() const
extern "C" Q_DECL_EXPORT
QVariantAnimation::KeyValues *ritual_ZNK17QVariantAnimation9keyValuesEv(
    const QVariantAnimation *self) {
  return new QVariantAnimation::KeyValues(self->keyValues());
}

//  void QVariantAnimation::setKeyValues(const KeyValues &values)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation12setKeyValuesERK5QListISt4pairId8QVariantEE(
    QVariantAnimation *self,
    const QVariantAnimation::KeyValues *values) {
  self->setKeyValues(*values);
}

//  QVariant QVariantAnimation::currentValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QVariantAnimation12currentValueEv(
    const QVariantAnimation *self) {
  return new QVariant(self->currentValue());
}

//  int QVariantAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QVariantAnimation8durationEv(const QVariantAnimation *self) {
  return self->duration();
}

//  void QVariantAnimation::setDuration(int msecs)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation11setDurationEi(
    QVariantAnimation *self,
    int msecs) {
  self->setDuration(msecs);
}

//  QBindable<int> QVariantAnimation::bindableDuration()
extern "C" Q_DECL_EXPORT
QBindable<int> *ritual_ZN17QVariantAnimation16bindableDurationEv(
    QVariantAnimation *self) {
  return new QBindable<int>(self->bindableDuration());
}

//  QEasingCurve QVariantAnimation::easingCurve() const
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZNK17QVariantAnimation11easingCurveEv(
    const QVariantAnimation *self) {
  return new QEasingCurve(self->easingCurve());
}

//  void QVariantAnimation::setEasingCurve(const QEasingCurve &easing)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation14setEasingCurveERK12QEasingCurve(
    QVariantAnimation *self,
    const QEasingCurve *easing) {
  self->setEasingCurve(*easing);
}

//  QBindable<QEasingCurve> QVariantAnimation::bindableEasingCurve()
extern "C" Q_DECL_EXPORT
QBindable<QEasingCurve> *ritual_ZN17QVariantAnimation19bindableEasingCurveEv(
    QVariantAnimation *self) {
  return new QBindable<QEasingCurve>(self->bindableEasingCurve());
}

//  void QVariantAnimation::valueChanged(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation12valueChangedERK8QVariant(
    QVariantAnimation *self,
    const QVariant *value) {
  self->valueChanged(*value);
}


//  bool QVariantAnimation::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QVariantAnimation5eventEP6QEvent(
    QVariantAnimation *self,
    QEvent *event) {
  return self->event(event);
}

//  void QVariantAnimation::updateCurrentTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation17updateCurrentTimeEi(
    QVariantAnimation *self,
    int a0) {
  self->updateCurrentTime(a0);
}

//  void QVariantAnimation::updateState(QAbstractAnimation::State newState,
//      QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation11updateStateEN18QAbstractAnimation5StateES1_(
    QVariantAnimation *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  self->updateState(newState, oldState);
}

//  void QVariantAnimation::updateCurrentValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QVariantAnimation18updateCurrentValueERK8QVariant(
    QVariantAnimation *self,
    const QVariant *value) {
  self->updateCurrentValue(*value);
}

//  QVariant QVariantAnimation::interpolated(const QVariant &from, const
//      QVariant &to, qreal progress) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QVariantAnimation12interpolatedERK8QVariantS2_d(
    const QVariantAnimation *self,
    const QVariant *from,
    const QVariant *to,
    qreal progress) {
  return new QVariant(self->interpolated(*from, *to, progress));
}




//  a Python function taken by a CuteQVariantAnimation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVariantAnimation(
    QVariantAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVariantAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QVariantAnimation, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVariantAnimation() {
  return &QVariantAnimation::staticMetaObject;
}

//  int QVariantAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK17QVariantAnimation8durationEv(
    const QVariantAnimation *self) {
  return self->QVariantAnimation::duration();
}

//  bool QVariantAnimation::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QVariantAnimation5eventEP6QEvent(
    QVariantAnimation *self,
    QEvent *event) {
  return static_cast<OwnQVariantAnimation *>(self)->OwnQVariantAnimation::event(
      event);
}

//  void QVariantAnimation::updateCurrentTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QVariantAnimation17updateCurrentTimeEi(
    QVariantAnimation *self,
    int a0) {
  static_cast<OwnQVariantAnimation *>(self)->OwnQVariantAnimation::updateCurrentTime(
      a0);
}

//  void QVariantAnimation::updateState(QAbstractAnimation::State newState,
//      QAbstractAnimation::State oldState)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QVariantAnimation11updateStateEN18QAbstractAnimation5StateES1_(
    QVariantAnimation *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState) {
  static_cast<OwnQVariantAnimation *>(self)->OwnQVariantAnimation::updateState(
      newState,
      oldState);
}

//  void QVariantAnimation::updateCurrentValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QVariantAnimation18updateCurrentValueERK8QVariant(
    QVariantAnimation *self,
    const QVariant *value) {
  static_cast<OwnQVariantAnimation *>(self)->OwnQVariantAnimation::updateCurrentValue(
      *value);
}

//  QVariant QVariantAnimation::interpolated(const QVariant &from, const
//      QVariant &to, qreal progress) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK17QVariantAnimation12interpolatedERK8QVariantS2_d(
    const QVariantAnimation *self,
    const QVariant *from,
    const QVariant *to,
    qreal progress) {
  return new QVariant(
      static_cast<const OwnQVariantAnimation *>(self)->OwnQVariantAnimation::interpolated(
          *from,
          *to,
          progress));
}

//  a QVariantAnimation::KeyValues a ritual of QVariantAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVariantAnimation__QVariantAnimation_KeyValues(
    QVariantAnimation::KeyValues *self) {
  delete self;
}

//  a QBindable<int> a ritual of QVariantAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVariantAnimation__QBindable_int(QBindable<int> *self) {
  delete self;
}

//  a QBindable<QEasingCurve> a ritual of QVariantAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVariantAnimation__QBindable_QEasingCurve(
    QBindable<QEasingCurve> *self) {
  delete self;
}

//  Added by hand on 2026-12-07, for QVariantAnimation.keyValues and
//  setKeyValues: Qt's 'QVariantAnimation::KeyValues' is a
//  'QList<std::pair<qreal, QVariant>>', a list of pairs, which no cute
//  class stands for. Python reads the list that
//  ritual_ZNK17QVariantAnimation9keyValuesEv gives, pair by pair, with the
//  three rituals below, and hands the pairs of 'setKeyValues' over as an
//  array of steps and an array of addresses of QVariant objects, of which
//  ritual_cute_variant_animation_set_key_values makes Qt's list.

//  the number of pairs of a QVariantAnimation::KeyValues
extern "C" Q_DECL_EXPORT
long long ritual_cute_variant_animation_key_count(
    const QVariantAnimation::KeyValues *values) {
  return values->size();
}

//  the step, the first of the pair at 'index' of a
//  QVariantAnimation::KeyValues
extern "C" Q_DECL_EXPORT
double ritual_cute_variant_animation_key_step(
    const QVariantAnimation::KeyValues *values,
    long long index) {
  return values->at(index).first;
}

//  a copy of the value, the second of the pair at 'index' of a
//  QVariantAnimation::KeyValues, for Python
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_variant_animation_key_value(
    const QVariantAnimation::KeyValues *values,
    long long index) {
  return new QVariant(values->at(index).second);
}

//  void QVariantAnimation::setKeyValues(const KeyValues &values), of the
//  'count' pairs of the step at 'steps[i]' and the QVariant at
//  'values[i]', in that order
extern "C" Q_DECL_EXPORT
void ritual_cute_variant_animation_set_key_values(
    QVariantAnimation *self,
    const double *steps,
    const QVariant *const *values,
    long long count) {
  QVariantAnimation::KeyValues pairs;
  pairs.reserve(count);
  for (long long index = 0; index < count; ++index)
    pairs.append(QVariantAnimation::KeyValue(steps[index], *values[index]));
  self->setKeyValues(pairs);
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
