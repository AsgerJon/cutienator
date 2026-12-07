//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qabstract3dseries_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qabstract3dseries.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qabstract3dseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qcolor.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qabstract3dseries_p.h>
#include <QtGraphs/private/qabstractdataproxy_p.h>
#include <QtGraphs/private/qquickgraphsitem_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 902, as _ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstractDataProxy
inline void QAbstract3DSeriesPrivate::setDataProxy(QAbstractDataProxy *proxy)
{
    Q_Q(QAbstract3DSeries);
    Q_ASSERT(proxy && proxy != m_dataProxy && !proxy->d_func()->series());

    delete m_dataProxy;
    m_dataProxy = proxy;

    proxy->d_func()->setSeries(q); // also sets parent

    if (m_graph) {
        connectGraphAndProxy(m_graph);
        m_graph->markDataDirty();
    }
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 918, as _ZN24QAbstract3DSeriesPrivate8setGraphEP16QQuickGraphsItem
inline void QAbstract3DSeriesPrivate::setGraph(QQuickGraphsItem *graph)
{
    Q_Q(QAbstract3DSeries);
    m_graph = graph;
    q->setParent(graph);
    connectGraphAndProxy(graph);
    markItemLabelDirty();
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 895, as _ZN24QAbstract3DSeriesPrivateD2Ev
inline QAbstract3DSeriesPrivate::~QAbstract3DSeriesPrivate() {}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 879, as _ZN24QAbstract3DSeriesPrivateC1EN17QAbstract3DSeries10SeriesTypeE
inline QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate(QAbstract3DSeries::SeriesType type)
    : m_type(type)
    , m_dataProxy(0)
    , m_visible(true)
    , m_graph(0)
    , m_mesh(QAbstract3DSeries::Mesh::Cube)
    , m_meshSmooth(false)
    , m_colorStyle(QGraphsTheme::ColorStyle::Uniform)
    , m_baseColor(Qt::black)
    , m_singleHighlightColor(Qt::black)
    , m_multiHighlightColor(Qt::black)
    , m_itemLabelDirty(true)
    , m_itemLabelVisible(true)
    , m_lightingMode(QAbstract3DSeries::LightingMode::Shaded)
{}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 897, as _ZNK24QAbstract3DSeriesPrivate9dataProxyEv
inline QAbstractDataProxy *QAbstract3DSeriesPrivate::dataProxy() const
{
    return m_dataProxy;
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 927, as _ZN24QAbstract3DSeriesPrivate18setItemLabelFormatERK7QString
inline void QAbstract3DSeriesPrivate::setItemLabelFormat(const QString &format)
{
    m_itemLabelFormat = format;
    markItemLabelDirty();
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 933, as _ZN24QAbstract3DSeriesPrivate10setVisibleEb
inline void QAbstract3DSeriesPrivate::setVisible(bool visible)
{
    m_visible = visible;
    markItemLabelDirty();
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 939, as _ZN24QAbstract3DSeriesPrivate7setMeshEN17QAbstract3DSeries4MeshE
inline void QAbstract3DSeriesPrivate::setMesh(QAbstract3DSeries::Mesh mesh)
{
    m_mesh = mesh;
    m_changeTracker.meshChanged = true;
    if (m_graph) {
        m_graph->markSeriesVisualsDirty();

        if (m_graph->optimizationHint() == QtGraphs3D::OptimizationHint::Default)
            m_graph->markDataDirty();
    }
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 951, as _ZN24QAbstract3DSeriesPrivate13setMeshSmoothEb
inline void QAbstract3DSeriesPrivate::setMeshSmooth(bool enable)
{
    m_meshSmooth = enable;
    m_changeTracker.meshSmoothChanged = true;
    if (m_graph) {
        m_graph->markSeriesVisualsDirty();

        if (m_graph->optimizationHint() == QtGraphs3D::OptimizationHint::Default)
            m_graph->markDataDirty();
    }
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 963, as _ZN24QAbstract3DSeriesPrivate15setMeshRotationERK11QQuaternion
inline void QAbstract3DSeriesPrivate::setMeshRotation(const QQuaternion &rotation)
{
    m_meshRotation = rotation;
    m_changeTracker.meshRotationChanged = true;
    if (m_graph) {
        m_graph->markSeriesVisualsDirty();

        if (m_graph->optimizationHint() == QtGraphs3D::OptimizationHint::Default)
            m_graph->markDataDirty();
    }
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 975, as _ZN24QAbstract3DSeriesPrivate18setUserDefinedMeshERK7QString
inline void QAbstract3DSeriesPrivate::setUserDefinedMesh(const QString &meshFile)
{
    m_userDefinedMesh = meshFile;
    m_changeTracker.userDefinedMeshChanged = true;
    if (m_graph) {
        m_graph->markSeriesVisualsDirty();

        if (m_graph->optimizationHint() == QtGraphs3D::OptimizationHint::Default)
            m_graph->markDataDirty();
    }
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 987, as _ZN24QAbstract3DSeriesPrivate13setColorStyleEN12QGraphsTheme10ColorStyleE
inline void QAbstract3DSeriesPrivate::setColorStyle(QGraphsTheme::ColorStyle style)
{
    m_colorStyle = style;
    m_changeTracker.colorStyleChanged = true;
    if (m_graph)
        m_graph->markSeriesVisualsDirty();
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 995, as _ZN24QAbstract3DSeriesPrivate12setBaseColorE6QColor
inline void QAbstract3DSeriesPrivate::setBaseColor(QColor color)
{
    m_baseColor = color;
    m_changeTracker.baseColorChanged = true;
    if (m_graph)
        m_graph->markSeriesVisualsDirty();
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 1012, as _ZN24QAbstract3DSeriesPrivate23setSingleHighlightColorE6QColor
inline void QAbstract3DSeriesPrivate::setSingleHighlightColor(QColor color)
{
    m_singleHighlightColor = color;
    m_changeTracker.singleHighlightColorChanged = true;
    if (m_graph)
        m_graph->markSeriesVisualsDirty();
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 1029, as _ZN24QAbstract3DSeriesPrivate22setMultiHighlightColorE6QColor
inline void QAbstract3DSeriesPrivate::setMultiHighlightColor(QColor color)
{
    m_multiHighlightColor = color;
    m_changeTracker.multiHighlightColorChanged = true;
    if (m_graph)
        m_graph->markSeriesVisualsDirty();
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 1054, as _ZN24QAbstract3DSeriesPrivate7setNameERK7QString
inline void QAbstract3DSeriesPrivate::setName(const QString &name)
{
    m_name = name;
    markItemLabelDirty();
    m_changeTracker.nameChanged = true;
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 1061, as _ZN24QAbstract3DSeriesPrivate12resetToThemeERK12QGraphsThemexb
inline void QAbstract3DSeriesPrivate::resetToTheme(const QGraphsTheme &theme, qsizetype seriesIndex, bool force)
{
    Q_Q(QAbstract3DSeries);
    qsizetype themeIndex = seriesIndex;
    if (force || !m_themeTracker.colorStyleOverride) {
        q->setColorStyle(theme.colorStyle());
        m_themeTracker.colorStyleOverride = false;
    }
    if (theme.seriesColors().size() && (force || !m_themeTracker.baseColorOverride)) {
        if (theme.seriesColors().size() <= seriesIndex)
            themeIndex = seriesIndex % theme.seriesColors().size();
        q->setBaseColor(theme.seriesColors().at(themeIndex));
        m_themeTracker.baseColorOverride = false;
    }
    if (theme.seriesGradients().size() && (force || !m_themeTracker.baseGradientOverride)) {
        if (theme.seriesGradients().size() <= seriesIndex)
            themeIndex = seriesIndex % theme.seriesGradients().size();
        q->setBaseGradient(theme.seriesGradients().at(themeIndex));
        m_themeTracker.baseGradientOverride = false;
    }
    if (force || !m_themeTracker.singleHighlightColorOverride) {
        q->setSingleHighlightColor(theme.singleHighlightColor());
        m_themeTracker.singleHighlightColorOverride = false;
    }
    if (force || !m_themeTracker.singleHighlightGradientOverride) {
        q->setSingleHighlightGradient(theme.singleHighlightGradient());
        m_themeTracker.singleHighlightGradientOverride = false;
    }
    if (force || !m_themeTracker.multiHighlightColorOverride) {
        q->setMultiHighlightColor(theme.multiHighlightColor());
        m_themeTracker.multiHighlightColorOverride = false;
    }
    if (force || !m_themeTracker.multiHighlightGradientOverride) {
        q->setMultiHighlightGradient(theme.multiHighlightGradient());
        m_themeTracker.multiHighlightGradientOverride = false;
    }
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 1099, as _ZN24QAbstract3DSeriesPrivate9itemLabelEv
inline QString QAbstract3DSeriesPrivate::itemLabel()
{
    Q_Q(QAbstract3DSeries);
    if (m_itemLabelDirty) {
        QString oldLabel = m_itemLabel;
        if (m_graph && m_visible)
            createItemLabel();
        else
            m_itemLabel = QString();
        m_itemLabelDirty = false;

        if (oldLabel != m_itemLabel)
            emit q->itemLabelChanged(m_itemLabel);
    }

    return m_itemLabel;
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 1117, as _ZN24QAbstract3DSeriesPrivate18markItemLabelDirtyEv
inline void QAbstract3DSeriesPrivate::markItemLabelDirty()
{
    m_itemLabelDirty = true;
    m_changeTracker.itemLabelChanged = true;
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 1123, as _ZN24QAbstract3DSeriesPrivate19setItemLabelVisibleEb
inline void QAbstract3DSeriesPrivate::setItemLabelVisible(bool visible)
{
    m_itemLabelVisible = visible;
    markItemLabelDirty();
    m_changeTracker.itemLabelVisibilityChanged = true;
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 1130, as _ZN24QAbstract3DSeriesPrivate15isUsingGradientEv
inline bool QAbstract3DSeriesPrivate::isUsingGradient()
{
    return m_colorStyle != QGraphsTheme::ColorStyle::Uniform ? true : false;
}

//  from ../qtgraphs/src/graphs3d/data/qabstract3dseries.cpp, line 1046, as _ZN24QAbstract3DSeriesPrivate15setLightingModeEN17QAbstract3DSeries12LightingModeE
inline void QAbstract3DSeriesPrivate::setLightingMode(QAbstract3DSeries::LightingMode lightingMode)
{
    m_lightingMode = lightingMode;
    if (m_graph)
        m_graph->markSeriesVisualsDirty();
    m_changeTracker.lightingModeChanged = true;
}
//  -----------------------------------------------------------------------

//  A QAbstract3DSeriesPrivate that Python can take functions over in. Every QAbstract3DSeriesPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQAbstract3DSeriesPrivateCall0)(const void *, QAbstractDataProxy *, int *);
typedef void (*CuteQAbstract3DSeriesPrivateCall1)(const void *, QQuickGraphsItem *, int *);
typedef void (*CuteQAbstract3DSeriesPrivateCall2)(const void *, QQuickGraphsItem *, int *);
typedef void (*CuteQAbstract3DSeriesPrivateCall3)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAbstract3DSeriesPrivateCall4)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAbstract3DSeriesPrivate : public QAbstract3DSeriesPrivate {
public:
  using QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstractDataProxy")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstract3DSeriesPrivate8setGraphEP16QQuickGraphsItem")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstract3DSeriesPrivate20connectGraphAndProxyEP16QQuickGraphsItem")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstract3DSeriesPrivate15createItemLabelEv")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QAbstract3DSeriesPrivate::setDataProxy(QAbstractDataProxy
  //      *proxy)
  void setDataProxy(QAbstractDataProxy *proxy) override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall0 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall0>(taken[0]);
      call(this, proxy, &handled);
      if (handled) return;
    }
    QAbstract3DSeriesPrivate::setDataProxy(proxy);
  }

  //  void QAbstract3DSeriesPrivate::setGraph(QQuickGraphsItem *graph)
  void setGraph(QQuickGraphsItem *graph) override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall1 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall1>(taken[1]);
      call(this, graph, &handled);
      if (handled) return;
    }
    QAbstract3DSeriesPrivate::setGraph(graph);
  }

  //  void QAbstract3DSeriesPrivate::connectGraphAndProxy(QQuickGraphsItem
  //      *newGraph)
  void connectGraphAndProxy(QQuickGraphsItem *newGraph) override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall2 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall2>(taken[2]);
      call(this, newGraph, &handled);
      if (handled) return;
    }
  }

  //  void QAbstract3DSeriesPrivate::createItemLabel()
  void createItemLabel() override {
    if (taken[3]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall3 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall4 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall4>(taken[4]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAbstract3DSeries *QAbstract3DSeriesPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstract3DSeries *ritual_ZN24QAbstract3DSeriesPrivate6q_funcEv(
    QAbstract3DSeriesPrivate *self) {
  return self->q_func();
}

//  const QAbstract3DSeries *QAbstract3DSeriesPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstract3DSeries *ritual_ZNK24QAbstract3DSeriesPrivate6q_funcEv(
    const QAbstract3DSeriesPrivate *self) {
  return self->q_func();
}

//  QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate(QAbstract3DSeries::Ser
//      iesType type)
extern "C" Q_DECL_EXPORT
QAbstract3DSeriesPrivate *ritual_ZN24QAbstract3DSeriesPrivateC1EN17QAbstract3DSeries10SeriesTypeE(
    QAbstract3DSeries::SeriesType type) {
  return new CuteQAbstract3DSeriesPrivate(type);
}

//  QAbstract3DSeriesPrivate::~QAbstract3DSeriesPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivateD1Ev(
    QAbstract3DSeriesPrivate *self) {
  delete self;
}

//  QAbstractDataProxy *QAbstract3DSeriesPrivate::dataProxy() const
extern "C" Q_DECL_EXPORT
QAbstractDataProxy *ritual_ZNK24QAbstract3DSeriesPrivate9dataProxyEv(
    const QAbstract3DSeriesPrivate *self) {
  return self->dataProxy();
}

//  void QAbstract3DSeriesPrivate::setDataProxy(QAbstractDataProxy *proxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstractDataProxy(
    QAbstract3DSeriesPrivate *self,
    QAbstractDataProxy *proxy) {
  self->setDataProxy(proxy);
}

//  void QAbstract3DSeriesPrivate::setGraph(QQuickGraphsItem *graph)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate8setGraphEP16QQuickGraphsItem(
    QAbstract3DSeriesPrivate *self,
    QQuickGraphsItem *graph) {
  self->setGraph(graph);
}

//  void QAbstract3DSeriesPrivate::connectGraphAndProxy(QQuickGraphsItem
//      *newGraph)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate20connectGraphAndProxyEP16QQuickGraphsItem(
    QAbstract3DSeriesPrivate *self,
    QQuickGraphsItem *newGraph) {
  self->connectGraphAndProxy(newGraph);
}

//  void QAbstract3DSeriesPrivate::createItemLabel()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate15createItemLabelEv(
    QAbstract3DSeriesPrivate *self) {
  self->createItemLabel();
}

//  void QAbstract3DSeriesPrivate::setItemLabelFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate18setItemLabelFormatERK7QString(
    QAbstract3DSeriesPrivate *self,
    const QString *format) {
  self->setItemLabelFormat(*format);
}

//  void QAbstract3DSeriesPrivate::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate10setVisibleEb(
    QAbstract3DSeriesPrivate *self,
    bool visible) {
  self->setVisible(visible);
}

//  void QAbstract3DSeriesPrivate::setMesh(QAbstract3DSeries::Mesh mesh)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate7setMeshEN17QAbstract3DSeries4MeshE(
    QAbstract3DSeriesPrivate *self,
    QAbstract3DSeries::Mesh mesh) {
  self->setMesh(mesh);
}

//  void QAbstract3DSeriesPrivate::setMeshSmooth(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate13setMeshSmoothEb(
    QAbstract3DSeriesPrivate *self,
    bool enable) {
  self->setMeshSmooth(enable);
}

//  void QAbstract3DSeriesPrivate::setMeshRotation(const QQuaternion
//      &rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate15setMeshRotationERK11QQuaternion(
    QAbstract3DSeriesPrivate *self,
    const QQuaternion *rotation) {
  self->setMeshRotation(*rotation);
}

//  void QAbstract3DSeriesPrivate::setUserDefinedMesh(const QString
//      &meshFile)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate18setUserDefinedMeshERK7QString(
    QAbstract3DSeriesPrivate *self,
    const QString *meshFile) {
  self->setUserDefinedMesh(*meshFile);
}

//  void QAbstract3DSeriesPrivate::setColorStyle(QGraphsTheme::ColorStyle
//      style)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate13setColorStyleEN12QGraphsTheme10ColorStyleE(
    QAbstract3DSeriesPrivate *self,
    QGraphsTheme::ColorStyle style) {
  self->setColorStyle(style);
}

//  void QAbstract3DSeriesPrivate::setBaseColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate12setBaseColorE6QColor(
    QAbstract3DSeriesPrivate *self,
    const QColor *color) {
  self->setBaseColor(*color);
}

