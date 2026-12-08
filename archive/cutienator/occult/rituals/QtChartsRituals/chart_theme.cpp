//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/charttheme_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/charttheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtGui/qfont.h>
#include <QtGui/qpen.h>
#include <QtCore/qlist.h>

//  ChartTheme::ChartTheme(QChart::ChartTheme id)
extern "C" Q_DECL_EXPORT
ChartTheme *ritual_ZN10ChartThemeC1EN6QChart10ChartThemeE(
    QChart::ChartTheme id) {
  return new ChartTheme(id);
}

//  QChart::ChartTheme ChartTheme::id() const
extern "C" Q_DECL_EXPORT
QChart::ChartTheme ritual_ZNK10ChartTheme2idEv(const ChartTheme *self) {
  return self->id();
}

//  QList<QGradient> ChartTheme::seriesGradients() const
extern "C" Q_DECL_EXPORT
QList<QGradient> *ritual_ZNK10ChartTheme15seriesGradientsEv(
    const ChartTheme *self) {
  return new QList<QGradient>(self->seriesGradients());
}

//  QList<QColor> ChartTheme::seriesColors() const
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_ZNK10ChartTheme12seriesColorsEv(
    const ChartTheme *self) {
  return new QList<QColor>(self->seriesColors());
}

//  QLinearGradient ChartTheme::chartBackgroundGradient() const
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_ZNK10ChartTheme23chartBackgroundGradientEv(
    const ChartTheme *self) {
  return new QLinearGradient(self->chartBackgroundGradient());
}

//  QFont ChartTheme::masterFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK10ChartTheme10masterFontEv(const ChartTheme *self) {
  return new QFont(self->masterFont());
}

//  QFont ChartTheme::labelFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK10ChartTheme9labelFontEv(const ChartTheme *self) {
  return new QFont(self->labelFont());
}

//  QBrush ChartTheme::labelBrush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK10ChartTheme10labelBrushEv(const ChartTheme *self) {
  return new QBrush(self->labelBrush());
}

//  QPen ChartTheme::axisLinePen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK10ChartTheme11axisLinePenEv(const ChartTheme *self) {
  return new QPen(self->axisLinePen());
}

//  QPen ChartTheme::backgroundShadesPen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK10ChartTheme19backgroundShadesPenEv(const ChartTheme *self) {
  return new QPen(self->backgroundShadesPen());
}

//  QPen ChartTheme::outlinePen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK10ChartTheme10outlinePenEv(const ChartTheme *self) {
  return new QPen(self->outlinePen());
}

//  QBrush ChartTheme::backgroundShadesBrush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK10ChartTheme21backgroundShadesBrushEv(
    const ChartTheme *self) {
  return new QBrush(self->backgroundShadesBrush());
}

//  BackgroundShadesMode ChartTheme::backgroundShades() const
extern "C" Q_DECL_EXPORT
ChartTheme::BackgroundShadesMode ritual_ZNK10ChartTheme16backgroundShadesEv(
    const ChartTheme *self) {
  return self->backgroundShades();
}

//  bool ChartTheme::isBackgroundDropShadowEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10ChartTheme29isBackgroundDropShadowEnabledEv(
    const ChartTheme *self) {
  return self->isBackgroundDropShadowEnabled();
}

//  QPen ChartTheme::gridLinePen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK10ChartTheme11gridLinePenEv(const ChartTheme *self) {
  return new QPen(self->gridLinePen());
}

//  QPen ChartTheme::minorGridLinePen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK10ChartTheme16minorGridLinePenEv(const ChartTheme *self) {
  return new QPen(self->minorGridLinePen());
}

//  ChartTheme::~ChartTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN10ChartThemeD1Ev(ChartTheme *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartTheme::ChartTheme(const ChartTheme &other)
extern "C" Q_DECL_EXPORT
ChartTheme *ritual_ZN10ChartThemeC1ERKS_(const ChartTheme *other) {
  return new ChartTheme(*other);
}

//  reads the data member QChart::ChartTheme ChartTheme::m_id
extern "C" Q_DECL_EXPORT
QChart::ChartTheme ritual_get_10ChartTheme4m_id(ChartTheme *self) {
  return self->m_id;
}

//  writes the data member QChart::ChartTheme ChartTheme::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme4m_id(
    ChartTheme *self,
    QChart::ChartTheme value) {
  self->m_id = value;
}

//  reads the data member QList<QColor> ChartTheme::m_seriesColors
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_get_10ChartTheme14m_seriesColors(ChartTheme *self) {
  return &self->m_seriesColors;
}

//  writes the data member QList<QColor> ChartTheme::m_seriesColors
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme14m_seriesColors(
    ChartTheme *self,
    const QList<QColor> *value) {
  self->m_seriesColors = *value;
}

//  reads the data member QList<QGradient> ChartTheme::m_seriesGradients
extern "C" Q_DECL_EXPORT
QList<QGradient> *ritual_get_10ChartTheme17m_seriesGradients(
    ChartTheme *self) {
  return &self->m_seriesGradients;
}

//  writes the data member QList<QGradient> ChartTheme::m_seriesGradients
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme17m_seriesGradients(
    ChartTheme *self,
    const QList<QGradient> *value) {
  self->m_seriesGradients = *value;
}

