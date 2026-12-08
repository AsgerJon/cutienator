//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(Script a, Script b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content6ScriptES1_(
    const QQmlJSMetaPropertyBinding::Content::Script *a,
    const QQmlJSMetaPropertyBinding::Content::Script *b) {
  return operator==(*a, *b);
}

//  bool operator!=(Script a, Script b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content6ScriptES1_(
    const QQmlJSMetaPropertyBinding::Content::Script *a,
    const QQmlJSMetaPropertyBinding::Content::Script *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::Script::Script()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::Script *ritual_ZN25QQmlJSMetaPropertyBinding7Content6ScriptC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::Script();
}

//  reads the data member QQmlJSMetaMethod::RelativeFunctionIndex
//      QQmlJSMetaPropertyBinding::Content::Script::index
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::RelativeFunctionIndex ritual_get_25QQmlJSMetaPropertyBinding7Content6Script5index(
    QQmlJSMetaPropertyBinding::Content::Script *self) {
  return self->index;
}

//  writes the data member QQmlJSMetaMethod::RelativeFunctionIndex
//      QQmlJSMetaPropertyBinding::Content::Script::index
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content6Script5index(
    QQmlJSMetaPropertyBinding::Content::Script *self,
    QQmlJSMetaMethod::RelativeFunctionIndex value) {
  self->index = value;
}

//  reads the data member ScriptBindingKind
//      QQmlJSMetaPropertyBinding::Content::Script::kind
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::ScriptBindingKind ritual_get_25QQmlJSMetaPropertyBinding7Content6Script4kind(
    QQmlJSMetaPropertyBinding::Content::Script *self) {
  return self->kind;
}

//  writes the data member ScriptBindingKind
//      QQmlJSMetaPropertyBinding::Content::Script::kind
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content6Script4kind(
    QQmlJSMetaPropertyBinding::Content::Script *self,
    QQmlJSMetaPropertyBinding::ScriptBindingKind value) {
  self->kind = value;
}

//  reads the data member ScriptBindingValueType
//      QQmlJSMetaPropertyBinding::Content::Script::valueType
extern "C" Q_DECL_EXPORT
ScriptBindingValueType ritual_get_25QQmlJSMetaPropertyBinding7Content6Script9valueType(
    QQmlJSMetaPropertyBinding::Content::Script *self) {
  return self->valueType;
}

//  writes the data member ScriptBindingValueType
//      QQmlJSMetaPropertyBinding::Content::Script::valueType
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content6Script9valueType(
    QQmlJSMetaPropertyBinding::Content::Script *self,
    ScriptBindingValueType value) {
  self->valueType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::Script::~Script()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content6ScriptD1Ev(
    QQmlJSMetaPropertyBinding::Content::Script *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::Script, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_Script() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::Script>());
}
