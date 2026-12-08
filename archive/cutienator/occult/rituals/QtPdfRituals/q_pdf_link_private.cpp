//  Written by dev_tooling.RitualGenerator from the records of
//  QtPdf/6.12.0/QtPdf/private/qpdflink_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtPdf/private/qtpdfglobal_p.h>
#include <QtPdf/QtPdf>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPdf/private/qpdflink_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QPdfLinkPrivate::QPdfLinkPrivate()
extern "C" Q_DECL_EXPORT
QPdfLinkPrivate *ritual_ZN15QPdfLinkPrivateC1Ev() {
  return new QPdfLinkPrivate();
}

//  QPdfLinkPrivate::QPdfLinkPrivate(int page, QPointF location, qreal zoom)
extern "C" Q_DECL_EXPORT
QPdfLinkPrivate *ritual_ZN15QPdfLinkPrivateC1Ei7QPointFd(
    int page,
    const QPointF *location,
    qreal zoom) {
  return new QPdfLinkPrivate(page, *location, zoom);
}

//  QPdfLinkPrivate::QPdfLinkPrivate(int page, QList<QRectF> rects, QString
//      contextBefore, QString contextAfter)
extern "C" Q_DECL_EXPORT
QPdfLinkPrivate *ritual_ZN15QPdfLinkPrivateC1Ei5QListI6QRectFE7QStringS3_(
    int page,
    const QList<QRectF> *rects,
    const QString *contextBefore,
    const QString *contextAfter) {
  return new QPdfLinkPrivate(page, *rects, *contextBefore, *contextAfter);
}

//  QPdfLinkPrivate::~QPdfLinkPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfLinkPrivateD1Ev(QPdfLinkPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  QPdfLinkPrivate::QPdfLinkPrivate(const QPdfLinkPrivate &other)
extern "C" Q_DECL_EXPORT
QPdfLinkPrivate *ritual_ZN15QPdfLinkPrivateC1ERKS_(
    const QPdfLinkPrivate *other) {
  return new QPdfLinkPrivate(*other);
}

//  reads the data member int QPdfLinkPrivate::page
extern "C" Q_DECL_EXPORT
int ritual_get_15QPdfLinkPrivate4page(QPdfLinkPrivate *self) {
  return self->page;
}

//  writes the data member int QPdfLinkPrivate::page
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfLinkPrivate4page(QPdfLinkPrivate *self, int value) {
  self->page = value;
}

//  reads the data member QPointF QPdfLinkPrivate::location
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_15QPdfLinkPrivate8location(QPdfLinkPrivate *self) {
  return &self->location;
}

//  writes the data member QPointF QPdfLinkPrivate::location
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfLinkPrivate8location(
    QPdfLinkPrivate *self,
    const QPointF *value) {
  self->location = *value;
}

//  reads the data member qreal QPdfLinkPrivate::zoom
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QPdfLinkPrivate4zoom(QPdfLinkPrivate *self) {
  return self->zoom;
}

//  writes the data member qreal QPdfLinkPrivate::zoom
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfLinkPrivate4zoom(QPdfLinkPrivate *self, qreal value) {
  self->zoom = value;
}

//  reads the data member QString QPdfLinkPrivate::contextBefore
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QPdfLinkPrivate13contextBefore(QPdfLinkPrivate *self) {
  return new QString(self->contextBefore);
}

//  writes the data member QString QPdfLinkPrivate::contextBefore
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfLinkPrivate13contextBefore(
    QPdfLinkPrivate *self,
    const QString *value) {
  self->contextBefore = *value;
}

//  reads the data member QString QPdfLinkPrivate::contextAfter
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QPdfLinkPrivate12contextAfter(QPdfLinkPrivate *self) {
  return new QString(self->contextAfter);
}

//  writes the data member QString QPdfLinkPrivate::contextAfter
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfLinkPrivate12contextAfter(
    QPdfLinkPrivate *self,
    const QString *value) {
  self->contextAfter = *value;
}

//  reads the data member QUrl QPdfLinkPrivate::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_15QPdfLinkPrivate3url(QPdfLinkPrivate *self) {
  return &self->url;
}

//  writes the data member QUrl QPdfLinkPrivate::url
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfLinkPrivate3url(
    QPdfLinkPrivate *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member QList<QRectF> QPdfLinkPrivate::rects
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_get_15QPdfLinkPrivate5rects(QPdfLinkPrivate *self) {
  return &self->rects;
}

//  writes the data member QList<QRectF> QPdfLinkPrivate::rects
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfLinkPrivate5rects(
    QPdfLinkPrivate *self,
    const QList<QRectF> *value) {
  self->rects = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPdfLinkPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfLinkPrivate() {
  return new QMetaType(QMetaType::fromType<QPdfLinkPrivate>());
}