//  void QAbstract3DSeriesPrivate::setSingleHighlightColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate23setSingleHighlightColorE6QColor(
    QAbstract3DSeriesPrivate *self,
    const QColor *color) {
  self->setSingleHighlightColor(*color);
}

//  void QAbstract3DSeriesPrivate::setMultiHighlightColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate22setMultiHighlightColorE6QColor(
    QAbstract3DSeriesPrivate *self,
    const QColor *color) {
  self->setMultiHighlightColor(*color);
}

//  void QAbstract3DSeriesPrivate::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate7setNameERK7QString(
    QAbstract3DSeriesPrivate *self,
    const QString *name) {
  self->setName(*name);
}

//  void QAbstract3DSeriesPrivate::resetToTheme(const QGraphsTheme &theme,
//      qsizetype seriesIndex, bool force)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate12resetToThemeERK12QGraphsThemexb(
    QAbstract3DSeriesPrivate *self,
    const QGraphsTheme *theme,
    qsizetype seriesIndex,
    bool force) {
  self->resetToTheme(*theme, seriesIndex, force);
}

//  QString QAbstract3DSeriesPrivate::itemLabel()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QAbstract3DSeriesPrivate9itemLabelEv(
    QAbstract3DSeriesPrivate *self) {
  return new QString(self->itemLabel());
}

