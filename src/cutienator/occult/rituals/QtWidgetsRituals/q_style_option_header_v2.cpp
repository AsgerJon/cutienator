//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qmetatype.h>

//  QStyleOptionHeaderV2::QStyleOptionHeaderV2()
extern "C" Q_DECL_EXPORT
QStyleOptionHeaderV2 *ritual_ZN20QStyleOptionHeaderV2C1Ev() {
  return new QStyleOptionHeaderV2();
}

//  QStyleOptionHeaderV2::QStyleOptionHeaderV2(const QStyleOptionHeaderV2
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionHeaderV2 *ritual_ZN20QStyleOptionHeaderV2C1ERKS_(
    const QStyleOptionHeaderV2 *other) {
  return new QStyleOptionHeaderV2(*other);
}

//  QStyleOptionHeaderV2 &QStyleOptionHeaderV2::operator=(const
//      QStyleOptionHeaderV2 &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionHeaderV2 *ritual_ZN20QStyleOptionHeaderV2aSERKS_(
    QStyleOptionHeaderV2 *self,
    const QStyleOptionHeaderV2 *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionHeaderV2::QStyleOptionHeaderV2(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionHeaderV2 *ritual_ZN20QStyleOptionHeaderV2C1Ei(int version) {
  return new QStyleOptionHeaderV2(version);
}

//  QStyleOptionHeaderV2::~QStyleOptionHeaderV2()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStyleOptionHeaderV2D1Ev(QStyleOptionHeaderV2 *self) {
  delete self;
}

//  reads the data member Qt::TextElideMode
//      QStyleOptionHeaderV2::textElideMode
extern "C" Q_DECL_EXPORT
Qt::TextElideMode ritual_get_20QStyleOptionHeaderV213textElideMode(
    QStyleOptionHeaderV2 *self) {
  return self->textElideMode;
}

//  writes the data member Qt::TextElideMode
//      QStyleOptionHeaderV2::textElideMode
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionHeaderV213textElideMode(
    QStyleOptionHeaderV2 *self,
    Qt::TextElideMode value) {
  self->textElideMode = value;
}

//  reads the data member bool QStyleOptionHeaderV2::isSectionDragTarget
extern "C" Q_DECL_EXPORT
bool ritual_get_20QStyleOptionHeaderV219isSectionDragTarget(
    QStyleOptionHeaderV2 *self) {
  return self->isSectionDragTarget;
}

//  writes the data member bool QStyleOptionHeaderV2::isSectionDragTarget
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionHeaderV219isSectionDragTarget(
    QStyleOptionHeaderV2 *self,
    bool value) {
  self->isSectionDragTarget = value;
}

//  reads the data member int QStyleOptionHeaderV2::unused
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionHeaderV26unused(QStyleOptionHeaderV2 *self) {
  return self->unused;
}

//  writes the data member int QStyleOptionHeaderV2::unused
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionHeaderV26unused(
    QStyleOptionHeaderV2 *self,
    int value) {
  self->unused = value;
}

//  the QMetaType of QStyleOptionHeaderV2, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionHeaderV2() {
  return new QMetaType(QMetaType::fromType<QStyleOptionHeaderV2>());
}
