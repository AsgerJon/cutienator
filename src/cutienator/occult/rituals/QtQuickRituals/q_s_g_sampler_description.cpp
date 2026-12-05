//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgtexture_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtexture_p.h>
#include <QtQuick/qsgtexture_platform.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQuick/private/qsgmaterialshader_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#include <QtQuick/private/qquickitem_p.h> // qquickwindow_p.h cannot be included on its own due to template nonsense
#include <QtQuick/private/qquickwindow_p.h>
#include <QtCore/private/qnativeinterface_p.h>
#include <QtGui/rhi/qrhi.h>
#if defined(CAN_BACKTRACE_EXECINFO)
#include <execinfo.h>
#include <QtCore/QHash>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgtexture.cpp, line 62, as _ZN21QSGSamplerDescription11fromTextureEP10QSGTexture
inline QSGSamplerDescription QSGSamplerDescription::fromTexture(QSGTexture *t)
{
    QSGSamplerDescription s;
    s.filtering = t->filtering();
    s.mipmapFiltering = t->mipmapFiltering();
    s.horizontalWrap = t->horizontalWrapMode();
    s.verticalWrap = t->verticalWrapMode();
    s.anisotropylevel = t->anisotropyLevel();
    return s;
}
//  -----------------------------------------------------------------------

//  QSGSamplerDescription QSGSamplerDescription::fromTexture(QSGTexture *t)
extern "C" Q_DECL_EXPORT
QSGSamplerDescription *ritual_ZN21QSGSamplerDescription11fromTextureEP10QSGTexture(
    QSGTexture *t) {
  return new QSGSamplerDescription(QSGSamplerDescription::fromTexture(t));
}

//  QSGSamplerDescription::~QSGSamplerDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSGSamplerDescriptionD1Ev(QSGSamplerDescription *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGSamplerDescription::QSGSamplerDescription()
extern "C" Q_DECL_EXPORT
QSGSamplerDescription *ritual_ZN21QSGSamplerDescriptionC1Ev() {
  return new QSGSamplerDescription();
}

//  QSGSamplerDescription::QSGSamplerDescription(const QSGSamplerDescription
//      &other)
extern "C" Q_DECL_EXPORT
QSGSamplerDescription *ritual_ZN21QSGSamplerDescriptionC1ERKS_(
    const QSGSamplerDescription *other) {
  return new QSGSamplerDescription(*other);
}

//  reads the data member QSGTexture::Filtering
//      QSGSamplerDescription::filtering
extern "C" Q_DECL_EXPORT
QSGTexture::Filtering ritual_get_21QSGSamplerDescription9filtering(
    QSGSamplerDescription *self) {
  return self->filtering;
}

//  writes the data member QSGTexture::Filtering
//      QSGSamplerDescription::filtering
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGSamplerDescription9filtering(
    QSGSamplerDescription *self,
    QSGTexture::Filtering value) {
  self->filtering = value;
}

//  reads the data member QSGTexture::Filtering
//      QSGSamplerDescription::mipmapFiltering
extern "C" Q_DECL_EXPORT
QSGTexture::Filtering ritual_get_21QSGSamplerDescription15mipmapFiltering(
    QSGSamplerDescription *self) {
  return self->mipmapFiltering;
}

//  writes the data member QSGTexture::Filtering
//      QSGSamplerDescription::mipmapFiltering
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGSamplerDescription15mipmapFiltering(
    QSGSamplerDescription *self,
    QSGTexture::Filtering value) {
  self->mipmapFiltering = value;
}

//  reads the data member QSGTexture::WrapMode
//      QSGSamplerDescription::horizontalWrap
extern "C" Q_DECL_EXPORT
QSGTexture::WrapMode ritual_get_21QSGSamplerDescription14horizontalWrap(
    QSGSamplerDescription *self) {
  return self->horizontalWrap;
}

//  writes the data member QSGTexture::WrapMode
//      QSGSamplerDescription::horizontalWrap
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGSamplerDescription14horizontalWrap(
    QSGSamplerDescription *self,
    QSGTexture::WrapMode value) {
  self->horizontalWrap = value;
}

//  reads the data member QSGTexture::WrapMode
//      QSGSamplerDescription::verticalWrap
extern "C" Q_DECL_EXPORT
QSGTexture::WrapMode ritual_get_21QSGSamplerDescription12verticalWrap(
    QSGSamplerDescription *self) {
  return self->verticalWrap;
}

//  writes the data member QSGTexture::WrapMode
//      QSGSamplerDescription::verticalWrap
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGSamplerDescription12verticalWrap(
    QSGSamplerDescription *self,
    QSGTexture::WrapMode value) {
  self->verticalWrap = value;
}

//  reads the data member QSGTexture::AnisotropyLevel
//      QSGSamplerDescription::anisotropylevel
extern "C" Q_DECL_EXPORT
QSGTexture::AnisotropyLevel ritual_get_21QSGSamplerDescription15anisotropylevel(
    QSGSamplerDescription *self) {
  return self->anisotropylevel;
}

//  writes the data member QSGTexture::AnisotropyLevel
//      QSGSamplerDescription::anisotropylevel
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGSamplerDescription15anisotropylevel(
    QSGSamplerDescription *self,
    QSGTexture::AnisotropyLevel value) {
  self->anisotropylevel = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QSGSamplerDescription, QRhiSampler *>: QHash<QSGSamplerDescription,
//      QRhiSampler *>()
extern "C" Q_DECL_EXPORT
QHash<QSGSamplerDescription, QRhiSampler *> *ritual_map_make_QHash_QSGSamplerDescription_QRhiSampler_ptr() {
  return new QHash<QSGSamplerDescription, QRhiSampler *>();
}

//  QHash<QSGSamplerDescription, QRhiSampler *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QSGSamplerDescription_QRhiSampler_ptr(
    const QHash<QSGSamplerDescription, QRhiSampler *> *self) {
  return self->size();
}

//  QHash<QSGSamplerDescription, QRhiSampler *>: the key at a place
extern "C" Q_DECL_EXPORT
QSGSamplerDescription *ritual_map_key_QHash_QSGSamplerDescription_QRhiSampler_ptr(
    const QHash<QSGSamplerDescription, QRhiSampler *> *self,
    long long index) {
  return new QSGSamplerDescription(*std::next(self->keyBegin(), index));
}

//  QHash<QSGSamplerDescription, QRhiSampler *>: the value at a place
extern "C" Q_DECL_EXPORT
QRhiSampler *ritual_map_value_QHash_QSGSamplerDescription_QRhiSampler_ptr(
    const QHash<QSGSamplerDescription, QRhiSampler *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QSGSamplerDescription, QRhiSampler *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QSGSamplerDescription_QRhiSampler_ptr(
    QHash<QSGSamplerDescription, QRhiSampler *> *self) {
  delete self;
}
