//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickicon_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickicon_p_p.h>
#include <QtQuickTemplates2/private/qquickicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QQuickIconPrivate::isResolved(const QQuickIcon &icon, int
//      resolveMask)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuickIconPrivate10isResolvedERK10QQuickIconi(
    const QQuickIcon *icon,
    int resolveMask) {
  return QQuickIconPrivate::isResolved(*icon, resolveMask);
}

//  QQuickIconPrivate::~QQuickIconPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickIconPrivateD1Ev(QQuickIconPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtGui/qcolor.h>

//  QQuickIconPrivate::QQuickIconPrivate()
extern "C" Q_DECL_EXPORT
QQuickIconPrivate *ritual_ZN17QQuickIconPrivateC1Ev() {
  return new QQuickIconPrivate();
}

//  QQuickIconPrivate::QQuickIconPrivate(const QQuickIconPrivate &other)
extern "C" Q_DECL_EXPORT
QQuickIconPrivate *ritual_ZN17QQuickIconPrivateC1ERKS_(
    const QQuickIconPrivate *other) {
  return new QQuickIconPrivate(*other);
}

//  reads the data member int QQuickIconPrivate::resolveMask
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickIconPrivate11resolveMask(QQuickIconPrivate *self) {
  return self->resolveMask;
}

//  writes the data member int QQuickIconPrivate::resolveMask
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickIconPrivate11resolveMask(
    QQuickIconPrivate *self,
    int value) {
  self->resolveMask = value;
}

//  reads the data member QString QQuickIconPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickIconPrivate4name(QQuickIconPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QQuickIconPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickIconPrivate4name(
    QQuickIconPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QUrl QQuickIconPrivate::source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_17QQuickIconPrivate6source(QQuickIconPrivate *self) {
  return &self->source;
}

//  writes the data member QUrl QQuickIconPrivate::source
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickIconPrivate6source(
    QQuickIconPrivate *self,
    const QUrl *value) {
  self->source = *value;
}

//  reads the data member QUrl QQuickIconPrivate::resolvedSource
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_17QQuickIconPrivate14resolvedSource(
    QQuickIconPrivate *self) {
  return &self->resolvedSource;
}

//  writes the data member QUrl QQuickIconPrivate::resolvedSource
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickIconPrivate14resolvedSource(
    QQuickIconPrivate *self,
    const QUrl *value) {
  self->resolvedSource = *value;
}

//  reads the data member int QQuickIconPrivate::width
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickIconPrivate5width(QQuickIconPrivate *self) {
  return self->width;
}

//  writes the data member int QQuickIconPrivate::width
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickIconPrivate5width(
    QQuickIconPrivate *self,
    int value) {
  self->width = value;
}

//  reads the data member int QQuickIconPrivate::height
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickIconPrivate6height(QQuickIconPrivate *self) {
  return self->height;
}

//  writes the data member int QQuickIconPrivate::height
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickIconPrivate6height(
    QQuickIconPrivate *self,
    int value) {
  self->height = value;
}

//  reads the data member QColor QQuickIconPrivate::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_17QQuickIconPrivate5color(QQuickIconPrivate *self) {
  return &self->color;
}

//  writes the data member QColor QQuickIconPrivate::color
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickIconPrivate5color(
    QQuickIconPrivate *self,
    const QColor *value) {
  self->color = *value;
}

//  reads the data member bool QQuickIconPrivate::cache
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickIconPrivate5cache(QQuickIconPrivate *self) {
  return self->cache;
}

//  writes the data member bool QQuickIconPrivate::cache
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickIconPrivate5cache(
    QQuickIconPrivate *self,
    bool value) {
  self->cache = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickIconPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickIconPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickIconPrivate>());
}
