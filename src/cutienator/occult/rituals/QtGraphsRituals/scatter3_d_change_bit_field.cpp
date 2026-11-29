//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsscatter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/qquickgraphsscatter_p.h>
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

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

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

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
