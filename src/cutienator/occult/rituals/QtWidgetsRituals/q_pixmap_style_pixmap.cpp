//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qpixmapstyle_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qpixmapstyle_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPixmapStylePixmap::~QPixmapStylePixmap()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPixmapStylePixmapD1Ev(QPixmapStylePixmap *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpixmap.h>
#include <QtCore/qmargins.h>

//  QPixmapStylePixmap::QPixmapStylePixmap()
extern "C" Q_DECL_EXPORT
QPixmapStylePixmap *ritual_ZN18QPixmapStylePixmapC1Ev() {
  return new QPixmapStylePixmap();
}

//  QPixmapStylePixmap::QPixmapStylePixmap(const QPixmapStylePixmap &other)
extern "C" Q_DECL_EXPORT
QPixmapStylePixmap *ritual_ZN18QPixmapStylePixmapC1ERKS_(
    const QPixmapStylePixmap *other) {
  return new QPixmapStylePixmap(*other);
}

//  reads the data member QPixmap QPixmapStylePixmap::pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_18QPixmapStylePixmap6pixmap(QPixmapStylePixmap *self) {
  return &self->pixmap;
}

//  writes the data member QPixmap QPixmapStylePixmap::pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_18QPixmapStylePixmap6pixmap(
    QPixmapStylePixmap *self,
    const QPixmap *value) {
  self->pixmap = *value;
}

//  reads the data member QMargins QPixmapStylePixmap::margins
extern "C" Q_DECL_EXPORT
QMargins *ritual_get_18QPixmapStylePixmap7margins(QPixmapStylePixmap *self) {
  return &self->margins;
}

//  writes the data member QMargins QPixmapStylePixmap::margins
extern "C" Q_DECL_EXPORT
void ritual_set_18QPixmapStylePixmap7margins(
    QPixmapStylePixmap *self,
    const QMargins *value) {
  self->margins = *value;
}
