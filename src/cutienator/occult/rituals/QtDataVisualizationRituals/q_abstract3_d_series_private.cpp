//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/qabstract3dseries_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QAbstract3DSeriesPrivate'
//  is pasted in, cut from what the moc of Qt 6.12.0 writes for its header:
//  Qt's library keeps it to itself; added are 2 rituals that lean on what
//  moc writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/qabstract3dseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtDataVisualization/private/qabstract3dseries_p.h>
#include <QtDataVisualization/private/qabstractdataproxy_p.h>
#include <QtDataVisualization/private/abstract3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtDataVisualization__QAbstract3DSeriesPrivate.cpp, line 1, as moc:QAbstract3DSeriesPrivate
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN24QAbstract3DSeriesPrivateE_t {};
} // unnamed namespace

template <> constexpr inline auto QAbstract3DSeriesPrivate::qt_create_metaobjectdata<qt_meta_tag_ZN24QAbstract3DSeriesPrivateE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QAbstract3DSeriesPrivate"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QAbstract3DSeriesPrivate, qt_meta_tag_ZN24QAbstract3DSeriesPrivateE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QAbstract3DSeriesPrivate::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QAbstract3DSeriesPrivateE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QAbstract3DSeriesPrivateE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN24QAbstract3DSeriesPrivateE_t>.metaTypes,
    nullptr
} };

