//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  bool operator==(RegexpLiteral a, RegexpLiteral b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content13RegexpLiteralES1_(
    const QQmlJSMetaPropertyBinding::Content::RegexpLiteral *a,
    const QQmlJSMetaPropertyBinding::Content::RegexpLiteral *b) {
  return operator==(*a, *b);
}

//  bool operator!=(RegexpLiteral a, RegexpLiteral b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content13RegexpLiteralES1_(
    const QQmlJSMetaPropertyBinding::Content::RegexpLiteral *a,
    const QQmlJSMetaPropertyBinding::Content::RegexpLiteral *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::RegexpLiteral::RegexpLiteral()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::RegexpLiteral *ritual_ZN25QQmlJSMetaPropertyBinding7Content13RegexpLiteralC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::RegexpLiteral();
}

//  reads the data member QString
//      QQmlJSMetaPropertyBinding::Content::RegexpLiteral::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQmlJSMetaPropertyBinding7Content13RegexpLiteral5value(
    QQmlJSMetaPropertyBinding::Content::RegexpLiteral *self) {
  return new QString(self->value);
}

//  writes the data member QString
//      QQmlJSMetaPropertyBinding::Content::RegexpLiteral::value
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content13RegexpLiteral5value(
    QQmlJSMetaPropertyBinding::Content::RegexpLiteral *self,
    const QString *value) {
  self->value = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::RegexpLiteral::~RegexpLiteral()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content13RegexpLiteralD1Ev(
    QQmlJSMetaPropertyBinding::Content::RegexpLiteral *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::RegexpLiteral, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_RegexpLiteral() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::RegexpLiteral>());
}
