//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(BoolLiteral a, BoolLiteral b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content11BoolLiteralES1_(
    const QQmlJSMetaPropertyBinding::Content::BoolLiteral *a,
    const QQmlJSMetaPropertyBinding::Content::BoolLiteral *b) {
  return operator==(*a, *b);
}

//  bool operator!=(BoolLiteral a, BoolLiteral b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content11BoolLiteralES1_(
    const QQmlJSMetaPropertyBinding::Content::BoolLiteral *a,
    const QQmlJSMetaPropertyBinding::Content::BoolLiteral *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::BoolLiteral::BoolLiteral()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::BoolLiteral *ritual_ZN25QQmlJSMetaPropertyBinding7Content11BoolLiteralC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::BoolLiteral();
}

//  reads the data member bool
//      QQmlJSMetaPropertyBinding::Content::BoolLiteral::value
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQmlJSMetaPropertyBinding7Content11BoolLiteral5value(
    QQmlJSMetaPropertyBinding::Content::BoolLiteral *self) {
  return self->value;
}

//  writes the data member bool
//      QQmlJSMetaPropertyBinding::Content::BoolLiteral::value
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content11BoolLiteral5value(
    QQmlJSMetaPropertyBinding::Content::BoolLiteral *self,
    bool value) {
  self->value = value;
}
