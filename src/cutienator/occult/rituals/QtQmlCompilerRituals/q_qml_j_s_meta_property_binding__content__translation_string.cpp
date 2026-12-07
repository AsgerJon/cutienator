//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  bool operator==(TranslationString a, TranslationString b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content17TranslationStringES1_(
    const QQmlJSMetaPropertyBinding::Content::TranslationString *a,
    const QQmlJSMetaPropertyBinding::Content::TranslationString *b) {
  return operator==(*a, *b);
}

//  bool operator!=(TranslationString a, TranslationString b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content17TranslationStringES1_(
    const QQmlJSMetaPropertyBinding::Content::TranslationString *a,
    const QQmlJSMetaPropertyBinding::Content::TranslationString *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::TranslationString::TranslationString(
//      )
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::TranslationString *ritual_ZN25QQmlJSMetaPropertyBinding7Content17TranslationStringC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::TranslationString();
}

//  reads the data member QString
//      QQmlJSMetaPropertyBinding::Content::TranslationString::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQmlJSMetaPropertyBinding7Content17TranslationString4text(
    QQmlJSMetaPropertyBinding::Content::TranslationString *self) {
  return new QString(self->text);
}

//  writes the data member QString
//      QQmlJSMetaPropertyBinding::Content::TranslationString::text
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content17TranslationString4text(
    QQmlJSMetaPropertyBinding::Content::TranslationString *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QString
//      QQmlJSMetaPropertyBinding::Content::TranslationString::comment
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQmlJSMetaPropertyBinding7Content17TranslationString7comment(
    QQmlJSMetaPropertyBinding::Content::TranslationString *self) {
  return new QString(self->comment);
}

//  writes the data member QString
//      QQmlJSMetaPropertyBinding::Content::TranslationString::comment
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content17TranslationString7comment(
    QQmlJSMetaPropertyBinding::Content::TranslationString *self,
    const QString *value) {
  self->comment = *value;
}

//  reads the data member QString
//      QQmlJSMetaPropertyBinding::Content::TranslationString::context
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQmlJSMetaPropertyBinding7Content17TranslationString7context(
    QQmlJSMetaPropertyBinding::Content::TranslationString *self) {
  return new QString(self->context);
}

//  writes the data member QString
//      QQmlJSMetaPropertyBinding::Content::TranslationString::context
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content17TranslationString7context(
    QQmlJSMetaPropertyBinding::Content::TranslationString *self,
    const QString *value) {
  self->context = *value;
}

//  reads the data member int
//      QQmlJSMetaPropertyBinding::Content::TranslationString::number
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlJSMetaPropertyBinding7Content17TranslationString6number(
    QQmlJSMetaPropertyBinding::Content::TranslationString *self) {
  return self->number;
}

//  writes the data member int
//      QQmlJSMetaPropertyBinding::Content::TranslationString::number
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content17TranslationString6number(
    QQmlJSMetaPropertyBinding::Content::TranslationString *self,
    int value) {
  self->number = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::TranslationString::~TranslationString
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content17TranslationStringD1Ev(
    QQmlJSMetaPropertyBinding::Content::TranslationString *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::TranslationString,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_TranslationString() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::TranslationString>());
}
