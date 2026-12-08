//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpixmapcache_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpixmapcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickPixmapKey::~QQuickPixmapKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickPixmapKeyD1Ev(QQuickPixmapKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/private/qquickpixmap_p.h>

//  QQuickPixmapKey::QQuickPixmapKey()
extern "C" Q_DECL_EXPORT
QQuickPixmapKey *ritual_ZN15QQuickPixmapKeyC1Ev() {
  return new QQuickPixmapKey();
}

//  QQuickPixmapKey::QQuickPixmapKey(const QQuickPixmapKey &other)
extern "C" Q_DECL_EXPORT
QQuickPixmapKey *ritual_ZN15QQuickPixmapKeyC1ERKS_(
    const QQuickPixmapKey *other) {
  return new QQuickPixmapKey(*other);
}

//  reads the data member const QUrl * QQuickPixmapKey::url
extern "C" Q_DECL_EXPORT
const QUrl *ritual_get_15QQuickPixmapKey3url(QQuickPixmapKey *self) {
  return self->url;
}

//  writes the data member const QUrl * QQuickPixmapKey::url
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickPixmapKey3url(
    QQuickPixmapKey *self,
    const QUrl *value) {
  self->url = value;
}

//  reads the data member const QRect * QQuickPixmapKey::region
extern "C" Q_DECL_EXPORT
const QRect *ritual_get_15QQuickPixmapKey6region(QQuickPixmapKey *self) {
  return self->region;
}

//  writes the data member const QRect * QQuickPixmapKey::region
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickPixmapKey6region(
    QQuickPixmapKey *self,
    const QRect *value) {
  self->region = value;
}

//  reads the data member const QSize * QQuickPixmapKey::size
extern "C" Q_DECL_EXPORT
const QSize *ritual_get_15QQuickPixmapKey4size(QQuickPixmapKey *self) {
  return self->size;
}

//  writes the data member const QSize * QQuickPixmapKey::size
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickPixmapKey4size(
    QQuickPixmapKey *self,
    const QSize *value) {
  self->size = value;
}

//  reads the data member int QQuickPixmapKey::frame
extern "C" Q_DECL_EXPORT
int ritual_get_15QQuickPixmapKey5frame(QQuickPixmapKey *self) {
  return self->frame;
}

//  writes the data member int QQuickPixmapKey::frame
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickPixmapKey5frame(QQuickPixmapKey *self, int value) {
  self->frame = value;
}

//  reads the data member QQuickImageProviderOptions QQuickPixmapKey::options
extern "C" Q_DECL_EXPORT
QQuickImageProviderOptions *ritual_get_15QQuickPixmapKey7options(
    QQuickPixmapKey *self) {
  return &self->options;
}

//  writes the data member QQuickImageProviderOptions
//      QQuickPixmapKey::options
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickPixmapKey7options(
    QQuickPixmapKey *self,
    const QQuickImageProviderOptions *value) {
  self->options = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickPixmapKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPixmapKey() {
  return new QMetaType(QMetaType::fromType<QQuickPixmapKey>());
}
