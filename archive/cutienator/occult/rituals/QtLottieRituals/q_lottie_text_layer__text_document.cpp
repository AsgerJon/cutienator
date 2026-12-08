//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottietextlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottietextlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLottieTextLayer::TextDocument::~TextDocument()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLottieTextLayer12TextDocumentD1Ev(
    QLottieTextLayer::TextDocument *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>

//  QLottieTextLayer::TextDocument::TextDocument()
extern "C" Q_DECL_EXPORT
QLottieTextLayer::TextDocument *ritual_ZN16QLottieTextLayer12TextDocumentC1Ev() {
  return new QLottieTextLayer::TextDocument();
}

//  QLottieTextLayer::TextDocument::TextDocument(const
//      QLottieTextLayer::TextDocument &other)
extern "C" Q_DECL_EXPORT
QLottieTextLayer::TextDocument *ritual_ZN16QLottieTextLayer12TextDocumentC1ERKS0_(
    const QLottieTextLayer::TextDocument *other) {
  return new QLottieTextLayer::TextDocument(*other);
}

//  reads the data member QString QLottieTextLayer::TextDocument::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QLottieTextLayer12TextDocument4text(
    QLottieTextLayer::TextDocument *self) {
  return new QString(self->text);
}

//  writes the data member QString QLottieTextLayer::TextDocument::text
extern "C" Q_DECL_EXPORT
void ritual_set_16QLottieTextLayer12TextDocument4text(
    QLottieTextLayer::TextDocument *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QString QLottieTextLayer::TextDocument::fontFamily
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QLottieTextLayer12TextDocument10fontFamily(
    QLottieTextLayer::TextDocument *self) {
  return new QString(self->fontFamily);
}

//  writes the data member QString QLottieTextLayer::TextDocument::fontFamily
extern "C" Q_DECL_EXPORT
void ritual_set_16QLottieTextLayer12TextDocument10fontFamily(
    QLottieTextLayer::TextDocument *self,
    const QString *value) {
  self->fontFamily = *value;
}

//  reads the data member qreal QLottieTextLayer::TextDocument::fontSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QLottieTextLayer12TextDocument8fontSize(
    QLottieTextLayer::TextDocument *self) {
  return self->fontSize;
}

//  writes the data member qreal QLottieTextLayer::TextDocument::fontSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QLottieTextLayer12TextDocument8fontSize(
    QLottieTextLayer::TextDocument *self,
    qreal value) {
  self->fontSize = value;
}

//  reads the data member QColor QLottieTextLayer::TextDocument::fillColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_16QLottieTextLayer12TextDocument9fillColor(
    QLottieTextLayer::TextDocument *self) {
  return &self->fillColor;
}

//  writes the data member QColor QLottieTextLayer::TextDocument::fillColor
extern "C" Q_DECL_EXPORT
void ritual_set_16QLottieTextLayer12TextDocument9fillColor(
    QLottieTextLayer::TextDocument *self,
    const QColor *value) {
  self->fillColor = *value;
}

//  reads the data member int QLottieTextLayer::TextDocument::justification
extern "C" Q_DECL_EXPORT
int ritual_get_16QLottieTextLayer12TextDocument13justification(
    QLottieTextLayer::TextDocument *self) {
  return self->justification;
}

//  writes the data member int QLottieTextLayer::TextDocument::justification
extern "C" Q_DECL_EXPORT
void ritual_set_16QLottieTextLayer12TextDocument13justification(
    QLottieTextLayer::TextDocument *self,
    int value) {
  self->justification = value;
}

//  reads the data member qreal QLottieTextLayer::TextDocument::tracking
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QLottieTextLayer12TextDocument8tracking(
    QLottieTextLayer::TextDocument *self) {
  return self->tracking;
}

//  writes the data member qreal QLottieTextLayer::TextDocument::tracking
extern "C" Q_DECL_EXPORT
void ritual_set_16QLottieTextLayer12TextDocument8tracking(
    QLottieTextLayer::TextDocument *self,
    qreal value) {
  self->tracking = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottieTextLayer::TextDocument, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottieTextLayer_TextDocument() {
  return new QMetaType(QMetaType::fromType<QLottieTextLayer::TextDocument>());
}
