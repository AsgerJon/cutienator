//  Written by dev_tooling.RitualGenerator from the records of
//  QtPdf/6.12.0/QtPdf/private/qpdfselection_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtPdf/private/qtpdfglobal_p.h>
#include <QtPdf/QtPdf>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPdf/private/qpdfselection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qpolygon.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  QPdfSelectionPrivate::QPdfSelectionPrivate()
extern "C" Q_DECL_EXPORT
QPdfSelectionPrivate *ritual_ZN20QPdfSelectionPrivateC1Ev() {
  return new QPdfSelectionPrivate();
}

//  QPdfSelectionPrivate::QPdfSelectionPrivate(const QString &text,
//      QList<QPolygonF> bounds, QRectF boundingRect, int startIndex, int
//      endIndex)
extern "C" Q_DECL_EXPORT
QPdfSelectionPrivate *ritual_ZN20QPdfSelectionPrivateC1ERK7QString5QListI9QPolygonFE6QRectFii(
    const QString *text,
    const QList<QPolygonF> *bounds,
    const QRectF *boundingRect,
    int startIndex,
    int endIndex) {
  return new QPdfSelectionPrivate(
      *text,
      *bounds,
      *boundingRect,
      startIndex,
      endIndex);
}

//  QPdfSelectionPrivate::~QPdfSelectionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPdfSelectionPrivateD1Ev(QPdfSelectionPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPdfSelectionPrivate::QPdfSelectionPrivate(const QPdfSelectionPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QPdfSelectionPrivate *ritual_ZN20QPdfSelectionPrivateC1ERKS_(
    const QPdfSelectionPrivate *other) {
  return new QPdfSelectionPrivate(*other);
}

//  reads the data member QString QPdfSelectionPrivate::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QPdfSelectionPrivate4text(QPdfSelectionPrivate *self) {
  return new QString(self->text);
}

//  writes the data member QString QPdfSelectionPrivate::text
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfSelectionPrivate4text(
    QPdfSelectionPrivate *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QList<QPolygonF> QPdfSelectionPrivate::bounds
extern "C" Q_DECL_EXPORT
QList<QPolygonF> *ritual_get_20QPdfSelectionPrivate6bounds(
    QPdfSelectionPrivate *self) {
  return &self->bounds;
}

//  writes the data member QList<QPolygonF> QPdfSelectionPrivate::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfSelectionPrivate6bounds(
    QPdfSelectionPrivate *self,
    const QList<QPolygonF> *value) {
  self->bounds = *value;
}

//  reads the data member QRectF QPdfSelectionPrivate::boundingRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_20QPdfSelectionPrivate12boundingRect(
    QPdfSelectionPrivate *self) {
  return &self->boundingRect;
}

//  writes the data member QRectF QPdfSelectionPrivate::boundingRect
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfSelectionPrivate12boundingRect(
    QPdfSelectionPrivate *self,
    const QRectF *value) {
  self->boundingRect = *value;
}

//  reads the data member int QPdfSelectionPrivate::startIndex
extern "C" Q_DECL_EXPORT
int ritual_get_20QPdfSelectionPrivate10startIndex(
    QPdfSelectionPrivate *self) {
  return self->startIndex;
}

//  writes the data member int QPdfSelectionPrivate::startIndex
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfSelectionPrivate10startIndex(
    QPdfSelectionPrivate *self,
    int value) {
  self->startIndex = value;
}

//  reads the data member int QPdfSelectionPrivate::endIndex
extern "C" Q_DECL_EXPORT
int ritual_get_20QPdfSelectionPrivate8endIndex(QPdfSelectionPrivate *self) {
  return self->endIndex;
}

//  writes the data member int QPdfSelectionPrivate::endIndex
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfSelectionPrivate8endIndex(
    QPdfSelectionPrivate *self,
    int value) {
  self->endIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPdfSelectionPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfSelectionPrivate() {
  return new QMetaType(QMetaType::fromType<QPdfSelectionPrivate>());
}
