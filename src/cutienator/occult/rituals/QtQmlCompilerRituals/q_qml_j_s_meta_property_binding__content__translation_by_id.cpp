//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  bool operator==(TranslationById a, TranslationById b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content15TranslationByIdES1_(
    const QQmlJSMetaPropertyBinding::Content::TranslationById *a,
    const QQmlJSMetaPropertyBinding::Content::TranslationById *b) {
  return operator==(*a, *b);
}

//  bool operator!=(TranslationById a, TranslationById b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content15TranslationByIdES1_(
    const QQmlJSMetaPropertyBinding::Content::TranslationById *a,
    const QQmlJSMetaPropertyBinding::Content::TranslationById *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::TranslationById::TranslationById()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::TranslationById *ritual_ZN25QQmlJSMetaPropertyBinding7Content15TranslationByIdC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::TranslationById();
}

//  reads the data member QString
//      QQmlJSMetaPropertyBinding::Content::TranslationById::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQmlJSMetaPropertyBinding7Content15TranslationById2id(
    QQmlJSMetaPropertyBinding::Content::TranslationById *self) {
  return new QString(self->id);
}

//  writes the data member QString
//      QQmlJSMetaPropertyBinding::Content::TranslationById::id
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content15TranslationById2id(
    QQmlJSMetaPropertyBinding::Content::TranslationById *self,
    const QString *value) {
  self->id = *value;
}

//  reads the data member int
//      QQmlJSMetaPropertyBinding::Content::TranslationById::number
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlJSMetaPropertyBinding7Content15TranslationById6number(
    QQmlJSMetaPropertyBinding::Content::TranslationById *self) {
  return self->number;
}

//  writes the data member int
//      QQmlJSMetaPropertyBinding::Content::TranslationById::number
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content15TranslationById6number(
    QQmlJSMetaPropertyBinding::Content::TranslationById *self,
    int value) {
  self->number = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::TranslationById::~TranslationById()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content15TranslationByIdD1Ev(
    QQmlJSMetaPropertyBinding::Content::TranslationById *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::TranslationById, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_TranslationById() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::TranslationById>());
}
