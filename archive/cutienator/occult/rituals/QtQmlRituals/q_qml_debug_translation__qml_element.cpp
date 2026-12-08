//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldebugtranslationprotocol_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_debug)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldebugtranslationprotocol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlDebugTranslation::QmlElement::QmlElement()
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::QmlElement *ritual_ZN20QQmlDebugTranslation10QmlElementC1Ev() {
  return new QQmlDebugTranslation::QmlElement();
}

//  QDataStream &operator>>(QDataStream &stream, QmlElement &qmlElement)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN20QQmlDebugTranslationrsER11QDataStreamRNS_10QmlElementE(
    QDataStream *stream,
    QQmlDebugTranslation::QmlElement *qmlElement) {
  return &(operator>>(*stream, *qmlElement));
}

//  QDataStream &operator<<(QDataStream &stream, const QmlElement
//      &qmlElement)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN20QQmlDebugTranslationlsER11QDataStreamRKNS_10QmlElementE(
    QDataStream *stream,
    const QQmlDebugTranslation::QmlElement *qmlElement) {
  return &(operator<<(*stream, *qmlElement));
}

//  QQmlDebugTranslation::QmlElement::~QmlElement()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlDebugTranslation10QmlElementD1Ev(
    QQmlDebugTranslation::QmlElement *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_debug)
#include <QtCore/qstring.h>

//  QQmlDebugTranslation::QmlElement::QmlElement(const
//      QQmlDebugTranslation::QmlElement &other)
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::QmlElement *ritual_ZN20QQmlDebugTranslation10QmlElementC1ERKS0_(
    const QQmlDebugTranslation::QmlElement *other) {
  return new QQmlDebugTranslation::QmlElement(*other);
}

//  reads the data member CodeMarker
//      QQmlDebugTranslation::QmlElement::codeMarker
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::CodeMarker *ritual_get_20QQmlDebugTranslation10QmlElement10codeMarker(
    QQmlDebugTranslation::QmlElement *self) {
  return &self->codeMarker;
}

//  writes the data member CodeMarker
//      QQmlDebugTranslation::QmlElement::codeMarker
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement10codeMarker(
    QQmlDebugTranslation::QmlElement *self,
    const QQmlDebugTranslation::CodeMarker *value) {
  self->codeMarker = *value;
}

//  reads the data member QString
//      QQmlDebugTranslation::QmlElement::propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation10QmlElement12propertyName(
    QQmlDebugTranslation::QmlElement *self) {
  return new QString(self->propertyName);
}

//  writes the data member QString
//      QQmlDebugTranslation::QmlElement::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement12propertyName(
    QQmlDebugTranslation::QmlElement *self,
    const QString *value) {
  self->propertyName = *value;
}

//  reads the data member QString
//      QQmlDebugTranslation::QmlElement::translationId
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation10QmlElement13translationId(
    QQmlDebugTranslation::QmlElement *self) {
  return new QString(self->translationId);
}

//  writes the data member QString
//      QQmlDebugTranslation::QmlElement::translationId
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement13translationId(
    QQmlDebugTranslation::QmlElement *self,
    const QString *value) {
  self->translationId = *value;
}

//  reads the data member QString
//      QQmlDebugTranslation::QmlElement::translatedText
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation10QmlElement14translatedText(
    QQmlDebugTranslation::QmlElement *self) {
  return new QString(self->translatedText);
}

//  writes the data member QString
//      QQmlDebugTranslation::QmlElement::translatedText
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement14translatedText(
    QQmlDebugTranslation::QmlElement *self,
    const QString *value) {
  self->translatedText = *value;
}

//  reads the data member QString
//      QQmlDebugTranslation::QmlElement::fontFamily
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation10QmlElement10fontFamily(
    QQmlDebugTranslation::QmlElement *self) {
  return new QString(self->fontFamily);
}

//  writes the data member QString
//      QQmlDebugTranslation::QmlElement::fontFamily
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement10fontFamily(
    QQmlDebugTranslation::QmlElement *self,
    const QString *value) {
  self->fontFamily = *value;
}

