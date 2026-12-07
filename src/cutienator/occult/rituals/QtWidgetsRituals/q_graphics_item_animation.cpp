//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicsitemanimation.h, Qt 6.12.0. Changes made here are
//  lost, save ritual_cute_graphics_item_animation_point_steps and
//  ritual_cute_graphics_item_animation_number_steps, written by hand on
//  2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(easingcurve) && QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicsitemanimation.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtGui/qtransform.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>
#include <utility>
#include <QtCore/QPointF>

//  Only a class built on QGraphicsItemAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsItemAnimation : QGraphicsItemAnimation {
  using QGraphicsItemAnimation::beforeAnimationStep;
  using QGraphicsItemAnimation::afterAnimationStep;
};

//  A QGraphicsItemAnimation that Python can take functions over in. Every QGraphicsItemAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemAnimationCall0)(const void *, qreal, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemAnimationCall1)(const void *, qreal, int *);
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsItemAnimationCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsItemAnimationCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsItemAnimationCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsItemAnimationCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsItemAnimationCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsItemAnimationCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsItemAnimationCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGraphicsItemAnimation : public QGraphicsItemAnimation {
public:
  using QGraphicsItemAnimation::QGraphicsItemAnimation;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN22QGraphicsItemAnimation19beforeAnimationStepEd")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN22QGraphicsItemAnimation18afterAnimationStepEd")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItemAnimation::beforeAnimationStep(qreal step)
  void beforeAnimationStep(qreal step) override {
    if (taken[0]) {
      int handled = 0;
      CuteQGraphicsItemAnimationCall0 call = reinterpret_cast<CuteQGraphicsItemAnimationCall0>(taken[0]);
      call(this, step, &handled);
      if (handled) return;
    }
    QGraphicsItemAnimation::beforeAnimationStep(step);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItemAnimation::afterAnimationStep(qreal step)
  void afterAnimationStep(qreal step) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGraphicsItemAnimationCall1 call = reinterpret_cast<CuteQGraphicsItemAnimationCall1>(taken[1]);
      call(this, step, &handled);
      if (handled) return;
    }
    QGraphicsItemAnimation::afterAnimationStep(step);
  }
#endif  // QT_CONFIG(graphicsview)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQGraphicsItemAnimationCall2 call = reinterpret_cast<CuteQGraphicsItemAnimationCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQGraphicsItemAnimationCall3 call = reinterpret_cast<CuteQGraphicsItemAnimationCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQGraphicsItemAnimationCall4 call = reinterpret_cast<CuteQGraphicsItemAnimationCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQGraphicsItemAnimationCall5 call = reinterpret_cast<CuteQGraphicsItemAnimationCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQGraphicsItemAnimationCall6 call = reinterpret_cast<CuteQGraphicsItemAnimationCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQGraphicsItemAnimationCall7 call = reinterpret_cast<CuteQGraphicsItemAnimationCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQGraphicsItemAnimationCall8 call = reinterpret_cast<CuteQGraphicsItemAnimationCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QGraphicsItemAnimation::metaObject();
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
    return QGraphicsItemAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGraphicsItemAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QGraphicsItemAnimation10metaObjectEv(
    const QGraphicsItemAnimation *self) {
  return self->metaObject();
}

//  void *QGraphicsItemAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QGraphicsItemAnimation11qt_metacastEPKc(
    QGraphicsItemAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphicsItemAnimation::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QGraphicsItemAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphicsItemAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGraphicsItemAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QGraphicsItemAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGraphicsItemAnimation::tr(s, c, n));
}

//  QGraphicsItemAnimation::QGraphicsItemAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
QGraphicsItemAnimation *ritual_ZN22QGraphicsItemAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQGraphicsItemAnimation(parent);
}

//  QGraphicsItemAnimation::~QGraphicsItemAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimationD1Ev(QGraphicsItemAnimation *self) {
  delete self;
}

//  QGraphicsItem *QGraphicsItemAnimation::item() const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZNK22QGraphicsItemAnimation4itemEv(
    const QGraphicsItemAnimation *self) {
  return self->item();
}

//  void QGraphicsItemAnimation::setItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation7setItemEP13QGraphicsItem(
    QGraphicsItemAnimation *self,
    QGraphicsItem *item) {
  self->setItem(item);
}

//  QTimeLine *QGraphicsItemAnimation::timeLine() const
extern "C" Q_DECL_EXPORT
QTimeLine *ritual_ZNK22QGraphicsItemAnimation8timeLineEv(
    const QGraphicsItemAnimation *self) {
  return self->timeLine();
}

//  void QGraphicsItemAnimation::setTimeLine(QTimeLine *timeLine)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation11setTimeLineEP9QTimeLine(
    QGraphicsItemAnimation *self,
    QTimeLine *timeLine) {
  self->setTimeLine(timeLine);
}

