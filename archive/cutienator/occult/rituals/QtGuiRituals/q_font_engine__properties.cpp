//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFontEngine::Properties::~Properties()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine10PropertiesD1Ev(QFontEngine::Properties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qrect.h>
#include <QtGui/private/qfixed_p.h>

//  QFontEngine::Properties::Properties()
extern "C" Q_DECL_EXPORT
QFontEngine::Properties *ritual_ZN11QFontEngine10PropertiesC1Ev() {
  return new QFontEngine::Properties();
}

//  QFontEngine::Properties::Properties(const QFontEngine::Properties &other)
extern "C" Q_DECL_EXPORT
QFontEngine::Properties *ritual_ZN11QFontEngine10PropertiesC1ERKS0_(
    const QFontEngine::Properties *other) {
  return new QFontEngine::Properties(*other);
}

//  reads the data member QByteArray QFontEngine::Properties::postscriptName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_11QFontEngine10Properties14postscriptName(
    QFontEngine::Properties *self) {
  return &self->postscriptName;
}

//  writes the data member QByteArray QFontEngine::Properties::postscriptName
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties14postscriptName(
    QFontEngine::Properties *self,
    const QByteArray *value) {
  self->postscriptName = *value;
}

//  reads the data member QByteArray QFontEngine::Properties::copyright
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_11QFontEngine10Properties9copyright(
    QFontEngine::Properties *self) {
  return &self->copyright;
}

//  writes the data member QByteArray QFontEngine::Properties::copyright
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties9copyright(
    QFontEngine::Properties *self,
    const QByteArray *value) {
  self->copyright = *value;
}

//  reads the data member QRectF QFontEngine::Properties::boundingBox
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_11QFontEngine10Properties11boundingBox(
    QFontEngine::Properties *self) {
  return &self->boundingBox;
}

//  writes the data member QRectF QFontEngine::Properties::boundingBox
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties11boundingBox(
    QFontEngine::Properties *self,
    const QRectF *value) {
  self->boundingBox = *value;
}

//  reads the data member QFixed QFontEngine::Properties::emSquare
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine10Properties8emSquare(
    QFontEngine::Properties *self) {
  return &self->emSquare;
}

//  writes the data member QFixed QFontEngine::Properties::emSquare
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties8emSquare(
    QFontEngine::Properties *self,
    const QFixed *value) {
  self->emSquare = *value;
}

//  reads the data member QFixed QFontEngine::Properties::ascent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine10Properties6ascent(
    QFontEngine::Properties *self) {
  return &self->ascent;
}

//  writes the data member QFixed QFontEngine::Properties::ascent
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties6ascent(
    QFontEngine::Properties *self,
    const QFixed *value) {
  self->ascent = *value;
}

//  reads the data member QFixed QFontEngine::Properties::descent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine10Properties7descent(
    QFontEngine::Properties *self) {
  return &self->descent;
}

//  writes the data member QFixed QFontEngine::Properties::descent
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties7descent(
    QFontEngine::Properties *self,
    const QFixed *value) {
  self->descent = *value;
}

//  reads the data member QFixed QFontEngine::Properties::leading
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine10Properties7leading(
    QFontEngine::Properties *self) {
  return &self->leading;
}

//  writes the data member QFixed QFontEngine::Properties::leading
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties7leading(
    QFontEngine::Properties *self,
    const QFixed *value) {
  self->leading = *value;
}

//  reads the data member QFixed QFontEngine::Properties::italicAngle
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine10Properties11italicAngle(
    QFontEngine::Properties *self) {
  return &self->italicAngle;
}

//  writes the data member QFixed QFontEngine::Properties::italicAngle
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties11italicAngle(
    QFontEngine::Properties *self,
    const QFixed *value) {
  self->italicAngle = *value;
}

//  reads the data member QFixed QFontEngine::Properties::capHeight
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine10Properties9capHeight(
    QFontEngine::Properties *self) {
  return &self->capHeight;
}

//  writes the data member QFixed QFontEngine::Properties::capHeight
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties9capHeight(
    QFontEngine::Properties *self,
    const QFixed *value) {
  self->capHeight = *value;
}

//  reads the data member QFixed QFontEngine::Properties::lineWidth
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine10Properties9lineWidth(
    QFontEngine::Properties *self) {
  return &self->lineWidth;
}

//  writes the data member QFixed QFontEngine::Properties::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10Properties9lineWidth(
    QFontEngine::Properties *self,
    const QFixed *value) {
  self->lineWidth = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontEngine::Properties, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngine_Properties() {
  return new QMetaType(QMetaType::fromType<QFontEngine::Properties>());
}
