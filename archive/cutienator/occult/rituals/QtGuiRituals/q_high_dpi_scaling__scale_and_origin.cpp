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

//  QHighDpiScaling::ScaleAndOrigin::~ScaleAndOrigin()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHighDpiScaling14ScaleAndOriginD1Ev(
    QHighDpiScaling::ScaleAndOrigin *self) {
  delete self;
}

#endif  // !defined(QT_NO_HIGHDPISCALING)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_HIGHDPISCALING)
#include <QtCore/qpoint.h>

//  QHighDpiScaling::ScaleAndOrigin::ScaleAndOrigin()
extern "C" Q_DECL_EXPORT
QHighDpiScaling::ScaleAndOrigin *ritual_ZN15QHighDpiScaling14ScaleAndOriginC1Ev() {
  return new QHighDpiScaling::ScaleAndOrigin();
}

//  QHighDpiScaling::ScaleAndOrigin::ScaleAndOrigin(const
//      QHighDpiScaling::ScaleAndOrigin &other)
extern "C" Q_DECL_EXPORT
QHighDpiScaling::ScaleAndOrigin *ritual_ZN15QHighDpiScaling14ScaleAndOriginC1ERKS0_(
    const QHighDpiScaling::ScaleAndOrigin *other) {
  return new QHighDpiScaling::ScaleAndOrigin(*other);
}

//  reads the data member qreal QHighDpiScaling::ScaleAndOrigin::factor
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QHighDpiScaling14ScaleAndOrigin6factor(
    QHighDpiScaling::ScaleAndOrigin *self) {
  return self->factor;
}

//  writes the data member qreal QHighDpiScaling::ScaleAndOrigin::factor
extern "C" Q_DECL_EXPORT
void ritual_set_15QHighDpiScaling14ScaleAndOrigin6factor(
    QHighDpiScaling::ScaleAndOrigin *self,
    qreal value) {
  self->factor = value;
}

//  reads the data member QPoint QHighDpiScaling::ScaleAndOrigin::origin
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_15QHighDpiScaling14ScaleAndOrigin6origin(
    QHighDpiScaling::ScaleAndOrigin *self) {
  return &self->origin;
}

//  writes the data member QPoint QHighDpiScaling::ScaleAndOrigin::origin
extern "C" Q_DECL_EXPORT
void ritual_set_15QHighDpiScaling14ScaleAndOrigin6origin(
    QHighDpiScaling::ScaleAndOrigin *self,
    const QPoint *value) {
  self->origin = *value;
}

#endif  // !defined(QT_NO_HIGHDPISCALING)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_HIGHDPISCALING)

//  the QMetaType of QHighDpiScaling::ScaleAndOrigin, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHighDpiScaling_ScaleAndOrigin() {
  return new QMetaType(QMetaType::fromType<QHighDpiScaling::ScaleAndOrigin>());
}

#endif  // !defined(QT_NO_HIGHDPISCALING)
