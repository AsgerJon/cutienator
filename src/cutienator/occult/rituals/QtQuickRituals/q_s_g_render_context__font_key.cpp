//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgcontext_p.h>
#include <QtQuick/private/qsgtexture_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#include <QtQuick/private/qquickpixmap_p.h>
#include <QtQuick/private/qsgadaptationlayer_p.h>
#include <QtQuick/private/qsginternaltextnode_p.h>
#include <QtGui/QGuiApplication>
#include <QtGui/QScreen>
#include <QtQuick/QQuickWindow>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQuick/private/qsgtexture_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/private/qabstractanimation_p.h>
#include <QtCore/private/qobject_p.h>
#include <QtCore/qmutex.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/qsgcontext.cpp, line 296, as _ZN16QSGRenderContext7FontKeyC1ERK8QRawFonti
inline QSGRenderContext::FontKey::FontKey(const QRawFont &font, int quality)
{
    QFontEngine *fe = QRawFontPrivate::get(font)->fontEngine;
    if (fe != nullptr)
        faceId = fe->faceId();
    style = font.style();
    weight = font.weight();
    renderTypeQuality = quality;
    if (faceId.filename.isEmpty()) {
        familyName = font.familyName();
        styleName = font.styleName();
    }
}
//  -----------------------------------------------------------------------

//  QSGRenderContext::FontKey::FontKey(const QRawFont &font, int
//      renderTypeQuality)
extern "C" Q_DECL_EXPORT
QSGRenderContext::FontKey *ritual_ZN16QSGRenderContext7FontKeyC1ERK8QRawFonti(
    const QRawFont *font,
    int renderTypeQuality) {
  return new QSGRenderContext::FontKey(*font, renderTypeQuality);
}

//  reads the data member QFontEngine::FaceId
//      QSGRenderContext::FontKey::faceId
extern "C" Q_DECL_EXPORT
QFontEngine::FaceId *ritual_get_16QSGRenderContext7FontKey6faceId(
    QSGRenderContext::FontKey *self) {
  return &self->faceId;
}

//  writes the data member QFontEngine::FaceId
//      QSGRenderContext::FontKey::faceId
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext7FontKey6faceId(
    QSGRenderContext::FontKey *self,
    const QFontEngine::FaceId *value) {
  self->faceId = *value;
}

//  reads the data member QFont::Style QSGRenderContext::FontKey::style
extern "C" Q_DECL_EXPORT
QFont::Style ritual_get_16QSGRenderContext7FontKey5style(
    QSGRenderContext::FontKey *self) {
  return self->style;
}

//  writes the data member QFont::Style QSGRenderContext::FontKey::style
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext7FontKey5style(
    QSGRenderContext::FontKey *self,
    QFont::Style value) {
  self->style = value;
}

//  reads the data member int QSGRenderContext::FontKey::weight
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGRenderContext7FontKey6weight(
    QSGRenderContext::FontKey *self) {
  return self->weight;
}

//  writes the data member int QSGRenderContext::FontKey::weight
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext7FontKey6weight(
    QSGRenderContext::FontKey *self,
    int value) {
  self->weight = value;
}

//  reads the data member int QSGRenderContext::FontKey::renderTypeQuality
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGRenderContext7FontKey17renderTypeQuality(
    QSGRenderContext::FontKey *self) {
  return self->renderTypeQuality;
}

//  writes the data member int QSGRenderContext::FontKey::renderTypeQuality
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext7FontKey17renderTypeQuality(
    QSGRenderContext::FontKey *self,
    int value) {
  self->renderTypeQuality = value;
}

//  reads the data member QString QSGRenderContext::FontKey::familyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QSGRenderContext7FontKey10familyName(
    QSGRenderContext::FontKey *self) {
  return new QString(self->familyName);
}

//  writes the data member QString QSGRenderContext::FontKey::familyName
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext7FontKey10familyName(
    QSGRenderContext::FontKey *self,
    const QString *value) {
  self->familyName = *value;
}

//  reads the data member QString QSGRenderContext::FontKey::styleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QSGRenderContext7FontKey9styleName(
    QSGRenderContext::FontKey *self) {
  return new QString(self->styleName);
}

//  writes the data member QString QSGRenderContext::FontKey::styleName
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext7FontKey9styleName(
    QSGRenderContext::FontKey *self,
    const QString *value) {
  self->styleName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGRenderContext::FontKey::~FontKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext7FontKeyD1Ev(
    QSGRenderContext::FontKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGRenderContext::FontKey, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRenderContext_FontKey() {
  return new QMetaType(QMetaType::fromType<QSGRenderContext::FontKey>());
}
