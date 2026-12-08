//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qbeziereasing_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qbeziereasing_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qbezier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QBezierEasing::addCubicBezierSegment(const QPointF &c1, const
//      QPointF &c2, const QPointF &endPoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBezierEasing21addCubicBezierSegmentERK7QPointFS2_S2_(
    QBezierEasing *self,
    const QPointF *c1,
    const QPointF *c2,
    const QPointF *endPoint) {
  self->addCubicBezierSegment(*c1, *c2, *endPoint);
}

//  qreal QBezierEasing::valueForProgress(qreal progress) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QBezierEasing16valueForProgressEd(
    const QBezierEasing *self,
    qreal progress) {
  return self->valueForProgress(progress);
}

//  QBezier QBezierEasing::bezier() const
extern "C" Q_DECL_EXPORT
QBezier *ritual_ZNK13QBezierEasing6bezierEv(const QBezierEasing *self) {
  return new QBezier(self->bezier());
}

//  qreal QBezierEasing::tForX(qreal x) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QBezierEasing5tForXEd(const QBezierEasing *self, qreal x) {
  return self->tForX(x);
}

//  QBezierEasing::~QBezierEasing()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBezierEasingD1Ev(QBezierEasing *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBezierEasing::QBezierEasing()
extern "C" Q_DECL_EXPORT
QBezierEasing *ritual_ZN13QBezierEasingC1Ev() {
  return new QBezierEasing();
}

//  QBezierEasing::QBezierEasing(const QBezierEasing &other)
extern "C" Q_DECL_EXPORT
QBezierEasing *ritual_ZN13QBezierEasingC1ERKS_(const QBezierEasing *other) {
  return new QBezierEasing(*other);
}

//  reads the data member QBezier QBezierEasing::mBezier
extern "C" Q_DECL_EXPORT
QBezier *ritual_get_13QBezierEasing7mBezier(QBezierEasing *self) {
  return &self->mBezier;
}

//  writes the data member QBezier QBezierEasing::mBezier
extern "C" Q_DECL_EXPORT
void ritual_set_13QBezierEasing7mBezier(
    QBezierEasing *self,
    const QBezier *value) {
  self->mBezier = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBezierEasing, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBezierEasing() {
  return new QMetaType(QMetaType::fromType<QBezierEasing>());
}
