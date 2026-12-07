//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qregion.h>
#include <QtCore/qpoint.h>

//  QWidgetPaintContext::QWidgetPaintContext(QPaintDevice *d, const QRegion
//      &r, const QPoint &o, QWidgetPrivate::DrawWidgetFlags f, QPainter *p,
//      QWidgetRepaintManager *rpm)
extern "C" Q_DECL_EXPORT
QWidgetPaintContext *ritual_ZN19QWidgetPaintContextC1EP12QPaintDeviceRK7QRegionRK6QPoint6QFlagsIN14QWidgetPrivate14DrawWidgetFlagEEP8QPainterP21QWidgetRepaintManager(
    QPaintDevice *d,
    const QRegion *r,
    const QPoint *o,
    int f,
    QPainter *p,
    QWidgetRepaintManager *rpm) {
  return new QWidgetPaintContext(
      d,
      *r,
      *o,
      QFlags<QWidgetPrivate::DrawWidgetFlag>::fromInt(f),
      p,
      rpm);
}

//  QWidgetPaintContext::~QWidgetPaintContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWidgetPaintContextD1Ev(QWidgetPaintContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWidgetPaintContext::QWidgetPaintContext(const QWidgetPaintContext
//      &other)
extern "C" Q_DECL_EXPORT
QWidgetPaintContext *ritual_ZN19QWidgetPaintContextC1ERKS_(
    const QWidgetPaintContext *other) {
  return new QWidgetPaintContext(*other);
}

//  reads the data member QPaintDevice * QWidgetPaintContext::pdev
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_get_19QWidgetPaintContext4pdev(
    QWidgetPaintContext *self) {
  return self->pdev;
}

//  writes the data member QPaintDevice * QWidgetPaintContext::pdev
extern "C" Q_DECL_EXPORT
void ritual_set_19QWidgetPaintContext4pdev(
    QWidgetPaintContext *self,
    QPaintDevice *value) {
  self->pdev = value;
}

//  reads the data member QRegion QWidgetPaintContext::rgn
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_19QWidgetPaintContext3rgn(QWidgetPaintContext *self) {
  return &self->rgn;
}

//  writes the data member QRegion QWidgetPaintContext::rgn
extern "C" Q_DECL_EXPORT
void ritual_set_19QWidgetPaintContext3rgn(
    QWidgetPaintContext *self,
    const QRegion *value) {
  self->rgn = *value;
}

//  reads the data member QPoint QWidgetPaintContext::offset
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_19QWidgetPaintContext6offset(QWidgetPaintContext *self) {
  return &self->offset;
}

//  writes the data member QPoint QWidgetPaintContext::offset
extern "C" Q_DECL_EXPORT
void ritual_set_19QWidgetPaintContext6offset(
    QWidgetPaintContext *self,
    const QPoint *value) {
  self->offset = *value;
}

//  reads the data member QWidgetPrivate::DrawWidgetFlags
//      QWidgetPaintContext::flags
extern "C" Q_DECL_EXPORT
int ritual_get_19QWidgetPaintContext5flags(QWidgetPaintContext *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QWidgetPrivate::DrawWidgetFlags
//      QWidgetPaintContext::flags
extern "C" Q_DECL_EXPORT
void ritual_set_19QWidgetPaintContext5flags(
    QWidgetPaintContext *self,
    int value) {
  self->flags = QFlags<QWidgetPrivate::DrawWidgetFlag>::fromInt(value);
}

//  reads the data member QPainter * QWidgetPaintContext::sharedPainter
extern "C" Q_DECL_EXPORT
QPainter *ritual_get_19QWidgetPaintContext13sharedPainter(
    QWidgetPaintContext *self) {
  return self->sharedPainter;
}

//  writes the data member QPainter * QWidgetPaintContext::sharedPainter
extern "C" Q_DECL_EXPORT
void ritual_set_19QWidgetPaintContext13sharedPainter(
    QWidgetPaintContext *self,
    QPainter *value) {
  self->sharedPainter = value;
}

//  reads the data member QWidgetRepaintManager *
//      QWidgetPaintContext::repaintManager
extern "C" Q_DECL_EXPORT
QWidgetRepaintManager *ritual_get_19QWidgetPaintContext14repaintManager(
    QWidgetPaintContext *self) {
  return self->repaintManager;
}

//  writes the data member QWidgetRepaintManager *
//      QWidgetPaintContext::repaintManager
extern "C" Q_DECL_EXPORT
void ritual_set_19QWidgetPaintContext14repaintManager(
    QWidgetPaintContext *self,
    QWidgetRepaintManager *value) {
  self->repaintManager = value;
}

//  reads the data member QPainter * QWidgetPaintContext::painter
extern "C" Q_DECL_EXPORT
QPainter *ritual_get_19QWidgetPaintContext7painter(
    QWidgetPaintContext *self) {
  return self->painter;
}

//  writes the data member QPainter * QWidgetPaintContext::painter
extern "C" Q_DECL_EXPORT
void ritual_set_19QWidgetPaintContext7painter(
    QWidgetPaintContext *self,
    QPainter *value) {
  self->painter = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWidgetPaintContext, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetPaintContext() {
  return new QMetaType(QMetaType::fromType<QWidgetPaintContext>());
}
