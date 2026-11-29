//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qguiapplication_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qguiapplication_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QGuiApplicationPrivate::SynthesizedMouseData::SynthesizedMouseData(const
//      QPointF &p, const QPointF &sp, QWindow *w)
extern "C" Q_DECL_EXPORT
QGuiApplicationPrivate::SynthesizedMouseData *ritual_ZN22QGuiApplicationPrivate20SynthesizedMouseDataC1ERK7QPointFS3_P7QWindow(
    const QPointF *p,
    const QPointF *sp,
    QWindow *w) {
  return new QGuiApplicationPrivate::SynthesizedMouseData(*p, *sp, w);
}

//  QGuiApplicationPrivate::SynthesizedMouseData::~SynthesizedMouseData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGuiApplicationPrivate20SynthesizedMouseDataD1Ev(
    QGuiApplicationPrivate::SynthesizedMouseData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGuiApplicationPrivate::SynthesizedMouseData::SynthesizedMouseData(const
//      QGuiApplicationPrivate::SynthesizedMouseData &other)
extern "C" Q_DECL_EXPORT
QGuiApplicationPrivate::SynthesizedMouseData *ritual_ZN22QGuiApplicationPrivate20SynthesizedMouseDataC1ERKS0_(
    const QGuiApplicationPrivate::SynthesizedMouseData *other) {
  return new QGuiApplicationPrivate::SynthesizedMouseData(*other);
}

//  reads the data member QPointF
//      QGuiApplicationPrivate::SynthesizedMouseData::pos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_22QGuiApplicationPrivate20SynthesizedMouseData3pos(
    QGuiApplicationPrivate::SynthesizedMouseData *self) {
  return &self->pos;
}

//  writes the data member QPointF
//      QGuiApplicationPrivate::SynthesizedMouseData::pos
extern "C" Q_DECL_EXPORT
void ritual_set_22QGuiApplicationPrivate20SynthesizedMouseData3pos(
    QGuiApplicationPrivate::SynthesizedMouseData *self,
    const QPointF *value) {
  self->pos = *value;
}

//  reads the data member QPointF
//      QGuiApplicationPrivate::SynthesizedMouseData::screenPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_22QGuiApplicationPrivate20SynthesizedMouseData9screenPos(
    QGuiApplicationPrivate::SynthesizedMouseData *self) {
  return &self->screenPos;
}

//  writes the data member QPointF
//      QGuiApplicationPrivate::SynthesizedMouseData::screenPos
extern "C" Q_DECL_EXPORT
void ritual_set_22QGuiApplicationPrivate20SynthesizedMouseData9screenPos(
    QGuiApplicationPrivate::SynthesizedMouseData *self,
    const QPointF *value) {
  self->screenPos = *value;
}
