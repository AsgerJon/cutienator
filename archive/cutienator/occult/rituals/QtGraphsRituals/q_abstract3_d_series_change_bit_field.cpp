//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qabstract3dseries_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qabstract3dseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstract3DSeriesChangeBitField::QAbstract3DSeriesChangeBitField()
extern "C" Q_DECL_EXPORT
QAbstract3DSeriesChangeBitField *ritual_ZN31QAbstract3DSeriesChangeBitFieldC1Ev() {
  return new QAbstract3DSeriesChangeBitField();
}

//  QAbstract3DSeriesChangeBitField::~QAbstract3DSeriesChangeBitField()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QAbstract3DSeriesChangeBitFieldD1Ev(
    QAbstract3DSeriesChangeBitField *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  QAbstract3DSeriesChangeBitField::QAbstract3DSeriesChangeBitField(const
//      QAbstract3DSeriesChangeBitField &other)
extern "C" Q_DECL_EXPORT
QAbstract3DSeriesChangeBitField *ritual_ZN31QAbstract3DSeriesChangeBitFieldC1ERKS_(
    const QAbstract3DSeriesChangeBitField *other) {
  return new QAbstract3DSeriesChangeBitField(*other);
}

//  reads the data member bool QAbstract3DSeriesChangeBitField::meshChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField11meshChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->meshChanged;
}

//  writes the data member bool QAbstract3DSeriesChangeBitField::meshChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField11meshChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->meshChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::meshSmoothChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField17meshSmoothChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->meshSmoothChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::meshSmoothChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField17meshSmoothChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->meshSmoothChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::meshRotationChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField19meshRotationChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->meshRotationChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::meshRotationChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField19meshRotationChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->meshRotationChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::userDefinedMeshChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField22userDefinedMeshChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->userDefinedMeshChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::userDefinedMeshChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField22userDefinedMeshChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->userDefinedMeshChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::colorStyleChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField17colorStyleChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->colorStyleChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::colorStyleChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField17colorStyleChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->colorStyleChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::baseColorChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField16baseColorChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->baseColorChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::baseColorChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField16baseColorChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->baseColorChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::baseGradientChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField19baseGradientChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->baseGradientChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::baseGradientChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField19baseGradientChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->baseGradientChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::singleHighlightColorChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField27singleHighlightColorChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->singleHighlightColorChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::singleHighlightColorChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField27singleHighlightColorChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->singleHighlightColorChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::singleHighlightGradientChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField30singleHighlightGradientChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->singleHighlightGradientChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::singleHighlightGradientChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField30singleHighlightGradientChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->singleHighlightGradientChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::multiHighlightColorChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField26multiHighlightColorChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->multiHighlightColorChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::multiHighlightColorChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField26multiHighlightColorChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->multiHighlightColorChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::multiHighlightGradientChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField29multiHighlightGradientChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->multiHighlightGradientChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::multiHighlightGradientChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField29multiHighlightGradientChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->multiHighlightGradientChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::lightingModeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField19lightingModeChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->lightingModeChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::lightingModeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField19lightingModeChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->lightingModeChanged = value;
}

//  reads the data member bool QAbstract3DSeriesChangeBitField::nameChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField11nameChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->nameChanged;
}

//  writes the data member bool QAbstract3DSeriesChangeBitField::nameChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField11nameChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->nameChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::itemLabelChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField16itemLabelChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->itemLabelChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::itemLabelChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField16itemLabelChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->itemLabelChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::itemLabelVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField26itemLabelVisibilityChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->itemLabelVisibilityChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::itemLabelVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField26itemLabelVisibilityChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->itemLabelVisibilityChanged = value;
}

//  reads the data member bool
//      QAbstract3DSeriesChangeBitField::visibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstract3DSeriesChangeBitField17visibilityChanged(
    QAbstract3DSeriesChangeBitField *self) {
  return self->visibilityChanged;
}

//  writes the data member bool
//      QAbstract3DSeriesChangeBitField::visibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstract3DSeriesChangeBitField17visibilityChanged(
    QAbstract3DSeriesChangeBitField *self,
    bool value) {
  self->visibilityChanged = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  the QMetaType of QAbstract3DSeriesChangeBitField, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstract3DSeriesChangeBitField() {
  return new QMetaType(QMetaType::fromType<QAbstract3DSeriesChangeBitField>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
