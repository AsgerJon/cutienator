//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlcomponentandaliasresolver_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlcomponentandaliasresolver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QString QQmlComponentAndAliasResolverBase::tr(const char *sourceText,
//      const char *disambiguation, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN33QQmlComponentAndAliasResolverBase2trEPKcS1_i(
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(
      QQmlComponentAndAliasResolverBase::tr(
          sourceText,
          disambiguation,
          n));
}

//  QQmlComponentAndAliasResolverBase::~QQmlComponentAndAliasResolverBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QQmlComponentAndAliasResolverBaseD1Ev(
    QQmlComponentAndAliasResolverBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlComponentAndAliasResolverBase::QQmlComponentAndAliasResolverBase()
extern "C" Q_DECL_EXPORT
QQmlComponentAndAliasResolverBase *ritual_ZN33QQmlComponentAndAliasResolverBaseC1Ev() {
  return new QQmlComponentAndAliasResolverBase();
}

//  QQmlComponentAndAliasResolverBase::QQmlComponentAndAliasResolverBase(cons
//      t QQmlComponentAndAliasResolverBase &other)
extern "C" Q_DECL_EXPORT
QQmlComponentAndAliasResolverBase *ritual_ZN33QQmlComponentAndAliasResolverBaseC1ERKS_(
    const QQmlComponentAndAliasResolverBase *other) {
  return new QQmlComponentAndAliasResolverBase(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlComponentAndAliasResolverBase, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlComponentAndAliasResolverBase() {
  return new QMetaType(QMetaType::fromType<QQmlComponentAndAliasResolverBase>());
}
