//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercamera_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercamera_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGCameraGlobalCalculationResult::~QSSGCameraGlobalCalculationResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QSSGCameraGlobalCalculationResultD1Ev(
    QSSGCameraGlobalCalculationResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGCameraGlobalCalculationResult::QSSGCameraGlobalCalculationResult()
extern "C" Q_DECL_EXPORT
QSSGCameraGlobalCalculationResult *ritual_ZN33QSSGCameraGlobalCalculationResultC1Ev() {
  return new QSSGCameraGlobalCalculationResult();
}

//  QSSGCameraGlobalCalculationResult::QSSGCameraGlobalCalculationResult(cons
//      t QSSGCameraGlobalCalculationResult &other)
extern "C" Q_DECL_EXPORT
QSSGCameraGlobalCalculationResult *ritual_ZN33QSSGCameraGlobalCalculationResultC1ERKS_(
    const QSSGCameraGlobalCalculationResult *other) {
  return new QSSGCameraGlobalCalculationResult(*other);
}

//  reads the data member bool QSSGCameraGlobalCalculationResult::m_wasDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_33QSSGCameraGlobalCalculationResult10m_wasDirty(
    QSSGCameraGlobalCalculationResult *self) {
  return self->m_wasDirty;
}

//  writes the data member bool QSSGCameraGlobalCalculationResult::m_wasDirty
extern "C" Q_DECL_EXPORT
void ritual_set_33QSSGCameraGlobalCalculationResult10m_wasDirty(
    QSSGCameraGlobalCalculationResult *self,
    bool value) {
  self->m_wasDirty = value;
}

//  reads the data member bool
//      QSSGCameraGlobalCalculationResult::m_computeFrustumSucceeded
extern "C" Q_DECL_EXPORT
bool ritual_get_33QSSGCameraGlobalCalculationResult25m_computeFrustumSucceeded(
    QSSGCameraGlobalCalculationResult *self) {
  return self->m_computeFrustumSucceeded;
}

//  writes the data member bool
//      QSSGCameraGlobalCalculationResult::m_computeFrustumSucceeded
extern "C" Q_DECL_EXPORT
void ritual_set_33QSSGCameraGlobalCalculationResult25m_computeFrustumSucceeded(
    QSSGCameraGlobalCalculationResult *self,
    bool value) {
  self->m_computeFrustumSucceeded = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGCameraGlobalCalculationResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGCameraGlobalCalculationResult() {
  return new QMetaType(QMetaType::fromType<QSSGCameraGlobalCalculationResult>());
}
