//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qxptype_traits.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qarraydataops.h>

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qxp::nonesuch, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qxp_nonesuch() {
  return new QMetaType(QMetaType::fromType<qxp::nonesuch>());
}
