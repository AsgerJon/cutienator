//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qguiapplication_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qguiapplication_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QGuiApplicationPrivate::SynthesizedMouseData::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_22QGuiApplicationPrivate20SynthesizedMouseData6window(
    QGuiApplicationPrivate::SynthesizedMouseData *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QGuiApplicationPrivate::SynthesizedMouseData::window
extern "C" Q_DECL_EXPORT
void ritual_set_22QGuiApplicationPrivate20SynthesizedMouseData6window(
    QGuiApplicationPrivate::SynthesizedMouseData *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGuiApplicationPrivate::SynthesizedMouseData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGuiApplicationPrivate_SynthesizedMouseData() {
  return new QMetaType(QMetaType::fromType<QGuiApplicationPrivate::SynthesizedMouseData>());
}
