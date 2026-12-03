//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qgraphpointanimation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphpointanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qxyseriesanimation_p.h>
#include <QtCore/QPointF>
#include <QtGraphs/qgraphsglobal.h>
#if QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line)
#include <QtGraphs/QLineSeries>
#endif
#include <QtGraphs/private/qgraphpointanimation_p.h>
#include <QtGraphs/private/qgraphtransition_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs2d/animation/qxyseriesanimation.cpp, line 25, as _ZN18QXYSeriesAnimationC2EP7QObject
inline QXYSeriesAnimation::QXYSeriesAnimation(QObject *parent)
    : QGraphAnimation(parent)
{}

//  from ../qtgraphs/src/graphs2d/animation/qxyseriesanimation.cpp, line 29, as _ZN18QXYSeriesAnimationD2Ev
inline QXYSeriesAnimation::~QXYSeriesAnimation() {}

//  from ../qtgraphs/src/graphs2d/animation/qgraphpointanimation.cpp, line 53, as _ZN20QGraphPointAnimation13animationTypeEv
inline QGraphAnimation::GraphAnimationType QGraphPointAnimation::animationType()
{
    return QGraphAnimation::GraphAnimationType::GraphPoint;
}

//  from ../qtgraphs/src/graphs2d/animation/qgraphpointanimation.cpp, line 58, as _ZN20QGraphPointAnimation17setAnimatingValueERK8QVariantS2_
inline void QGraphPointAnimation::setAnimatingValue(const QVariant &start, const QVariant &end)
{
    setStartValue(start);
    setEndValue(end);
}

//  from ../qtgraphs/src/graphs2d/animation/qgraphpointanimation.cpp, line 64, as _ZNK20QGraphPointAnimation12interpolatedERK8QVariantS2_d
inline QVariant QGraphPointAnimation::interpolated(const QVariant &start,
                                            const QVariant &end,
                                            qreal progress) const
{
    auto startPoint = qvariant_cast<QPointF>(start);
    auto endPoint = qvariant_cast<QPointF>(end);

    auto interpolatedPoint = QPointF{
        qreal(startPoint.x() * (1.0 - progress) + endPoint.x() * progress),
        qreal(startPoint.y() * (1.0 - progress) + endPoint.y() * progress),
    };

    return QVariant::fromValue(interpolatedPoint);
}
//  -----------------------------------------------------------------------

//  A QGraphPointAnimation that Python can take functions over in. Every QGraphPointAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQGraphPointAnimationCall0)(const void *, int *);
typedef void (*CuteQGraphPointAnimationCall1)(const void *, const QVariant *, const QVariant *, int *);
#if QT_CONFIG(animation)
typedef const QVariant * (*CuteQGraphPointAnimationCall2)(const void *, const QVariant *, const QVariant *, qreal, int *);
#endif  // QT_CONFIG(animation)
typedef void (*CuteQGraphPointAnimationCall3)(const void *, int *);
typedef void (*CuteQGraphPointAnimationCall4)(const void *, int *);
typedef void (*CuteQGraphPointAnimationCall5)(const void *, const QVariant *, int *);
#if QT_CONFIG(animation)
typedef int (*CuteQGraphPointAnimationCall6)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef bool (*CuteQGraphPointAnimationCall7)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CuteQGraphPointAnimationCall8)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQGraphPointAnimationCall9)(const void *, int, int, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQGraphPointAnimationCall10)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQGraphPointAnimationCall11)(const void *, int, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphPointAnimationCall12)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphPointAnimationCall13)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphPointAnimationCall14)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphPointAnimationCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphPointAnimationCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphPointAnimationCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGraphPointAnimation : public QGraphPointAnimation {
public:
  using QGraphPointAnimation::QGraphPointAnimation;
  void *taken[18] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QGraphAnimation13animationTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QGraphAnimation17setAnimatingValueERK8QVariantS2_")) {
      taken[1] = call;
      return true;
    }
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK17QVariantAnimation12interpolatedERK8QVariantS2_d")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN15QGraphAnimation7animateEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QGraphAnimation3endEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QGraphAnimation12valueUpdatedERK8QVariant")) {
      taken[5] = call;
      return true;
    }
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK18QAbstractAnimation8durationEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation17updateCurrentTimeEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation11updateStateENS_5StateES0_")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN17QVariantAnimation18updateCurrentValueERK8QVariant")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN18QAbstractAnimation15updateDirectionENS_9DirectionE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  GraphAnimationType QGraphPointAnimation::animationType()
  QGraphAnimation::GraphAnimationType animationType() override {
    if (taken[0]) {
      int handled = 0;
      CuteQGraphPointAnimationCall0 call = reinterpret_cast<CuteQGraphPointAnimationCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QGraphAnimation::GraphAnimationType>(given);
    }
    return QGraphPointAnimation::animationType();
  }

  //  void QGraphPointAnimation::setAnimatingValue(const QVariant &start,
  //      const QVariant &end)
  void setAnimatingValue(
      const QVariant &start,
      const QVariant &end) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGraphPointAnimationCall1 call = reinterpret_cast<CuteQGraphPointAnimationCall1>(taken[1]);
      call(this, &start, &end, &handled);
      if (handled) return;
    }
    QGraphPointAnimation::setAnimatingValue(start, end);
  }

