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

//  QAbstract3DSeriesThemeOverrideBitField::QAbstract3DSeriesThemeOverrideBit
//      Field()
extern "C" Q_DECL_EXPORT
QAbstract3DSeriesThemeOverrideBitField *ritual_ZN38QAbstract3DSeriesThemeOverrideBitFieldC1Ev() {
  return new QAbstract3DSeriesThemeOverrideBitField();
}

//  QAbstract3DSeriesThemeOverrideBitField::~QAbstract3DSeriesThemeOverrideBi
//      tField()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QAbstract3DSeriesThemeOverrideBitFieldD1Ev(
    QAbstract3DSeriesThemeOverrideBitField *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  QAbstract3DSeriesThemeOverrideBitField::QAbstract3DSeriesThemeOverrideBit
//      Field(const QAbstract3DSeriesThemeOverrideBitField &other)
extern "C" Q_DECL_EXPORT
QAbstract3DSeriesThemeOverrideBitField *ritual_ZN38QAbstract3DSeriesThemeOverrideBitFieldC1ERKS_(
    const QAbstract3DSeriesThemeOverrideBitField *other) {
  return new QAbstract3DSeriesThemeOverrideBitField(*other);
}

//  reads the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::colorStyleOverride
extern "C" Q_DECL_EXPORT
bool ritual_get_38QAbstract3DSeriesThemeOverrideBitField18colorStyleOverride(
    QAbstract3DSeriesThemeOverrideBitField *self) {
  return self->colorStyleOverride;
}

//  writes the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::colorStyleOverride
extern "C" Q_DECL_EXPORT
void ritual_set_38QAbstract3DSeriesThemeOverrideBitField18colorStyleOverride(
    QAbstract3DSeriesThemeOverrideBitField *self,
    bool value) {
  self->colorStyleOverride = value;
}

//  reads the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::baseColorOverride
extern "C" Q_DECL_EXPORT
bool ritual_get_38QAbstract3DSeriesThemeOverrideBitField17baseColorOverride(
    QAbstract3DSeriesThemeOverrideBitField *self) {
  return self->baseColorOverride;
}

//  writes the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::baseColorOverride
extern "C" Q_DECL_EXPORT
void ritual_set_38QAbstract3DSeriesThemeOverrideBitField17baseColorOverride(
    QAbstract3DSeriesThemeOverrideBitField *self,
    bool value) {
  self->baseColorOverride = value;
}

//  reads the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::baseGradientOverride
extern "C" Q_DECL_EXPORT
bool ritual_get_38QAbstract3DSeriesThemeOverrideBitField20baseGradientOverride(
    QAbstract3DSeriesThemeOverrideBitField *self) {
  return self->baseGradientOverride;
}

//  writes the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::baseGradientOverride
extern "C" Q_DECL_EXPORT
void ritual_set_38QAbstract3DSeriesThemeOverrideBitField20baseGradientOverride(
    QAbstract3DSeriesThemeOverrideBitField *self,
    bool value) {
  self->baseGradientOverride = value;
}

//  reads the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::singleHighlightColorOverride
extern "C" Q_DECL_EXPORT
bool ritual_get_38QAbstract3DSeriesThemeOverrideBitField28singleHighlightColorOverride(
    QAbstract3DSeriesThemeOverrideBitField *self) {
  return self->singleHighlightColorOverride;
}

//  writes the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::singleHighlightColorOverride
extern "C" Q_DECL_EXPORT
void ritual_set_38QAbstract3DSeriesThemeOverrideBitField28singleHighlightColorOverride(
    QAbstract3DSeriesThemeOverrideBitField *self,
    bool value) {
  self->singleHighlightColorOverride = value;
}

//  reads the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::singleHighlightGradientOverri
//      de
extern "C" Q_DECL_EXPORT
bool ritual_get_38QAbstract3DSeriesThemeOverrideBitField31singleHighlightGradientOverride(
    QAbstract3DSeriesThemeOverrideBitField *self) {
  return self->singleHighlightGradientOverride;
}

//  writes the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::singleHighlightGradientOverri
//      de
extern "C" Q_DECL_EXPORT
void ritual_set_38QAbstract3DSeriesThemeOverrideBitField31singleHighlightGradientOverride(
    QAbstract3DSeriesThemeOverrideBitField *self,
    bool value) {
  self->singleHighlightGradientOverride = value;
}

//  reads the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::multiHighlightColorOverride
extern "C" Q_DECL_EXPORT
bool ritual_get_38QAbstract3DSeriesThemeOverrideBitField27multiHighlightColorOverride(
    QAbstract3DSeriesThemeOverrideBitField *self) {
  return self->multiHighlightColorOverride;
}

//  writes the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::multiHighlightColorOverride
extern "C" Q_DECL_EXPORT
void ritual_set_38QAbstract3DSeriesThemeOverrideBitField27multiHighlightColorOverride(
    QAbstract3DSeriesThemeOverrideBitField *self,
    bool value) {
  self->multiHighlightColorOverride = value;
}

//  reads the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::multiHighlightGradientOverrid
//      e
extern "C" Q_DECL_EXPORT
bool ritual_get_38QAbstract3DSeriesThemeOverrideBitField30multiHighlightGradientOverride(
    QAbstract3DSeriesThemeOverrideBitField *self) {
  return self->multiHighlightGradientOverride;
}

//  writes the data member bool
//      QAbstract3DSeriesThemeOverrideBitField::multiHighlightGradientOverrid
//      e
extern "C" Q_DECL_EXPORT
void ritual_set_38QAbstract3DSeriesThemeOverrideBitField30multiHighlightGradientOverride(
    QAbstract3DSeriesThemeOverrideBitField *self,
    bool value) {
  self->multiHighlightGradientOverride = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  the QMetaType of QAbstract3DSeriesThemeOverrideBitField, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstract3DSeriesThemeOverrideBitField() {
  return new QMetaType(QMetaType::fromType<QAbstract3DSeriesThemeOverrideBitField>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