//  void QAbstract3DSeriesPrivate::markItemLabelDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate18markItemLabelDirtyEv(
    QAbstract3DSeriesPrivate *self) {
  self->markItemLabelDirty();
}

//  bool QAbstract3DSeriesPrivate::itemLabelDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QAbstract3DSeriesPrivate14itemLabelDirtyEv(
    const QAbstract3DSeriesPrivate *self) {
  return self->itemLabelDirty();
}

//  void QAbstract3DSeriesPrivate::setItemLabelVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate19setItemLabelVisibleEb(
    QAbstract3DSeriesPrivate *self,
    bool visible) {
  self->setItemLabelVisible(visible);
}

//  bool QAbstract3DSeriesPrivate::isUsingGradient()
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QAbstract3DSeriesPrivate15isUsingGradientEv(
    QAbstract3DSeriesPrivate *self) {
  return self->isUsingGradient();
}

//  void
//      QAbstract3DSeriesPrivate::setLightingMode(QAbstract3DSeries::Lighting
//      Mode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate15setLightingModeEN17QAbstract3DSeries12LightingModeE(
    QAbstract3DSeriesPrivate *self,
    QAbstract3DSeries::LightingMode mode) {
  self->setLightingMode(mode);
}

//  a Python function taken by a CuteQAbstract3DSeriesPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstract3DSeriesPrivate(
    QAbstract3DSeriesPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstract3DSeriesPrivate *>(self)->take(key, call);
}

