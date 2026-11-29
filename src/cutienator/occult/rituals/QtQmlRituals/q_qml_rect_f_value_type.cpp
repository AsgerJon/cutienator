//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>

//  void QQmlRectFValueType::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlRectFValueType20qt_qmlMarker_foreignEv(
    QQmlRectFValueType *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlRectFValueType::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlRectFValueType21qt_qmlMarker_extendedEv(
    QQmlRectFValueType *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlRectFValueType::QQmlRectFValueType()
extern "C" Q_DECL_EXPORT
QQmlRectFValueType *ritual_ZN18QQmlRectFValueTypeC1Ev() {
  return new QQmlRectFValueType();
}

//  QQmlRectFValueType::QQmlRectFValueType(const QRectF &rect)
extern "C" Q_DECL_EXPORT
QQmlRectFValueType *ritual_ZN18QQmlRectFValueTypeC1ERK6QRectF(
    const QRectF *rect) {
  return new QQmlRectFValueType(*rect);
}

//  QQmlRectFValueType::QQmlRectFValueType(const QRect &rect)
extern "C" Q_DECL_EXPORT
QQmlRectFValueType *ritual_ZN18QQmlRectFValueTypeC1ERK5QRect(
    const QRect *rect) {
  return new QQmlRectFValueType(*rect);
}

//  QString QQmlRectFValueType::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlRectFValueType8toStringEv(
    const QQmlRectFValueType *self) {
  return new QString(self->toString());
}

//  qreal QQmlRectFValueType::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlRectFValueType1xEv(const QQmlRectFValueType *self) {
  return self->x();
}

//  qreal QQmlRectFValueType::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlRectFValueType1yEv(const QQmlRectFValueType *self) {
  return self->y();
}

//  void QQmlRectFValueType::setX(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlRectFValueType4setXEd(
    QQmlRectFValueType *self,
    qreal a0) {
  self->setX(a0);
}

//  void QQmlRectFValueType::setY(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlRectFValueType4setYEd(
    QQmlRectFValueType *self,
    qreal a0) {
  self->setY(a0);
}

//  qreal QQmlRectFValueType::width() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlRectFValueType5widthEv(
    const QQmlRectFValueType *self) {
  return self->width();
}

//  qreal QQmlRectFValueType::height() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlRectFValueType6heightEv(
    const QQmlRectFValueType *self) {
  return self->height();
}

//  void QQmlRectFValueType::setWidth(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlRectFValueType8setWidthEd(
    QQmlRectFValueType *self,
    qreal a0) {
  self->setWidth(a0);
}

//  void QQmlRectFValueType::setHeight(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlRectFValueType9setHeightEd(
    QQmlRectFValueType *self,
    qreal a0) {
  self->setHeight(a0);
}

//  qreal QQmlRectFValueType::left() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlRectFValueType4leftEv(const QQmlRectFValueType *self) {
  return self->left();
}

//  qreal QQmlRectFValueType::right() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlRectFValueType5rightEv(
    const QQmlRectFValueType *self) {
  return self->right();
}

//  qreal QQmlRectFValueType::top() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlRectFValueType3topEv(const QQmlRectFValueType *self) {
  return self->top();
}

//  qreal QQmlRectFValueType::bottom() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlRectFValueType6bottomEv(
    const QQmlRectFValueType *self) {
  return self->bottom();
}

//  QQmlRectFValueType::~QQmlRectFValueType()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlRectFValueTypeD1Ev(QQmlRectFValueType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlRectFValueType::QQmlRectFValueType(const QQmlRectFValueType &other)
extern "C" Q_DECL_EXPORT
QQmlRectFValueType *ritual_ZN18QQmlRectFValueTypeC1ERKS_(
    const QQmlRectFValueType *other) {
  return new QQmlRectFValueType(*other);
}
