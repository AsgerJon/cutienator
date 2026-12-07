//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qgridlayoutengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGridLayoutMultiCellData::QGridLayoutMultiCellData()
extern "C" Q_DECL_EXPORT
QGridLayoutMultiCellData *ritual_ZN24QGridLayoutMultiCellDataC1Ev() {
  return new QGridLayoutMultiCellData();
}

//  QGridLayoutMultiCellData::~QGridLayoutMultiCellData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGridLayoutMultiCellDataD1Ev(
    QGridLayoutMultiCellData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGridLayoutMultiCellData::QGridLayoutMultiCellData(const
//      QGridLayoutMultiCellData &other)
extern "C" Q_DECL_EXPORT
QGridLayoutMultiCellData *ritual_ZN24QGridLayoutMultiCellDataC1ERKS_(
    const QGridLayoutMultiCellData *other) {
  return new QGridLayoutMultiCellData(*other);
}

//  reads the data member QGridLayoutBox QGridLayoutMultiCellData::q_box
extern "C" Q_DECL_EXPORT
QGridLayoutBox *ritual_get_24QGridLayoutMultiCellData5q_box(
    QGridLayoutMultiCellData *self) {
  return &self->q_box;
}

//  writes the data member QGridLayoutBox QGridLayoutMultiCellData::q_box
extern "C" Q_DECL_EXPORT
void ritual_set_24QGridLayoutMultiCellData5q_box(
    QGridLayoutMultiCellData *self,
    const QGridLayoutBox *value) {
  self->q_box = *value;
}

//  reads the data member int QGridLayoutMultiCellData::q_stretch
extern "C" Q_DECL_EXPORT
int ritual_get_24QGridLayoutMultiCellData9q_stretch(
    QGridLayoutMultiCellData *self) {
  return self->q_stretch;
}

//  writes the data member int QGridLayoutMultiCellData::q_stretch
extern "C" Q_DECL_EXPORT
void ritual_set_24QGridLayoutMultiCellData9q_stretch(
    QGridLayoutMultiCellData *self,
    int value) {
  self->q_stretch = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGridLayoutMultiCellData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGridLayoutMultiCellData() {
  return new QMetaType(QMetaType::fromType<QGridLayoutMultiCellData>());
}
