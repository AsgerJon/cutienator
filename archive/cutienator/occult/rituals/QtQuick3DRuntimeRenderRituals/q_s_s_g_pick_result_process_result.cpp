//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpickresult_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderpickresult_p.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrenderpickresult.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGPickResultProcessResult::QSSGPickResultProcessResult(const
//      QSSGRenderPickResult &inSrc)
extern "C" Q_DECL_EXPORT
QSSGPickResultProcessResult *ritual_ZN27QSSGPickResultProcessResultC1ERK20QSSGRenderPickResult(
    const QSSGRenderPickResult *inSrc) {
  return new QSSGPickResultProcessResult(*inSrc);
}

//  QSSGPickResultProcessResult::QSSGPickResultProcessResult(const
//      QSSGRenderPickResult &inSrc, bool consumed)
extern "C" Q_DECL_EXPORT
QSSGPickResultProcessResult *ritual_ZN27QSSGPickResultProcessResultC1ERK20QSSGRenderPickResultb(
    const QSSGRenderPickResult *inSrc,
    bool consumed) {
  return new QSSGPickResultProcessResult(*inSrc, consumed);
}

//  QSSGPickResultProcessResult::QSSGPickResultProcessResult()
extern "C" Q_DECL_EXPORT
QSSGPickResultProcessResult *ritual_ZN27QSSGPickResultProcessResultC1Ev() {
  return new QSSGPickResultProcessResult();
}

//  QSSGPickResultProcessResult::~QSSGPickResultProcessResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSSGPickResultProcessResultD1Ev(
    QSSGPickResultProcessResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGPickResultProcessResult::QSSGPickResultProcessResult(const
//      QSSGPickResultProcessResult &other)
extern "C" Q_DECL_EXPORT
QSSGPickResultProcessResult *ritual_ZN27QSSGPickResultProcessResultC1ERKS_(
    const QSSGPickResultProcessResult *other) {
  return new QSSGPickResultProcessResult(*other);
}

//  reads the data member bool QSSGPickResultProcessResult::m_wasPickConsumed
extern "C" Q_DECL_EXPORT
bool ritual_get_27QSSGPickResultProcessResult17m_wasPickConsumed(
    QSSGPickResultProcessResult *self) {
  return self->m_wasPickConsumed;
}

//  writes the data member bool
//      QSSGPickResultProcessResult::m_wasPickConsumed
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGPickResultProcessResult17m_wasPickConsumed(
    QSSGPickResultProcessResult *self,
    bool value) {
  self->m_wasPickConsumed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGPickResultProcessResult, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGPickResultProcessResult() {
  return new QMetaType(QMetaType::fromType<QSSGPickResultProcessResult>());
}
