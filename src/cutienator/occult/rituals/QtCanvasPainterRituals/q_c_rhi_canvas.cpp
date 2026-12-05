//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef QCPAINTER_DISABLE_TEXT_SUPPORT
#include <QtCanvasPainter/private/qcdistancefieldglyphcache_p.h>
#include <QtGui/private/qrawfont_p.h>
#endif
#include <QtCanvasPainter/private/qcpainterengine_p.h>
#include <QtCanvasPainter/private/qcpainterrhirenderer_p.h>
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#include <QtCanvasPainter/qcanvascustombrush.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <QtCore/QFile>
#include <QtGui/private/qvectorpath_p.h>
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::Literals::StringLiterals;

//  from ../qtcanvaspainter/src/canvaspainter/engine/qcpainterrhirenderer.cpp, line 3727, as _ZN11QCRhiCanvas7destroyEv
inline void QCRhiCanvas::destroy()
{
    delete rp;
    delete rt;
    delete ds;
    delete msaaColorBuffer;
    delete tex;
}
//  -----------------------------------------------------------------------

//  bool QCRhiCanvas::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QCRhiCanvas6isNullEv(const QCRhiCanvas *self) {
  return self->isNull();
}

//  void QCRhiCanvas::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QCRhiCanvas7destroyEv(QCRhiCanvas *self) {
  self->destroy();
}

//  QCRhiCanvas::~QCRhiCanvas()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QCRhiCanvasD1Ev(QCRhiCanvas *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCRhiCanvas::QCRhiCanvas()
extern "C" Q_DECL_EXPORT
QCRhiCanvas *ritual_ZN11QCRhiCanvasC1Ev() {
  return new QCRhiCanvas();
}

//  QCRhiCanvas::QCRhiCanvas(const QCRhiCanvas &other)
extern "C" Q_DECL_EXPORT
QCRhiCanvas *ritual_ZN11QCRhiCanvasC1ERKS_(const QCRhiCanvas *other) {
  return new QCRhiCanvas(*other);
}

//  reads the data member QRhiTexture * QCRhiCanvas::tex
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_11QCRhiCanvas3tex(QCRhiCanvas *self) {
  return self->tex;
}

//  writes the data member QRhiTexture * QCRhiCanvas::tex
extern "C" Q_DECL_EXPORT
void ritual_set_11QCRhiCanvas3tex(QCRhiCanvas *self, QRhiTexture *value) {
  self->tex = value;
}

//  reads the data member QRhiRenderBuffer * QCRhiCanvas::msaaColorBuffer
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_11QCRhiCanvas15msaaColorBuffer(
    QCRhiCanvas *self) {
  return self->msaaColorBuffer;
}

//  writes the data member QRhiRenderBuffer * QCRhiCanvas::msaaColorBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_11QCRhiCanvas15msaaColorBuffer(
    QCRhiCanvas *self,
    QRhiRenderBuffer *value) {
  self->msaaColorBuffer = value;
}

//  reads the data member QRhiRenderBuffer * QCRhiCanvas::ds
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_11QCRhiCanvas2ds(QCRhiCanvas *self) {
  return self->ds;
}

//  writes the data member QRhiRenderBuffer * QCRhiCanvas::ds
extern "C" Q_DECL_EXPORT
void ritual_set_11QCRhiCanvas2ds(
    QCRhiCanvas *self,
    QRhiRenderBuffer *value) {
  self->ds = value;
}

//  reads the data member QRhiTextureRenderTarget * QCRhiCanvas::rt
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_get_11QCRhiCanvas2rt(QCRhiCanvas *self) {
  return self->rt;
}

//  writes the data member QRhiTextureRenderTarget * QCRhiCanvas::rt
extern "C" Q_DECL_EXPORT
void ritual_set_11QCRhiCanvas2rt(
    QCRhiCanvas *self,
    QRhiTextureRenderTarget *value) {
  self->rt = value;
}

//  reads the data member QRhiRenderPassDescriptor * QCRhiCanvas::rp
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_11QCRhiCanvas2rp(QCRhiCanvas *self) {
  return self->rp;
}

//  writes the data member QRhiRenderPassDescriptor * QCRhiCanvas::rp
extern "C" Q_DECL_EXPORT
void ritual_set_11QCRhiCanvas2rp(
    QCRhiCanvas *self,
    QRhiRenderPassDescriptor *value) {
  self->rp = value;
}

//  reads the data member QCanvasOffscreenCanvas::Flags QCRhiCanvas::flags
extern "C" Q_DECL_EXPORT
int ritual_get_11QCRhiCanvas5flags(QCRhiCanvas *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QCanvasOffscreenCanvas::Flags QCRhiCanvas::flags
extern "C" Q_DECL_EXPORT
void ritual_set_11QCRhiCanvas5flags(QCRhiCanvas *self, int value) {
  self->flags = QFlags<QCanvasOffscreenCanvas::Flag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QCRhiCanvas>::QList()
extern "C" Q_DECL_EXPORT
QList<QCRhiCanvas> *ritual_list_make_QCRhiCanvas() {
  return new QList<QCRhiCanvas>();
}

//  void QList<QCRhiCanvas>::append(const QCRhiCanvas &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCRhiCanvas(
    QList<QCRhiCanvas> *self,
    const QCRhiCanvas *element) {
  self->append(*element);
}

//  qsizetype QList<QCRhiCanvas>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCRhiCanvas(const QList<QCRhiCanvas> *self) {
  return self->size();
}

//  const QCRhiCanvas &QList<QCRhiCanvas>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCRhiCanvas *ritual_list_at_QCRhiCanvas(
    const QList<QCRhiCanvas> *self,
    long long index) {
  return new QCRhiCanvas(self->at(index));
}

//  QList<QCRhiCanvas>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCRhiCanvas(QList<QCRhiCanvas> *self) {
  delete self;
}
