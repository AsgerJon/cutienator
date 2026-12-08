//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapecurverenderer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapecurverenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsggradientcache_p.h>
#include <QtQuick/private/qsgtransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#include <QtGui/qpen.h>
#include <QtGui/qpainterpath.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquadpath_p.h>
#include <QtQuick/private/qsgcurveabstractnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  bool QQuickShapeCurveRenderer::PathData::isFillVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QQuickShapeCurveRenderer8PathData13isFillVisibleEv(
    const QQuickShapeCurveRenderer::PathData *self) {
  return self->isFillVisible();
}

//  bool QQuickShapeCurveRenderer::PathData::isStrokeVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QQuickShapeCurveRenderer8PathData15isStrokeVisibleEv(
    const QQuickShapeCurveRenderer::PathData *self) {
  return self->isStrokeVisible();
}

//  QQuickShapeCurveRenderer::PathData::PathData()
extern "C" Q_DECL_EXPORT
QQuickShapeCurveRenderer::PathData *ritual_ZN24QQuickShapeCurveRenderer8PathDataC1Ev() {
  return new QQuickShapeCurveRenderer::PathData();
}

//  reads the data member QGradient::Type
//      QQuickShapeCurveRenderer::PathData::gradientType
extern "C" Q_DECL_EXPORT
QGradient::Type ritual_get_24QQuickShapeCurveRenderer8PathData12gradientType(
    QQuickShapeCurveRenderer::PathData *self) {
  return self->gradientType;
}

//  writes the data member QGradient::Type
//      QQuickShapeCurveRenderer::PathData::gradientType
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData12gradientType(
    QQuickShapeCurveRenderer::PathData *self,
    QGradient::Type value) {
  self->gradientType = value;
}

//  reads the data member QSGGradientCache::GradientDesc
//      QQuickShapeCurveRenderer::PathData::gradient
extern "C" Q_DECL_EXPORT
QSGGradientCache::GradientDesc *ritual_get_24QQuickShapeCurveRenderer8PathData8gradient(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->gradient;
}

//  writes the data member QSGGradientCache::GradientDesc
//      QQuickShapeCurveRenderer::PathData::gradient
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData8gradient(
    QQuickShapeCurveRenderer::PathData *self,
    const QSGGradientCache::GradientDesc *value) {
  self->gradient = *value;
}

//  reads the data member QGradient::Type
//      QQuickShapeCurveRenderer::PathData::strokeGradientType
extern "C" Q_DECL_EXPORT
QGradient::Type ritual_get_24QQuickShapeCurveRenderer8PathData18strokeGradientType(
    QQuickShapeCurveRenderer::PathData *self) {
  return self->strokeGradientType;
}

//  writes the data member QGradient::Type
//      QQuickShapeCurveRenderer::PathData::strokeGradientType
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData18strokeGradientType(
    QQuickShapeCurveRenderer::PathData *self,
    QGradient::Type value) {
  self->strokeGradientType = value;
}

//  reads the data member QSGGradientCache::GradientDesc
//      QQuickShapeCurveRenderer::PathData::strokeGradient
extern "C" Q_DECL_EXPORT
QSGGradientCache::GradientDesc *ritual_get_24QQuickShapeCurveRenderer8PathData14strokeGradient(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->strokeGradient;
}

//  writes the data member QSGGradientCache::GradientDesc
//      QQuickShapeCurveRenderer::PathData::strokeGradient
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData14strokeGradient(
    QQuickShapeCurveRenderer::PathData *self,
    const QSGGradientCache::GradientDesc *value) {
  self->strokeGradient = *value;
}

//  reads the data member QSGTransform
//      QQuickShapeCurveRenderer::PathData::fillTransform
extern "C" Q_DECL_EXPORT
QSGTransform *ritual_get_24QQuickShapeCurveRenderer8PathData13fillTransform(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->fillTransform;
}

//  writes the data member QSGTransform
//      QQuickShapeCurveRenderer::PathData::fillTransform
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData13fillTransform(
    QQuickShapeCurveRenderer::PathData *self,
    const QSGTransform *value) {
  self->fillTransform = *value;
}

//  reads the data member QColor
//      QQuickShapeCurveRenderer::PathData::fillColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_24QQuickShapeCurveRenderer8PathData9fillColor(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->fillColor;
}

