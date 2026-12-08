//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4executablecompilationunit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4executablecompilationunit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::ExecutableCompilationUnit::TranslationDataIndex::~TranslationDataInd
//      ex()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV425ExecutableCompilationUnit20TranslationDataIndexD1Ev(
    QV4::ExecutableCompilationUnit::TranslationDataIndex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::ExecutableCompilationUnit::TranslationDataIndex::TranslationDataInde
//      x()
extern "C" Q_DECL_EXPORT
QV4::ExecutableCompilationUnit::TranslationDataIndex *ritual_ZN3QV425ExecutableCompilationUnit20TranslationDataIndexC1Ev() {
  return new QV4::ExecutableCompilationUnit::TranslationDataIndex();
}

//  QV4::ExecutableCompilationUnit::TranslationDataIndex::TranslationDataInde
//      x(const QV4::ExecutableCompilationUnit::TranslationDataIndex &other)
extern "C" Q_DECL_EXPORT
QV4::ExecutableCompilationUnit::TranslationDataIndex *ritual_ZN3QV425ExecutableCompilationUnit20TranslationDataIndexC1ERKS1_(
    const QV4::ExecutableCompilationUnit::TranslationDataIndex *other) {
  return new QV4::ExecutableCompilationUnit::TranslationDataIndex(*other);
}

//  reads the data member uint
//      QV4::ExecutableCompilationUnit::TranslationDataIndex::index
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV425ExecutableCompilationUnit20TranslationDataIndex5index(
    QV4::ExecutableCompilationUnit::TranslationDataIndex *self) {
  return self->index;
}

//  writes the data member uint
//      QV4::ExecutableCompilationUnit::TranslationDataIndex::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV425ExecutableCompilationUnit20TranslationDataIndex5index(
    QV4::ExecutableCompilationUnit::TranslationDataIndex *self,
    uint value) {
  self->index = value;
}

//  reads the data member bool
//      QV4::ExecutableCompilationUnit::TranslationDataIndex::byId
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV425ExecutableCompilationUnit20TranslationDataIndex4byId(
    QV4::ExecutableCompilationUnit::TranslationDataIndex *self) {
  return self->byId;
}

//  writes the data member bool
//      QV4::ExecutableCompilationUnit::TranslationDataIndex::byId
extern "C" Q_DECL_EXPORT
void ritual_set_3QV425ExecutableCompilationUnit20TranslationDataIndex4byId(
    QV4::ExecutableCompilationUnit::TranslationDataIndex *self,
    bool value) {
  self->byId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::ExecutableCompilationUnit::TranslationDataIndex, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ExecutableCompilationUnit_TranslationDataIndex() {
  return new QMetaType(QMetaType::fromType<QV4::ExecutableCompilationUnit::TranslationDataIndex>());
}
