//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(NumberLiteral a, NumberLiteral b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content13NumberLiteralES1_(
    const QQmlJSMetaPropertyBinding::Content::NumberLiteral *a,
    const QQmlJSMetaPropertyBinding::Content::NumberLiteral *b) {
  return operator==(*a, *b);
}

//  bool operator!=(NumberLiteral a, NumberLiteral b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content13NumberLiteralES1_(
    const QQmlJSMetaPropertyBinding::Content::NumberLiteral *a,
    const QQmlJSMetaPropertyBinding::Content::NumberLiteral *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::NumberLiteral::NumberLiteral()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::NumberLiteral *ritual_ZN25QQmlJSMetaPropertyBinding7Content13NumberLiteralC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::NumberLiteral();
}

//  reads the data member double
//      QQmlJSMetaPropertyBinding::Content::NumberLiteral::value
extern "C" Q_DECL_EXPORT
double ritual_get_25QQmlJSMetaPropertyBinding7Content13NumberLiteral5value(
    QQmlJSMetaPropertyBinding::Content::NumberLiteral *self) {
  return self->value;
}

//  writes the data member double
//      QQmlJSMetaPropertyBinding::Content::NumberLiteral::value
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content13NumberLiteral5value(
    QQmlJSMetaPropertyBinding::Content::NumberLiteral *self,
    double value) {
  self->value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::NumberLiteral::~NumberLiteral()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content13NumberLiteralD1Ev(
    QQmlJSMetaPropertyBinding::Content::NumberLiteral *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::NumberLiteral, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_NumberLiteral() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::NumberLiteral>());
}
