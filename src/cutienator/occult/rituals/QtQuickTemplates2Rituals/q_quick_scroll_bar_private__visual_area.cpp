//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickscrollbar_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickscrollbar_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickScrollBarPrivate::VisualArea::VisualArea(qreal pos, qreal sz)
extern "C" Q_DECL_EXPORT
QQuickScrollBarPrivate::VisualArea *ritual_ZN22QQuickScrollBarPrivate10VisualAreaC1Edd(
    qreal pos,
    qreal sz) {
  return new QQuickScrollBarPrivate::VisualArea(pos, sz);
}

//  QQuickScrollBarPrivate::VisualArea::~VisualArea()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickScrollBarPrivate10VisualAreaD1Ev(
    QQuickScrollBarPrivate::VisualArea *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickScrollBarPrivate::VisualArea::VisualArea(const
//      QQuickScrollBarPrivate::VisualArea &other)
extern "C" Q_DECL_EXPORT
QQuickScrollBarPrivate::VisualArea *ritual_ZN22QQuickScrollBarPrivate10VisualAreaC1ERKS0_(
    const QQuickScrollBarPrivate::VisualArea *other) {
  return new QQuickScrollBarPrivate::VisualArea(*other);
}

//  reads the data member qreal QQuickScrollBarPrivate::VisualArea::position
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickScrollBarPrivate10VisualArea8position(
    QQuickScrollBarPrivate::VisualArea *self) {
  return self->position;
}

//  writes the data member qreal QQuickScrollBarPrivate::VisualArea::position
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickScrollBarPrivate10VisualArea8position(
    QQuickScrollBarPrivate::VisualArea *self,
    qreal value) {
  self->position = value;
}

//  reads the data member qreal QQuickScrollBarPrivate::VisualArea::size
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickScrollBarPrivate10VisualArea4size(
    QQuickScrollBarPrivate::VisualArea *self) {
  return self->size;
}

//  writes the data member qreal QQuickScrollBarPrivate::VisualArea::size
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickScrollBarPrivate10VisualArea4size(
    QQuickScrollBarPrivate::VisualArea *self,
    qreal value) {
  self->size = value;
}