//  void QAbstract3DSeriesPrivate::setDataProxy(QAbstractDataProxy *proxy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstractDataProxy(
    QAbstract3DSeriesPrivate *self,
    QAbstractDataProxy *proxy) {
  self->QAbstract3DSeriesPrivate::setDataProxy(proxy);
}

//  void QAbstract3DSeriesPrivate::setGraph(QQuickGraphsItem *graph)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QAbstract3DSeriesPrivate8setGraphEP16QQuickGraphsItem(
    QAbstract3DSeriesPrivate *self,
    QQuickGraphsItem *graph) {
  self->QAbstract3DSeriesPrivate::setGraph(graph);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGui/qbrush.h>

//  reads the data member QAbstract3DSeriesChangeBitField
//      QAbstract3DSeriesPrivate::m_changeTracker
extern "C" Q_DECL_EXPORT
QAbstract3DSeriesChangeBitField *ritual_get_24QAbstract3DSeriesPrivate15m_changeTracker(
    QAbstract3DSeriesPrivate *self) {
  return &self->m_changeTracker;
}

//  writes the data member QAbstract3DSeriesChangeBitField
//      QAbstract3DSeriesPrivate::m_changeTracker
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate15m_changeTracker(
    QAbstract3DSeriesPrivate *self,
    const QAbstract3DSeriesChangeBitField *value) {
  self->m_changeTracker = *value;
}

//  reads the data member QAbstract3DSeriesThemeOverrideBitField
//      QAbstract3DSeriesPrivate::m_themeTracker
extern "C" Q_DECL_EXPORT
QAbstract3DSeriesThemeOverrideBitField *ritual_get_24QAbstract3DSeriesPrivate14m_themeTracker(
    QAbstract3DSeriesPrivate *self) {
  return &self->m_themeTracker;
}

//  writes the data member QAbstract3DSeriesThemeOverrideBitField
//      QAbstract3DSeriesPrivate::m_themeTracker
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate14m_themeTracker(
    QAbstract3DSeriesPrivate *self,
    const QAbstract3DSeriesThemeOverrideBitField *value) {
  self->m_themeTracker = *value;
}

//  reads the data member QAbstract3DSeries::SeriesType
//      QAbstract3DSeriesPrivate::m_type
extern "C" Q_DECL_EXPORT
QAbstract3DSeries::SeriesType ritual_get_24QAbstract3DSeriesPrivate6m_type(
    QAbstract3DSeriesPrivate *self) {
  return self->m_type;
}

//  writes the data member QAbstract3DSeries::SeriesType
//      QAbstract3DSeriesPrivate::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate6m_type(
    QAbstract3DSeriesPrivate *self,
    QAbstract3DSeries::SeriesType value) {
  self->m_type = value;
}