//  reads the data member QString
//      QQmlDebugTranslation::QmlElement::fontStyleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation10QmlElement13fontStyleName(
    QQmlDebugTranslation::QmlElement *self) {
  return new QString(self->fontStyleName);
}

//  writes the data member QString
//      QQmlDebugTranslation::QmlElement::fontStyleName
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement13fontStyleName(
    QQmlDebugTranslation::QmlElement *self,
    const QString *value) {
  self->fontStyleName = *value;
}

//  reads the data member QString QQmlDebugTranslation::QmlElement::elementId
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation10QmlElement9elementId(
    QQmlDebugTranslation::QmlElement *self) {
  return new QString(self->elementId);
}

//  writes the data member QString
//      QQmlDebugTranslation::QmlElement::elementId
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement9elementId(
    QQmlDebugTranslation::QmlElement *self,
    const QString *value) {
  self->elementId = *value;
}

//  reads the data member QString
//      QQmlDebugTranslation::QmlElement::elementType
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation10QmlElement11elementType(
    QQmlDebugTranslation::QmlElement *self) {
  return new QString(self->elementType);
}

//  writes the data member QString
//      QQmlDebugTranslation::QmlElement::elementType
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement11elementType(
    QQmlDebugTranslation::QmlElement *self,
    const QString *value) {
  self->elementType = *value;
}

//  reads the data member qreal
//      QQmlDebugTranslation::QmlElement::fontPointSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQmlDebugTranslation10QmlElement13fontPointSize(
    QQmlDebugTranslation::QmlElement *self) {
  return self->fontPointSize;
}

//  writes the data member qreal
//      QQmlDebugTranslation::QmlElement::fontPointSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement13fontPointSize(
    QQmlDebugTranslation::QmlElement *self,
    qreal value) {
  self->fontPointSize = value;
}

//  reads the data member QString QQmlDebugTranslation::QmlElement::stateName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation10QmlElement9stateName(
    QQmlDebugTranslation::QmlElement *self) {
  return new QString(self->stateName);
}

//  writes the data member QString
//      QQmlDebugTranslation::QmlElement::stateName
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement9stateName(
    QQmlDebugTranslation::QmlElement *self,
    const QString *value) {
  self->stateName = *value;
}

//  reads the data member int QQmlDebugTranslation::QmlElement::fontPixelSize
extern "C" Q_DECL_EXPORT
int ritual_get_20QQmlDebugTranslation10QmlElement13fontPixelSize(
    QQmlDebugTranslation::QmlElement *self) {
  return self->fontPixelSize;
}

//  writes the data member int
//      QQmlDebugTranslation::QmlElement::fontPixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement13fontPixelSize(
    QQmlDebugTranslation::QmlElement *self,
    int value) {
  self->fontPixelSize = value;
}

//  reads the data member int
//      QQmlDebugTranslation::QmlElement::horizontalAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_20QQmlDebugTranslation10QmlElement19horizontalAlignment(
    QQmlDebugTranslation::QmlElement *self) {
  return self->horizontalAlignment;
}

//  writes the data member int
//      QQmlDebugTranslation::QmlElement::horizontalAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement19horizontalAlignment(
    QQmlDebugTranslation::QmlElement *self,
    int value) {
  self->horizontalAlignment = value;
}

//  reads the data member int
//      QQmlDebugTranslation::QmlElement::verticalAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_20QQmlDebugTranslation10QmlElement17verticalAlignment(
    QQmlDebugTranslation::QmlElement *self) {
  return self->verticalAlignment;
}

//  writes the data member int
//      QQmlDebugTranslation::QmlElement::verticalAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10QmlElement17verticalAlignment(
    QQmlDebugTranslation::QmlElement *self,
    int value) {
  self->verticalAlignment = value;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_debug)

//  the QMetaType of QQmlDebugTranslation::QmlElement, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDebugTranslation_QmlElement() {
  return new QMetaType(QMetaType::fromType<QQmlDebugTranslation::QmlElement>());
}

#endif  // QT_CONFIG(qml_debug)
