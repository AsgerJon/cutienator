//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Abstract3DChangeBitField::Abstract3DChangeBitField()
extern "C" Q_DECL_EXPORT
Abstract3DChangeBitField *ritual_ZN24Abstract3DChangeBitFieldC1Ev() {
  return new Abstract3DChangeBitField();
}

//  Abstract3DChangeBitField::~Abstract3DChangeBitField()
extern "C" Q_DECL_EXPORT
void ritual_ZN24Abstract3DChangeBitFieldD1Ev(
    Abstract3DChangeBitField *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Abstract3DChangeBitField::Abstract3DChangeBitField(const
//      Abstract3DChangeBitField &other)
extern "C" Q_DECL_EXPORT
Abstract3DChangeBitField *ritual_ZN24Abstract3DChangeBitFieldC1ERKS_(
    const Abstract3DChangeBitField *other) {
  return new Abstract3DChangeBitField(*other);
}

//  reads the data member bool Abstract3DChangeBitField::themeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField12themeChanged(
    Abstract3DChangeBitField *self) {
  return self->themeChanged;
}

//  writes the data member bool Abstract3DChangeBitField::themeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField12themeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::shadowQualityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField20shadowQualityChanged(
    Abstract3DChangeBitField *self) {
  return self->shadowQualityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::shadowQualityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField20shadowQualityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->shadowQualityChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::selectionModeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField20selectionModeChanged(
    Abstract3DChangeBitField *self) {
  return self->selectionModeChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::selectionModeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField20selectionModeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->selectionModeChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::optimizationHintChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField23optimizationHintChanged(
    Abstract3DChangeBitField *self) {
  return self->optimizationHintChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::optimizationHintChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField23optimizationHintChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->optimizationHintChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisXTypeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField16axisXTypeChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXTypeChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisXTypeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField16axisXTypeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXTypeChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisYTypeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField16axisYTypeChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYTypeChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisYTypeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField16axisYTypeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYTypeChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisZTypeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField16axisZTypeChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZTypeChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisZTypeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField16axisZTypeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZTypeChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisXTitleChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17axisXTitleChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXTitleChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisXTitleChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17axisXTitleChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXTitleChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisYTitleChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17axisYTitleChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYTitleChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisYTitleChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17axisYTitleChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYTitleChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisZTitleChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17axisZTitleChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZTitleChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisZTitleChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17axisZTitleChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZTitleChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisXLabelsChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField18axisXLabelsChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXLabelsChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisXLabelsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField18axisXLabelsChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXLabelsChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisYLabelsChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField18axisYLabelsChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYLabelsChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisYLabelsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField18axisYLabelsChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYLabelsChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisZLabelsChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField18axisZLabelsChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZLabelsChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisZLabelsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField18axisZLabelsChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZLabelsChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisXRangeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17axisXRangeChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXRangeChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisXRangeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17axisXRangeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXRangeChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisYRangeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17axisYRangeChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYRangeChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisYRangeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17axisYRangeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYRangeChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisZRangeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17axisZRangeChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZRangeChanged;
}

//  writes the data member bool Abstract3DChangeBitField::axisZRangeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17axisZRangeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZRangeChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXSegmentCountChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField24axisXSegmentCountChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXSegmentCountChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXSegmentCountChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField24axisXSegmentCountChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXSegmentCountChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYSegmentCountChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField24axisYSegmentCountChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYSegmentCountChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYSegmentCountChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField24axisYSegmentCountChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYSegmentCountChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZSegmentCountChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField24axisZSegmentCountChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZSegmentCountChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZSegmentCountChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField24axisZSegmentCountChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZSegmentCountChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXSubSegmentCountChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27axisXSubSegmentCountChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXSubSegmentCountChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXSubSegmentCountChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27axisXSubSegmentCountChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXSubSegmentCountChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYSubSegmentCountChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27axisYSubSegmentCountChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYSubSegmentCountChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYSubSegmentCountChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27axisYSubSegmentCountChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYSubSegmentCountChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZSubSegmentCountChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27axisZSubSegmentCountChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZSubSegmentCountChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZSubSegmentCountChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27axisZSubSegmentCountChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZSubSegmentCountChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXLabelFormatChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField23axisXLabelFormatChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXLabelFormatChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXLabelFormatChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField23axisXLabelFormatChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXLabelFormatChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYLabelFormatChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField23axisYLabelFormatChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYLabelFormatChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYLabelFormatChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField23axisYLabelFormatChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYLabelFormatChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZLabelFormatChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField23axisZLabelFormatChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZLabelFormatChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZLabelFormatChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField23axisZLabelFormatChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZLabelFormatChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisXReversedChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField20axisXReversedChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXReversedChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXReversedChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField20axisXReversedChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXReversedChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisYReversedChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField20axisYReversedChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYReversedChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYReversedChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField20axisYReversedChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYReversedChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::axisZReversedChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField20axisZReversedChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZReversedChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZReversedChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField20axisZReversedChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZReversedChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXFormatterChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField21axisXFormatterChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXFormatterChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXFormatterChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField21axisXFormatterChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXFormatterChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYFormatterChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField21axisYFormatterChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYFormatterChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYFormatterChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField21axisYFormatterChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYFormatterChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZFormatterChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField21axisZFormatterChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZFormatterChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZFormatterChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField21axisZFormatterChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZFormatterChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::projectionChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17projectionChanged(
    Abstract3DChangeBitField *self) {
  return self->projectionChanged;
}

//  writes the data member bool Abstract3DChangeBitField::projectionChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17projectionChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->projectionChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXLabelAutoRotationChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField29axisXLabelAutoRotationChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXLabelAutoRotationChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXLabelAutoRotationChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField29axisXLabelAutoRotationChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXLabelAutoRotationChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYLabelAutoRotationChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField29axisYLabelAutoRotationChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYLabelAutoRotationChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYLabelAutoRotationChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField29axisYLabelAutoRotationChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYLabelAutoRotationChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZLabelAutoRotationChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField29axisZLabelAutoRotationChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZLabelAutoRotationChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZLabelAutoRotationChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField29axisZLabelAutoRotationChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZLabelAutoRotationChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXScaleLabelsByCountChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField30axisXScaleLabelsByCountChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXScaleLabelsByCountChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXScaleLabelsByCountChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField30axisXScaleLabelsByCountChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXScaleLabelsByCountChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYScaleLabelsByCountChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField30axisYScaleLabelsByCountChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYScaleLabelsByCountChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYScaleLabelsByCountChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField30axisYScaleLabelsByCountChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYScaleLabelsByCountChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZScaleLabelsByCountChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField30axisZScaleLabelsByCountChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZScaleLabelsByCountChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZScaleLabelsByCountChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField30axisZScaleLabelsByCountChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZScaleLabelsByCountChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXLabelSizeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField21axisXLabelSizeChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXLabelSizeChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXLabelSizeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField21axisXLabelSizeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXLabelSizeChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYLabelSizeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField21axisYLabelSizeChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYLabelSizeChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYLabelSizeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField21axisYLabelSizeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYLabelSizeChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZLabelSizeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField21axisZLabelSizeChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZLabelSizeChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZLabelSizeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField21axisZLabelSizeChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZLabelSizeChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::aspectRatioChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField18aspectRatioChanged(
    Abstract3DChangeBitField *self) {
  return self->aspectRatioChanged;
}

