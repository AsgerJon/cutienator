//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertycachecreator_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertycachecreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlPropertyCacheCreatorBase::IncrementalResult::~IncrementalResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlPropertyCacheCreatorBase17IncrementalResultD1Ev(
    QQmlPropertyCacheCreatorBase::IncrementalResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/qqmlerror.h>

//  QQmlPropertyCacheCreatorBase::IncrementalResult::IncrementalResult()
extern "C" Q_DECL_EXPORT
QQmlPropertyCacheCreatorBase::IncrementalResult *ritual_ZN28QQmlPropertyCacheCreatorBase17IncrementalResultC1Ev() {
  return new QQmlPropertyCacheCreatorBase::IncrementalResult();
}

//  QQmlPropertyCacheCreatorBase::IncrementalResult::IncrementalResult(const
//      QQmlPropertyCacheCreatorBase::IncrementalResult &other)
extern "C" Q_DECL_EXPORT
QQmlPropertyCacheCreatorBase::IncrementalResult *ritual_ZN28QQmlPropertyCacheCreatorBase17IncrementalResultC1ERKS0_(
    const QQmlPropertyCacheCreatorBase::IncrementalResult *other) {
  return new QQmlPropertyCacheCreatorBase::IncrementalResult(*other);
}

//  reads the data member QQmlError
//      QQmlPropertyCacheCreatorBase::IncrementalResult::error
extern "C" Q_DECL_EXPORT
QQmlError *ritual_get_28QQmlPropertyCacheCreatorBase17IncrementalResult5error(
    QQmlPropertyCacheCreatorBase::IncrementalResult *self) {
  return &self->error;
}

//  writes the data member QQmlError
//      QQmlPropertyCacheCreatorBase::IncrementalResult::error
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlPropertyCacheCreatorBase17IncrementalResult5error(
    QQmlPropertyCacheCreatorBase::IncrementalResult *self,
    const QQmlError *value) {
  self->error = *value;
}

//  reads the data member bool
//      QQmlPropertyCacheCreatorBase::IncrementalResult::canResume
extern "C" Q_DECL_EXPORT
bool ritual_get_28QQmlPropertyCacheCreatorBase17IncrementalResult9canResume(
    QQmlPropertyCacheCreatorBase::IncrementalResult *self) {
  return self->canResume;
}

//  writes the data member bool
//      QQmlPropertyCacheCreatorBase::IncrementalResult::canResume
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlPropertyCacheCreatorBase17IncrementalResult9canResume(
    QQmlPropertyCacheCreatorBase::IncrementalResult *self,
    bool value) {
  self->canResume = value;
}

//  reads the data member int
//      QQmlPropertyCacheCreatorBase::IncrementalResult::processedRoot
extern "C" Q_DECL_EXPORT
int ritual_get_28QQmlPropertyCacheCreatorBase17IncrementalResult13processedRoot(
    QQmlPropertyCacheCreatorBase::IncrementalResult *self) {
  return self->processedRoot;
}

//  writes the data member int
//      QQmlPropertyCacheCreatorBase::IncrementalResult::processedRoot
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlPropertyCacheCreatorBase17IncrementalResult13processedRoot(
    QQmlPropertyCacheCreatorBase::IncrementalResult *self,
    int value) {
  self->processedRoot = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPropertyCacheCreatorBase::IncrementalResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPropertyCacheCreatorBase_IncrementalResult() {
  return new QMetaType(QMetaType::fromType<QQmlPropertyCacheCreatorBase::IncrementalResult>());
}
