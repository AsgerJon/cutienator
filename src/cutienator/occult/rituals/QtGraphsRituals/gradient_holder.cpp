//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/gradientholder_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/gradientholder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  GradientHolder::~GradientHolder()
extern "C" Q_DECL_EXPORT
void ritual_ZN14GradientHolderD1Ev(GradientHolder *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  GradientHolder::GradientHolder()
extern "C" Q_DECL_EXPORT
GradientHolder *ritual_ZN14GradientHolderC1Ev() {
  return new GradientHolder();
}

//  GradientHolder::GradientHolder(const GradientHolder &other)
extern "C" Q_DECL_EXPORT
GradientHolder *ritual_ZN14GradientHolderC1ERKS_(
    const GradientHolder *other) {
  return new GradientHolder(*other);
}

//  reads the data member QQuickGradient * GradientHolder::m_baseGradient
extern "C" Q_DECL_EXPORT
QQuickGradient *ritual_get_14GradientHolder14m_baseGradient(
    GradientHolder *self) {
  return self->m_baseGradient;
}

//  writes the data member QQuickGradient * GradientHolder::m_baseGradient
extern "C" Q_DECL_EXPORT
void ritual_set_14GradientHolder14m_baseGradient(
    GradientHolder *self,
    QQuickGradient *value) {
  self->m_baseGradient = value;
}

//  reads the data member QQuickGradient *
//      GradientHolder::m_singleHighlightGradient
extern "C" Q_DECL_EXPORT
QQuickGradient *ritual_get_14GradientHolder25m_singleHighlightGradient(
    GradientHolder *self) {
  return self->m_singleHighlightGradient;
}

//  writes the data member QQuickGradient *
//      GradientHolder::m_singleHighlightGradient
extern "C" Q_DECL_EXPORT
void ritual_set_14GradientHolder25m_singleHighlightGradient(
    GradientHolder *self,
    QQuickGradient *value) {
  self->m_singleHighlightGradient = value;
}

//  reads the data member QQuickGradient *
//      GradientHolder::m_multiHighlightGradient
extern "C" Q_DECL_EXPORT
QQuickGradient *ritual_get_14GradientHolder24m_multiHighlightGradient(
    GradientHolder *self) {
  return self->m_multiHighlightGradient;
}

//  writes the data member QQuickGradient *
//      GradientHolder::m_multiHighlightGradient
extern "C" Q_DECL_EXPORT
void ritual_set_14GradientHolder24m_multiHighlightGradient(
    GradientHolder *self,
    QQuickGradient *value) {
  self->m_multiHighlightGradient = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