//  reads the data member QString QAbstract3DSeriesPrivate::m_itemLabelFormat
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QAbstract3DSeriesPrivate17m_itemLabelFormat(
    QAbstract3DSeriesPrivate *self) {
  return new QString(self->m_itemLabelFormat);
}

//  writes the data member QString
//      QAbstract3DSeriesPrivate::m_itemLabelFormat
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate17m_itemLabelFormat(
    QAbstract3DSeriesPrivate *self,
    const QString *value) {
  self->m_itemLabelFormat = *value;
}

//  reads the data member QAbstractDataProxy *
//      QAbstract3DSeriesPrivate::m_dataProxy
extern "C" Q_DECL_EXPORT
QAbstractDataProxy *ritual_get_24QAbstract3DSeriesPrivate11m_dataProxy(
    QAbstract3DSeriesPrivate *self) {
  return self->m_dataProxy;
}

//  writes the data member QAbstractDataProxy *
//      QAbstract3DSeriesPrivate::m_dataProxy
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate11m_dataProxy(
    QAbstract3DSeriesPrivate *self,
    QAbstractDataProxy *value) {
  self->m_dataProxy = value;
}

//  reads the data member bool QAbstract3DSeriesPrivate::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAbstract3DSeriesPrivate9m_visible(
    QAbstract3DSeriesPrivate *self) {
  return self->m_visible;
}

