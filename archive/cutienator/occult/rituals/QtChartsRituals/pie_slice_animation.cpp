//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/piesliceanimation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCharts/qchartglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/piesliceanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/pieslicedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on PieSliceAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnPieSliceAnimation : PieSliceAnimation {
  using PieSliceAnimation::interpolated;
  using PieSliceAnimation::updateCurrentValue;
};

//  A PieSliceAnimation that Python can take functions over in. Every PieSliceAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(animation)
typedef const QVariant * (*CutePieSliceAnimationCall0)(const void *, const QVariant *, const QVariant *, qreal, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CutePieSliceAnimationCall1)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef int (*CutePieSliceAnimationCall2)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef bool (*CutePieSliceAnimationCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CutePieSliceAnimationCall4)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CutePieSliceAnimationCall5)(const void *, int, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CutePieSliceAnimationCall6)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CutePieSliceAnimationCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePieSliceAnimationCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePieSliceAnimationCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePieSliceAnimationCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePieSliceAnimationCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePieSliceAnimationCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CutePieSliceAnimation : public PieSliceAnimation {
public:
  using PieSliceAnimation::PieSliceAnimation;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK17QVariantAnimation12interpolatedERK8QVariantS2_d")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN17QVariantAnimation18updateCurrentValueERK8QVariant")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK18QAbstractAnimation8durationEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation17updateCurrentTimeEi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation11updateStateENS_5StateES0_")) {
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
  //  QVariant PieSliceAnimation::interpolated(const QVariant &start, const
  //      QVariant &end, qreal progress) const
  QVariant interpolated(
      const QVariant &start,
      const QVariant &end,
      qreal progress) const override {
    if (taken[0]) {
      int handled = 0;
      CutePieSliceAnimationCall0 call = reinterpret_cast<CutePieSliceAnimationCall0>(taken[0]);
      const QVariant * given = call(this, &start, &end, progress, &handled);
      if (handled && given) return *given;
    }
    return PieSliceAnimation::interpolated(start, end, progress);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void PieSliceAnimation::updateCurrentValue(const QVariant &value)
  void updateCurrentValue(const QVariant &value) override {
    if (taken[1]) {
      int handled = 0;
      CutePieSliceAnimationCall1 call = reinterpret_cast<CutePieSliceAnimationCall1>(taken[1]);
      call(this, &value, &handled);
      if (handled) return;
    }
    PieSliceAnimation::updateCurrentValue(value);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  int QVariantAnimation::duration() const
  int duration() const override {
    if (taken[2]) {
      int handled = 0;
      CutePieSliceAnimationCall2 call = reinterpret_cast<CutePieSliceAnimationCall2>(taken[2]);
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
    if (taken[3]) {
      int handled = 0;
      CutePieSliceAnimationCall3 call = reinterpret_cast<CutePieSliceAnimationCall3>(taken[3]);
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
    if (taken[4]) {
      int handled = 0;
      CutePieSliceAnimationCall4 call = reinterpret_cast<CutePieSliceAnimationCall4>(taken[4]);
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
    if (taken[5]) {
      int handled = 0;
      CutePieSliceAnimationCall5 call = reinterpret_cast<CutePieSliceAnimationCall5>(taken[5]);
      call(this, static_cast<int>(newState), static_cast<int>(oldState), &handled);
      if (handled) return;
    }
    QVariantAnimation::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void
  //      QAbstractAnimation::updateDirection(QAbstractAnimation::Direction
  //      direction)
  void updateDirection(QAbstractAnimation::Direction direction) override {
    if (taken[6]) {
      int handled = 0;
      CutePieSliceAnimationCall6 call = reinterpret_cast<CutePieSliceAnimationCall6>(taken[6]);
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
      CutePieSliceAnimationCall7 call = reinterpret_cast<CutePieSliceAnimationCall7>(taken[7]);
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
      CutePieSliceAnimationCall8 call = reinterpret_cast<CutePieSliceAnimationCall8>(taken[8]);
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
      CutePieSliceAnimationCall9 call = reinterpret_cast<CutePieSliceAnimationCall9>(taken[9]);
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
      CutePieSliceAnimationCall10 call = reinterpret_cast<CutePieSliceAnimationCall10>(taken[10]);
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
      CutePieSliceAnimationCall11 call = reinterpret_cast<CutePieSliceAnimationCall11>(taken[11]);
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
      CutePieSliceAnimationCall12 call = reinterpret_cast<CutePieSliceAnimationCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : PieSliceAnimation::metaObject();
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
    return PieSliceAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  PieSliceAnimation::PieSliceAnimation(PieSliceItem *sliceItem)
extern "C" Q_DECL_EXPORT
PieSliceAnimation *ritual_ZN17PieSliceAnimationC1EP12PieSliceItem(
    PieSliceItem *sliceItem) {
  return new CutePieSliceAnimation(sliceItem);
}

//  PieSliceAnimation::~PieSliceAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN17PieSliceAnimationD1Ev(PieSliceAnimation *self) {
  delete self;
}

//  void PieSliceAnimation::setValue(const PieSliceData &startValue, const
//      PieSliceData &endValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN17PieSliceAnimation8setValueERK12PieSliceDataS2_(
    PieSliceAnimation *self,
    const PieSliceData *startValue,
    const PieSliceData *endValue) {
  self->setValue(*startValue, *endValue);
}

//  void PieSliceAnimation::updateValue(const PieSliceData &endValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN17PieSliceAnimation11updateValueERK12PieSliceData(
    PieSliceAnimation *self,
    const PieSliceData *endValue) {
  self->updateValue(*endValue);
}

//  PieSliceData PieSliceAnimation::currentSliceValue()
extern "C" Q_DECL_EXPORT
PieSliceData *ritual_ZN17PieSliceAnimation17currentSliceValueEv(
    PieSliceAnimation *self) {
  return new PieSliceData(self->currentSliceValue());
}

//  QVariant PieSliceAnimation::interpolated(const QVariant &start, const
//      QVariant &end, qreal progress) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17PieSliceAnimation12interpolatedERK8QVariantS2_d(
    const PieSliceAnimation *self,
    const QVariant *start,
    const QVariant *end,
    qreal progress) {
  return new QVariant(self->interpolated(*start, *end, progress));
}

//  void PieSliceAnimation::updateCurrentValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17PieSliceAnimation18updateCurrentValueERK8QVariant(
    PieSliceAnimation *self,
    const QVariant *value) {
  self->updateCurrentValue(*value);
}

//  a Python function taken by a CutePieSliceAnimation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_PieSliceAnimation(
    PieSliceAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CutePieSliceAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for PieSliceAnimation, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_PieSliceAnimation() {
  return &PieSliceAnimation::staticMetaObject;
}

//  QVariant PieSliceAnimation::interpolated(const QVariant &start, const
//      QVariant &end, qreal progress) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK17PieSliceAnimation12interpolatedERK8QVariantS2_d(
    const PieSliceAnimation *self,
    const QVariant *start,
    const QVariant *end,
    qreal progress) {
  return new QVariant(
      static_cast<const OwnPieSliceAnimation *>(self)->OwnPieSliceAnimation::interpolated(
          *start,
          *end,
          progress));
}

//  void PieSliceAnimation::updateCurrentValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17PieSliceAnimation18updateCurrentValueERK8QVariant(
    PieSliceAnimation *self,
    const QVariant *value) {
  static_cast<OwnPieSliceAnimation *>(self)->OwnPieSliceAnimation::updateCurrentValue(
      *value);
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_pie_chart)

//  reads the data member PieSliceItem * PieSliceAnimation::m_sliceItem
extern "C" Q_DECL_EXPORT
PieSliceItem *ritual_get_17PieSliceAnimation11m_sliceItem(
    PieSliceAnimation *self) {
  return self->m_sliceItem;
}

//  writes the data member PieSliceItem * PieSliceAnimation::m_sliceItem
extern "C" Q_DECL_EXPORT
void ritual_set_17PieSliceAnimation11m_sliceItem(
    PieSliceAnimation *self,
    PieSliceItem *value) {
  self->m_sliceItem = value;
}

//  reads the data member PieSliceData PieSliceAnimation::m_currentValue
extern "C" Q_DECL_EXPORT
PieSliceData *ritual_get_17PieSliceAnimation14m_currentValue(
    PieSliceAnimation *self) {
  return &self->m_currentValue;
}

//  writes the data member PieSliceData PieSliceAnimation::m_currentValue
extern "C" Q_DECL_EXPORT
void ritual_set_17PieSliceAnimation14m_currentValue(
    PieSliceAnimation *self,
    const PieSliceData *value) {
  self->m_currentValue = *value;
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(charts_pie_chart)

//  QHash<PieSliceItem *, PieSliceAnimation *>: QHash<PieSliceItem *,
//      PieSliceAnimation *>()
extern "C" Q_DECL_EXPORT
QHash<PieSliceItem *, PieSliceAnimation *> *ritual_map_make_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr() {
  return new QHash<PieSliceItem *, PieSliceAnimation *>();
}

//  QHash<PieSliceItem *, PieSliceAnimation *>: insert(const Key &key, const
//      T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr(
    QHash<PieSliceItem *, PieSliceAnimation *> *self,
    PieSliceItem *key,
    PieSliceAnimation *value) {
  self->insert(key, value);
}

//  QHash<PieSliceItem *, PieSliceAnimation *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr(
    const QHash<PieSliceItem *, PieSliceAnimation *> *self) {
  return self->size();
}

