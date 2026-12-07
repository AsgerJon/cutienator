//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qcustom3ditem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qcustom3ditem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCustomItemDirtyBitField::QCustomItemDirtyBitField()
extern "C" Q_DECL_EXPORT
QCustomItemDirtyBitField *ritual_ZN24QCustomItemDirtyBitFieldC1Ev() {
  return new QCustomItemDirtyBitField();
}

//  QCustomItemDirtyBitField::~QCustomItemDirtyBitField()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QCustomItemDirtyBitFieldD1Ev(
    QCustomItemDirtyBitField *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  QCustomItemDirtyBitField::QCustomItemDirtyBitField(const
//      QCustomItemDirtyBitField &other)
extern "C" Q_DECL_EXPORT
QCustomItemDirtyBitField *ritual_ZN24QCustomItemDirtyBitFieldC1ERKS_(
    const QCustomItemDirtyBitField *other) {
  return new QCustomItemDirtyBitField(*other);
}

//  reads the data member bool QCustomItemDirtyBitField::textureDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24QCustomItemDirtyBitField12textureDirty(
    QCustomItemDirtyBitField *self) {
  return self->textureDirty;
}

//  writes the data member bool QCustomItemDirtyBitField::textureDirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QCustomItemDirtyBitField12textureDirty(
    QCustomItemDirtyBitField *self,
    bool value) {
  self->textureDirty = value;
}

//  reads the data member bool QCustomItemDirtyBitField::meshDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24QCustomItemDirtyBitField9meshDirty(
    QCustomItemDirtyBitField *self) {
  return self->meshDirty;
}

//  writes the data member bool QCustomItemDirtyBitField::meshDirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QCustomItemDirtyBitField9meshDirty(
    QCustomItemDirtyBitField *self,
    bool value) {
  self->meshDirty = value;
}

//  reads the data member bool QCustomItemDirtyBitField::positionDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24QCustomItemDirtyBitField13positionDirty(
    QCustomItemDirtyBitField *self) {
  return self->positionDirty;
}

//  writes the data member bool QCustomItemDirtyBitField::positionDirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QCustomItemDirtyBitField13positionDirty(
    QCustomItemDirtyBitField *self,
    bool value) {
  self->positionDirty = value;
}

//  reads the data member bool QCustomItemDirtyBitField::scalingDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24QCustomItemDirtyBitField12scalingDirty(
    QCustomItemDirtyBitField *self) {
  return self->scalingDirty;
}

//  writes the data member bool QCustomItemDirtyBitField::scalingDirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QCustomItemDirtyBitField12scalingDirty(
    QCustomItemDirtyBitField *self,
    bool value) {
  self->scalingDirty = value;
}

//  reads the data member bool QCustomItemDirtyBitField::rotationDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24QCustomItemDirtyBitField13rotationDirty(
    QCustomItemDirtyBitField *self) {
  return self->rotationDirty;
}

//  writes the data member bool QCustomItemDirtyBitField::rotationDirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QCustomItemDirtyBitField13rotationDirty(
    QCustomItemDirtyBitField *self,
    bool value) {
  self->rotationDirty = value;
}

//  reads the data member bool QCustomItemDirtyBitField::visibleDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24QCustomItemDirtyBitField12visibleDirty(
    QCustomItemDirtyBitField *self) {
  return self->visibleDirty;
}

//  writes the data member bool QCustomItemDirtyBitField::visibleDirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QCustomItemDirtyBitField12visibleDirty(
    QCustomItemDirtyBitField *self,
    bool value) {
  self->visibleDirty = value;
}

//  reads the data member bool QCustomItemDirtyBitField::shadowCastingDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24QCustomItemDirtyBitField18shadowCastingDirty(
    QCustomItemDirtyBitField *self) {
  return self->shadowCastingDirty;
}

//  writes the data member bool QCustomItemDirtyBitField::shadowCastingDirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QCustomItemDirtyBitField18shadowCastingDirty(
    QCustomItemDirtyBitField *self,
    bool value) {
  self->shadowCastingDirty = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  the QMetaType of QCustomItemDirtyBitField, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCustomItemDirtyBitField() {
  return new QMetaType(QMetaType::fromType<QCustomItemDirtyBitField>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
