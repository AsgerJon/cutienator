//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qtgrpcnamespace.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qtgrpcnamespace.h>
#include <QtCore/qmetatype.h>

//  QtGrpc::MultiValue_t::MultiValue_t()
extern "C" Q_DECL_EXPORT
QtGrpc::MultiValue_t *ritual_ZN6QtGrpc12MultiValue_tC1Ev() {
  return new QtGrpc::MultiValue_t();
}

//  QtGrpc::MultiValue_t::MultiValue_t(const QtGrpc::MultiValue_t &other)
extern "C" Q_DECL_EXPORT
QtGrpc::MultiValue_t *ritual_ZN6QtGrpc12MultiValue_tC1ERKS0_(
    const QtGrpc::MultiValue_t *other) {
  return new QtGrpc::MultiValue_t(*other);
}

//  QtGrpc::MultiValue_t::~MultiValue_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QtGrpc12MultiValue_tD1Ev(QtGrpc::MultiValue_t *self) {
  delete self;
}

//  the QMetaType of QtGrpc::MultiValue_t, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtGrpc_MultiValue_t() {
  return new QMetaType(QMetaType::fromType<QtGrpc::MultiValue_t>());
}