//  QPointF QGraphicsItemAnimation::posAt(qreal step) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK22QGraphicsItemAnimation5posAtEd(
    const QGraphicsItemAnimation *self,
    qreal step) {
  return new QPointF(self->posAt(step));
}

//  QList<std::pair<qreal, QPointF>> QGraphicsItemAnimation::posList() const
extern "C" Q_DECL_EXPORT
QList<std::pair<qreal, QPointF>> *ritual_ZNK22QGraphicsItemAnimation7posListEv(
    const QGraphicsItemAnimation *self) {
  return new QList<std::pair<qreal, QPointF>>(self->posList());
}

//  void QGraphicsItemAnimation::setPosAt(qreal step, const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation8setPosAtEdRK7QPointF(
    QGraphicsItemAnimation *self,
    qreal step,
    const QPointF *pos) {
  self->setPosAt(step, *pos);
}

//  QTransform QGraphicsItemAnimation::transformAt(qreal step) const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK22QGraphicsItemAnimation11transformAtEd(
    const QGraphicsItemAnimation *self,
    qreal step) {
  return new QTransform(self->transformAt(step));
}

//  qreal QGraphicsItemAnimation::rotationAt(qreal step) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QGraphicsItemAnimation10rotationAtEd(
    const QGraphicsItemAnimation *self,
    qreal step) {
  return self->rotationAt(step);
}

//  QList<std::pair<qreal, qreal>> QGraphicsItemAnimation::rotationList()
//      const
extern "C" Q_DECL_EXPORT
QList<std::pair<qreal, qreal>> *ritual_ZNK22QGraphicsItemAnimation12rotationListEv(
    const QGraphicsItemAnimation *self) {
  return new QList<std::pair<qreal, qreal>>(self->rotationList());
}

//  void QGraphicsItemAnimation::setRotationAt(qreal step, qreal angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation13setRotationAtEdd(
    QGraphicsItemAnimation *self,
    qreal step,
    qreal angle) {
  self->setRotationAt(step, angle);
}

//  qreal QGraphicsItemAnimation::xTranslationAt(qreal step) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QGraphicsItemAnimation14xTranslationAtEd(
    const QGraphicsItemAnimation *self,
    qreal step) {
  return self->xTranslationAt(step);
}

//  qreal QGraphicsItemAnimation::yTranslationAt(qreal step) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QGraphicsItemAnimation14yTranslationAtEd(
    const QGraphicsItemAnimation *self,
    qreal step) {
  return self->yTranslationAt(step);
}

//  QList<std::pair<qreal, QPointF>>
//      QGraphicsItemAnimation::translationList() const
extern "C" Q_DECL_EXPORT
QList<std::pair<qreal, QPointF>> *ritual_ZNK22QGraphicsItemAnimation15translationListEv(
    const QGraphicsItemAnimation *self) {
  return new QList<std::pair<qreal, QPointF>>(self->translationList());
}

//  void QGraphicsItemAnimation::setTranslationAt(qreal step, qreal dx, qreal
//      dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation16setTranslationAtEddd(
    QGraphicsItemAnimation *self,
    qreal step,
    qreal dx,
    qreal dy) {
  self->setTranslationAt(step, dx, dy);
}

//  qreal QGraphicsItemAnimation::verticalScaleAt(qreal step) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QGraphicsItemAnimation15verticalScaleAtEd(
    const QGraphicsItemAnimation *self,
    qreal step) {
  return self->verticalScaleAt(step);
}

//  qreal QGraphicsItemAnimation::horizontalScaleAt(qreal step) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QGraphicsItemAnimation17horizontalScaleAtEd(
    const QGraphicsItemAnimation *self,
    qreal step) {
  return self->horizontalScaleAt(step);
}

//  QList<std::pair<qreal, QPointF>> QGraphicsItemAnimation::scaleList()
//      const
extern "C" Q_DECL_EXPORT
QList<std::pair<qreal, QPointF>> *ritual_ZNK22QGraphicsItemAnimation9scaleListEv(
    const QGraphicsItemAnimation *self) {
  return new QList<std::pair<qreal, QPointF>>(self->scaleList());
}

//  void QGraphicsItemAnimation::setScaleAt(qreal step, qreal sx, qreal sy)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation10setScaleAtEddd(
    QGraphicsItemAnimation *self,
    qreal step,
    qreal sx,
    qreal sy) {
  self->setScaleAt(step, sx, sy);
}

//  qreal QGraphicsItemAnimation::verticalShearAt(qreal step) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QGraphicsItemAnimation15verticalShearAtEd(
    const QGraphicsItemAnimation *self,
    qreal step) {
  return self->verticalShearAt(step);
}

//  qreal QGraphicsItemAnimation::horizontalShearAt(qreal step) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QGraphicsItemAnimation17horizontalShearAtEd(
    const QGraphicsItemAnimation *self,
    qreal step) {
  return self->horizontalShearAt(step);
}