//  writes the data member bool Abstract3DChangeBitField::aspectRatioChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField18aspectRatioChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->aspectRatioChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::horizontalAspectRatioChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField28horizontalAspectRatioChanged(
    Abstract3DChangeBitField *self) {
  return self->horizontalAspectRatioChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::horizontalAspectRatioChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField28horizontalAspectRatioChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->horizontalAspectRatioChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXTitleVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27axisXTitleVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXTitleVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXTitleVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27axisXTitleVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXTitleVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYTitleVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27axisYTitleVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYTitleVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYTitleVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27axisYTitleVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYTitleVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZTitleVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27axisZTitleVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZTitleVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZTitleVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27axisZTitleVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZTitleVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXLabelVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27axisXLabelVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXLabelVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXLabelVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27axisXLabelVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXLabelVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYLabelVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27axisYLabelVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYLabelVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYLabelVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27axisYLabelVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYLabelVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZLabelVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27axisZLabelVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZLabelVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZLabelVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27axisZLabelVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZLabelVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXTitleFixedChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField22axisXTitleFixedChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXTitleFixedChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXTitleFixedChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField22axisXTitleFixedChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXTitleFixedChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYTitleFixedChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField22axisYTitleFixedChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYTitleFixedChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYTitleFixedChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField22axisYTitleFixedChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYTitleFixedChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZTitleFixedChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField22axisZTitleFixedChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZTitleFixedChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZTitleFixedChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField22axisZTitleFixedChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZTitleFixedChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisXTitleOffsetChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField23axisXTitleOffsetChanged(
    Abstract3DChangeBitField *self) {
  return self->axisXTitleOffsetChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisXTitleOffsetChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField23axisXTitleOffsetChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisXTitleOffsetChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisYTitleOffsetChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField23axisYTitleOffsetChanged(
    Abstract3DChangeBitField *self) {
  return self->axisYTitleOffsetChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisYTitleOffsetChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField23axisYTitleOffsetChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisYTitleOffsetChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::axisZTitleOffsetChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField23axisZTitleOffsetChanged(
    Abstract3DChangeBitField *self) {
  return self->axisZTitleOffsetChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::axisZTitleOffsetChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField23axisZTitleOffsetChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->axisZTitleOffsetChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::multiAxisChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField16multiAxisChanged(
    Abstract3DChangeBitField *self) {
  return self->multiAxisChanged;
}

//  writes the data member bool Abstract3DChangeBitField::multiAxisChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField16multiAxisChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->multiAxisChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::polarChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField12polarChanged(
    Abstract3DChangeBitField *self) {
  return self->polarChanged;
}

//  writes the data member bool Abstract3DChangeBitField::polarChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField12polarChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->polarChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::labelMarginChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField18labelMarginChanged(
    Abstract3DChangeBitField *self) {
  return self->labelMarginChanged;
}

//  writes the data member bool Abstract3DChangeBitField::labelMarginChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField18labelMarginChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->labelMarginChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::radialLabelOffsetChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField24radialLabelOffsetChanged(
    Abstract3DChangeBitField *self) {
  return self->radialLabelOffsetChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::radialLabelOffsetChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField24radialLabelOffsetChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->radialLabelOffsetChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::marginChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField13marginChanged(
    Abstract3DChangeBitField *self) {
  return self->marginChanged;
}

//  writes the data member bool Abstract3DChangeBitField::marginChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField13marginChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->marginChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::cameraChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField13cameraChanged(
    Abstract3DChangeBitField *self) {
  return self->cameraChanged;
}

//  writes the data member bool Abstract3DChangeBitField::cameraChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField13cameraChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->cameraChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themeBackgroundColorChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField27themeBackgroundColorChanged(
    Abstract3DChangeBitField *self) {
  return self->themeBackgroundColorChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themeBackgroundColorChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField27themeBackgroundColorChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeBackgroundColorChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themeBackgroundVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField32themeBackgroundVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->themeBackgroundVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themeBackgroundVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField32themeBackgroundVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeBackgroundVisibilityChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::themeAxisXChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17themeAxisXChanged(
    Abstract3DChangeBitField *self) {
  return self->themeAxisXChanged;
}

//  writes the data member bool Abstract3DChangeBitField::themeAxisXChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17themeAxisXChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeAxisXChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::themeAxisYChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17themeAxisYChanged(
    Abstract3DChangeBitField *self) {
  return self->themeAxisYChanged;
}

