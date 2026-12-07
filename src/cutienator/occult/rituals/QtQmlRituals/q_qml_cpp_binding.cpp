//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlcppbinding_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlcppbinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qproperty.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltranslation_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QUntypedPropertyBinding QQmlCppBinding::createBindingForBindable(const
//      QV4::ExecutableCompilationUnit *unit, QObject *thisObject, qsizetype
//      functionIndex, QObject *bindingTarget, int metaPropertyIndex, int
//      valueTypePropertyIndex, const QString &propertyName)
extern "C" Q_DECL_EXPORT
QUntypedPropertyBinding *ritual_ZN14QQmlCppBinding24createBindingForBindableEPKN3QV425ExecutableCompilationUnitEP7QObjectxS5_iiRK7QString(
    const QV4::ExecutableCompilationUnit *unit,
    QObject *thisObject,
    qsizetype functionIndex,
    QObject *bindingTarget,
    int metaPropertyIndex,
    int valueTypePropertyIndex,
    const QString *propertyName) {
  return new QUntypedPropertyBinding(
      QQmlCppBinding::createBindingForBindable(
          unit,
          thisObject,
          functionIndex,
          bindingTarget,
          metaPropertyIndex,
          valueTypePropertyIndex,
          *propertyName));
}

//  void QQmlCppBinding::createBindingForNonBindable(const
//      QV4::ExecutableCompilationUnit *unit, QObject *thisObject, qsizetype
//      functionIndex, QObject *bindingTarget, int metaPropertyIndex, int
//      valueTypePropertyIndex, const QString &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlCppBinding27createBindingForNonBindableEPKN3QV425ExecutableCompilationUnitEP7QObjectxS5_iiRK7QString(
    const QV4::ExecutableCompilationUnit *unit,
    QObject *thisObject,
    qsizetype functionIndex,
    QObject *bindingTarget,
    int metaPropertyIndex,
    int valueTypePropertyIndex,
    const QString *propertyName) {
  QQmlCppBinding::createBindingForNonBindable(
      unit,
      thisObject,
      functionIndex,
      bindingTarget,
      metaPropertyIndex,
      valueTypePropertyIndex,
      *propertyName);
}

//  QUntypedPropertyBinding
//      QQmlCppBinding::createTranslationBindingForBindable(const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, QObject
//      *bindingTarget, int metaPropertyIndex, const QQmlTranslation
//      &translationData, const QString &propertyName)
extern "C" Q_DECL_EXPORT
QUntypedPropertyBinding *ritual_ZN14QQmlCppBinding35createTranslationBindingForBindableERK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEEP7QObjectiRK15QQmlTranslationRK7QString(
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *unit,
    QObject *bindingTarget,
    int metaPropertyIndex,
    const QQmlTranslation *translationData,
    const QString *propertyName) {
  return new QUntypedPropertyBinding(
      QQmlCppBinding::createTranslationBindingForBindable(
          *unit,
          bindingTarget,
          metaPropertyIndex,
          *translationData,
          *propertyName));
}

//  void QQmlCppBinding::createTranslationBindingForNonBindable(const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const
//      QQmlSourceLocation &location, const QQmlTranslation &translationData,
//      QObject *thisObject, QObject *bindingTarget, int metaPropertyIndex,
//      const QString &propertyName, int valueTypePropertyIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlCppBinding38createTranslationBindingForNonBindableERK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK18QQmlSourceLocationRK15QQmlTranslationP7QObjectSD_iRK7QStringi(
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *unit,
    const QQmlSourceLocation *location,
    const QQmlTranslation *translationData,
    QObject *thisObject,
    QObject *bindingTarget,
    int metaPropertyIndex,
    const QString *propertyName,
    int valueTypePropertyIndex) {
  QQmlCppBinding::createTranslationBindingForNonBindable(
      *unit,
      *location,
      *translationData,
      thisObject,
      bindingTarget,
      metaPropertyIndex,
      *propertyName,
      valueTypePropertyIndex);
}

//  QQmlCppBinding::~QQmlCppBinding()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlCppBindingD1Ev(QQmlCppBinding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlCppBinding::QQmlCppBinding()
extern "C" Q_DECL_EXPORT
QQmlCppBinding *ritual_ZN14QQmlCppBindingC1Ev() {
  return new QQmlCppBinding();
}

//  QQmlCppBinding::QQmlCppBinding(const QQmlCppBinding &other)
extern "C" Q_DECL_EXPORT
QQmlCppBinding *ritual_ZN14QQmlCppBindingC1ERKS_(
    const QQmlCppBinding *other) {
  return new QQmlCppBinding(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlCppBinding, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlCppBinding() {
  return new QMetaType(QMetaType::fromType<QQmlCppBinding>());
}
