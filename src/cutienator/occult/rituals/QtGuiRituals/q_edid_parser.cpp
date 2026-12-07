//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qedidparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qedidparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>

//  bool QEdidParser::parse(const QByteArray &blob)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QEdidParser5parseERK10QByteArray(
    QEdidParser *self,
    const QByteArray *blob) {
  return self->parse(*blob);
}

//  QString QEdidParser::parseEdidString(const quint8 *data)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QEdidParser15parseEdidStringEPKh(
    QEdidParser *self,
    const quint8 *data) {
  return new QString(self->parseEdidString(data));
}

//  QEdidParser::~QEdidParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QEdidParserD1Ev(QEdidParser *self) {
  delete self;
}

#endif  // (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>

//  QEdidParser::QEdidParser()
extern "C" Q_DECL_EXPORT
QEdidParser *ritual_ZN11QEdidParserC1Ev() {
  return new QEdidParser();
}

//  QEdidParser::QEdidParser(const QEdidParser &other)
extern "C" Q_DECL_EXPORT
QEdidParser *ritual_ZN11QEdidParserC1ERKS_(const QEdidParser *other) {
  return new QEdidParser(*other);
}

//  reads the data member QString QEdidParser::identifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QEdidParser10identifier(QEdidParser *self) {
  return new QString(self->identifier);
}

//  writes the data member QString QEdidParser::identifier
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser10identifier(
    QEdidParser *self,
    const QString *value) {
  self->identifier = *value;
}

//  reads the data member QString QEdidParser::manufacturer
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QEdidParser12manufacturer(QEdidParser *self) {
  return new QString(self->manufacturer);
}

//  writes the data member QString QEdidParser::manufacturer
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser12manufacturer(
    QEdidParser *self,
    const QString *value) {
  self->manufacturer = *value;
}

//  reads the data member QString QEdidParser::model
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QEdidParser5model(QEdidParser *self) {
  return new QString(self->model);
}

//  writes the data member QString QEdidParser::model
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser5model(
    QEdidParser *self,
    const QString *value) {
  self->model = *value;
}

//  reads the data member QString QEdidParser::serialNumber
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QEdidParser12serialNumber(QEdidParser *self) {
  return new QString(self->serialNumber);
}

//  writes the data member QString QEdidParser::serialNumber
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser12serialNumber(
    QEdidParser *self,
    const QString *value) {
  self->serialNumber = *value;
}

//  reads the data member QSizeF QEdidParser::physicalSize
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_11QEdidParser12physicalSize(QEdidParser *self) {
  return &self->physicalSize;
}

//  writes the data member QSizeF QEdidParser::physicalSize
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser12physicalSize(
    QEdidParser *self,
    const QSizeF *value) {
  self->physicalSize = *value;
}

//  reads the data member qreal QEdidParser::gamma
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QEdidParser5gamma(QEdidParser *self) {
  return self->gamma;
}

//  writes the data member qreal QEdidParser::gamma
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser5gamma(QEdidParser *self, qreal value) {
  self->gamma = value;
}

//  reads the data member QPointF QEdidParser::redChromaticity
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_11QEdidParser15redChromaticity(QEdidParser *self) {
  return &self->redChromaticity;
}

//  writes the data member QPointF QEdidParser::redChromaticity
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser15redChromaticity(
    QEdidParser *self,
    const QPointF *value) {
  self->redChromaticity = *value;
}

//  reads the data member QPointF QEdidParser::greenChromaticity
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_11QEdidParser17greenChromaticity(QEdidParser *self) {
  return &self->greenChromaticity;
}

//  writes the data member QPointF QEdidParser::greenChromaticity
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser17greenChromaticity(
    QEdidParser *self,
    const QPointF *value) {
  self->greenChromaticity = *value;
}

//  reads the data member QPointF QEdidParser::blueChromaticity
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_11QEdidParser16blueChromaticity(QEdidParser *self) {
  return &self->blueChromaticity;
}

//  writes the data member QPointF QEdidParser::blueChromaticity
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser16blueChromaticity(
    QEdidParser *self,
    const QPointF *value) {
  self->blueChromaticity = *value;
}

//  reads the data member QPointF QEdidParser::whiteChromaticity
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_11QEdidParser17whiteChromaticity(QEdidParser *self) {
  return &self->whiteChromaticity;
}

//  writes the data member QPointF QEdidParser::whiteChromaticity
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser17whiteChromaticity(
    QEdidParser *self,
    const QPointF *value) {
  self->whiteChromaticity = *value;
}

//  reads the data member bool QEdidParser::sRgb
extern "C" Q_DECL_EXPORT
bool ritual_get_11QEdidParser4sRgb(QEdidParser *self) {
  return self->sRgb;
}

//  writes the data member bool QEdidParser::sRgb
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser4sRgb(QEdidParser *self, bool value) {
  self->sRgb = value;
}

//  reads the data member bool QEdidParser::useTables
extern "C" Q_DECL_EXPORT
bool ritual_get_11QEdidParser9useTables(QEdidParser *self) {
  return self->useTables;
}

//  writes the data member bool QEdidParser::useTables
extern "C" Q_DECL_EXPORT
void ritual_set_11QEdidParser9useTables(QEdidParser *self, bool value) {
  self->useTables = value;
}

#endif  // (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))

//  the QMetaType of QEdidParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEdidParser() {
  return new QMetaType(QMetaType::fromType<QEdidParser>());
}

#endif  // (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))