//  writes the data member bool QAbstract3DSeriesPrivate::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate9m_visible(
    QAbstract3DSeriesPrivate *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member QQuickGraphsItem *
//      QAbstract3DSeriesPrivate::m_graph
extern "C" Q_DECL_EXPORT
QQuickGraphsItem *ritual_get_24QAbstract3DSeriesPrivate7m_graph(
    QAbstract3DSeriesPrivate *self) {
  return self->m_graph;
}

//  writes the data member QQuickGraphsItem *
//      QAbstract3DSeriesPrivate::m_graph
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate7m_graph(
    QAbstract3DSeriesPrivate *self,
    QQuickGraphsItem *value) {
  self->m_graph = value;
}

//  reads the data member QAbstract3DSeries::Mesh
//      QAbstract3DSeriesPrivate::m_mesh
extern "C" Q_DECL_EXPORT
QAbstract3DSeries::Mesh ritual_get_24QAbstract3DSeriesPrivate6m_mesh(
    QAbstract3DSeriesPrivate *self) {
  return self->m_mesh;
}

//  writes the data member QAbstract3DSeries::Mesh
//      QAbstract3DSeriesPrivate::m_mesh
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate6m_mesh(
    QAbstract3DSeriesPrivate *self,
    QAbstract3DSeries::Mesh value) {
  self->m_mesh = value;
}

