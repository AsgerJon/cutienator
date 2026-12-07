//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qglyphrun_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_RAWFONT)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qglyphrun_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qglyphrun.h>

//  QGlyphRunPrivate::QGlyphRunPrivate()
extern "C" Q_DECL_EXPORT
QGlyphRunPrivate *ritual_ZN16QGlyphRunPrivateC1Ev() {
  return new QGlyphRunPrivate();
}

//  QGlyphRunPrivate::QGlyphRunPrivate(const QGlyphRunPrivate &other)
extern "C" Q_DECL_EXPORT
QGlyphRunPrivate *ritual_ZN16QGlyphRunPrivateC1ERKS_(
    const QGlyphRunPrivate *other) {
  return new QGlyphRunPrivate(*other);
}

//  QGlyphRunPrivate *QGlyphRunPrivate::get(const QGlyphRun &glyphRun)
extern "C" Q_DECL_EXPORT
QGlyphRunPrivate *ritual_ZN16QGlyphRunPrivate3getERK9QGlyphRun(
    const QGlyphRun *glyphRun) {
  return QGlyphRunPrivate::get(*glyphRun);
}

//  QGlyphRunPrivate::~QGlyphRunPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGlyphRunPrivateD1Ev(QGlyphRunPrivate *self) {
  delete self;
}

#endif  // !defined(QT_NO_RAWFONT)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_RAWFONT)
#include <QtCore/qpoint.h>
#include <QtGui/qrawfont.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QList<quint32> QGlyphRunPrivate::glyphIndexes
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_16QGlyphRunPrivate12glyphIndexes(
    QGlyphRunPrivate *self) {
  return &self->glyphIndexes;
}

//  writes the data member QList<quint32> QGlyphRunPrivate::glyphIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate12glyphIndexes(
    QGlyphRunPrivate *self,
    const QList<unsigned int> *value) {
  self->glyphIndexes = *value;
}

//  reads the data member QList<QPointF> QGlyphRunPrivate::glyphPositions
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_get_16QGlyphRunPrivate14glyphPositions(
    QGlyphRunPrivate *self) {
  return &self->glyphPositions;
}

//  writes the data member QList<QPointF> QGlyphRunPrivate::glyphPositions
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate14glyphPositions(
    QGlyphRunPrivate *self,
    const QList<QPointF> *value) {
  self->glyphPositions = *value;
}

//  reads the data member QList<qsizetype> QGlyphRunPrivate::stringIndexes
extern "C" Q_DECL_EXPORT
QList<long long> *ritual_get_16QGlyphRunPrivate13stringIndexes(
    QGlyphRunPrivate *self) {
  return &self->stringIndexes;
}

//  writes the data member QList<qsizetype> QGlyphRunPrivate::stringIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate13stringIndexes(
    QGlyphRunPrivate *self,
    const QList<long long> *value) {
  self->stringIndexes = *value;
}

//  reads the data member QRawFont QGlyphRunPrivate::rawFont
extern "C" Q_DECL_EXPORT
QRawFont *ritual_get_16QGlyphRunPrivate7rawFont(QGlyphRunPrivate *self) {
  return &self->rawFont;
}

//  writes the data member QRawFont QGlyphRunPrivate::rawFont
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate7rawFont(
    QGlyphRunPrivate *self,
    const QRawFont *value) {
  self->rawFont = *value;
}

//  reads the data member QRectF QGlyphRunPrivate::boundingRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_16QGlyphRunPrivate12boundingRect(QGlyphRunPrivate *self) {
  return &self->boundingRect;
}

//  writes the data member QRectF QGlyphRunPrivate::boundingRect
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate12boundingRect(
    QGlyphRunPrivate *self,
    const QRectF *value) {
  self->boundingRect = *value;
}

//  reads the data member QString QGlyphRunPrivate::sourceString
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QGlyphRunPrivate12sourceString(
    QGlyphRunPrivate *self) {
  return new QString(self->sourceString);
}

