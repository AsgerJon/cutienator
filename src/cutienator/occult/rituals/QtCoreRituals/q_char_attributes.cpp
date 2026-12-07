//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qunicodetools_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qunicodetools_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCharAttributes::~QCharAttributes()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCharAttributesD1Ev(QCharAttributes *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCharAttributes::QCharAttributes()
extern "C" Q_DECL_EXPORT
QCharAttributes *ritual_ZN15QCharAttributesC1Ev() {
  return new QCharAttributes();
}

//  QCharAttributes::QCharAttributes(const QCharAttributes &other)
extern "C" Q_DECL_EXPORT
QCharAttributes *ritual_ZN15QCharAttributesC1ERKS_(
    const QCharAttributes *other) {
  return new QCharAttributes(*other);
}

//  reads the data member uchar QCharAttributes::graphemeBoundary
extern "C" Q_DECL_EXPORT
uchar ritual_get_15QCharAttributes16graphemeBoundary(QCharAttributes *self) {
  return self->graphemeBoundary;
}

//  writes the data member uchar QCharAttributes::graphemeBoundary
extern "C" Q_DECL_EXPORT
void ritual_set_15QCharAttributes16graphemeBoundary(
    QCharAttributes *self,
    uchar value) {
  self->graphemeBoundary = value;
}

//  reads the data member uchar QCharAttributes::wordBreak
extern "C" Q_DECL_EXPORT
uchar ritual_get_15QCharAttributes9wordBreak(QCharAttributes *self) {
  return self->wordBreak;
}

//  writes the data member uchar QCharAttributes::wordBreak
extern "C" Q_DECL_EXPORT
void ritual_set_15QCharAttributes9wordBreak(
    QCharAttributes *self,
    uchar value) {
  self->wordBreak = value;
}

//  reads the data member uchar QCharAttributes::sentenceBoundary
extern "C" Q_DECL_EXPORT
uchar ritual_get_15QCharAttributes16sentenceBoundary(QCharAttributes *self) {
  return self->sentenceBoundary;
}

//  writes the data member uchar QCharAttributes::sentenceBoundary
extern "C" Q_DECL_EXPORT
void ritual_set_15QCharAttributes16sentenceBoundary(
    QCharAttributes *self,
    uchar value) {
  self->sentenceBoundary = value;
}

//  reads the data member uchar QCharAttributes::lineBreak
extern "C" Q_DECL_EXPORT
uchar ritual_get_15QCharAttributes9lineBreak(QCharAttributes *self) {
  return self->lineBreak;
}

//  writes the data member uchar QCharAttributes::lineBreak
extern "C" Q_DECL_EXPORT
void ritual_set_15QCharAttributes9lineBreak(
    QCharAttributes *self,
    uchar value) {
  self->lineBreak = value;
}

//  reads the data member uchar QCharAttributes::whiteSpace
extern "C" Q_DECL_EXPORT
uchar ritual_get_15QCharAttributes10whiteSpace(QCharAttributes *self) {
  return self->whiteSpace;
}

//  writes the data member uchar QCharAttributes::whiteSpace
extern "C" Q_DECL_EXPORT
void ritual_set_15QCharAttributes10whiteSpace(
    QCharAttributes *self,
    uchar value) {
  self->whiteSpace = value;
}

//  reads the data member uchar QCharAttributes::wordStart
extern "C" Q_DECL_EXPORT
uchar ritual_get_15QCharAttributes9wordStart(QCharAttributes *self) {
  return self->wordStart;
}

//  writes the data member uchar QCharAttributes::wordStart
extern "C" Q_DECL_EXPORT
void ritual_set_15QCharAttributes9wordStart(
    QCharAttributes *self,
    uchar value) {
  self->wordStart = value;
}

//  reads the data member uchar QCharAttributes::wordEnd
extern "C" Q_DECL_EXPORT
uchar ritual_get_15QCharAttributes7wordEnd(QCharAttributes *self) {
  return self->wordEnd;
}

//  writes the data member uchar QCharAttributes::wordEnd
extern "C" Q_DECL_EXPORT
void ritual_set_15QCharAttributes7wordEnd(
    QCharAttributes *self,
    uchar value) {
  self->wordEnd = value;
}

//  reads the data member uchar QCharAttributes::mandatoryBreak
extern "C" Q_DECL_EXPORT
uchar ritual_get_15QCharAttributes14mandatoryBreak(QCharAttributes *self) {
  return self->mandatoryBreak;
}

//  writes the data member uchar QCharAttributes::mandatoryBreak
extern "C" Q_DECL_EXPORT
void ritual_set_15QCharAttributes14mandatoryBreak(
    QCharAttributes *self,
    uchar value) {
  self->mandatoryBreak = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCharAttributes, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCharAttributes() {
  return new QMetaType(QMetaType::fromType<QCharAttributes>());
}
