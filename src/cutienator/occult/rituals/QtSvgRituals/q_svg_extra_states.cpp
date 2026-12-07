//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSvgExtraStates::QSvgExtraStates()
extern "C" Q_DECL_EXPORT
QSvgExtraStates *ritual_ZN15QSvgExtraStatesC1Ev() {
  return new QSvgExtraStates();
}

//  QSvgExtraStates::QSvgExtraStates(const QSvgDocument *doc)
extern "C" Q_DECL_EXPORT
QSvgExtraStates *ritual_ZN15QSvgExtraStatesC1EPK12QSvgDocument(
    const QSvgDocument *doc) {
  return new QSvgExtraStates(doc);
}

//  const QSvgDocument *QSvgExtraStates::doc() const
extern "C" Q_DECL_EXPORT
const QSvgDocument *ritual_ZNK15QSvgExtraStates3docEv(
    const QSvgExtraStates *self) {
  return self->doc();
}

//  QSvgExtraStates::~QSvgExtraStates()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgExtraStatesD1Ev(QSvgExtraStates *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgExtraStates::QSvgExtraStates(const QSvgExtraStates &other)
extern "C" Q_DECL_EXPORT
QSvgExtraStates *ritual_ZN15QSvgExtraStatesC1ERKS_(
    const QSvgExtraStates *other) {
  return new QSvgExtraStates(*other);
}

//  reads the data member qreal QSvgExtraStates::fillOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgExtraStates11fillOpacity(QSvgExtraStates *self) {
  return self->fillOpacity;
}

//  writes the data member qreal QSvgExtraStates::fillOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates11fillOpacity(
    QSvgExtraStates *self,
    qreal value) {
  self->fillOpacity = value;
}

//  reads the data member qreal QSvgExtraStates::strokeOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgExtraStates13strokeOpacity(QSvgExtraStates *self) {
  return self->strokeOpacity;
}

//  writes the data member qreal QSvgExtraStates::strokeOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates13strokeOpacity(
    QSvgExtraStates *self,
    qreal value) {
  self->strokeOpacity = value;
}

//  reads the data member QSvgFont * QSvgExtraStates::svgFont
extern "C" Q_DECL_EXPORT
QSvgFont *ritual_get_15QSvgExtraStates7svgFont(QSvgExtraStates *self) {
  return self->svgFont;
}

//  writes the data member QSvgFont * QSvgExtraStates::svgFont
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates7svgFont(
    QSvgExtraStates *self,
    QSvgFont *value) {
  self->svgFont = value;
}

//  reads the data member Qt::Alignment QSvgExtraStates::textAnchor
extern "C" Q_DECL_EXPORT
int ritual_get_15QSvgExtraStates10textAnchor(QSvgExtraStates *self) {
  return static_cast<int>(self->textAnchor.toInt());
}

//  writes the data member Qt::Alignment QSvgExtraStates::textAnchor
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates10textAnchor(
    QSvgExtraStates *self,
    int value) {
  self->textAnchor = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member int QSvgExtraStates::fontWeight
extern "C" Q_DECL_EXPORT
int ritual_get_15QSvgExtraStates10fontWeight(QSvgExtraStates *self) {
  return self->fontWeight;
}

//  writes the data member int QSvgExtraStates::fontWeight
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates10fontWeight(
    QSvgExtraStates *self,
    int value) {
  self->fontWeight = value;
}

//  reads the data member Qt::FillRule QSvgExtraStates::fillRule
extern "C" Q_DECL_EXPORT
Qt::FillRule ritual_get_15QSvgExtraStates8fillRule(QSvgExtraStates *self) {
  return self->fillRule;
}

//  writes the data member Qt::FillRule QSvgExtraStates::fillRule
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates8fillRule(
    QSvgExtraStates *self,
    Qt::FillRule value) {
  self->fillRule = value;
}

//  reads the data member qreal QSvgExtraStates::strokeDashOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgExtraStates16strokeDashOffset(QSvgExtraStates *self) {
  return self->strokeDashOffset;
}

//  writes the data member qreal QSvgExtraStates::strokeDashOffset
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates16strokeDashOffset(
    QSvgExtraStates *self,
    qreal value) {
  self->strokeDashOffset = value;
}

//  reads the data member int QSvgExtraStates::nestedUseLevel
extern "C" Q_DECL_EXPORT
int ritual_get_15QSvgExtraStates14nestedUseLevel(QSvgExtraStates *self) {
  return self->nestedUseLevel;
}

//  writes the data member int QSvgExtraStates::nestedUseLevel
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates14nestedUseLevel(
    QSvgExtraStates *self,
    int value) {
  self->nestedUseLevel = value;
}

//  reads the data member int QSvgExtraStates::nestedUseCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QSvgExtraStates14nestedUseCount(QSvgExtraStates *self) {
  return self->nestedUseCount;
}

//  writes the data member int QSvgExtraStates::nestedUseCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates14nestedUseCount(
    QSvgExtraStates *self,
    int value) {
  self->nestedUseCount = value;
}

//  reads the data member bool QSvgExtraStates::trustedSource
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSvgExtraStates13trustedSource(QSvgExtraStates *self) {
  return self->trustedSource;
}

//  writes the data member bool QSvgExtraStates::trustedSource
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates13trustedSource(
    QSvgExtraStates *self,
    bool value) {
  self->trustedSource = value;
}

//  reads the data member quint8 QSvgExtraStates::remainingNestedNodes
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QSvgExtraStates20remainingNestedNodes(
    QSvgExtraStates *self) {
  return self->remainingNestedNodes;
}

//  writes the data member quint8 QSvgExtraStates::remainingNestedNodes
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates20remainingNestedNodes(
    QSvgExtraStates *self,
    quint8 value) {
  self->remainingNestedNodes = value;
}

//  reads the data member bool QSvgExtraStates::vectorEffect
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSvgExtraStates12vectorEffect(QSvgExtraStates *self) {
  return self->vectorEffect;
}

//  writes the data member bool QSvgExtraStates::vectorEffect
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates12vectorEffect(
    QSvgExtraStates *self,
    bool value) {
  self->vectorEffect = value;
}

//  reads the data member qint8 QSvgExtraStates::imageRendering
extern "C" Q_DECL_EXPORT
qint8 ritual_get_15QSvgExtraStates14imageRendering(QSvgExtraStates *self) {
  return self->imageRendering;
}

//  writes the data member qint8 QSvgExtraStates::imageRendering
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates14imageRendering(
    QSvgExtraStates *self,
    qint8 value) {
  self->imageRendering = value;
}

//  reads the data member bool QSvgExtraStates::inUse
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSvgExtraStates5inUse(QSvgExtraStates *self) {
  return self->inUse;
}

//  writes the data member bool QSvgExtraStates::inUse
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates5inUse(QSvgExtraStates *self, bool value) {
  self->inUse = value;
}

//  reads the data member const QSvgDocument * QSvgExtraStates::m_doc
extern "C" Q_DECL_EXPORT
const QSvgDocument *ritual_get_15QSvgExtraStates5m_doc(
    QSvgExtraStates *self) {
  return self->m_doc;
}

//  writes the data member const QSvgDocument * QSvgExtraStates::m_doc
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgExtraStates5m_doc(
    QSvgExtraStates *self,
    const QSvgDocument *value) {
  self->m_doc = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgExtraStates, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgExtraStates() {
  return new QMetaType(QMetaType::fromType<QSvgExtraStates>());
}
