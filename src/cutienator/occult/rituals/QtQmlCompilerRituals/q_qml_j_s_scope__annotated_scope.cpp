//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsscope_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsscope_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSScope::AnnotatedScope::~AnnotatedScope()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope14AnnotatedScopeD1Ev(
    QQmlJSScope::AnnotatedScope *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSScope::AnnotatedScope::AnnotatedScope()
extern "C" Q_DECL_EXPORT
QQmlJSScope::AnnotatedScope *ritual_ZN11QQmlJSScope14AnnotatedScopeC1Ev() {
  return new QQmlJSScope::AnnotatedScope();
}

//  QQmlJSScope::AnnotatedScope::AnnotatedScope(const
//      QQmlJSScope::AnnotatedScope &other)
extern "C" Q_DECL_EXPORT
QQmlJSScope::AnnotatedScope *ritual_ZN11QQmlJSScope14AnnotatedScopeC1ERKS0_(
    const QQmlJSScope::AnnotatedScope *other) {
  return new QQmlJSScope::AnnotatedScope(*other);
}

//  reads the data member ExtensionKind
//      QQmlJSScope::AnnotatedScope::extensionSpecifier
extern "C" Q_DECL_EXPORT
QQmlJSScope::ExtensionKind ritual_get_11QQmlJSScope14AnnotatedScope18extensionSpecifier(
    QQmlJSScope::AnnotatedScope *self) {
  return self->extensionSpecifier;
}

//  writes the data member ExtensionKind
//      QQmlJSScope::AnnotatedScope::extensionSpecifier
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope14AnnotatedScope18extensionSpecifier(
    QQmlJSScope::AnnotatedScope *self,
    QQmlJSScope::ExtensionKind value) {
  self->extensionSpecifier = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSScope::AnnotatedScope, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSScope_AnnotatedScope() {
  return new QMetaType(QMetaType::fromType<QQmlJSScope::AnnotatedScope>());
}
