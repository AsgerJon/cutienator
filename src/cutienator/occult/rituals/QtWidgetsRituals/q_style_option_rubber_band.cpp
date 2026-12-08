//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(rubberband)
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qmetatype.h>

//  QStyleOptionRubberBand::QStyleOptionRubberBand()
extern "C" Q_DECL_EXPORT
QStyleOptionRubberBand *ritual_ZN22QStyleOptionRubberBandC1Ev() {
  return new QStyleOptionRubberBand();
}

//  QStyleOptionRubberBand::QStyleOptionRubberBand(const
//      QStyleOptionRubberBand &other)
extern "C" Q_DECL_EXPORT
QStyleOptionRubberBand *ritual_ZN22QStyleOptionRubberBandC1ERKS_(
    const QStyleOptionRubberBand *other) {
  return new QStyleOptionRubberBand(*other);
}

//  QStyleOptionRubberBand &QStyleOptionRubberBand::operator=(const
//      QStyleOptionRubberBand &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionRubberBand *ritual_ZN22QStyleOptionRubberBandaSERKS_(
    QStyleOptionRubberBand *self,
    const QStyleOptionRubberBand *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionRubberBand::QStyleOptionRubberBand(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionRubberBand *ritual_ZN22QStyleOptionRubberBandC1Ei(int version) {
  return new QStyleOptionRubberBand(version);
}

//  QStyleOptionRubberBand::~QStyleOptionRubberBand()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QStyleOptionRubberBandD1Ev(QStyleOptionRubberBand *self) {
  delete self;
}

//  reads the data member QRubberBand::Shape QStyleOptionRubberBand::shape
extern "C" Q_DECL_EXPORT
QRubberBand::Shape ritual_get_22QStyleOptionRubberBand5shape(
    QStyleOptionRubberBand *self) {
  return self->shape;
}

//  writes the data member QRubberBand::Shape QStyleOptionRubberBand::shape
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionRubberBand5shape(
    QStyleOptionRubberBand *self,
    QRubberBand::Shape value) {
  self->shape = value;
}

//  reads the data member bool QStyleOptionRubberBand::opaque
extern "C" Q_DECL_EXPORT
bool ritual_get_22QStyleOptionRubberBand6opaque(
    QStyleOptionRubberBand *self) {
  return self->opaque;
}

//  writes the data member bool QStyleOptionRubberBand::opaque
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionRubberBand6opaque(
    QStyleOptionRubberBand *self,
    bool value) {
  self->opaque = value;
}

//  the QMetaType of QStyleOptionRubberBand, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionRubberBand() {
  return new QMetaType(QMetaType::fromType<QStyleOptionRubberBand>());
}

#endif  // QT_CONFIG(rubberband)
