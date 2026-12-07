//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/qcanvasoffscreencanvas.h, Qt 6.12.0. Changes made here
//  are lost, save 'ritual_cute_offscreen_canvas_detach', the class
//  'QCanvasOffscreenCanvasPrivate' and the line including
//  'qcpainterrhirenderer_p.h', written by hand on 2026-12-06 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtCanvasPainter/qcanvasoffscreencanvas.h>
#include <QtCore/qsize.h>
#include <QtGui/qcolor.h>
#include <QtCanvasPainter/private/qcpainterrhirenderer_p.h>

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source by hand on 2026-12-06, because Qt's private header
//  'qcanvasoffscreencanvas_p.h' cannot be included as Qt installs it
//  (it asks for "engine/qcpainterrhirenderer_p.h", a folder the
//  installed headers do not have; the header itself is included above
//  by the name it is installed by). 'detach' below needs the class
//  whole. Copyright (C) The Qt Company Ltd. It stays under the license
//  of the file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  The class is as Qt wrote it, under Qt's own include guard.

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasoffscreencanvas_p.h
#ifndef QCANVASOFFSCREENCANVAS_P_H
#define QCANVASOFFSCREENCANVAS_P_H
QT_BEGIN_NAMESPACE

class QCanvasOffscreenCanvasPrivate : public QSharedData
{
public:
    static QCanvasOffscreenCanvasPrivate *get(
        QCanvasOffscreenCanvas *canvas) { return canvas->d.get(); }
    static const QCanvasOffscreenCanvasPrivate *get(
        const QCanvasOffscreenCanvas *canvas) { return canvas->d.get(); }

    QCRhiCanvas rhiCanvas;
    QColor fillColor = {0, 0, 0, 0};
};

QT_END_NAMESPACE
#endif  // QCANVASOFFSCREENCANVAS_P_H
//  -----------------------------------------------------------------------

//  QCanvasOffscreenCanvas::QCanvasOffscreenCanvas()
extern "C" Q_DECL_EXPORT
QCanvasOffscreenCanvas *ritual_ZN22QCanvasOffscreenCanvasC1Ev() {
  return new QCanvasOffscreenCanvas();
}

//  QCanvasOffscreenCanvas::QCanvasOffscreenCanvas(const
//      QCanvasOffscreenCanvas &canvas)
extern "C" Q_DECL_EXPORT
QCanvasOffscreenCanvas *ritual_ZN22QCanvasOffscreenCanvasC1ERKS_(
    const QCanvasOffscreenCanvas *canvas) {
  return new QCanvasOffscreenCanvas(*canvas);
}

//  QCanvasOffscreenCanvas::~QCanvasOffscreenCanvas()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCanvasOffscreenCanvasD1Ev(QCanvasOffscreenCanvas *self) {
  delete self;
}

//  QCanvasOffscreenCanvas &QCanvasOffscreenCanvas::operator=(const
//      QCanvasOffscreenCanvas &canvas)
extern "C" Q_DECL_EXPORT
QCanvasOffscreenCanvas *ritual_ZN22QCanvasOffscreenCanvasaSERKS_(
    QCanvasOffscreenCanvas *self,
    const QCanvasOffscreenCanvas *canvas) {
  return &(self->operator=(*canvas));
}

//  QCanvasOffscreenCanvas::QCanvasOffscreenCanvas(QCanvasOffscreenCanvas
//      &&other)
extern "C" Q_DECL_EXPORT
QCanvasOffscreenCanvas *ritual_ZN22QCanvasOffscreenCanvasC1EOS_(
    QCanvasOffscreenCanvas *other) {
  return new QCanvasOffscreenCanvas(std::move(*other));
}

//  QCanvasOffscreenCanvas
//      &QCanvasOffscreenCanvas::operator=(QCanvasOffscreenCanvas &&other)
extern "C" Q_DECL_EXPORT
QCanvasOffscreenCanvas *ritual_ZN22QCanvasOffscreenCanvasaSEOS_(
    QCanvasOffscreenCanvas *self,
    QCanvasOffscreenCanvas *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QCanvasOffscreenCanvas::swap(QCanvasOffscreenCanvas &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCanvasOffscreenCanvas4swapERS_(
    QCanvasOffscreenCanvas *self,
    QCanvasOffscreenCanvas *other) {
  self->swap(*other);
}

//  bool QCanvasOffscreenCanvas::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QCanvasOffscreenCanvas6isNullEv(
    const QCanvasOffscreenCanvas *self) {
  return self->isNull();
}

//  int QCanvasOffscreenCanvas::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QCanvasOffscreenCanvas5widthEv(
    const QCanvasOffscreenCanvas *self) {
  return self->width();
}

//  int QCanvasOffscreenCanvas::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QCanvasOffscreenCanvas6heightEv(
    const QCanvasOffscreenCanvas *self) {
  return self->height();
}

//  QSize QCanvasOffscreenCanvas::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK22QCanvasOffscreenCanvas4sizeEv(
    const QCanvasOffscreenCanvas *self) {
  return new QSize(self->size());
}

//  Flags QCanvasOffscreenCanvas::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QCanvasOffscreenCanvas5flagsEv(
    const QCanvasOffscreenCanvas *self) {
  return static_cast<int>(self->flags().toInt());
}

//  QColor QCanvasOffscreenCanvas::fillColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK22QCanvasOffscreenCanvas9fillColorEv(
    const QCanvasOffscreenCanvas *self) {
  return new QColor(self->fillColor());
}

//  void QCanvasOffscreenCanvas::setFillColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCanvasOffscreenCanvas12setFillColorE6QColor(
    QCanvasOffscreenCanvas *self,
    const QColor *color) {
  self->setFillColor(*color);
}

//  QRhiTexture *QCanvasOffscreenCanvas::texture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK22QCanvasOffscreenCanvas7textureEv(
    const QCanvasOffscreenCanvas *self) {
  return self->texture();
}

//  bool operator==(const QCanvasOffscreenCanvas &lhs, const
//      QCanvasOffscreenCanvas &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK22QCanvasOffscreenCanvasS1_(
    const QCanvasOffscreenCanvas *lhs,
    const QCanvasOffscreenCanvas *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QCanvasOffscreenCanvas &lhs, const
//      QCanvasOffscreenCanvas &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK22QCanvasOffscreenCanvasS1_(
    const QCanvasOffscreenCanvas *lhs,
    const QCanvasOffscreenCanvas *rhs) {
  return operator!=(*lhs, *rhs);
}

//  void QCanvasOffscreenCanvas::detach(), written by hand on 2026-12-06.
//  Qt's library carries the function under no name (it is private and
//  not exported), so its body is here, as Qt wrote it in
//  qcanvasoffscreencanvas.cpp: the data are made this canvas's own where
//  others share them, and made anew where the canvas has none (a canvas
//  moved from). The copy compiles where RitualGenerator's did not
//  because Qt's class QCanvasOffscreenCanvasPrivate, taken above, is a
//  whole type here, which copying it and removing it need; everything
//  QExplicitlySharedDataPointer does for it is inline. The private 'd'
//  is reached as every private member is, by '-fno-access-control'.
extern "C" Q_DECL_EXPORT
void ritual_cute_offscreen_canvas_detach(QCanvasOffscreenCanvas *self) {
  if (self->d)
    self->d.detach();
  else
    self->d = new QCanvasOffscreenCanvasPrivate;
}