//  QList<std::pair<qreal, QPointF>> QGraphicsItemAnimation::shearList()
//      const
extern "C" Q_DECL_EXPORT
QList<std::pair<qreal, QPointF>> *ritual_ZNK22QGraphicsItemAnimation9shearListEv(
    const QGraphicsItemAnimation *self) {
  return new QList<std::pair<qreal, QPointF>>(self->shearList());
}

//  void QGraphicsItemAnimation::setShearAt(qreal step, qreal sh, qreal sv)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation10setShearAtEddd(
    QGraphicsItemAnimation *self,
    qreal step,
    qreal sh,
    qreal sv) {
  self->setShearAt(step, sh, sv);
}

//  void QGraphicsItemAnimation::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation5clearEv(
    QGraphicsItemAnimation *self) {
  self->clear();
}

//  void QGraphicsItemAnimation::setStep(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation7setStepEd(
    QGraphicsItemAnimation *self,
    qreal x) {
  self->setStep(x);
}

//  void QGraphicsItemAnimation::beforeAnimationStep(qreal step)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation19beforeAnimationStepEd(
    QGraphicsItemAnimation *self,
    qreal step) {
  self->beforeAnimationStep(step);
}

//  void QGraphicsItemAnimation::afterAnimationStep(qreal step)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemAnimation18afterAnimationStepEd(
    QGraphicsItemAnimation *self,
    qreal step) {
  self->afterAnimationStep(step);
}

//  a Python function taken by a CuteQGraphicsItemAnimation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsItemAnimation(
    QGraphicsItemAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsItemAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QGraphicsItemAnimation, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGraphicsItemAnimation() {
  return &QGraphicsItemAnimation::staticMetaObject;
}

//  void QGraphicsItemAnimation::beforeAnimationStep(qreal step)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QGraphicsItemAnimation19beforeAnimationStepEd(
    QGraphicsItemAnimation *self,
    qreal step) {
  static_cast<OwnQGraphicsItemAnimation *>(self)->OwnQGraphicsItemAnimation::beforeAnimationStep(
      step);
}

//  void QGraphicsItemAnimation::afterAnimationStep(qreal step)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QGraphicsItemAnimation18afterAnimationStepEd(
    QGraphicsItemAnimation *self,
    qreal step) {
  static_cast<OwnQGraphicsItemAnimation *>(self)->OwnQGraphicsItemAnimation::afterAnimationStep(
      step);
}

//  a QList<std::pair<qreal, QPointF>> a ritual of QGraphicsItemAnimation
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGraphicsItemAnimation__QList_std_pair_qreal_QPointF(
    QList<std::pair<qreal, QPointF>> *self) {
  delete self;
}

//  a QList<std::pair<qreal, qreal>> a ritual of QGraphicsItemAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGraphicsItemAnimation__QList_std_pair_qreal_qreal(
    QList<std::pair<qreal, qreal>> *self) {
  delete self;
}

//  Written by hand on 2026-12-06, for QGraphicsItemAnimation.posList,
//  scaleList, shearList and translationList: a list of pairs has no cute
//  class, so the pairs of a QList<std::pair<qreal, QPointF>> a ritual gave
//  are laid out in one new QList<qreal>, each step followed by the x and
//  the y of its point, which Python pairs up again. The list given stays
//  as it is, for its own drop ritual.
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_cute_graphics_item_animation_point_steps(
    const QList<std::pair<qreal, QPointF>> *pairs) {
  QList<qreal> *flat = new QList<qreal>();
  flat->reserve(pairs->size() * 3);
  for (const std::pair<qreal, QPointF> &pair : *pairs) {
    flat->append(pair.first);
    flat->append(pair.second.x());
    flat->append(pair.second.y());
  }
  return flat;
}

//  Written by hand on 2026-12-06, for QGraphicsItemAnimation.rotationList:
//  as ritual_cute_graphics_item_animation_point_steps, for a
//  QList<std::pair<qreal, qreal>>: each step followed by its number.
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_cute_graphics_item_animation_number_steps(
    const QList<std::pair<qreal, qreal>> *pairs) {
  QList<qreal> *flat = new QList<qreal>();
  flat->reserve(pairs->size() * 2);
  for (const std::pair<qreal, qreal> &pair : *pairs) {
    flat->append(pair.first);
    flat->append(pair.second);
  }
  return flat;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(easingcurve) && QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(easingcurve) && QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  reads the data member QGraphicsItemAnimationPrivate *
//      QGraphicsItemAnimation::d
extern "C" Q_DECL_EXPORT
QGraphicsItemAnimationPrivate *ritual_get_22QGraphicsItemAnimation1d(
    QGraphicsItemAnimation *self) {
  return self->d;
}

//  writes the data member QGraphicsItemAnimationPrivate *
//      QGraphicsItemAnimation::d
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemAnimation1d(
    QGraphicsItemAnimation *self,
    QGraphicsItemAnimationPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(easingcurve) && QT_CONFIG(graphicsview)
