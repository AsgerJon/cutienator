//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qnamespace.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qnamespace.h>
#include <QtCore/qmetatype.h>

//  Qt::Disambiguated_t::Disambiguated_t()
extern "C" Q_DECL_EXPORT
Qt::Disambiguated_t *ritual_ZN2Qt15Disambiguated_tC1Ev() {
  return new Qt::Disambiguated_t();
}

//  Qt::Disambiguated_t::Disambiguated_t(const Qt::Disambiguated_t &other)
extern "C" Q_DECL_EXPORT
Qt::Disambiguated_t *ritual_ZN2Qt15Disambiguated_tC1ERKS0_(
    const Qt::Disambiguated_t *other) {
  return new Qt::Disambiguated_t(*other);
}

//  Qt::Disambiguated_t::~Disambiguated_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN2Qt15Disambiguated_tD1Ev(Qt::Disambiguated_t *self) {
  delete self;
}

//  the QMetaType of Qt::Disambiguated_t, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt_Disambiguated_t() {
  return new QMetaType(QMetaType::fromType<Qt::Disambiguated_t>());
}
