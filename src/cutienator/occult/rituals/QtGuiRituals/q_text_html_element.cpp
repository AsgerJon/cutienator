//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtexthtmlparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_TEXTHTMLPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtexthtmlparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextHtmlElement::~QTextHtmlElement()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTextHtmlElementD1Ev(QTextHtmlElement *self) {
  delete self;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_TEXTHTMLPARSER)
#include <QtCore/qbytearrayview.h>

//  QTextHtmlElement::QTextHtmlElement()
extern "C" Q_DECL_EXPORT
QTextHtmlElement *ritual_ZN16QTextHtmlElementC1Ev() {
  return new QTextHtmlElement();
}

//  QTextHtmlElement::QTextHtmlElement(const QTextHtmlElement &other)
extern "C" Q_DECL_EXPORT
QTextHtmlElement *ritual_ZN16QTextHtmlElementC1ERKS_(
    const QTextHtmlElement *other) {
  return new QTextHtmlElement(*other);
}

//  reads the data member QByteArrayView QTextHtmlElement::name
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_get_16QTextHtmlElement4name(QTextHtmlElement *self) {
  return &self->name;
}

//  writes the data member QByteArrayView QTextHtmlElement::name
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextHtmlElement4name(
    QTextHtmlElement *self,
    const QByteArrayView *value) {
  self->name = *value;
}

//  reads the data member QTextHTMLElements QTextHtmlElement::id
extern "C" Q_DECL_EXPORT
QTextHTMLElements ritual_get_16QTextHtmlElement2id(QTextHtmlElement *self) {
  return self->id;
}

//  writes the data member QTextHTMLElements QTextHtmlElement::id
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextHtmlElement2id(
    QTextHtmlElement *self,
    QTextHTMLElements value) {
  self->id = value;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_TEXTHTMLPARSER)

//  the QMetaType of QTextHtmlElement, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextHtmlElement() {
  return new QMetaType(QMetaType::fromType<QTextHtmlElement>());
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)
