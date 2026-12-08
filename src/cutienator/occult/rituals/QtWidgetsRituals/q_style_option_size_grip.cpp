//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qmetatype.h>

//  QStyleOptionSizeGrip::QStyleOptionSizeGrip()
extern "C" Q_DECL_EXPORT
QStyleOptionSizeGrip *ritual_ZN20QStyleOptionSizeGripC1Ev() {
  return new QStyleOptionSizeGrip();
}

//  QStyleOptionSizeGrip::QStyleOptionSizeGrip(const QStyleOptionSizeGrip
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionSizeGrip *ritual_ZN20QStyleOptionSizeGripC1ERKS_(
    const QStyleOptionSizeGrip *other) {
  return new QStyleOptionSizeGrip(*other);
}

//  QStyleOptionSizeGrip &QStyleOptionSizeGrip::operator=(const
//      QStyleOptionSizeGrip &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionSizeGrip *ritual_ZN20QStyleOptionSizeGripaSERKS_(
    QStyleOptionSizeGrip *self,
    const QStyleOptionSizeGrip *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionSizeGrip::QStyleOptionSizeGrip(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionSizeGrip *ritual_ZN20QStyleOptionSizeGripC1Ei(int version) {
  return new QStyleOptionSizeGrip(version);
}

//  QStyleOptionSizeGrip::~QStyleOptionSizeGrip()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStyleOptionSizeGripD1Ev(QStyleOptionSizeGrip *self) {
  delete self;
}

//  reads the data member Qt::Corner QStyleOptionSizeGrip::corner
extern "C" Q_DECL_EXPORT
Qt::Corner ritual_get_20QStyleOptionSizeGrip6corner(
    QStyleOptionSizeGrip *self) {
  return self->corner;
}

//  writes the data member Qt::Corner QStyleOptionSizeGrip::corner
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionSizeGrip6corner(
    QStyleOptionSizeGrip *self,
    Qt::Corner value) {
  self->corner = value;
}

//  the QMetaType of QStyleOptionSizeGrip, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionSizeGrip() {
  return new QMetaType(QMetaType::fromType<QStyleOptionSizeGrip>());
}
