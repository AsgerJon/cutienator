//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativepieseries_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativepieseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *DeclarativePieSlice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19DeclarativePieSlice10metaObjectEv(
    const DeclarativePieSlice *self) {
  return self->metaObject();
}

//  void *DeclarativePieSlice::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19DeclarativePieSlice11qt_metacastEPKc(
    DeclarativePieSlice *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int DeclarativePieSlice::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19DeclarativePieSlice11qt_metacallEN11QMetaObject4CallEiPPv(
    DeclarativePieSlice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString DeclarativePieSlice::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19DeclarativePieSlice2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(DeclarativePieSlice::tr(s, c, n));
}

//  DeclarativePieSlice::DeclarativePieSlice(QObject *parent)
extern "C" Q_DECL_EXPORT
DeclarativePieSlice *ritual_ZN19DeclarativePieSliceC1EP7QObject(
    QObject *parent) {
  return new DeclarativePieSlice(parent);
}

//  QString DeclarativePieSlice::brushFilename() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19DeclarativePieSlice13brushFilenameEv(
    const DeclarativePieSlice *self) {
  return new QString(self->brushFilename());
}

//  void DeclarativePieSlice::setBrushFilename(const QString &brushFilename)
extern "C" Q_DECL_EXPORT
void ritual_ZN19DeclarativePieSlice16setBrushFilenameERK7QString(
    DeclarativePieSlice *self,
    const QString *brushFilename) {
  self->setBrushFilename(*brushFilename);
}

//  void DeclarativePieSlice::brushFilenameChanged(const QString
//      &brushFilename)
extern "C" Q_DECL_EXPORT
void ritual_ZN19DeclarativePieSlice20brushFilenameChangedERK7QString(
    DeclarativePieSlice *self,
    const QString *brushFilename) {
  self->brushFilenameChanged(*brushFilename);
}

//  void DeclarativePieSlice::handleBrushChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19DeclarativePieSlice18handleBrushChangedEv(
    DeclarativePieSlice *self) {
  self->handleBrushChanged();
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_pie_chart)
#include <QtGui/qimage.h>

//  reads the data member QString DeclarativePieSlice::m_brushFilename
extern "C" Q_DECL_EXPORT
QString *ritual_get_19DeclarativePieSlice15m_brushFilename(
    DeclarativePieSlice *self) {
  return new QString(self->m_brushFilename);
}

//  writes the data member QString DeclarativePieSlice::m_brushFilename
extern "C" Q_DECL_EXPORT
void ritual_set_19DeclarativePieSlice15m_brushFilename(
    DeclarativePieSlice *self,
    const QString *value) {
  self->m_brushFilename = *value;
}

//  reads the data member QImage DeclarativePieSlice::m_brushImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_19DeclarativePieSlice12m_brushImage(
    DeclarativePieSlice *self) {
  return &self->m_brushImage;
}

//  writes the data member QImage DeclarativePieSlice::m_brushImage
extern "C" Q_DECL_EXPORT
void ritual_set_19DeclarativePieSlice12m_brushImage(
    DeclarativePieSlice *self,
    const QImage *value) {
  self->m_brushImage = *value;
}

#endif  // QT_CONFIG(charts_pie_chart)
