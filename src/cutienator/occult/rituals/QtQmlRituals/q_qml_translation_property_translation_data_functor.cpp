//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertybinding_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertybinding_p.h>
#include <QtQml/private/qqmltranslation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>

//  QQmlTranslationPropertyTranslationDataFunctor::QQmlTranslationPropertyTra
//      nslationDataFunctor(const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QQmlTranslation &translationData)
extern "C" Q_DECL_EXPORT
QQmlTranslationPropertyTranslationDataFunctor *ritual_ZN45QQmlTranslationPropertyTranslationDataFunctorC1ERK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK15QQmlTranslation(
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QQmlTranslation *translationData) {
  return new QQmlTranslationPropertyTranslationDataFunctor(
      *compilationUnit,
      *translationData);
}

//  bool QQmlTranslationPropertyTranslationDataFunctor::operator()(QMetaType
//      metaType, void *dataPtr)
extern "C" Q_DECL_EXPORT
bool ritual_ZN45QQmlTranslationPropertyTranslationDataFunctorclE9QMetaTypePv(
    QQmlTranslationPropertyTranslationDataFunctor *self,
    const QMetaType *metaType,
    void *dataPtr) {
  return self->operator()(*metaType, dataPtr);
}

//  QQmlTranslationPropertyTranslationDataFunctor::~QQmlTranslationPropertyTr
//      anslationDataFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN45QQmlTranslationPropertyTranslationDataFunctorD1Ev(
    QQmlTranslationPropertyTranslationDataFunctor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlTranslationPropertyTranslationDataFunctor::QQmlTranslationPropertyTra
//      nslationDataFunctor(const
//      QQmlTranslationPropertyTranslationDataFunctor &other)
extern "C" Q_DECL_EXPORT
QQmlTranslationPropertyTranslationDataFunctor *ritual_ZN45QQmlTranslationPropertyTranslationDataFunctorC1ERKS_(
    const QQmlTranslationPropertyTranslationDataFunctor *other) {
  return new QQmlTranslationPropertyTranslationDataFunctor(*other);
}

//  reads the data member const QQmlTranslation
//      QQmlTranslationPropertyTranslationDataFunctor::translationData
extern "C" Q_DECL_EXPORT
QQmlTranslation *ritual_get_45QQmlTranslationPropertyTranslationDataFunctor15translationData(
    QQmlTranslationPropertyTranslationDataFunctor *self) {
  return new QQmlTranslation(self->translationData);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlTranslationPropertyTranslationDataFunctor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTranslationPropertyTranslationDataFunctor() {
  return new QMetaType(QMetaType::fromType<QQmlTranslationPropertyTranslationDataFunctor>());
}