//  writes the data member QString QGlyphRunPrivate::sourceString
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate12sourceString(
    QGlyphRunPrivate *self,
    const QString *value) {
  self->sourceString = *value;
}

//  reads the data member QGlyphRun::GlyphRunFlags QGlyphRunPrivate::flags
extern "C" Q_DECL_EXPORT
int ritual_get_16QGlyphRunPrivate5flags(QGlyphRunPrivate *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QGlyphRun::GlyphRunFlags QGlyphRunPrivate::flags
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate5flags(QGlyphRunPrivate *self, int value) {
  self->flags = QFlags<QGlyphRun::GlyphRunFlag>::fromInt(value);
}

//  reads the data member const quint32 * QGlyphRunPrivate::glyphIndexData
extern "C" Q_DECL_EXPORT
const quint32 *ritual_get_16QGlyphRunPrivate14glyphIndexData(
    QGlyphRunPrivate *self) {
  return self->glyphIndexData;
}

//  writes the data member const quint32 * QGlyphRunPrivate::glyphIndexData
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate14glyphIndexData(
    QGlyphRunPrivate *self,
    const quint32 *value) {
  self->glyphIndexData = value;
}

//  reads the data member int QGlyphRunPrivate::glyphIndexDataSize
extern "C" Q_DECL_EXPORT
int ritual_get_16QGlyphRunPrivate18glyphIndexDataSize(
    QGlyphRunPrivate *self) {
  return self->glyphIndexDataSize;
}

//  writes the data member int QGlyphRunPrivate::glyphIndexDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate18glyphIndexDataSize(
    QGlyphRunPrivate *self,
    int value) {
  self->glyphIndexDataSize = value;
}

//  reads the data member const QPointF * QGlyphRunPrivate::glyphPositionData
extern "C" Q_DECL_EXPORT
const QPointF *ritual_get_16QGlyphRunPrivate17glyphPositionData(
    QGlyphRunPrivate *self) {
  return self->glyphPositionData;
}

//  writes the data member const QPointF *
//      QGlyphRunPrivate::glyphPositionData
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate17glyphPositionData(
    QGlyphRunPrivate *self,
    const QPointF *value) {
  self->glyphPositionData = value;
}

//  reads the data member int QGlyphRunPrivate::glyphPositionDataSize
extern "C" Q_DECL_EXPORT
int ritual_get_16QGlyphRunPrivate21glyphPositionDataSize(
    QGlyphRunPrivate *self) {
  return self->glyphPositionDataSize;
}

//  writes the data member int QGlyphRunPrivate::glyphPositionDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate21glyphPositionDataSize(
    QGlyphRunPrivate *self,
    int value) {
  self->glyphPositionDataSize = value;
}

//  reads the data member int QGlyphRunPrivate::textRangeStart
extern "C" Q_DECL_EXPORT
int ritual_get_16QGlyphRunPrivate14textRangeStart(QGlyphRunPrivate *self) {
  return self->textRangeStart;
}

//  writes the data member int QGlyphRunPrivate::textRangeStart
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate14textRangeStart(
    QGlyphRunPrivate *self,
    int value) {
  self->textRangeStart = value;
}

//  reads the data member int QGlyphRunPrivate::textRangeEnd
extern "C" Q_DECL_EXPORT
int ritual_get_16QGlyphRunPrivate12textRangeEnd(QGlyphRunPrivate *self) {
  return self->textRangeEnd;
}

//  writes the data member int QGlyphRunPrivate::textRangeEnd
extern "C" Q_DECL_EXPORT
void ritual_set_16QGlyphRunPrivate12textRangeEnd(
    QGlyphRunPrivate *self,
    int value) {
  self->textRangeEnd = value;
}

#endif  // !defined(QT_NO_RAWFONT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_RAWFONT)

//  the QMetaType of QGlyphRunPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGlyphRunPrivate() {
  return new QMetaType(QMetaType::fromType<QGlyphRunPrivate>());
}

#endif  // !defined(QT_NO_RAWFONT)
