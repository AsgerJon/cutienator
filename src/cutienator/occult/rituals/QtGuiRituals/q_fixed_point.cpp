//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfixed_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfixed_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QFixedPoint::QFixedPoint()
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_ZN11QFixedPointC1Ev() {
  return new QFixedPoint();
}

//  QFixedPoint::QFixedPoint(QFixed _x, QFixed _y)
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_ZN11QFixedPointC1E6QFixedS0_(
    const QFixed *_x,
    const QFixed *_y) {
  return new QFixedPoint(*_x, *_y);
}

//  QPointF QFixedPoint::toPointF() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK11QFixedPoint8toPointFEv(const QFixedPoint *self) {
  return new QPointF(self->toPointF());
}

//  QFixedPoint QFixedPoint::fromPointF(const QPointF &p)
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_ZN11QFixedPoint10fromPointFERK7QPointF(
    const QPointF *p) {
  return new QFixedPoint(QFixedPoint::fromPointF(*p));
}

//  bool QFixedPoint::operator==(const QFixedPoint &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFixedPointeqERKS_(
    const QFixedPoint *self,
    const QFixedPoint *other) {
  return self->operator==(*other);
}

//  QFixedPoint::~QFixedPoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFixedPointD1Ev(QFixedPoint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QFixedPoint::QFixedPoint(const QFixedPoint &other)
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_ZN11QFixedPointC1ERKS_(const QFixedPoint *other) {
  return new QFixedPoint(*other);
}

//  reads the data member QFixed QFixedPoint::x
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFixedPoint1x(QFixedPoint *self) {
  return &self->x;
}

//  writes the data member QFixed QFixedPoint::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QFixedPoint1x(QFixedPoint *self, const QFixed *value) {
  self->x = *value;
}

//  reads the data member QFixed QFixedPoint::y
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFixedPoint1y(QFixedPoint *self) {
  return &self->y;
}

//  writes the data member QFixed QFixedPoint::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QFixedPoint1y(QFixedPoint *self, const QFixed *value) {
  self->y = *value;
}

//  QList<QFixedPoint>::QList()
extern "C" Q_DECL_EXPORT
QList<QFixedPoint> *ritual_list_make_QFixedPoint() {
  return new QList<QFixedPoint>();
}

//  void QList<QFixedPoint>::append(const QFixedPoint &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QFixedPoint(
    QList<QFixedPoint> *self,
    const QFixedPoint *element) {
  self->append(*element);
}

//  qsizetype QList<QFixedPoint>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QFixedPoint(const QList<QFixedPoint> *self) {
  return self->size();
}

//  const QFixedPoint &QList<QFixedPoint>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_list_at_QFixedPoint(
    const QList<QFixedPoint> *self,
    long long index) {
  return new QFixedPoint(self->at(index));
}

//  QList<QFixedPoint>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QFixedPoint(QList<QFixedPoint> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFixedPoint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFixedPoint() {
  return new QMetaType(QMetaType::fromType<QFixedPoint>());
}

//  the QMetaType of QList<QFixedPoint>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QFixedPoint() {
  return new QMetaType(QMetaType::fromType<QList<QFixedPoint>>());
}

//  the QMetaSequence of QList<QFixedPoint>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QFixedPoint() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QFixedPoint>>());
}