//  reads the data member QLinearGradient
//      ChartTheme::m_chartBackgroundGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_10ChartTheme25m_chartBackgroundGradient(
    ChartTheme *self) {
  return &self->m_chartBackgroundGradient;
}

//  writes the data member QLinearGradient
//      ChartTheme::m_chartBackgroundGradient
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme25m_chartBackgroundGradient(
    ChartTheme *self,
    const QLinearGradient *value) {
  self->m_chartBackgroundGradient = *value;
}

//  reads the data member QFont ChartTheme::m_masterFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_10ChartTheme12m_masterFont(ChartTheme *self) {
  return &self->m_masterFont;
}

//  writes the data member QFont ChartTheme::m_masterFont
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme12m_masterFont(
    ChartTheme *self,
    const QFont *value) {
  self->m_masterFont = *value;
}

//  reads the data member QFont ChartTheme::m_labelFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_10ChartTheme11m_labelFont(ChartTheme *self) {
  return &self->m_labelFont;
}

//  writes the data member QFont ChartTheme::m_labelFont
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme11m_labelFont(
    ChartTheme *self,
    const QFont *value) {
  self->m_labelFont = *value;
}

//  reads the data member QBrush ChartTheme::m_labelBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_10ChartTheme12m_labelBrush(ChartTheme *self) {
  return &self->m_labelBrush;
}

//  writes the data member QBrush ChartTheme::m_labelBrush
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme12m_labelBrush(
    ChartTheme *self,
    const QBrush *value) {
  self->m_labelBrush = *value;
}

//  reads the data member QPen ChartTheme::m_axisLinePen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_10ChartTheme13m_axisLinePen(ChartTheme *self) {
  return &self->m_axisLinePen;
}

//  writes the data member QPen ChartTheme::m_axisLinePen
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme13m_axisLinePen(
    ChartTheme *self,
    const QPen *value) {
  self->m_axisLinePen = *value;
}

//  reads the data member QPen ChartTheme::m_backgroundShadesPen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_10ChartTheme21m_backgroundShadesPen(ChartTheme *self) {
  return &self->m_backgroundShadesPen;
}

//  writes the data member QPen ChartTheme::m_backgroundShadesPen
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme21m_backgroundShadesPen(
    ChartTheme *self,
    const QPen *value) {
  self->m_backgroundShadesPen = *value;
}

//  reads the data member QPen ChartTheme::m_outlinePen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_10ChartTheme12m_outlinePen(ChartTheme *self) {
  return &self->m_outlinePen;
}

//  writes the data member QPen ChartTheme::m_outlinePen
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme12m_outlinePen(
    ChartTheme *self,
    const QPen *value) {
  self->m_outlinePen = *value;
}

//  reads the data member QBrush ChartTheme::m_backgroundShadesBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_10ChartTheme23m_backgroundShadesBrush(ChartTheme *self) {
  return &self->m_backgroundShadesBrush;
}

//  writes the data member QBrush ChartTheme::m_backgroundShadesBrush
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme23m_backgroundShadesBrush(
    ChartTheme *self,
    const QBrush *value) {
  self->m_backgroundShadesBrush = *value;
}

//  reads the data member BackgroundShadesMode ChartTheme::m_backgroundShades
extern "C" Q_DECL_EXPORT
ChartTheme::BackgroundShadesMode ritual_get_10ChartTheme18m_backgroundShades(
    ChartTheme *self) {
  return self->m_backgroundShades;
}

//  writes the data member BackgroundShadesMode
//      ChartTheme::m_backgroundShades
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme18m_backgroundShades(
    ChartTheme *self,
    ChartTheme::BackgroundShadesMode value) {
  self->m_backgroundShades = value;
}

//  reads the data member bool ChartTheme::m_backgroundDropShadowEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10ChartTheme29m_backgroundDropShadowEnabled(
    ChartTheme *self) {
  return self->m_backgroundDropShadowEnabled;
}

//  writes the data member bool ChartTheme::m_backgroundDropShadowEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme29m_backgroundDropShadowEnabled(
    ChartTheme *self,
    bool value) {
  self->m_backgroundDropShadowEnabled = value;
}

//  reads the data member QPen ChartTheme::m_gridLinePen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_10ChartTheme13m_gridLinePen(ChartTheme *self) {
  return &self->m_gridLinePen;
}

//  writes the data member QPen ChartTheme::m_gridLinePen
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme13m_gridLinePen(
    ChartTheme *self,
    const QPen *value) {
  self->m_gridLinePen = *value;
}

//  reads the data member QPen ChartTheme::m_minorGridLinePen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_10ChartTheme18m_minorGridLinePen(ChartTheme *self) {
  return &self->m_minorGridLinePen;
}

//  writes the data member QPen ChartTheme::m_minorGridLinePen
extern "C" Q_DECL_EXPORT
void ritual_set_10ChartTheme18m_minorGridLinePen(
    ChartTheme *self,
    const QPen *value) {
  self->m_minorGridLinePen = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ChartTheme, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ChartTheme() {
  return new QMetaType(QMetaType::fromType<ChartTheme>());
}
