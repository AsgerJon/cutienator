//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qpolygon.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand:
//  'ritual_ZN8QPolygon9setPointsEiiiz',
//  'ritual_ZN8QPolygon9putPointsEiiiiz'. Kept as it is when the generator
//  runs again.
#include <QtGui/qpolygon.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QPolygon::QPolygon()
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZN8QPolygonC1Ev() {
  return new QPolygon();
}

//  QPolygon::QPolygon(const QList<QPoint> &v)
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZN8QPolygonC1ERK5QListI6QPointE(const QList<QPoint> *v) {
  return new QPolygon(*v);
}

//  QPolygon::QPolygon(QList<QPoint> &&v)
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZN8QPolygonC1EO5QListI6QPointE(QList<QPoint> *v) {
  return new QPolygon(std::move(*v));
}

//  QPolygon::QPolygon(const QRect &r, bool closed)
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZN8QPolygonC1ERK5QRectb(const QRect *r, bool closed) {
  return new QPolygon(*r, closed);
}

//  QPolygon::QPolygon(int nPoints, const int *points)
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZN8QPolygonC1EiPKi(int nPoints, const int *points) {
  return new QPolygon(nPoints, points);
}

//  void QPolygon::swap(QPolygon &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon4swapERS_(QPolygon *self, QPolygon *other) {
  self->swap(*other);
}

//  QVariant QPolygon::operator QVariant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK8QPolygoncv8QVariantEv(const QPolygon *self) {
  return new QVariant(self->operator QVariant());
}

//  void QPolygon::translate(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon9translateEii(QPolygon *self, int dx, int dy) {
  self->translate(dx, dy);
}

//  void QPolygon::translate(const QPoint &offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon9translateERK6QPoint(
    QPolygon *self,
    const QPoint *offset) {
  self->translate(*offset);
}

//  QPolygon QPolygon::translated(int dx, int dy) const
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZNK8QPolygon10translatedEii(
    const QPolygon *self,
    int dx,
    int dy) {
  return new QPolygon(self->translated(dx, dy));
}

//  QPolygon QPolygon::translated(const QPoint &offset) const
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZNK8QPolygon10translatedERK6QPoint(
    const QPolygon *self,
    const QPoint *offset) {
  return new QPolygon(self->translated(*offset));
}

//  QRect QPolygon::boundingRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK8QPolygon12boundingRectEv(const QPolygon *self) {
  return new QRect(self->boundingRect());
}

//  void QPolygon::point(int i, int *x, int *y) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QPolygon5pointEiPiS0_(
    const QPolygon *self,
    int i,
    int *x,
    int *y) {
  self->point(i, x, y);
}

//  QPoint QPolygon::point(int i) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK8QPolygon5pointEi(const QPolygon *self, int i) {
  return new QPoint(self->point(i));
}

//  void QPolygon::setPoint(int index, int x, int y)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon8setPointEiii(
    QPolygon *self,
    int index,
    int x,
    int y) {
  self->setPoint(index, x, y);
}

//  void QPolygon::setPoint(int index, const QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon8setPointEiRK6QPoint(
    QPolygon *self,
    int index,
    const QPoint *p) {
  self->setPoint(index, *p);
}

//  void QPolygon::setPoints(int nPoints, const int *points)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon9setPointsEiPKi(
    QPolygon *self,
    int nPoints,
    const int *points) {
  self->setPoints(nPoints, points);
}

//  void QPolygon::putPoints(int index, int nPoints, const int *points)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon9putPointsEiiPKi(
    QPolygon *self,
    int index,
    int nPoints,
    const int *points) {
  self->putPoints(index, nPoints, points);
}

//  void QPolygon::putPoints(int index, int nPoints, const QPolygon &from,
//      int fromIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon9putPointsEiiRKS_i(
    QPolygon *self,
    int index,
    int nPoints,
    const QPolygon *from,
    int fromIndex) {
  self->putPoints(index, nPoints, *from, fromIndex);
}

//  bool QPolygon::containsPoint(const QPoint &pt, Qt::FillRule fillRule)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QPolygon13containsPointERK6QPointN2Qt8FillRuleE(
    const QPolygon *self,
    const QPoint *pt,
    Qt::FillRule fillRule) {
  return self->containsPoint(*pt, fillRule);
}

//  QPolygon QPolygon::united(const QPolygon &r) const
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZNK8QPolygon6unitedERKS_(
    const QPolygon *self,
    const QPolygon *r) {
  return new QPolygon(self->united(*r));
}

//  QPolygon QPolygon::intersected(const QPolygon &r) const
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZNK8QPolygon11intersectedERKS_(
    const QPolygon *self,
    const QPolygon *r) {
  return new QPolygon(self->intersected(*r));
}

//  QPolygon QPolygon::subtracted(const QPolygon &r) const
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZNK8QPolygon10subtractedERKS_(
    const QPolygon *self,
    const QPolygon *r) {
  return new QPolygon(self->subtracted(*r));
}

//  bool QPolygon::intersects(const QPolygon &r) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QPolygon10intersectsERKS_(
    const QPolygon *self,
    const QPolygon *r) {
  return self->intersects(*r);
}

//  QPolygonF QPolygon::toPolygonF() const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK8QPolygon10toPolygonFEv(const QPolygon *self) {
  return new QPolygonF(self->toPolygonF());
}

//  QPolygon::~QPolygon()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygonD1Ev(QPolygon *self) {
  delete self;
}

//  void QPolygon::setPoints(int nPoints, int firstx, int firsty, ...)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon9setPointsEiiiz(
    QPolygon *self,
    int nPoints,
    const int *points) {
  self->setPoints(nPoints, points);
}

//  void QPolygon::putPoints(int index, int nPoints, int firstx, int
//      firsty, ...)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPolygon9putPointsEiiiiz(
    QPolygon *self,
    int index,
    int nPoints,
    const int *points) {
  self->putPoints(index, nPoints, points);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPolygon::QPolygon(const QPolygon &other)
extern "C" Q_DECL_EXPORT
QPolygon *ritual_ZN8QPolygonC1ERKS_(const QPolygon *other) {
  return new QPolygon(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPolygon, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPolygon() {
  return new QMetaType(QMetaType::fromType<QPolygon>());
}
