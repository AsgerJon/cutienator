//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::BoolLiteral::~BoolLiteral()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content11BoolLiteralD1Ev(
    QQmlJSMetaPropertyBinding::Content::BoolLiteral *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::BoolLiteral, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_BoolLiteral() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::BoolLiteral>());
}