void QAbstract3DSeriesPrivate::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QAbstract3DSeriesPrivate *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QAbstract3DSeriesPrivate::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QAbstract3DSeriesPrivate::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QAbstract3DSeriesPrivateE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int QAbstract3DSeriesPrivate::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 665, as _ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstractDataProxy
inline void QAbstract3DSeriesPrivate::setDataProxy(QAbstractDataProxy *proxy)
{
    Q_ASSERT(proxy && proxy != m_dataProxy && !proxy->d_ptr->series());

    delete m_dataProxy;
    m_dataProxy = proxy;

    proxy->d_ptr->setSeries(q_ptr); // also sets parent

    if (m_controller) {
        connectControllerAndProxy(m_controller);
        m_controller->markDataDirty();
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 680, as _ZN24QAbstract3DSeriesPrivate13setControllerEP20Abstract3DController
inline void QAbstract3DSeriesPrivate::setController(Abstract3DController *controller)
{
    connectControllerAndProxy(controller);
    m_controller = controller;
    q_ptr->setParent(controller);
    markItemLabelDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 656, as _ZN24QAbstract3DSeriesPrivateD0Ev
inline QAbstract3DSeriesPrivate::~QAbstract3DSeriesPrivate()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 637, as _ZN24QAbstract3DSeriesPrivateC1EP17QAbstract3DSeriesNS0_10SeriesTypeE
inline QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate(QAbstract3DSeries *q,
                                                   QAbstract3DSeries::SeriesType type)
    : QObject(0),
      q_ptr(q),
      m_type(type),
      m_dataProxy(0),
      m_visible(true),
      m_controller(0),
      m_mesh(QAbstract3DSeries::MeshCube),
      m_meshSmooth(false),
      m_colorStyle(Q3DTheme::ColorStyleUniform),
      m_baseColor(Qt::black),
      m_singleHighlightColor(Qt::black),
      m_multiHighlightColor(Qt::black),
      m_itemLabelDirty(true),
      m_itemLabelVisible(true)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 660, as _ZNK24QAbstract3DSeriesPrivate9dataProxyEv
inline QAbstractDataProxy *QAbstract3DSeriesPrivate::dataProxy() const
{
    return m_dataProxy;
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 688, as _ZN24QAbstract3DSeriesPrivate18setItemLabelFormatERK7QString
inline void QAbstract3DSeriesPrivate::setItemLabelFormat(const QString &format)
{
    m_itemLabelFormat = format;
    markItemLabelDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 694, as _ZN24QAbstract3DSeriesPrivate10setVisibleEb
inline void QAbstract3DSeriesPrivate::setVisible(bool visible)
{
    m_visible = visible;
    markItemLabelDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 700, as _ZN24QAbstract3DSeriesPrivate7setMeshEN17QAbstract3DSeries4MeshE
inline void QAbstract3DSeriesPrivate::setMesh(QAbstract3DSeries::Mesh mesh)
{
    m_mesh = mesh;
    m_changeTracker.meshChanged = true;
    if (m_controller) {
        m_controller->markSeriesVisualsDirty();

        if (m_controller->optimizationHints().testFlag(QAbstract3DGraph::OptimizationStatic))
            m_controller->markDataDirty();
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 712, as _ZN24QAbstract3DSeriesPrivate13setMeshSmoothEb
inline void QAbstract3DSeriesPrivate::setMeshSmooth(bool enable)
{
    m_meshSmooth = enable;
    m_changeTracker.meshSmoothChanged = true;
    if (m_controller) {
        m_controller->markSeriesVisualsDirty();

        if (m_controller->optimizationHints().testFlag(QAbstract3DGraph::OptimizationStatic))
            m_controller->markDataDirty();
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 724, as _ZN24QAbstract3DSeriesPrivate15setMeshRotationERK11QQuaternion
inline void QAbstract3DSeriesPrivate::setMeshRotation(const QQuaternion &rotation)
{
    m_meshRotation = rotation;
    m_changeTracker.meshRotationChanged = true;
    if (m_controller) {
        m_controller->markSeriesVisualsDirty();

        if (m_controller->optimizationHints().testFlag(QAbstract3DGraph::OptimizationStatic))
            m_controller->markDataDirty();
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 736, as _ZN24QAbstract3DSeriesPrivate18setUserDefinedMeshERK7QString
inline void QAbstract3DSeriesPrivate::setUserDefinedMesh(const QString &meshFile)
{
    m_userDefinedMesh = meshFile;
    m_changeTracker.userDefinedMeshChanged = true;
    if (m_controller) {
        m_controller->markSeriesVisualsDirty();

        if (m_controller->optimizationHints().testFlag(QAbstract3DGraph::OptimizationStatic))
            m_controller->markDataDirty();
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 748, as _ZN24QAbstract3DSeriesPrivate13setColorStyleEN8Q3DTheme10ColorStyleE
inline void QAbstract3DSeriesPrivate::setColorStyle(Q3DTheme::ColorStyle style)
{
    m_colorStyle = style;
    m_changeTracker.colorStyleChanged = true;
    if (m_controller)
        m_controller->markSeriesVisualsDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 756, as _ZN24QAbstract3DSeriesPrivate12setBaseColorERK6QColor
inline void QAbstract3DSeriesPrivate::setBaseColor(const QColor &color)
{
    m_baseColor = color;
    m_changeTracker.baseColorChanged = true;
    if (m_controller)
        m_controller->markSeriesVisualsDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 764, as _ZN24QAbstract3DSeriesPrivate15setBaseGradientERK15QLinearGradient
inline void QAbstract3DSeriesPrivate::setBaseGradient(const QLinearGradient &gradient)
{
    m_baseGradient = gradient;
    m_changeTracker.baseGradientChanged = true;
    if (m_controller)
        m_controller->markSeriesVisualsDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 772, as _ZN24QAbstract3DSeriesPrivate23setSingleHighlightColorERK6QColor
inline void QAbstract3DSeriesPrivate::setSingleHighlightColor(const QColor &color)
{
    m_singleHighlightColor = color;
    m_changeTracker.singleHighlightColorChanged = true;
    if (m_controller)
        m_controller->markSeriesVisualsDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 780, as _ZN24QAbstract3DSeriesPrivate26setSingleHighlightGradientERK15QLinearGradient
inline void QAbstract3DSeriesPrivate::setSingleHighlightGradient(const QLinearGradient &gradient)
{
    m_singleHighlightGradient = gradient;
    m_changeTracker.singleHighlightGradientChanged = true;
    if (m_controller)
        m_controller->markSeriesVisualsDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 788, as _ZN24QAbstract3DSeriesPrivate22setMultiHighlightColorERK6QColor
inline void QAbstract3DSeriesPrivate::setMultiHighlightColor(const QColor &color)
{
    m_multiHighlightColor = color;
    m_changeTracker.multiHighlightColorChanged = true;
    if (m_controller)
        m_controller->markSeriesVisualsDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 796, as _ZN24QAbstract3DSeriesPrivate25setMultiHighlightGradientERK15QLinearGradient
inline void QAbstract3DSeriesPrivate::setMultiHighlightGradient(const QLinearGradient &gradient)
{
    m_multiHighlightGradient = gradient;
    m_changeTracker.multiHighlightGradientChanged = true;
    if (m_controller)
        m_controller->markSeriesVisualsDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 804, as _ZN24QAbstract3DSeriesPrivate7setNameERK7QString
inline void QAbstract3DSeriesPrivate::setName(const QString &name)
{
    m_name = name;
    markItemLabelDirty();
    m_changeTracker.nameChanged = true;
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 811, as _ZN24QAbstract3DSeriesPrivate12resetToThemeERK8Q3DThemeib
inline void QAbstract3DSeriesPrivate::resetToTheme(const Q3DTheme &theme, int seriesIndex, bool force)
{
    int themeIndex = seriesIndex;
    if (force || !m_themeTracker.colorStyleOverride) {
        q_ptr->setColorStyle(theme.colorStyle());
        m_themeTracker.colorStyleOverride = false;
    }
    if (force || !m_themeTracker.baseColorOverride) {
        if (theme.baseColors().size() <= seriesIndex)
            themeIndex = seriesIndex % theme.baseColors().size();
        q_ptr->setBaseColor(theme.baseColors().at(themeIndex));
        m_themeTracker.baseColorOverride = false;
    }
    if (force || !m_themeTracker.baseGradientOverride) {
        if (theme.baseGradients().size() <= seriesIndex)
            themeIndex = seriesIndex % theme.baseGradients().size();
        q_ptr->setBaseGradient(theme.baseGradients().at(themeIndex));
        m_themeTracker.baseGradientOverride = false;
    }
    if (force || !m_themeTracker.singleHighlightColorOverride) {
        q_ptr->setSingleHighlightColor(theme.singleHighlightColor());
        m_themeTracker.singleHighlightColorOverride = false;
    }
    if (force || !m_themeTracker.singleHighlightGradientOverride) {
        q_ptr->setSingleHighlightGradient(theme.singleHighlightGradient());
        m_themeTracker.singleHighlightGradientOverride = false;
    }
    if (force || !m_themeTracker.multiHighlightColorOverride) {
        q_ptr->setMultiHighlightColor(theme.multiHighlightColor());
        m_themeTracker.multiHighlightColorOverride = false;
    }
    if (force || !m_themeTracker.multiHighlightGradientOverride) {
        q_ptr->setMultiHighlightGradient(theme.multiHighlightGradient());
        m_themeTracker.multiHighlightGradientOverride = false;
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 848, as _ZN24QAbstract3DSeriesPrivate9itemLabelEv
inline QString QAbstract3DSeriesPrivate::itemLabel()
{
    if (m_itemLabelDirty) {
        QString oldLabel = m_itemLabel;
        if (m_controller && m_visible)
            createItemLabel();
        else
            m_itemLabel = QString();
        m_itemLabelDirty = false;

        if (oldLabel != m_itemLabel)
            emit q_ptr->itemLabelChanged(m_itemLabel);
    }

    return m_itemLabel;
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 865, as _ZN24QAbstract3DSeriesPrivate18markItemLabelDirtyEv
inline void QAbstract3DSeriesPrivate::markItemLabelDirty()
{
    m_itemLabelDirty = true;
    m_changeTracker.itemLabelChanged = true;
    if (m_controller)
        m_controller->markSeriesVisualsDirty();
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstract3dseries.cpp, line 873, as _ZN24QAbstract3DSeriesPrivate19setItemLabelVisibleEb
inline void QAbstract3DSeriesPrivate::setItemLabelVisible(bool visible)
{
    m_itemLabelVisible = visible;
    markItemLabelDirty();
    m_changeTracker.itemLabelVisibilityChanged = true;
}
//  -----------------------------------------------------------------------

//  A QAbstract3DSeriesPrivate that Python can take functions over in. Every QAbstract3DSeriesPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQAbstract3DSeriesPrivateCall0)(const void *, QAbstractDataProxy *, int *);
typedef void (*CuteQAbstract3DSeriesPrivateCall1)(const void *, Abstract3DController *, int *);
typedef void (*CuteQAbstract3DSeriesPrivateCall2)(const void *, Abstract3DController *, int *);
typedef void (*CuteQAbstract3DSeriesPrivateCall3)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstract3DSeriesPrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstract3DSeriesPrivateCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstract3DSeriesPrivateCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstract3DSeriesPrivateCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstract3DSeriesPrivateCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstract3DSeriesPrivateCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstract3DSeriesPrivateCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstract3DSeriesPrivate : public QAbstract3DSeriesPrivate {
public:
  using QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstractDataProxy")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstract3DSeriesPrivate13setControllerEP20Abstract3DController")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstract3DSeriesPrivate25connectControllerAndProxyEP20Abstract3DController")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstract3DSeriesPrivate15createItemLabelEv")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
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

  //  void QAbstract3DSeriesPrivate::setController(Abstract3DController
  //      *controller)
  void setController(Abstract3DController *controller) override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall1 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall1>(taken[1]);
      call(this, controller, &handled);
      if (handled) return;
    }
    QAbstract3DSeriesPrivate::setController(controller);
  }

  //  void QAbstract3DSeriesPrivate::connectControllerAndProxy(Abstract3DCo
  //      ntroller *newController)
  void connectControllerAndProxy(
      Abstract3DController *newController) override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall2 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall2>(taken[2]);
      call(this, newController, &handled);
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

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall4 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall4>(taken[4]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall5 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall5>(taken[5]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall6 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall7 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall8 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall9 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQAbstract3DSeriesPrivateCall10 call = reinterpret_cast<CuteQAbstract3DSeriesPrivateCall10>(taken[10]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QAbstract3DSeriesPrivate::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QAbstract3DSeriesPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstract3DSeriesPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QAbstract3DSeriesPrivate10metaObjectEv(
    const QAbstract3DSeriesPrivate *self) {
  return self->metaObject();
}

//  void *QAbstract3DSeriesPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QAbstract3DSeriesPrivate11qt_metacastEPKc(
    QAbstract3DSeriesPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstract3DSeriesPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QAbstract3DSeriesPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstract3DSeriesPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstract3DSeriesPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QAbstract3DSeriesPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstract3DSeriesPrivate::tr(s, c, n));
}

//  QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate(QAbstract3DSeries *q,
//      QAbstract3DSeries::SeriesType type)
extern "C" Q_DECL_EXPORT
QAbstract3DSeriesPrivate *ritual_ZN24QAbstract3DSeriesPrivateC1EP17QAbstract3DSeriesNS0_10SeriesTypeE(
    QAbstract3DSeries *q,
    QAbstract3DSeries::SeriesType type) {
  return new CuteQAbstract3DSeriesPrivate(q, type);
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

//  void QAbstract3DSeriesPrivate::setController(Abstract3DController
//      *controller)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate13setControllerEP20Abstract3DController(
    QAbstract3DSeriesPrivate *self,
    Abstract3DController *controller) {
  self->setController(controller);
}

//  void
//      QAbstract3DSeriesPrivate::connectControllerAndProxy(Abstract3DControl
//      ler *newController)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate25connectControllerAndProxyEP20Abstract3DController(
    QAbstract3DSeriesPrivate *self,
    Abstract3DController *newController) {
  self->connectControllerAndProxy(newController);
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

//  void QAbstract3DSeriesPrivate::setColorStyle(Q3DTheme::ColorStyle style)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate13setColorStyleEN8Q3DTheme10ColorStyleE(
    QAbstract3DSeriesPrivate *self,
    Q3DTheme::ColorStyle style) {
  self->setColorStyle(style);
}

//  void QAbstract3DSeriesPrivate::setBaseColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate12setBaseColorERK6QColor(
    QAbstract3DSeriesPrivate *self,
    const QColor *color) {
  self->setBaseColor(*color);
}

//  void QAbstract3DSeriesPrivate::setBaseGradient(const QLinearGradient
//      &gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate15setBaseGradientERK15QLinearGradient(
    QAbstract3DSeriesPrivate *self,
    const QLinearGradient *gradient) {
  self->setBaseGradient(*gradient);
}

//  void QAbstract3DSeriesPrivate::setSingleHighlightColor(const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate23setSingleHighlightColorERK6QColor(
    QAbstract3DSeriesPrivate *self,
    const QColor *color) {
  self->setSingleHighlightColor(*color);
}

//  void QAbstract3DSeriesPrivate::setSingleHighlightGradient(const
//      QLinearGradient &gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate26setSingleHighlightGradientERK15QLinearGradient(
    QAbstract3DSeriesPrivate *self,
    const QLinearGradient *gradient) {
  self->setSingleHighlightGradient(*gradient);
}

//  void QAbstract3DSeriesPrivate::setMultiHighlightColor(const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate22setMultiHighlightColorERK6QColor(
    QAbstract3DSeriesPrivate *self,
    const QColor *color) {
  self->setMultiHighlightColor(*color);
}

//  void QAbstract3DSeriesPrivate::setMultiHighlightGradient(const
//      QLinearGradient &gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate25setMultiHighlightGradientERK15QLinearGradient(
    QAbstract3DSeriesPrivate *self,
    const QLinearGradient *gradient) {
  self->setMultiHighlightGradient(*gradient);
}

//  void QAbstract3DSeriesPrivate::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate7setNameERK7QString(
    QAbstract3DSeriesPrivate *self,
    const QString *name) {
  self->setName(*name);
}

//  void QAbstract3DSeriesPrivate::resetToTheme(const Q3DTheme &theme, int
//      seriesIndex, bool force)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstract3DSeriesPrivate12resetToThemeERK8Q3DThemeib(
    QAbstract3DSeriesPrivate *self,
    const Q3DTheme *theme,
    int seriesIndex,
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

//  a Python function taken by a CuteQAbstract3DSeriesPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstract3DSeriesPrivate(
    QAbstract3DSeriesPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstract3DSeriesPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstract3DSeriesPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstract3DSeriesPrivate() {
  return &QAbstract3DSeriesPrivate::staticMetaObject;
}

//  void QAbstract3DSeriesPrivate::setDataProxy(QAbstractDataProxy *proxy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstractDataProxy(
    QAbstract3DSeriesPrivate *self,
    QAbstractDataProxy *proxy) {
  self->QAbstract3DSeriesPrivate::setDataProxy(proxy);
}

//  void QAbstract3DSeriesPrivate::setController(Abstract3DController
//      *controller)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QAbstract3DSeriesPrivate13setControllerEP20Abstract3DController(
    QAbstract3DSeriesPrivate *self,
    Abstract3DController *controller) {
  self->QAbstract3DSeriesPrivate::setController(controller);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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

//  reads the data member QAbstract3DSeries * QAbstract3DSeriesPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QAbstract3DSeries *ritual_get_24QAbstract3DSeriesPrivate5q_ptr(
    QAbstract3DSeriesPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QAbstract3DSeries *
//      QAbstract3DSeriesPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate5q_ptr(
    QAbstract3DSeriesPrivate *self,
    QAbstract3DSeries *value) {
  self->q_ptr = value;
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

//  reads the data member Abstract3DController *
//      QAbstract3DSeriesPrivate::m_controller
extern "C" Q_DECL_EXPORT
Abstract3DController *ritual_get_24QAbstract3DSeriesPrivate12m_controller(
    QAbstract3DSeriesPrivate *self) {
  return self->m_controller;
}

//  writes the data member Abstract3DController *
//      QAbstract3DSeriesPrivate::m_controller
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate12m_controller(
    QAbstract3DSeriesPrivate *self,
    Abstract3DController *value) {
  self->m_controller = value;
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

//  reads the data member Q3DTheme::ColorStyle
//      QAbstract3DSeriesPrivate::m_colorStyle
extern "C" Q_DECL_EXPORT
Q3DTheme::ColorStyle ritual_get_24QAbstract3DSeriesPrivate12m_colorStyle(
    QAbstract3DSeriesPrivate *self) {
  return self->m_colorStyle;
}

//  writes the data member Q3DTheme::ColorStyle
//      QAbstract3DSeriesPrivate::m_colorStyle
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstract3DSeriesPrivate12m_colorStyle(
    QAbstract3DSeriesPrivate *self,
    Q3DTheme::ColorStyle value) {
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
