//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qhighdpiscaling_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_HIGHDPISCALING)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qhighdpiscaling_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHighDpiScaling::Point::~Point()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHighDpiScaling5PointD1Ev(QHighDpiScaling::Point *self) {
  delete self;
}

#endif  // !defined(QT_NO_HIGHDPISCALING)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_HIGHDPISCALING)
#include <QtCore/qpoint.h>

//  QHighDpiScaling::Point::Point()
extern "C" Q_DECL_EXPORT
QHighDpiScaling::Point *ritual_ZN15QHighDpiScaling5PointC1Ev() {
  return new QHighDpiScaling::Point();
}

//  QHighDpiScaling::Point::Point(const QHighDpiScaling::Point &other)
extern "C" Q_DECL_EXPORT
QHighDpiScaling::Point *ritual_ZN15QHighDpiScaling5PointC1ERKS0_(
    const QHighDpiScaling::Point *other) {
  return new QHighDpiScaling::Point(*other);
}

//  reads the data member Kind QHighDpiScaling::Point::kind
extern "C" Q_DECL_EXPORT
QHighDpiScaling::Point::Kind ritual_get_15QHighDpiScaling5Point4kind(
    QHighDpiScaling::Point *self) {
  return self->kind;
}

//  writes the data member Kind QHighDpiScaling::Point::kind
extern "C" Q_DECL_EXPORT
void ritual_set_15QHighDpiScaling5Point4kind(
    QHighDpiScaling::Point *self,
    QHighDpiScaling::Point::Kind value) {
  self->kind = value;
}

//  reads the data member QPoint QHighDpiScaling::Point::point
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_15QHighDpiScaling5Point5point(
    QHighDpiScaling::Point *self) {
  return &self->point;
}

//  writes the data member QPoint QHighDpiScaling::Point::point
extern "C" Q_DECL_EXPORT
void ritual_set_15QHighDpiScaling5Point5point(
    QHighDpiScaling::Point *self,
    const QPoint *value) {
  self->point = *value;
}

#endif  // !defined(QT_NO_HIGHDPISCALING)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_HIGHDPISCALING)

//  the QMetaType of QHighDpiScaling::Point, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHighDpiScaling_Point() {
  return new QMetaType(QMetaType::fromType<QHighDpiScaling::Point>());
}

#endif  // !defined(QT_NO_HIGHDPISCALING)
