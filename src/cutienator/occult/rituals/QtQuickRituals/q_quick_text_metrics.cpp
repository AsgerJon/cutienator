//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextmetrics_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquicktextmetrics_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtCore/qrect.h>

//  const QMetaObject *QQuickTextMetrics::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QQuickTextMetrics10metaObjectEv(
    const QQuickTextMetrics *self) {
  return self->metaObject();
}

//  void *QQuickTextMetrics::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QQuickTextMetrics11qt_metacastEPKc(
    QQuickTextMetrics *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickTextMetrics::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQuickTextMetrics11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickTextMetrics *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickTextMetrics::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQuickTextMetrics2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickTextMetrics::tr(s, c, n));
}

//  QQuickTextMetrics::QQuickTextMetrics(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickTextMetrics *ritual_ZN17QQuickTextMetricsC1EP7QObject(
    QObject *parent) {
  return new QQuickTextMetrics(parent);
}

//  QFont QQuickTextMetrics::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK17QQuickTextMetrics4fontEv(const QQuickTextMetrics *self) {
  return new QFont(self->font());
}

//  void QQuickTextMetrics::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics7setFontERK5QFont(
    QQuickTextMetrics *self,
    const QFont *font) {
  self->setFont(*font);
}

//  QString QQuickTextMetrics::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QQuickTextMetrics4textEv(
    const QQuickTextMetrics *self) {
  return new QString(self->text());
}

//  void QQuickTextMetrics::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics7setTextERK7QString(
    QQuickTextMetrics *self,
    const QString *text) {
  self->setText(*text);
}

//  Qt::TextElideMode QQuickTextMetrics::elide() const
extern "C" Q_DECL_EXPORT
Qt::TextElideMode ritual_ZNK17QQuickTextMetrics5elideEv(
    const QQuickTextMetrics *self) {
  return self->elide();
}

//  void QQuickTextMetrics::setElide(Qt::TextElideMode elide)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics8setElideEN2Qt13TextElideModeE(
    QQuickTextMetrics *self,
    Qt::TextElideMode elide) {
  self->setElide(elide);
}

//  qreal QQuickTextMetrics::elideWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextMetrics10elideWidthEv(
    const QQuickTextMetrics *self) {
  return self->elideWidth();
}

//  void QQuickTextMetrics::setElideWidth(qreal elideWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics13setElideWidthEd(
    QQuickTextMetrics *self,
    qreal elideWidth) {
  self->setElideWidth(elideWidth);
}

//  qreal QQuickTextMetrics::advanceWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextMetrics12advanceWidthEv(
    const QQuickTextMetrics *self) {
  return self->advanceWidth();
}

//  QRectF QQuickTextMetrics::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QQuickTextMetrics12boundingRectEv(
    const QQuickTextMetrics *self) {
  return new QRectF(self->boundingRect());
}

//  qreal QQuickTextMetrics::width() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextMetrics5widthEv(const QQuickTextMetrics *self) {
  return self->width();
}

//  qreal QQuickTextMetrics::height() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextMetrics6heightEv(const QQuickTextMetrics *self) {
  return self->height();
}

//  QRectF QQuickTextMetrics::tightBoundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QQuickTextMetrics17tightBoundingRectEv(
    const QQuickTextMetrics *self) {
  return new QRectF(self->tightBoundingRect());
}

//  QString QQuickTextMetrics::elidedText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QQuickTextMetrics10elidedTextEv(
    const QQuickTextMetrics *self) {
  return new QString(self->elidedText());
}

//  QQuickText::RenderType QQuickTextMetrics::renderType() const
extern "C" Q_DECL_EXPORT
QQuickText::RenderType ritual_ZNK17QQuickTextMetrics10renderTypeEv(
    const QQuickTextMetrics *self) {
  return self->renderType();
}

//  void QQuickTextMetrics::setRenderType(QQuickText::RenderType renderType)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics13setRenderTypeEN10QQuickText10RenderTypeE(
    QQuickTextMetrics *self,
    QQuickText::RenderType renderType) {
  self->setRenderType(renderType);
}

//  void QQuickTextMetrics::fontChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics11fontChangedEv(QQuickTextMetrics *self) {
  self->fontChanged();
}

//  void QQuickTextMetrics::textChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics11textChangedEv(QQuickTextMetrics *self) {
  self->textChanged();
}

//  void QQuickTextMetrics::elideChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics12elideChangedEv(QQuickTextMetrics *self) {
  self->elideChanged();
}

//  void QQuickTextMetrics::elideWidthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics17elideWidthChangedEv(
    QQuickTextMetrics *self) {
  self->elideWidthChanged();
}

//  void QQuickTextMetrics::metricsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics14metricsChangedEv(
    QQuickTextMetrics *self) {
  self->metricsChanged();
}

//  void QQuickTextMetrics::renderTypeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextMetrics17renderTypeChangedEv(
    QQuickTextMetrics *self) {
  self->renderTypeChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qfontmetrics.h>

//  reads the data member QString QQuickTextMetrics::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickTextMetrics6m_text(QQuickTextMetrics *self) {
  return new QString(self->m_text);
}

//  writes the data member QString QQuickTextMetrics::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextMetrics6m_text(
    QQuickTextMetrics *self,
    const QString *value) {
  self->m_text = *value;
}

//  reads the data member QFont QQuickTextMetrics::m_font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_17QQuickTextMetrics6m_font(QQuickTextMetrics *self) {
  return &self->m_font;
}

//  writes the data member QFont QQuickTextMetrics::m_font
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextMetrics6m_font(
    QQuickTextMetrics *self,
    const QFont *value) {
  self->m_font = *value;
}

//  reads the data member QFontMetricsF QQuickTextMetrics::m_metrics
extern "C" Q_DECL_EXPORT
QFontMetricsF *ritual_get_17QQuickTextMetrics9m_metrics(
    QQuickTextMetrics *self) {
  return &self->m_metrics;
}

//  writes the data member QFontMetricsF QQuickTextMetrics::m_metrics
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextMetrics9m_metrics(
    QQuickTextMetrics *self,
    const QFontMetricsF *value) {
  self->m_metrics = *value;
}

//  reads the data member Qt::TextElideMode QQuickTextMetrics::m_elide
extern "C" Q_DECL_EXPORT
Qt::TextElideMode ritual_get_17QQuickTextMetrics7m_elide(
    QQuickTextMetrics *self) {
  return self->m_elide;
}

//  writes the data member Qt::TextElideMode QQuickTextMetrics::m_elide
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextMetrics7m_elide(
    QQuickTextMetrics *self,
    Qt::TextElideMode value) {
  self->m_elide = value;
}

//  reads the data member qreal QQuickTextMetrics::m_elideWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickTextMetrics12m_elideWidth(QQuickTextMetrics *self) {
  return self->m_elideWidth;
}

//  writes the data member qreal QQuickTextMetrics::m_elideWidth
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextMetrics12m_elideWidth(
    QQuickTextMetrics *self,
    qreal value) {
  self->m_elideWidth = value;
}

//  reads the data member QQuickText::RenderType
//      QQuickTextMetrics::m_renderType
extern "C" Q_DECL_EXPORT
QQuickText::RenderType ritual_get_17QQuickTextMetrics12m_renderType(
    QQuickTextMetrics *self) {
  return self->m_renderType;
}

//  writes the data member QQuickText::RenderType
//      QQuickTextMetrics::m_renderType
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextMetrics12m_renderType(
    QQuickTextMetrics *self,
    QQuickText::RenderType value) {
  self->m_renderType = value;
}
