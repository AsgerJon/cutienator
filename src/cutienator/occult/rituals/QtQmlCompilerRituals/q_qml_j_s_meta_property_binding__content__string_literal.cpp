//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  bool operator==(StringLiteral a, StringLiteral b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content13StringLiteralES1_(
    const QQmlJSMetaPropertyBinding::Content::StringLiteral *a,
    const QQmlJSMetaPropertyBinding::Content::StringLiteral *b) {
  return operator==(*a, *b);
}

//  bool operator!=(StringLiteral a, StringLiteral b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content13StringLiteralES1_(
    const QQmlJSMetaPropertyBinding::Content::StringLiteral *a,
    const QQmlJSMetaPropertyBinding::Content::StringLiteral *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::StringLiteral::StringLiteral()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::StringLiteral *ritual_ZN25QQmlJSMetaPropertyBinding7Content13StringLiteralC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::StringLiteral();
}

//  reads the data member QString
//      QQmlJSMetaPropertyBinding::Content::StringLiteral::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQmlJSMetaPropertyBinding7Content13StringLiteral5value(
    QQmlJSMetaPropertyBinding::Content::StringLiteral *self) {
  return new QString(self->value);
}

//  writes the data member QString
//      QQmlJSMetaPropertyBinding::Content::StringLiteral::value
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content13StringLiteral5value(
    QQmlJSMetaPropertyBinding::Content::StringLiteral *self,
    const QString *value) {
  self->value = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::StringLiteral::~StringLiteral()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content13StringLiteralD1Ev(
    QQmlJSMetaPropertyBinding::Content::StringLiteral *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::StringLiteral, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_StringLiteral() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::StringLiteral>());
}