//  reads the data member bool QAbstract3DSeriesPrivate::m_meshSmooth
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAbstract3DSeriesPrivate12m_meshSmooth(
    QAbstract3DSeriesPrivate *self) {
  return self->m_meshSmooth;
}

//  writes the data member bool QAbstract3DSeriesPrivate::m_meshSmooth
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate12m_meshSmooth(
    QAbstract3DSeriesPrivate *self,
    bool value) {
  self->m_meshSmooth = value;
}

//  reads the data member QQuaternion
//      QAbstract3DSeriesPrivate::m_meshRotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_24QAbstract3DSeriesPrivate14m_meshRotation(
    QAbstract3DSeriesPrivate *self) {
  return &self->m_meshRotation;
}

//  writes the data member QQuaternion
//      QAbstract3DSeriesPrivate::m_meshRotation
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate14m_meshRotation(
    QAbstract3DSeriesPrivate *self,
    const QQuaternion *value) {
  self->m_meshRotation = *value;
}

//  reads the data member QString QAbstract3DSeriesPrivate::m_userDefinedMesh
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QAbstract3DSeriesPrivate17m_userDefinedMesh(
    QAbstract3DSeriesPrivate *self) {
  return new QString(self->m_userDefinedMesh);
}

//  writes the data member QString
//      QAbstract3DSeriesPrivate::m_userDefinedMesh
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate17m_userDefinedMesh(
    QAbstract3DSeriesPrivate *self,
    const QString *value) {
  self->m_userDefinedMesh = *value;
}

//  reads the data member QGraphsTheme::ColorStyle
//      QAbstract3DSeriesPrivate::m_colorStyle
extern "C" Q_DECL_EXPORT
QGraphsTheme::ColorStyle ritual_get_24QAbstract3DSeriesPrivate12m_colorStyle(
    QAbstract3DSeriesPrivate *self) {
  return self->m_colorStyle;
}

//  writes the data member QGraphsTheme::ColorStyle
//      QAbstract3DSeriesPrivate::m_colorStyle
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate12m_colorStyle(
    QAbstract3DSeriesPrivate *self,
    QGraphsTheme::ColorStyle value) {
  self->m_colorStyle = value;
}

//  reads the data member QColor QAbstract3DSeriesPrivate::m_baseColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_24QAbstract3DSeriesPrivate11m_baseColor(
    QAbstract3DSeriesPrivate *self) {
  return &self->m_baseColor;
}

//  writes the data member QColor QAbstract3DSeriesPrivate::m_baseColor
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate11m_baseColor(
    QAbstract3DSeriesPrivate *self,
    const QColor *value) {
  self->m_baseColor = *value;
}

//  reads the data member QLinearGradient
//      QAbstract3DSeriesPrivate::m_baseGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_24QAbstract3DSeriesPrivate14m_baseGradient(
    QAbstract3DSeriesPrivate *self) {
  return &self->m_baseGradient;
}

//  writes the data member QLinearGradient
//      QAbstract3DSeriesPrivate::m_baseGradient
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate14m_baseGradient(
    QAbstract3DSeriesPrivate *self,
    const QLinearGradient *value) {
  self->m_baseGradient = *value;
}

//  reads the data member QColor
//      QAbstract3DSeriesPrivate::m_singleHighlightColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_24QAbstract3DSeriesPrivate22m_singleHighlightColor(
    QAbstract3DSeriesPrivate *self) {
  return &self->m_singleHighlightColor;
}

//  writes the data member QColor
//      QAbstract3DSeriesPrivate::m_singleHighlightColor
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate22m_singleHighlightColor(
    QAbstract3DSeriesPrivate *self,
    const QColor *value) {
  self->m_singleHighlightColor = *value;
}

