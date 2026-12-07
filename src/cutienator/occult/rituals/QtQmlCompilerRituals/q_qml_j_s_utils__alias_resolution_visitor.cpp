//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSUtils::AliasResolutionVisitor::~AliasResolutionVisitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSUtils22AliasResolutionVisitorD1Ev(
    QQmlJSUtils::AliasResolutionVisitor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSUtils::AliasResolutionVisitor::AliasResolutionVisitor()
extern "C" Q_DECL_EXPORT
QQmlJSUtils::AliasResolutionVisitor *ritual_ZN11QQmlJSUtils22AliasResolutionVisitorC1Ev() {
  return new QQmlJSUtils::AliasResolutionVisitor();
}

//  QQmlJSUtils::AliasResolutionVisitor::AliasResolutionVisitor(const
//      QQmlJSUtils::AliasResolutionVisitor &other)
extern "C" Q_DECL_EXPORT
QQmlJSUtils::AliasResolutionVisitor *ritual_ZN11QQmlJSUtils22AliasResolutionVisitorC1ERKS0_(
    const QQmlJSUtils::AliasResolutionVisitor *other) {
  return new QQmlJSUtils::AliasResolutionVisitor(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSUtils::AliasResolutionVisitor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSUtils_AliasResolutionVisitor() {
  return new QMetaType(QMetaType::fromType<QQmlJSUtils::AliasResolutionVisitor>());
}
