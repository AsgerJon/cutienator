//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSUtils::ResolvedAlias::~ResolvedAlias()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSUtils13ResolvedAliasD1Ev(
    QQmlJSUtils::ResolvedAlias *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h>

//  QQmlJSUtils::ResolvedAlias::ResolvedAlias()
extern "C" Q_DECL_EXPORT
QQmlJSUtils::ResolvedAlias *ritual_ZN11QQmlJSUtils13ResolvedAliasC1Ev() {
  return new QQmlJSUtils::ResolvedAlias();
}

//  QQmlJSUtils::ResolvedAlias::ResolvedAlias(const
//      QQmlJSUtils::ResolvedAlias &other)
extern "C" Q_DECL_EXPORT
QQmlJSUtils::ResolvedAlias *ritual_ZN11QQmlJSUtils13ResolvedAliasC1ERKS0_(
    const QQmlJSUtils::ResolvedAlias *other) {
  return new QQmlJSUtils::ResolvedAlias(*other);
}

//  reads the data member QQmlJSMetaProperty
//      QQmlJSUtils::ResolvedAlias::property
extern "C" Q_DECL_EXPORT
QQmlJSMetaProperty *ritual_get_11QQmlJSUtils13ResolvedAlias8property(
    QQmlJSUtils::ResolvedAlias *self) {
  return &self->property;
}

//  writes the data member QQmlJSMetaProperty
//      QQmlJSUtils::ResolvedAlias::property
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSUtils13ResolvedAlias8property(
    QQmlJSUtils::ResolvedAlias *self,
    const QQmlJSMetaProperty *value) {
  self->property = *value;
}

//  reads the data member ResolvedAliasTarget
//      QQmlJSUtils::ResolvedAlias::kind
extern "C" Q_DECL_EXPORT
QQmlJSUtils::ResolvedAliasTarget ritual_get_11QQmlJSUtils13ResolvedAlias4kind(
    QQmlJSUtils::ResolvedAlias *self) {
  return self->kind;
}

//  writes the data member ResolvedAliasTarget
//      QQmlJSUtils::ResolvedAlias::kind
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSUtils13ResolvedAlias4kind(
    QQmlJSUtils::ResolvedAlias *self,
    QQmlJSUtils::ResolvedAliasTarget value) {
  self->kind = value;
}
