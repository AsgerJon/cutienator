//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeboxplotseries_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeboxplotseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  const QMetaObject *DeclarativeBoxSet::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17DeclarativeBoxSet10metaObjectEv(
    const DeclarativeBoxSet *self) {
  return self->metaObject();
}

//  void *DeclarativeBoxSet::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17DeclarativeBoxSet11qt_metacastEPKc(
    DeclarativeBoxSet *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int DeclarativeBoxSet::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17DeclarativeBoxSet11qt_metacallEN11QMetaObject4CallEiPPv(
    DeclarativeBoxSet *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString DeclarativeBoxSet::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17DeclarativeBoxSet2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(DeclarativeBoxSet::tr(s, c, n));
}

//  DeclarativeBoxSet::DeclarativeBoxSet(const QString label, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
DeclarativeBoxSet *ritual_ZN17DeclarativeBoxSetC1E7QStringP7QObject(
    const QString *label,
    QObject *parent) {
  return new DeclarativeBoxSet(*label, parent);
}

//  QVariantList DeclarativeBoxSet::values()
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_ZN17DeclarativeBoxSet6valuesEv(
    DeclarativeBoxSet *self) {
  return new QList<QVariant>(self->values());
}

//  void DeclarativeBoxSet::setValues(QVariantList values)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DeclarativeBoxSet9setValuesE5QListI8QVariantE(
    DeclarativeBoxSet *self,
    const QList<QVariant> *values) {
  self->setValues(*values);
}

//  QString DeclarativeBoxSet::brushFilename() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17DeclarativeBoxSet13brushFilenameEv(
    const DeclarativeBoxSet *self) {
  return new QString(self->brushFilename());
}

//  void DeclarativeBoxSet::setBrushFilename(const QString &brushFilename)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DeclarativeBoxSet16setBrushFilenameERK7QString(
    DeclarativeBoxSet *self,
    const QString *brushFilename) {
  self->setBrushFilename(*brushFilename);
}

//  void DeclarativeBoxSet::append(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DeclarativeBoxSet6appendEd(
    DeclarativeBoxSet *self,
    qreal value) {
  self->append(value);
}

//  void DeclarativeBoxSet::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DeclarativeBoxSet5clearEv(DeclarativeBoxSet *self) {
  self->clear();
}

//  qreal DeclarativeBoxSet::at(int index)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN17DeclarativeBoxSet2atEi(DeclarativeBoxSet *self, int index) {
  return self->at(index);
}

//  void DeclarativeBoxSet::setValue(int index, qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DeclarativeBoxSet8setValueEid(
    DeclarativeBoxSet *self,
    int index,
    qreal value) {
  self->setValue(index, value);
}

//  void DeclarativeBoxSet::changedValues()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DeclarativeBoxSet13changedValuesEv(DeclarativeBoxSet *self) {
  self->changedValues();
}

//  void DeclarativeBoxSet::changedValue(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DeclarativeBoxSet12changedValueEi(
    DeclarativeBoxSet *self,
    int index) {
  self->changedValue(index);
}

//  void DeclarativeBoxSet::brushFilenameChanged(const QString
//      &brushFilename)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DeclarativeBoxSet20brushFilenameChangedERK7QString(
    DeclarativeBoxSet *self,
    const QString *brushFilename) {
  self->brushFilenameChanged(*brushFilename);
}

//  void DeclarativeBoxSet::handleBrushChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DeclarativeBoxSet18handleBrushChangedEv(
    DeclarativeBoxSet *self) {
  self->handleBrushChanged();
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_boxplot_chart)
#include <QtGui/qimage.h>

//  reads the data member QString DeclarativeBoxSet::m_brushFilename
extern "C" Q_DECL_EXPORT
QString *ritual_get_17DeclarativeBoxSet15m_brushFilename(
    DeclarativeBoxSet *self) {
  return new QString(self->m_brushFilename);
}

//  writes the data member QString DeclarativeBoxSet::m_brushFilename
extern "C" Q_DECL_EXPORT
void ritual_set_17DeclarativeBoxSet15m_brushFilename(
    DeclarativeBoxSet *self,
    const QString *value) {
  self->m_brushFilename = *value;
}

//  reads the data member QImage DeclarativeBoxSet::m_brushImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_17DeclarativeBoxSet12m_brushImage(
    DeclarativeBoxSet *self) {
  return &self->m_brushImage;
}

//  writes the data member QImage DeclarativeBoxSet::m_brushImage
extern "C" Q_DECL_EXPORT
void ritual_set_17DeclarativeBoxSet12m_brushImage(
    DeclarativeBoxSet *self,
    const QImage *value) {
  self->m_brushImage = *value;
}

#endif  // QT_CONFIG(charts_boxplot_chart)
