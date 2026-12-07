//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsscope_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsscope_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSScope::JavaScriptIdentifier::~JavaScriptIdentifier()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope20JavaScriptIdentifierD1Ev(
    QQmlJSScope::JavaScriptIdentifier *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/QtQml>
#include <QtQml/private/qqmljssourcelocation_p.h>

//  QQmlJSScope::JavaScriptIdentifier::JavaScriptIdentifier()
extern "C" Q_DECL_EXPORT
QQmlJSScope::JavaScriptIdentifier *ritual_ZN11QQmlJSScope20JavaScriptIdentifierC1Ev() {
  return new QQmlJSScope::JavaScriptIdentifier();
}

//  QQmlJSScope::JavaScriptIdentifier::JavaScriptIdentifier(const
//      QQmlJSScope::JavaScriptIdentifier &other)
extern "C" Q_DECL_EXPORT
QQmlJSScope::JavaScriptIdentifier *ritual_ZN11QQmlJSScope20JavaScriptIdentifierC1ERKS0_(
    const QQmlJSScope::JavaScriptIdentifier *other) {
  return new QQmlJSScope::JavaScriptIdentifier(*other);
}

//  reads the data member Kind QQmlJSScope::JavaScriptIdentifier::kind
extern "C" Q_DECL_EXPORT
QQmlJSScope::JavaScriptIdentifier::Kind ritual_get_11QQmlJSScope20JavaScriptIdentifier4kind(
    QQmlJSScope::JavaScriptIdentifier *self) {
  return self->kind;
}

//  writes the data member Kind QQmlJSScope::JavaScriptIdentifier::kind
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope20JavaScriptIdentifier4kind(
    QQmlJSScope::JavaScriptIdentifier *self,
    QQmlJSScope::JavaScriptIdentifier::Kind value) {
  self->kind = value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSScope::JavaScriptIdentifier::location
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_11QQmlJSScope20JavaScriptIdentifier8location(
    QQmlJSScope::JavaScriptIdentifier *self) {
  return &self->location;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSScope::JavaScriptIdentifier::location
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope20JavaScriptIdentifier8location(
    QQmlJSScope::JavaScriptIdentifier *self,
    const QQmlJS::SourceLocation *value) {
  self->location = *value;
}

//  reads the data member bool QQmlJSScope::JavaScriptIdentifier::isConst
extern "C" Q_DECL_EXPORT
bool ritual_get_11QQmlJSScope20JavaScriptIdentifier7isConst(
    QQmlJSScope::JavaScriptIdentifier *self) {
  return self->isConst;
}

//  writes the data member bool QQmlJSScope::JavaScriptIdentifier::isConst
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope20JavaScriptIdentifier7isConst(
    QQmlJSScope::JavaScriptIdentifier *self,
    bool value) {
  self->isConst = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSScope::JavaScriptIdentifier, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSScope_JavaScriptIdentifier() {
  return new QMetaType(QMetaType::fromType<QQmlJSScope::JavaScriptIdentifier>());
}
