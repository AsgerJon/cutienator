//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h>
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
