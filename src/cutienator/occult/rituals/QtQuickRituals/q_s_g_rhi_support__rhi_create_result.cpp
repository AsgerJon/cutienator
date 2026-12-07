//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhisupport_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhisupport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGRhiSupport::RhiCreateResult::~RhiCreateResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport15RhiCreateResultD1Ev(
    QSGRhiSupport::RhiCreateResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGRhiSupport::RhiCreateResult::RhiCreateResult()
extern "C" Q_DECL_EXPORT
QSGRhiSupport::RhiCreateResult *ritual_ZN13QSGRhiSupport15RhiCreateResultC1Ev() {
  return new QSGRhiSupport::RhiCreateResult();
}

//  QSGRhiSupport::RhiCreateResult::RhiCreateResult(const
//      QSGRhiSupport::RhiCreateResult &other)
extern "C" Q_DECL_EXPORT
QSGRhiSupport::RhiCreateResult *ritual_ZN13QSGRhiSupport15RhiCreateResultC1ERKS0_(
    const QSGRhiSupport::RhiCreateResult *other) {
  return new QSGRhiSupport::RhiCreateResult(*other);
}

//  reads the data member QRhi * QSGRhiSupport::RhiCreateResult::rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_13QSGRhiSupport15RhiCreateResult3rhi(
    QSGRhiSupport::RhiCreateResult *self) {
  return self->rhi;
}

//  writes the data member QRhi * QSGRhiSupport::RhiCreateResult::rhi
extern "C" Q_DECL_EXPORT
void ritual_set_13QSGRhiSupport15RhiCreateResult3rhi(
    QSGRhiSupport::RhiCreateResult *self,
    QRhi *value) {
  self->rhi = value;
}

//  reads the data member bool QSGRhiSupport::RhiCreateResult::own
extern "C" Q_DECL_EXPORT
bool ritual_get_13QSGRhiSupport15RhiCreateResult3own(
    QSGRhiSupport::RhiCreateResult *self) {
  return self->own;
}

//  writes the data member bool QSGRhiSupport::RhiCreateResult::own
extern "C" Q_DECL_EXPORT
void ritual_set_13QSGRhiSupport15RhiCreateResult3own(
    QSGRhiSupport::RhiCreateResult *self,
    bool value) {
  self->own = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGRhiSupport::RhiCreateResult, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRhiSupport_RhiCreateResult() {
  return new QMetaType(QMetaType::fromType<QSGRhiSupport::RhiCreateResult>());
}
