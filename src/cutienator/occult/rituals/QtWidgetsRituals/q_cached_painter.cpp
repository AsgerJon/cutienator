//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qstyle_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>

//  QCachedPainter::QCachedPainter(QPainter *painter, const QString
//      &cachePrefix, const QStyleOption *option, QSize size, QRect
//      paintRect)
extern "C" Q_DECL_EXPORT
QCachedPainter *ritual_ZN14QCachedPainterC1EP8QPainterRK7QStringPK12QStyleOption5QSize5QRect(
    QPainter *painter,
    const QString *cachePrefix,
    const QStyleOption *option,
    const QSize *size,
    const QRect *paintRect) {
  return new QCachedPainter(
      painter,
      *cachePrefix,
      option,
      *size,
      *paintRect);
}

//  QCachedPainter::~QCachedPainter()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QCachedPainterD1Ev(QCachedPainter *self) {
  delete self;
}

//  void QCachedPainter::finish()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QCachedPainter6finishEv(QCachedPainter *self) {
  self->finish();
}

//  bool QCachedPainter::needsPainting() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QCachedPainter13needsPaintingEv(
    const QCachedPainter *self) {
  return self->needsPainting();
}

//  QRect QCachedPainter::pixmapRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK14QCachedPainter10pixmapRectEv(const QCachedPainter *self) {
  return new QRect(self->pixmapRect());
}

//  QPainter *QCachedPainter::operator->()
extern "C" Q_DECL_EXPORT
QPainter *ritual_ZN14QCachedPainterptEv(QCachedPainter *self) {
  return self->operator->();
}

//  QPainter *QCachedPainter::painter()
extern "C" Q_DECL_EXPORT
QPainter *ritual_ZN14QCachedPainter7painterEv(QCachedPainter *self) {
  return self->painter();
}

//  void QCachedPainter::cleanupPixmapCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QCachedPainter18cleanupPixmapCacheEv() {
  QCachedPainter::cleanupPixmapCache();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpixmap.h>

//  reads the data member QPainter * QCachedPainter::m_painter
extern "C" Q_DECL_EXPORT
QPainter *ritual_get_14QCachedPainter9m_painter(QCachedPainter *self) {
  return self->m_painter;
}

//  writes the data member QPainter * QCachedPainter::m_painter
extern "C" Q_DECL_EXPORT
void ritual_set_14QCachedPainter9m_painter(
    QCachedPainter *self,
    QPainter *value) {
  self->m_painter = value;
}

//  reads the data member const QStyleOption * QCachedPainter::m_option
extern "C" Q_DECL_EXPORT
const QStyleOption *ritual_get_14QCachedPainter8m_option(
    QCachedPainter *self) {
  return self->m_option;
}

//  writes the data member const QStyleOption * QCachedPainter::m_option
extern "C" Q_DECL_EXPORT
void ritual_set_14QCachedPainter8m_option(
    QCachedPainter *self,
    const QStyleOption *value) {
  self->m_option = value;
}

//  reads the data member QString QCachedPainter::m_pixmapName
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QCachedPainter12m_pixmapName(QCachedPainter *self) {
  return new QString(self->m_pixmapName);
}

//  writes the data member QString QCachedPainter::m_pixmapName
extern "C" Q_DECL_EXPORT
void ritual_set_14QCachedPainter12m_pixmapName(
    QCachedPainter *self,
    const QString *value) {
  self->m_pixmapName = *value;
}

//  reads the data member QPixmap QCachedPainter::m_pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_14QCachedPainter8m_pixmap(QCachedPainter *self) {
  return &self->m_pixmap;
}

//  writes the data member QPixmap QCachedPainter::m_pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_14QCachedPainter8m_pixmap(
    QCachedPainter *self,
    const QPixmap *value) {
  self->m_pixmap = *value;
}

//  reads the data member QRect QCachedPainter::m_paintRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_14QCachedPainter11m_paintRect(QCachedPainter *self) {
  return &self->m_paintRect;
}

//  writes the data member QRect QCachedPainter::m_paintRect
extern "C" Q_DECL_EXPORT
void ritual_set_14QCachedPainter11m_paintRect(
    QCachedPainter *self,
    const QRect *value) {
  self->m_paintRect = *value;
}

//  reads the data member bool QCachedPainter::m_alreadyCached
extern "C" Q_DECL_EXPORT
bool ritual_get_14QCachedPainter15m_alreadyCached(QCachedPainter *self) {
  return self->m_alreadyCached;
}

//  writes the data member bool QCachedPainter::m_alreadyCached
extern "C" Q_DECL_EXPORT
void ritual_set_14QCachedPainter15m_alreadyCached(
    QCachedPainter *self,
    bool value) {
  self->m_alreadyCached = value;
}

//  reads the data member bool QCachedPainter::m_pixmapDrawn
extern "C" Q_DECL_EXPORT
bool ritual_get_14QCachedPainter13m_pixmapDrawn(QCachedPainter *self) {
  return self->m_pixmapDrawn;
}

//  writes the data member bool QCachedPainter::m_pixmapDrawn
extern "C" Q_DECL_EXPORT
void ritual_set_14QCachedPainter13m_pixmapDrawn(
    QCachedPainter *self,
    bool value) {
  self->m_pixmapDrawn = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCachedPainter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCachedPainter() {
  return new QMetaType(QMetaType::fromType<QCachedPainter>());
}