//  reads the data member QLinearGradient
//      QAbstract3DSeriesPrivate::m_singleHighlightGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_24QAbstract3DSeriesPrivate25m_singleHighlightGradient(
    QAbstract3DSeriesPrivate *self) {
  return &self->m_singleHighlightGradient;
}

//  writes the data member QLinearGradient
//      QAbstract3DSeriesPrivate::m_singleHighlightGradient
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate25m_singleHighlightGradient(
    QAbstract3DSeriesPrivate *self,
    const QLinearGradient *value) {
  self->m_singleHighlightGradient = *value;
}

//  reads the data member QColor
//      QAbstract3DSeriesPrivate::m_multiHighlightColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_24QAbstract3DSeriesPrivate21m_multiHighlightColor(
    QAbstract3DSeriesPrivate *self) {
  return &self->m_multiHighlightColor;
}

//  writes the data member QColor
//      QAbstract3DSeriesPrivate::m_multiHighlightColor
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate21m_multiHighlightColor(
    QAbstract3DSeriesPrivate *self,
    const QColor *value) {
  self->m_multiHighlightColor = *value;
}

//  reads the data member QLinearGradient
//      QAbstract3DSeriesPrivate::m_multiHighlightGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_24QAbstract3DSeriesPrivate24m_multiHighlightGradient(
    QAbstract3DSeriesPrivate *self) {
  return &self->m_multiHighlightGradient;
}

//  writes the data member QLinearGradient
//      QAbstract3DSeriesPrivate::m_multiHighlightGradient
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate24m_multiHighlightGradient(
    QAbstract3DSeriesPrivate *self,
    const QLinearGradient *value) {
  self->m_multiHighlightGradient = *value;
}

//  reads the data member QString QAbstract3DSeriesPrivate::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QAbstract3DSeriesPrivate6m_name(
    QAbstract3DSeriesPrivate *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QAbstract3DSeriesPrivate::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate6m_name(
    QAbstract3DSeriesPrivate *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QString QAbstract3DSeriesPrivate::m_itemLabel
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QAbstract3DSeriesPrivate11m_itemLabel(
    QAbstract3DSeriesPrivate *self) {
  return new QString(self->m_itemLabel);
}

//  writes the data member QString QAbstract3DSeriesPrivate::m_itemLabel
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate11m_itemLabel(
    QAbstract3DSeriesPrivate *self,
    const QString *value) {
  self->m_itemLabel = *value;
}

//  reads the data member bool QAbstract3DSeriesPrivate::m_itemLabelDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAbstract3DSeriesPrivate16m_itemLabelDirty(
    QAbstract3DSeriesPrivate *self) {
  return self->m_itemLabelDirty;
}

//  writes the data member bool QAbstract3DSeriesPrivate::m_itemLabelDirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate16m_itemLabelDirty(
    QAbstract3DSeriesPrivate *self,
    bool value) {
  self->m_itemLabelDirty = value;
}

//  reads the data member bool QAbstract3DSeriesPrivate::m_itemLabelVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_24QAbstract3DSeriesPrivate18m_itemLabelVisible(
    QAbstract3DSeriesPrivate *self) {
  return self->m_itemLabelVisible;
}

//  writes the data member bool QAbstract3DSeriesPrivate::m_itemLabelVisible
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate18m_itemLabelVisible(
    QAbstract3DSeriesPrivate *self,
    bool value) {
  self->m_itemLabelVisible = value;
}

//  reads the data member QAbstract3DSeries::LightingMode
//      QAbstract3DSeriesPrivate::m_lightingMode
extern "C" Q_DECL_EXPORT
QAbstract3DSeries::LightingMode ritual_get_24QAbstract3DSeriesPrivate14m_lightingMode(
    QAbstract3DSeriesPrivate *self) {
  return self->m_lightingMode;
}

//  writes the data member QAbstract3DSeries::LightingMode
//      QAbstract3DSeriesPrivate::m_lightingMode
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate14m_lightingMode(
    QAbstract3DSeriesPrivate *self,
    QAbstract3DSeries::LightingMode value) {
  self->m_lightingMode = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  the QMetaType of QAbstract3DSeriesPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstract3DSeriesPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstract3DSeriesPrivate>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