//  writes the data member QColor
//      QQuickShapeCurveRenderer::PathData::fillColor
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData9fillColor(
    QQuickShapeCurveRenderer::PathData *self,
    const QColor *value) {
  self->fillColor = *value;
}

//  reads the data member Qt::FillRule
//      QQuickShapeCurveRenderer::PathData::fillRule
extern "C" Q_DECL_EXPORT
Qt::FillRule ritual_get_24QQuickShapeCurveRenderer8PathData8fillRule(
    QQuickShapeCurveRenderer::PathData *self) {
  return self->fillRule;
}

//  writes the data member Qt::FillRule
//      QQuickShapeCurveRenderer::PathData::fillRule
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData8fillRule(
    QQuickShapeCurveRenderer::PathData *self,
    Qt::FillRule value) {
  self->fillRule = value;
}

//  reads the data member QPen QQuickShapeCurveRenderer::PathData::pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_24QQuickShapeCurveRenderer8PathData3pen(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->pen;
}

//  writes the data member QPen QQuickShapeCurveRenderer::PathData::pen
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData3pen(
    QQuickShapeCurveRenderer::PathData *self,
    const QPen *value) {
  self->pen = *value;
}

//  reads the data member bool
//      QQuickShapeCurveRenderer::PathData::validPenWidth
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickShapeCurveRenderer8PathData13validPenWidth(
    QQuickShapeCurveRenderer::PathData *self) {
  return self->validPenWidth;
}

//  writes the data member bool
//      QQuickShapeCurveRenderer::PathData::validPenWidth
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData13validPenWidth(
    QQuickShapeCurveRenderer::PathData *self,
    bool value) {
  self->validPenWidth = value;
}

//  reads the data member int QQuickShapeCurveRenderer::PathData::m_dirty
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuickShapeCurveRenderer8PathData7m_dirty(
    QQuickShapeCurveRenderer::PathData *self) {
  return self->m_dirty;
}

//  writes the data member int QQuickShapeCurveRenderer::PathData::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData7m_dirty(
    QQuickShapeCurveRenderer::PathData *self,
    int value) {
  self->m_dirty = value;
}

//  reads the data member QQuickShapePath::PathHints
//      QQuickShapeCurveRenderer::PathData::pathHints
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuickShapeCurveRenderer8PathData9pathHints(
    QQuickShapeCurveRenderer::PathData *self) {
  return static_cast<int>(self->pathHints.toInt());
}

//  writes the data member QQuickShapePath::PathHints
//      QQuickShapeCurveRenderer::PathData::pathHints
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData9pathHints(
    QQuickShapeCurveRenderer::PathData *self,
    int value) {
  self->pathHints = QFlags<QQuickShapePath::PathHint>::fromInt(value);
}

//  reads the data member QPainterPath
//      QQuickShapeCurveRenderer::PathData::originalPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_24QQuickShapeCurveRenderer8PathData12originalPath(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->originalPath;
}

//  writes the data member QPainterPath
//      QQuickShapeCurveRenderer::PathData::originalPath
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData12originalPath(
    QQuickShapeCurveRenderer::PathData *self,
    const QPainterPath *value) {
  self->originalPath = *value;
}

//  reads the data member QQuadPath QQuickShapeCurveRenderer::PathData::path
extern "C" Q_DECL_EXPORT
QQuadPath *ritual_get_24QQuickShapeCurveRenderer8PathData4path(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->path;
}

//  writes the data member QQuadPath QQuickShapeCurveRenderer::PathData::path
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData4path(
    QQuickShapeCurveRenderer::PathData *self,
    const QQuadPath *value) {
  self->path = *value;
}

//  reads the data member QQuadPath
//      QQuickShapeCurveRenderer::PathData::fillPath
extern "C" Q_DECL_EXPORT
QQuadPath *ritual_get_24QQuickShapeCurveRenderer8PathData8fillPath(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->fillPath;
}

//  writes the data member QQuadPath
//      QQuickShapeCurveRenderer::PathData::fillPath
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData8fillPath(
    QQuickShapeCurveRenderer::PathData *self,
    const QQuadPath *value) {
  self->fillPath = *value;
}

//  reads the data member NodeList
//      QQuickShapeCurveRenderer::PathData::fillNodes
extern "C" Q_DECL_EXPORT
QList<QSGCurveAbstractNode *> *ritual_get_24QQuickShapeCurveRenderer8PathData9fillNodes(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->fillNodes;
}