//  writes the data member bool Abstract3DChangeBitField::themeAxisYChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17themeAxisYChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeAxisYChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::themeAxisZChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField17themeAxisZChanged(
    Abstract3DChangeBitField *self) {
  return self->themeAxisZChanged;
}

//  writes the data member bool Abstract3DChangeBitField::themeAxisZChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField17themeAxisZChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeAxisZChanged = value;
}

//  reads the data member bool Abstract3DChangeBitField::themeGridChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField16themeGridChanged(
    Abstract3DChangeBitField *self) {
  return self->themeGridChanged;
}

//  writes the data member bool Abstract3DChangeBitField::themeGridChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField16themeGridChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeGridChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themeGridVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField26themeGridVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->themeGridVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themeGridVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField26themeGridVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeGridVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themeLabelBackgroundColorChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField32themeLabelBackgroundColorChanged(
    Abstract3DChangeBitField *self) {
  return self->themeLabelBackgroundColorChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themeLabelBackgroundColorChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField32themeLabelBackgroundColorChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeLabelBackgroundColorChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themeLabelBackgroundVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField37themeLabelBackgroundVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->themeLabelBackgroundVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themeLabelBackgroundVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField37themeLabelBackgroundVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeLabelBackgroundVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themeLabelBorderVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField33themeLabelBorderVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->themeLabelBorderVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themeLabelBorderVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField33themeLabelBorderVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeLabelBorderVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themeLabelFontChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField21themeLabelFontChanged(
    Abstract3DChangeBitField *self) {
  return self->themeLabelFontChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themeLabelFontChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField21themeLabelFontChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeLabelFontChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themeLabelTextColorChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField26themeLabelTextColorChanged(
    Abstract3DChangeBitField *self) {
  return self->themeLabelTextColorChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themeLabelTextColorChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField26themeLabelTextColorChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeLabelTextColorChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themeLabelsVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField28themeLabelsVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->themeLabelsVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themeLabelsVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField28themeLabelsVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themeLabelsVisibilityChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themePlotAreaBackgroundColorChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField35themePlotAreaBackgroundColorChanged(
    Abstract3DChangeBitField *self) {
  return self->themePlotAreaBackgroundColorChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themePlotAreaBackgroundColorChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField35themePlotAreaBackgroundColorChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themePlotAreaBackgroundColorChanged = value;
}

//  reads the data member bool
//      Abstract3DChangeBitField::themePlotAreaBackgroundVisibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24Abstract3DChangeBitField40themePlotAreaBackgroundVisibilityChanged(
    Abstract3DChangeBitField *self) {
  return self->themePlotAreaBackgroundVisibilityChanged;
}

//  writes the data member bool
//      Abstract3DChangeBitField::themePlotAreaBackgroundVisibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24Abstract3DChangeBitField40themePlotAreaBackgroundVisibilityChanged(
    Abstract3DChangeBitField *self,
    bool value) {
  self->themePlotAreaBackgroundVisibilityChanged = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  the QMetaType of Abstract3DChangeBitField, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Abstract3DChangeBitField() {
  return new QMetaType(QMetaType::fromType<Abstract3DChangeBitField>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