//  QHash<PieSliceItem *, PieSliceAnimation *>: the key at a place
extern "C" Q_DECL_EXPORT
PieSliceItem *ritual_map_key_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr(
    const QHash<PieSliceItem *, PieSliceAnimation *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<PieSliceItem *, PieSliceAnimation *>: the value at a place
extern "C" Q_DECL_EXPORT
PieSliceAnimation *ritual_map_value_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr(
    const QHash<PieSliceItem *, PieSliceAnimation *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<PieSliceItem *, PieSliceAnimation *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr(
    const QHash<PieSliceItem *, PieSliceAnimation *> *self,
    PieSliceItem *key) {
  return self->contains(key);
}

//  QHash<PieSliceItem *, PieSliceAnimation *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
PieSliceAnimation *ritual_map_get_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr(
    const QHash<PieSliceItem *, PieSliceAnimation *> *self,
    PieSliceItem *key) {
  return self->value(key);
}

//  QHash<PieSliceItem *, PieSliceAnimation *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr(
    QHash<PieSliceItem *, PieSliceAnimation *> *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(charts_pie_chart)

//  the QMetaType of QHash<PieSliceItem *, PieSliceAnimation *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<PieSliceItem *, PieSliceAnimation *>>());
}

//  the QMetaAssociation of QHash<PieSliceItem *, PieSliceAnimation *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<PieSliceItem *, PieSliceAnimation *>>());
}

#endif  // QT_CONFIG(charts_pie_chart)
