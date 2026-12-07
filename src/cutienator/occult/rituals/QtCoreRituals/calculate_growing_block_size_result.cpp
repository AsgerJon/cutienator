//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtools_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtools_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  CalculateGrowingBlockSizeResult::~CalculateGrowingBlockSizeResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN31CalculateGrowingBlockSizeResultD1Ev(
    CalculateGrowingBlockSizeResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CalculateGrowingBlockSizeResult::CalculateGrowingBlockSizeResult()
extern "C" Q_DECL_EXPORT
CalculateGrowingBlockSizeResult *ritual_ZN31CalculateGrowingBlockSizeResultC1Ev() {
  return new CalculateGrowingBlockSizeResult();
}

//  CalculateGrowingBlockSizeResult::CalculateGrowingBlockSizeResult(const
//      CalculateGrowingBlockSizeResult &other)
extern "C" Q_DECL_EXPORT
CalculateGrowingBlockSizeResult *ritual_ZN31CalculateGrowingBlockSizeResultC1ERKS_(
    const CalculateGrowingBlockSizeResult *other) {
  return new CalculateGrowingBlockSizeResult(*other);
}

//  reads the data member qsizetype CalculateGrowingBlockSizeResult::size
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_31CalculateGrowingBlockSizeResult4size(
    CalculateGrowingBlockSizeResult *self) {
  return self->size;
}

//  writes the data member qsizetype CalculateGrowingBlockSizeResult::size
extern "C" Q_DECL_EXPORT
void ritual_set_31CalculateGrowingBlockSizeResult4size(
    CalculateGrowingBlockSizeResult *self,
    qsizetype value) {
  self->size = value;
}

//  reads the data member qsizetype
//      CalculateGrowingBlockSizeResult::elementCount
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_31CalculateGrowingBlockSizeResult12elementCount(
    CalculateGrowingBlockSizeResult *self) {
  return self->elementCount;
}

//  writes the data member qsizetype
//      CalculateGrowingBlockSizeResult::elementCount
extern "C" Q_DECL_EXPORT
void ritual_set_31CalculateGrowingBlockSizeResult12elementCount(
    CalculateGrowingBlockSizeResult *self,
    qsizetype value) {
  self->elementCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CalculateGrowingBlockSizeResult, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CalculateGrowingBlockSizeResult() {
  return new QMetaType(QMetaType::fromType<CalculateGrowingBlockSizeResult>());
}
