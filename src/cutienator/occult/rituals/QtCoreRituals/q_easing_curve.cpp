//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qeasingcurve.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(easingcurve)
#if QT_CONFIG(easingcurve)
#include <QtCore/qeasingcurve.h>
#include <QtCore/qpoint.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>

//  QEasingCurve::QEasingCurve(Type type)
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZN12QEasingCurveC1ENS_4TypeE(QEasingCurve::Type type) {
  return new QEasingCurve(type);
}

//  QEasingCurve::QEasingCurve(const QEasingCurve &other)
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZN12QEasingCurveC1ERKS_(const QEasingCurve *other) {
  return new QEasingCurve(*other);
}

//  QEasingCurve::~QEasingCurve()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QEasingCurveD1Ev(QEasingCurve *self) {
  delete self;
}

//  QEasingCurve &QEasingCurve::operator=(const QEasingCurve &other)
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZN12QEasingCurveaSERKS_(
    QEasingCurve *self,
    const QEasingCurve *other) {
  return &(self->operator=(*other));
}

//  QEasingCurve::QEasingCurve(QEasingCurve &&other)
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZN12QEasingCurveC1EOS_(QEasingCurve *other) {
  return new QEasingCurve(std::move(*other));
}

//  QEasingCurve &QEasingCurve::operator=(QEasingCurve &&other)
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZN12QEasingCurveaSEOS_(
    QEasingCurve *self,
    QEasingCurve *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QEasingCurve::swap(QEasingCurve &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QEasingCurve4swapERS_(
    QEasingCurve *self,
    QEasingCurve *other) {
  self->swap(*other);
}

//  qreal QEasingCurve::amplitude() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QEasingCurve9amplitudeEv(const QEasingCurve *self) {
  return self->amplitude();
}

//  void QEasingCurve::setAmplitude(qreal amplitude)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QEasingCurve12setAmplitudeEd(
    QEasingCurve *self,
    qreal amplitude) {
  self->setAmplitude(amplitude);
}

//  qreal QEasingCurve::period() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QEasingCurve6periodEv(const QEasingCurve *self) {
  return self->period();
}

//  void QEasingCurve::setPeriod(qreal period)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QEasingCurve9setPeriodEd(QEasingCurve *self, qreal period) {
  self->setPeriod(period);
}

//  qreal QEasingCurve::overshoot() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QEasingCurve9overshootEv(const QEasingCurve *self) {
  return self->overshoot();
}

//  void QEasingCurve::setOvershoot(qreal overshoot)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QEasingCurve12setOvershootEd(
    QEasingCurve *self,
    qreal overshoot) {
  self->setOvershoot(overshoot);
}

//  void QEasingCurve::addCubicBezierSegment(const QPointF &c1, const QPointF
//      &c2, const QPointF &endPoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QEasingCurve21addCubicBezierSegmentERK7QPointFS2_S2_(
    QEasingCurve *self,
    const QPointF *c1,
    const QPointF *c2,
    const QPointF *endPoint) {
  self->addCubicBezierSegment(*c1, *c2, *endPoint);
}

//  void QEasingCurve::addTCBSegment(const QPointF &nextPoint, qreal t, qreal
//      c, qreal b)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QEasingCurve13addTCBSegmentERK7QPointFddd(
    QEasingCurve *self,
    const QPointF *nextPoint,
    qreal t,
    qreal c,
    qreal b) {
  self->addTCBSegment(*nextPoint, t, c, b);
}

//  QList<QPointF> QEasingCurve::toCubicSpline() const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZNK12QEasingCurve13toCubicSplineEv(
    const QEasingCurve *self) {
  return new QList<QPointF>(self->toCubicSpline());
}

//  Type QEasingCurve::type() const
extern "C" Q_DECL_EXPORT
QEasingCurve::Type ritual_ZNK12QEasingCurve4typeEv(
    const QEasingCurve *self) {
  return self->type();
}

//  void QEasingCurve::setType(Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QEasingCurve7setTypeENS_4TypeE(
    QEasingCurve *self,
    QEasingCurve::Type type) {
  self->setType(type);
}

//  void QEasingCurve::setCustomType(EasingFunction func)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QEasingCurve13setCustomTypeEPFddE(
    QEasingCurve *self,
    void *func) {
  self->setCustomType(reinterpret_cast<QEasingCurve::EasingFunction>(func));
}

//  EasingFunction QEasingCurve::customType() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK12QEasingCurve10customTypeEv(const QEasingCurve *self) {
  return reinterpret_cast<void *>(self->customType());
}

//  qreal QEasingCurve::valueForProgress(qreal progress) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QEasingCurve16valueForProgressEd(
    const QEasingCurve *self,
    qreal progress) {
  return self->valueForProgress(progress);
}

//  QEasingCurve QEasingCurve::fromCubicBezier(QPointF c1, QPointF c2)
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZN12QEasingCurve15fromCubicBezierE7QPointFS0_(
    const QPointF *c1,
    const QPointF *c2) {
  return new QEasingCurve(QEasingCurve::fromCubicBezier(*c1, *c2));
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, const QEasingCurve &item)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK12QEasingCurve(
    const QDebug *debug,
    const QEasingCurve *item) {
  return new QDebug(operator<<(*debug, *item));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &a0, const QEasingCurve &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK12QEasingCurve(
    QDataStream *a0,
    const QEasingCurve *a1) {
  return &(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &a0, QEasingCurve &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR12QEasingCurve(
    QDataStream *a0,
    QEasingCurve *a1) {
  return &(operator>>(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator==(const QEasingCurve &lhs, const QEasingCurve &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12QEasingCurveS1_(
    const QEasingCurve *lhs,
    const QEasingCurve *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator!=(const QEasingCurve &lhs, const QEasingCurve &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12QEasingCurveS1_(
    const QEasingCurve *lhs,
    const QEasingCurve *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#endif  // QT_CONFIG(easingcurve)
#endif  // QT_CONFIG(easingcurve)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(easingcurve)
#if QT_CONFIG(easingcurve)

//  reads the data member QEasingCurvePrivate * QEasingCurve::d_ptr
extern "C" Q_DECL_EXPORT
QEasingCurvePrivate *ritual_get_12QEasingCurve5d_ptr(QEasingCurve *self) {
  return self->d_ptr;
}

//  writes the data member QEasingCurvePrivate * QEasingCurve::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_12QEasingCurve5d_ptr(
    QEasingCurve *self,
    QEasingCurvePrivate *value) {
  self->d_ptr = value;
}

#endif  // QT_CONFIG(easingcurve)
#endif  // QT_CONFIG(easingcurve)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(easingcurve)
#if QT_CONFIG(easingcurve)

//  the QMetaType of QEasingCurve, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEasingCurve() {
  return new QMetaType(QMetaType::fromType<QEasingCurve>());
}

//  the meta-object moc wrote for QEasingCurve, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QEasingCurve() {
  return &QEasingCurve::staticMetaObject;
}

#endif  // QT_CONFIG(easingcurve)
#endif  // QT_CONFIG(easingcurve)
