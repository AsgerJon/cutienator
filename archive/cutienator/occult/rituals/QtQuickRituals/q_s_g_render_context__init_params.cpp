//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGRenderContext::InitParams::~InitParams()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext10InitParamsD1Ev(
    QSGRenderContext::InitParams *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGRenderContext::InitParams::InitParams()
extern "C" Q_DECL_EXPORT
QSGRenderContext::InitParams *ritual_ZN16QSGRenderContext10InitParamsC1Ev() {
  return new QSGRenderContext::InitParams();
}

//  QSGRenderContext::InitParams::InitParams(const
//      QSGRenderContext::InitParams &other)
extern "C" Q_DECL_EXPORT
QSGRenderContext::InitParams *ritual_ZN16QSGRenderContext10InitParamsC1ERKS0_(
    const QSGRenderContext::InitParams *other) {
  return new QSGRenderContext::InitParams(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGRenderContext::InitParams, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRenderContext_InitParams() {
  return new QMetaType(QMetaType::fromType<QSGRenderContext::InitParams>());
}
