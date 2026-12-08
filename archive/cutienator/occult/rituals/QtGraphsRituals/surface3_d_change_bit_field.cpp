//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphssurface_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphssurface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Surface3DChangeBitField::Surface3DChangeBitField()
extern "C" Q_DECL_EXPORT
Surface3DChangeBitField *ritual_ZN23Surface3DChangeBitFieldC1Ev() {
  return new Surface3DChangeBitField();
}

//  Surface3DChangeBitField::~Surface3DChangeBitField()
extern "C" Q_DECL_EXPORT
void ritual_ZN23Surface3DChangeBitFieldD1Ev(Surface3DChangeBitField *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Surface3DChangeBitField::Surface3DChangeBitField(const
//      Surface3DChangeBitField &other)
extern "C" Q_DECL_EXPORT
Surface3DChangeBitField *ritual_ZN23Surface3DChangeBitFieldC1ERKS_(
    const Surface3DChangeBitField *other) {
  return new Surface3DChangeBitField(*other);
}

//  reads the data member bool Surface3DChangeBitField::selectedPointChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23Surface3DChangeBitField20selectedPointChanged(
    Surface3DChangeBitField *self) {
  return self->selectedPointChanged;
}

//  writes the data member bool Surface3DChangeBitField::selectedPointChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23Surface3DChangeBitField20selectedPointChanged(
    Surface3DChangeBitField *self,
    bool value) {
  self->selectedPointChanged = value;
}

//  reads the data member bool Surface3DChangeBitField::rowsChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23Surface3DChangeBitField11rowsChanged(
    Surface3DChangeBitField *self) {
  return self->rowsChanged;
}

//  writes the data member bool Surface3DChangeBitField::rowsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23Surface3DChangeBitField11rowsChanged(
    Surface3DChangeBitField *self,
    bool value) {
  self->rowsChanged = value;
}

//  reads the data member bool Surface3DChangeBitField::itemChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23Surface3DChangeBitField11itemChanged(
    Surface3DChangeBitField *self) {
  return self->itemChanged;
}

//  writes the data member bool Surface3DChangeBitField::itemChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23Surface3DChangeBitField11itemChanged(
    Surface3DChangeBitField *self,
    bool value) {
  self->itemChanged = value;
}

//  reads the data member bool
//      Surface3DChangeBitField::flipHorizontalGridChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23Surface3DChangeBitField25flipHorizontalGridChanged(
    Surface3DChangeBitField *self) {
  return self->flipHorizontalGridChanged;
}

//  writes the data member bool
//      Surface3DChangeBitField::flipHorizontalGridChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23Surface3DChangeBitField25flipHorizontalGridChanged(
    Surface3DChangeBitField *self,
    bool value) {
  self->flipHorizontalGridChanged = value;
}

//  reads the data member bool Surface3DChangeBitField::surfaceTextureChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23Surface3DChangeBitField21surfaceTextureChanged(
    Surface3DChangeBitField *self) {
  return self->surfaceTextureChanged;
}

//  writes the data member bool
//      Surface3DChangeBitField::surfaceTextureChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23Surface3DChangeBitField21surfaceTextureChanged(
    Surface3DChangeBitField *self,
    bool value) {
  self->surfaceTextureChanged = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  the QMetaType of Surface3DChangeBitField, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Surface3DChangeBitField() {
  return new QMetaType(QMetaType::fromType<Surface3DChangeBitField>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
