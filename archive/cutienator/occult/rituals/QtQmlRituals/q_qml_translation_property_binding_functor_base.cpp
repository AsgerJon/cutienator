//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertybinding_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertybinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const QQmlRefPointer<QV4::ExecutableCompilationUnit>
//      &QQmlTranslationPropertyBindingFunctorBase::compilationUnit() const
extern "C" Q_DECL_EXPORT
const QQmlRefPointer<QV4::ExecutableCompilationUnit> *ritual_ZNK41QQmlTranslationPropertyBindingFunctorBase15compilationUnitEv(
    const QQmlTranslationPropertyBindingFunctorBase *self) {
  return &(self->compilationUnit());
}

//  QQmlTranslationPropertyBindingFunctorBase::QQmlTranslationPropertyBinding
//      FunctorBase(const QQmlRefPointer<QV4::ExecutableCompilationUnit>
//      &compilationUnit)
extern "C" Q_DECL_EXPORT
QQmlTranslationPropertyBindingFunctorBase *ritual_ZN41QQmlTranslationPropertyBindingFunctorBaseC1ERK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEE(
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit) {
  return new QQmlTranslationPropertyBindingFunctorBase(*compilationUnit);
}

//  QQmlTranslationPropertyBindingFunctorBase::~QQmlTranslationPropertyBindin
//      gFunctorBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN41QQmlTranslationPropertyBindingFunctorBaseD1Ev(
    QQmlTranslationPropertyBindingFunctorBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlTranslationPropertyBindingFunctorBase::QQmlTranslationPropertyBinding
//      FunctorBase(const QQmlTranslationPropertyBindingFunctorBase &other)
extern "C" Q_DECL_EXPORT
QQmlTranslationPropertyBindingFunctorBase *ritual_ZN41QQmlTranslationPropertyBindingFunctorBaseC1ERKS_(
    const QQmlTranslationPropertyBindingFunctorBase *other) {
  return new QQmlTranslationPropertyBindingFunctorBase(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTranslationPropertyBindingFunctorBase, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTranslationPropertyBindingFunctorBase() {
  return new QMetaType(QMetaType::fromType<QQmlTranslationPropertyBindingFunctorBase>());
}
