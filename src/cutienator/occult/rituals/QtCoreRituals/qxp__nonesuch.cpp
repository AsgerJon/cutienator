//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qxptype_traits.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qarraydataops.h>
#include <QtCore/qmetatype.h>

//  the QMetaType of qxp::nonesuch, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qxp_nonesuch() {
  return new QMetaType(QMetaType::fromType<qxp::nonesuch>());
}