//  writes the data member NodeList
//      QQuickShapeCurveRenderer::PathData::fillNodes
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData9fillNodes(
    QQuickShapeCurveRenderer::PathData *self,
    const QList<QSGCurveAbstractNode *> *value) {
  self->fillNodes = *value;
}

//  reads the data member NodeList
//      QQuickShapeCurveRenderer::PathData::strokeNodes
extern "C" Q_DECL_EXPORT
QList<QSGCurveAbstractNode *> *ritual_get_24QQuickShapeCurveRenderer8PathData11strokeNodes(
    QQuickShapeCurveRenderer::PathData *self) {
  return &self->strokeNodes;
}

//  writes the data member NodeList
//      QQuickShapeCurveRenderer::PathData::strokeNodes
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData11strokeNodes(
    QQuickShapeCurveRenderer::PathData *self,
    const QList<QSGCurveAbstractNode *> *value) {
  self->strokeNodes = *value;
}

//  reads the data member QQuickShapeCurveRunnable *
//      QQuickShapeCurveRenderer::PathData::currentRunner
extern "C" Q_DECL_EXPORT
QQuickShapeCurveRunnable *ritual_get_24QQuickShapeCurveRenderer8PathData13currentRunner(
    QQuickShapeCurveRenderer::PathData *self) {
  return self->currentRunner;
}

//  writes the data member QQuickShapeCurveRunnable *
//      QQuickShapeCurveRenderer::PathData::currentRunner
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData13currentRunner(
    QQuickShapeCurveRenderer::PathData *self,
    QQuickShapeCurveRunnable *value) {
  self->currentRunner = value;
}

//  reads the data member QQuickItem *
//      QQuickShapeCurveRenderer::PathData::fillTextureProviderItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_24QQuickShapeCurveRenderer8PathData23fillTextureProviderItem(
    QQuickShapeCurveRenderer::PathData *self) {
  return self->fillTextureProviderItem;
}

//  writes the data member QQuickItem *
//      QQuickShapeCurveRenderer::PathData::fillTextureProviderItem
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRenderer8PathData23fillTextureProviderItem(
    QQuickShapeCurveRenderer::PathData *self,
    QQuickItem *value) {
  self->fillTextureProviderItem = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQuickShapeCurveRenderer::PathData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickShapeCurveRenderer::PathData> *ritual_list_make_QQuickShapeCurveRenderer__PathData() {
  return new QList<QQuickShapeCurveRenderer::PathData>();
}

//  void QList<QQuickShapeCurveRenderer::PathData>::append(const
//      QQuickShapeCurveRenderer::PathData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickShapeCurveRenderer__PathData(
    QList<QQuickShapeCurveRenderer::PathData> *self,
    const QQuickShapeCurveRenderer::PathData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickShapeCurveRenderer::PathData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickShapeCurveRenderer__PathData(
    const QList<QQuickShapeCurveRenderer::PathData> *self) {
  return self->size();
}

//  const QQuickShapeCurveRenderer::PathData
//      &QList<QQuickShapeCurveRenderer::PathData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickShapeCurveRenderer::PathData *ritual_list_at_QQuickShapeCurveRenderer__PathData(
    const QList<QQuickShapeCurveRenderer::PathData> *self,
    long long index) {
  return new QQuickShapeCurveRenderer::PathData(self->at(index));
}

//  QList<QQuickShapeCurveRenderer::PathData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickShapeCurveRenderer__PathData(
    QList<QQuickShapeCurveRenderer::PathData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickShapeCurveRenderer::PathData::~PathData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickShapeCurveRenderer8PathDataD1Ev(
    QQuickShapeCurveRenderer::PathData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickShapeCurveRenderer::PathData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShapeCurveRenderer_PathData() {
  return new QMetaType(QMetaType::fromType<QQuickShapeCurveRenderer::PathData>());
}

//  the QMetaType of QList<QQuickShapeCurveRenderer::PathData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickShapeCurveRenderer__PathData() {
  return new QMetaType(QMetaType::fromType<QList<QQuickShapeCurveRenderer::PathData>>());
}

//  the QMetaSequence of QList<QQuickShapeCurveRenderer::PathData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickShapeCurveRenderer__PathData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickShapeCurveRenderer::PathData>>());
}
