//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/scatter3dcontroller_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/scatter3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Scatter3DChangeBitField::Scatter3DChangeBitField()
extern "C" Q_DECL_EXPORT
Scatter3DChangeBitField *ritual_ZN23Scatter3DChangeBitFieldC1Ev() {
  return new Scatter3DChangeBitField();
}

//  Scatter3DChangeBitField::~Scatter3DChangeBitField()
extern "C" Q_DECL_EXPORT
void ritual_ZN23Scatter3DChangeBitFieldD1Ev(Scatter3DChangeBitField *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Scatter3DChangeBitField::Scatter3DChangeBitField(const
//      Scatter3DChangeBitField &other)
extern "C" Q_DECL_EXPORT
Scatter3DChangeBitField *ritual_ZN23Scatter3DChangeBitFieldC1ERKS_(
    const Scatter3DChangeBitField *other) {
  return new Scatter3DChangeBitField(*other);
}

//  reads the data member bool Scatter3DChangeBitField::selectedItemChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23Scatter3DChangeBitField19selectedItemChanged(
    Scatter3DChangeBitField *self) {
  return self->selectedItemChanged;
}

//  writes the data member bool Scatter3DChangeBitField::selectedItemChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23Scatter3DChangeBitField19selectedItemChanged(
    Scatter3DChangeBitField *self,
    bool value) {
  self->selectedItemChanged = value;
}

//  reads the data member bool Scatter3DChangeBitField::itemChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23Scatter3DChangeBitField11itemChanged(
    Scatter3DChangeBitField *self) {
  return self->itemChanged;
}

//  writes the data member bool Scatter3DChangeBitField::itemChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23Scatter3DChangeBitField11itemChanged(
    Scatter3DChangeBitField *self,
    bool value) {
  self->itemChanged = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Scatter3DChangeBitField, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Scatter3DChangeBitField() {
  return new QMetaType(QMetaType::fromType<Scatter3DChangeBitField>());
}