#if QT_CONFIG(animation)
  //  QVariant QGraphPointAnimation::interpolated(const QVariant &start,
  //      const QVariant &end, qreal progress) const
  QVariant interpolated(
      const QVariant &start,
      const QVariant &end,
      qreal progress) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQGraphPointAnimationCall2 call = reinterpret_cast<CuteQGraphPointAnimationCall2>(taken[2]);
      const QVariant * given = call(this, &start, &end, progress, &handled);
      if (handled && given) return *given;
    }
    return QGraphPointAnimation::interpolated(start, end, progress);
  }
#endif  // QT_CONFIG(animation)

  //  void QGraphPointAnimation::animate()
  void animate() override {
    if (taken[3]) {
      int handled = 0;
      CuteQGraphPointAnimationCall3 call = reinterpret_cast<CuteQGraphPointAnimationCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QGraphPointAnimation::animate();
  }

  //  void QGraphPointAnimation::end()
  void end() override {
    if (taken[4]) {
      int handled = 0;
      CuteQGraphPointAnimationCall4 call = reinterpret_cast<CuteQGraphPointAnimationCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QGraphPointAnimation::end();
  }

  //  void QGraphPointAnimation::valueUpdated(const QVariant &value)
  void valueUpdated(const QVariant &value) override {
    if (taken[5]) {
      int handled = 0;
      CuteQGraphPointAnimationCall5 call = reinterpret_cast<CuteQGraphPointAnimationCall5>(taken[5]);
      call(this, &value, &handled);
      if (handled) return;
    }
    QGraphPointAnimation::valueUpdated(value);
  }

#if QT_CONFIG(animation)
  //  int QVariantAnimation::duration() const
  int duration() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQGraphPointAnimationCall6 call = reinterpret_cast<CuteQGraphPointAnimationCall6>(taken[6]);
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
    if (taken[7]) {
      int handled = 0;
      CuteQGraphPointAnimationCall7 call = reinterpret_cast<CuteQGraphPointAnimationCall7>(taken[7]);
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
    if (taken[8]) {
      int handled = 0;
      CuteQGraphPointAnimationCall8 call = reinterpret_cast<CuteQGraphPointAnimationCall8>(taken[8]);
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
    if (taken[9]) {
      int handled = 0;
      CuteQGraphPointAnimationCall9 call = reinterpret_cast<CuteQGraphPointAnimationCall9>(taken[9]);
      call(this, static_cast<int>(newState), static_cast<int>(oldState), &handled);
      if (handled) return;
    }
    QVariantAnimation::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QVariantAnimation::updateCurrentValue(const QVariant &value)
  void updateCurrentValue(const QVariant &value) override {
    if (taken[10]) {
      int handled = 0;
      CuteQGraphPointAnimationCall10 call = reinterpret_cast<CuteQGraphPointAnimationCall10>(taken[10]);
      call(this, &value, &handled);
      if (handled) return;
    }
    QVariantAnimation::updateCurrentValue(value);
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void
  //      QAbstractAnimation::updateDirection(QAbstractAnimation::Direction
  //      direction)
  void updateDirection(QAbstractAnimation::Direction direction) override {
    if (taken[11]) {
      int handled = 0;
      CuteQGraphPointAnimationCall11 call = reinterpret_cast<CuteQGraphPointAnimationCall11>(taken[11]);
      call(this, static_cast<int>(direction), &handled);
      if (handled) return;
    }
    QAbstractAnimation::updateDirection(direction);
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQGraphPointAnimationCall12 call = reinterpret_cast<CuteQGraphPointAnimationCall12>(taken[12]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQGraphPointAnimationCall13 call = reinterpret_cast<CuteQGraphPointAnimationCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQGraphPointAnimationCall14 call = reinterpret_cast<CuteQGraphPointAnimationCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[15]) {
      int handled = 0;
      CuteQGraphPointAnimationCall15 call = reinterpret_cast<CuteQGraphPointAnimationCall15>(taken[15]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int handled = 0;
      CuteQGraphPointAnimationCall16 call = reinterpret_cast<CuteQGraphPointAnimationCall16>(taken[16]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int handled = 0;
      CuteQGraphPointAnimationCall17 call = reinterpret_cast<CuteQGraphPointAnimationCall17>(taken[17]);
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
    return cuteClassMeta ? cuteClassMeta : QGraphPointAnimation::metaObject();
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
    return QGraphPointAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGraphPointAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QGraphPointAnimation10metaObjectEv(
    const QGraphPointAnimation *self) {
  return self->metaObject();
}

//  void *QGraphPointAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QGraphPointAnimation11qt_metacastEPKc(
    QGraphPointAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphPointAnimation::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QGraphPointAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphPointAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QGraphPointAnimation::~QGraphPointAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphPointAnimationD1Ev(QGraphPointAnimation *self) {
  delete self;
}

//  GraphAnimationType QGraphPointAnimation::animationType()
extern "C" Q_DECL_EXPORT
QGraphAnimation::GraphAnimationType ritual_ZN20QGraphPointAnimation13animationTypeEv(
    QGraphPointAnimation *self) {
  return self->animationType();
}

//  void QGraphPointAnimation::setAnimatingValue(const QVariant &start, const
//      QVariant &end)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphPointAnimation17setAnimatingValueERK8QVariantS2_(
    QGraphPointAnimation *self,
    const QVariant *start,
    const QVariant *end) {
  self->setAnimatingValue(*start, *end);
}

//  QVariant QGraphPointAnimation::interpolated(const QVariant &start, const
//      QVariant &end, qreal progress) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QGraphPointAnimation12interpolatedERK8QVariantS2_d(
    const QGraphPointAnimation *self,
    const QVariant *start,
    const QVariant *end,
    qreal progress) {
  return new QVariant(self->interpolated(*start, *end, progress));
}

//  void QGraphPointAnimation::animate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphPointAnimation7animateEv(QGraphPointAnimation *self) {
  self->animate();
}

//  void QGraphPointAnimation::end()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphPointAnimation3endEv(QGraphPointAnimation *self) {
  self->end();
}

//  void QGraphPointAnimation::valueUpdated(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphPointAnimation12valueUpdatedERK8QVariant(
    QGraphPointAnimation *self,
    const QVariant *value) {
  self->valueUpdated(*value);
}

//  a Python function taken by a CuteQGraphPointAnimation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphPointAnimation(
    QGraphPointAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphPointAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QGraphPointAnimation, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGraphPointAnimation() {
  return &QGraphPointAnimation::staticMetaObject;
}

//  GraphAnimationType QGraphPointAnimation::animationType()
extern "C" Q_DECL_EXPORT
QGraphAnimation::GraphAnimationType ritual_own_ZN20QGraphPointAnimation13animationTypeEv(
    QGraphPointAnimation *self) {
  return self->QGraphPointAnimation::animationType();
}

//  void QGraphPointAnimation::setAnimatingValue(const QVariant &start, const
//      QVariant &end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphPointAnimation17setAnimatingValueERK8QVariantS2_(
    QGraphPointAnimation *self,
    const QVariant *start,
    const QVariant *end) {
  self->QGraphPointAnimation::setAnimatingValue(*start, *end);
}

//  QVariant QGraphPointAnimation::interpolated(const QVariant &start, const
//      QVariant &end, qreal progress) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK20QGraphPointAnimation12interpolatedERK8QVariantS2_d(
    const QGraphPointAnimation *self,
    const QVariant *start,
    const QVariant *end,
    qreal progress) {
  return new QVariant(
      self->QGraphPointAnimation::interpolated(
          *start,
          *end,
          progress));
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
