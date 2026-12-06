//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qregion.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>

//  reads the data member void * QWExtra::glContext
extern "C" Q_DECL_EXPORT
void *ritual_get_7QWExtra9glContext(QWExtra *self) {
  return self->glContext;
}

//  writes the data member void * QWExtra::glContext
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra9glContext(QWExtra *self, void *value) {
  self->glContext = value;
}

#if QT_CONFIG(graphicsview)
//  reads the data member QGraphicsProxyWidget * QWExtra::proxyWidget
extern "C" Q_DECL_EXPORT
QGraphicsProxyWidget *ritual_get_7QWExtra11proxyWidget(QWExtra *self) {
  return self->proxyWidget;
}
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
//  writes the data member QGraphicsProxyWidget * QWExtra::proxyWidget
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra11proxyWidget(
    QWExtra *self,
    QGraphicsProxyWidget *value) {
  self->proxyWidget = value;
}
#endif  // QT_CONFIG(graphicsview)

//  reads the data member QRegion QWExtra::mask
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_7QWExtra4mask(QWExtra *self) {
  return &self->mask;
}

//  writes the data member QRegion QWExtra::mask
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra4mask(QWExtra *self, const QRegion *value) {
  self->mask = *value;
}

//  reads the data member QString QWExtra::styleSheet
extern "C" Q_DECL_EXPORT
QString *ritual_get_7QWExtra10styleSheet(QWExtra *self) {
  return new QString(self->styleSheet);
}

//  writes the data member QString QWExtra::styleSheet
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra10styleSheet(QWExtra *self, const QString *value) {
  self->styleSheet = *value;
}

//  reads the data member qint32 QWExtra::minw
extern "C" Q_DECL_EXPORT
qint32 ritual_get_7QWExtra4minw(QWExtra *self) {
  return self->minw;
}

//  writes the data member qint32 QWExtra::minw
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra4minw(QWExtra *self, qint32 value) {
  self->minw = value;
}

//  reads the data member qint32 QWExtra::minh
extern "C" Q_DECL_EXPORT
qint32 ritual_get_7QWExtra4minh(QWExtra *self) {
  return self->minh;
}

//  writes the data member qint32 QWExtra::minh
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra4minh(QWExtra *self, qint32 value) {
  self->minh = value;
}

//  reads the data member qint32 QWExtra::maxw
extern "C" Q_DECL_EXPORT
qint32 ritual_get_7QWExtra4maxw(QWExtra *self) {
  return self->maxw;
}

//  writes the data member qint32 QWExtra::maxw
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra4maxw(QWExtra *self, qint32 value) {
  self->maxw = value;
}

//  reads the data member qint32 QWExtra::maxh
extern "C" Q_DECL_EXPORT
qint32 ritual_get_7QWExtra4maxh(QWExtra *self) {
  return self->maxh;
}

//  writes the data member qint32 QWExtra::maxh
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra4maxh(QWExtra *self, qint32 value) {
  self->maxh = value;
}

//  reads the data member quint16 QWExtra::customDpiX
extern "C" Q_DECL_EXPORT
quint16 ritual_get_7QWExtra10customDpiX(QWExtra *self) {
  return self->customDpiX;
}

//  writes the data member quint16 QWExtra::customDpiX
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra10customDpiX(QWExtra *self, quint16 value) {
  self->customDpiX = value;
}

//  reads the data member quint16 QWExtra::customDpiY
extern "C" Q_DECL_EXPORT
quint16 ritual_get_7QWExtra10customDpiY(QWExtra *self) {
  return self->customDpiY;
}

//  writes the data member quint16 QWExtra::customDpiY
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra10customDpiY(QWExtra *self, quint16 value) {
  self->customDpiY = value;
}

//  reads the data member QSize QWExtra::staticContentsSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_7QWExtra18staticContentsSize(QWExtra *self) {
  return &self->staticContentsSize;
}

//  writes the data member QSize QWExtra::staticContentsSize
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra18staticContentsSize(
    QWExtra *self,
    const QSize *value) {
  self->staticContentsSize = *value;
}

//  reads the data member uint QWExtra::explicitMinSize
extern "C" Q_DECL_EXPORT
uint ritual_get_7QWExtra15explicitMinSize(QWExtra *self) {
  return self->explicitMinSize;
}

//  writes the data member uint QWExtra::explicitMinSize
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra15explicitMinSize(QWExtra *self, uint value) {
  self->explicitMinSize = value;
}

//  reads the data member uint QWExtra::explicitMaxSize
extern "C" Q_DECL_EXPORT
uint ritual_get_7QWExtra15explicitMaxSize(QWExtra *self) {
  return self->explicitMaxSize;
}

//  writes the data member uint QWExtra::explicitMaxSize
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra15explicitMaxSize(QWExtra *self, uint value) {
  self->explicitMaxSize = value;
}

//  reads the data member uint QWExtra::autoFillBackground
extern "C" Q_DECL_EXPORT
uint ritual_get_7QWExtra18autoFillBackground(QWExtra *self) {
  return self->autoFillBackground;
}

//  writes the data member uint QWExtra::autoFillBackground
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra18autoFillBackground(QWExtra *self, uint value) {
  self->autoFillBackground = value;
}

//  reads the data member uint QWExtra::nativeChildrenForced
extern "C" Q_DECL_EXPORT
uint ritual_get_7QWExtra20nativeChildrenForced(QWExtra *self) {
  return self->nativeChildrenForced;
}

//  writes the data member uint QWExtra::nativeChildrenForced
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra20nativeChildrenForced(QWExtra *self, uint value) {
  self->nativeChildrenForced = value;
}

//  reads the data member uint QWExtra::inRenderWithPainter
extern "C" Q_DECL_EXPORT
uint ritual_get_7QWExtra19inRenderWithPainter(QWExtra *self) {
  return self->inRenderWithPainter;
}

//  writes the data member uint QWExtra::inRenderWithPainter
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra19inRenderWithPainter(QWExtra *self, uint value) {
  self->inRenderWithPainter = value;
}

//  reads the data member uint QWExtra::hasMask
extern "C" Q_DECL_EXPORT
uint ritual_get_7QWExtra7hasMask(QWExtra *self) {
  return self->hasMask;
}

//  writes the data member uint QWExtra::hasMask
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra7hasMask(QWExtra *self, uint value) {
  self->hasMask = value;
}

//  reads the data member uint QWExtra::hasWindowContainer
extern "C" Q_DECL_EXPORT
uint ritual_get_7QWExtra18hasWindowContainer(QWExtra *self) {
  return self->hasWindowContainer;
}

//  writes the data member uint QWExtra::hasWindowContainer
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra18hasWindowContainer(QWExtra *self, uint value) {
  self->hasWindowContainer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qstyle.h>
#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QStyle> QWExtra::style
extern "C" Q_DECL_EXPORT
QStyle *ritual_get_7QWExtra5style(QWExtra *self) {
  return (self->style).data();
}

//  writes the data member QPointer<QStyle> QWExtra::style
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra5style(QWExtra *self, QStyle *value) {
  self->style = QPointer<QStyle>(value);
}

//  reads the data member QPointer<QWidget> QWExtra::focus_proxy
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_7QWExtra11focus_proxy(QWExtra *self) {
  return (self->focus_proxy).data();
}

//  writes the data member QPointer<QWidget> QWExtra::focus_proxy
extern "C" Q_DECL_EXPORT
void ritual_set_7QWExtra11focus_proxy(QWExtra *self, QWidget *value) {
  self->focus_proxy = QPointer<QWidget>(value);
}
