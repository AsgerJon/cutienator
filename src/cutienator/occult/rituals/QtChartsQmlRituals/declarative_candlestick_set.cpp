//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativecandlestickseries_p.h,
//  Qt 6.12.0.
//  Edited by hand on 2026-11-25: the header of 'DeclarativeAxes' is
//  included before Qt's header of the class, which only declares
//  'DeclarativeAxes' and then calls its functions inline, so the
//  compiler refused it as an incomplete type. Kept as it is when the
//  generator runs again.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeaxes_p.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativecandlestickseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *DeclarativeCandlestickSet::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25DeclarativeCandlestickSet10metaObjectEv(
    const DeclarativeCandlestickSet *self) {
  return self->metaObject();
}

//  void *DeclarativeCandlestickSet::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25DeclarativeCandlestickSet11qt_metacastEPKc(
    DeclarativeCandlestickSet *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString DeclarativeCandlestickSet::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25DeclarativeCandlestickSet2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(DeclarativeCandlestickSet::tr(s, c, n));
}

//  DeclarativeCandlestickSet::DeclarativeCandlestickSet(qreal timestamp,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
DeclarativeCandlestickSet *ritual_ZN25DeclarativeCandlestickSetC1EdP7QObject(
    qreal timestamp,
    QObject *parent) {
  return new DeclarativeCandlestickSet(timestamp, parent);
}

//  void DeclarativeCandlestickSet::setBrushFilename(const QString
//      &brushFilename)
extern "C" Q_DECL_EXPORT
void ritual_ZN25DeclarativeCandlestickSet16setBrushFilenameERK7QString(
    DeclarativeCandlestickSet *self,
    const QString *brushFilename) {
  self->setBrushFilename(*brushFilename);
}

//  QString DeclarativeCandlestickSet::brushFilename() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK25DeclarativeCandlestickSet13brushFilenameEv(
    const DeclarativeCandlestickSet *self) {
  return new QString(self->brushFilename());
}

//  void DeclarativeCandlestickSet::handleBrushChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25DeclarativeCandlestickSet18handleBrushChangedEv(
    DeclarativeCandlestickSet *self) {
  self->handleBrushChanged();
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)
#include <QtGui/qimage.h>

//  reads the data member QString DeclarativeCandlestickSet::m_brushFilename
extern "C" Q_DECL_EXPORT
QString *ritual_get_25DeclarativeCandlestickSet15m_brushFilename(
    DeclarativeCandlestickSet *self) {
  return new QString(self->m_brushFilename);
}

//  writes the data member QString DeclarativeCandlestickSet::m_brushFilename
extern "C" Q_DECL_EXPORT
void ritual_set_25DeclarativeCandlestickSet15m_brushFilename(
    DeclarativeCandlestickSet *self,
    const QString *value) {
  self->m_brushFilename = *value;
}

//  reads the data member QImage DeclarativeCandlestickSet::m_brushImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_25DeclarativeCandlestickSet12m_brushImage(
    DeclarativeCandlestickSet *self) {
  return &self->m_brushImage;
}

//  writes the data member QImage DeclarativeCandlestickSet::m_brushImage
extern "C" Q_DECL_EXPORT
void ritual_set_25DeclarativeCandlestickSet12m_brushImage(
    DeclarativeCandlestickSet *self,
    const QImage *value) {
  self->m_brushImage = *value;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(charts_candlestick_chart)

//  void DeclarativeCandlestickSet::brushFilenameChanged(const QString
//      &brushFilename)
extern "C" Q_DECL_EXPORT
void ritual_ZN25DeclarativeCandlestickSet20brushFilenameChangedERK7QString(
    DeclarativeCandlestickSet *self,
    const QString *brushFilename) {
  self->brushFilenameChanged(*brushFilename);
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(charts_candlestick_chart)

//  int DeclarativeCandlestickSet::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25DeclarativeCandlestickSet11qt_metacallEN11QMetaObject4CallEiPPv(
    DeclarativeCandlestickSet *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

#endif  // QT_CONFIG(charts_candlestick_chart)
