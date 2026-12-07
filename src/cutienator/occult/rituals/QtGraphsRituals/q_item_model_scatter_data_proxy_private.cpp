//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qitemmodelscatterdataproxy_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qitemmodelscatterdataproxy.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qitemmodelscatterdataproxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qscatter3dseries_p.h>
#include <QtGraphs/private/scatteritemmodelhandler_p.h>
#include <QtGui/qquaternion.h>
#include <QtGraphs/private/qabstract3daxis_p.h>
#include <QtGraphs/private/qscatter3dseries_p.h>
#include <QtGraphs/private/qscatterdataproxy_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#include <QtGraphs/private/qitemmodelscatterdataproxy_p.h>
#include <QtGraphs/private/scatteritemmodelhandler_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#include <QtGraphs/private/abstractitemmodelhandler_p.h>
#include <QtGraphs/private/qabstract3dseries_p.h>
#include <QtGraphs/private/qabstractdataproxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs3d/data/scatteritemmodelhandler.cpp, line 27, as _ZN23ScatterItemModelHandlerC1EP26QItemModelScatterDataProxyP7QObject
inline ScatterItemModelHandler::ScatterItemModelHandler(QItemModelScatterDataProxy *proxy, QObject *parent)
    : AbstractItemModelHandler(parent)
    , m_proxy(proxy)
    , m_proxyArray(0)
    , m_xPosRole(noRoleIndex)
    , m_yPosRole(noRoleIndex)
    , m_zPosRole(noRoleIndex)
    , m_rotationRole(noRoleIndex)
    , m_scaleRole(noRoleIndex)
    , m_haveXPosPattern(false)
    , m_haveYPosPattern(false)
    , m_haveZPosPattern(false)
    , m_haveRotationPattern(false)
    , m_haveScalePattern(false)
{}

//  from ../qtgraphs/src/graphs3d/data/qscatterdataproxy.cpp, line 488, as _ZN24QScatterDataProxyPrivate9setSeriesEP17QAbstract3DSeries
inline void QScatterDataProxyPrivate::setSeries(QAbstract3DSeries *series)
{
    Q_Q(QScatterDataProxy);
    QAbstractDataProxyPrivate::setSeries(series);
    QScatter3DSeries *scatterSeries = static_cast<QScatter3DSeries *>(series);
    emit q->seriesChanged(scatterSeries);
}

//  from ../qtgraphs/src/graphs3d/data/qscatterdataproxy.cpp, line 329, as _ZN24QScatterDataProxyPrivateC2Ev
inline QScatterDataProxyPrivate::QScatterDataProxyPrivate()
    : QAbstractDataProxyPrivate(QAbstractDataProxy::DataType::Scatter)
{}

//  from ../qtgraphs/src/graphs3d/data/qscatterdataproxy.cpp, line 333, as _ZN24QScatterDataProxyPrivateD2Ev
inline QScatterDataProxyPrivate::~QScatterDataProxyPrivate() {}

//  from ../qtgraphs/src/graphs3d/data/qitemmodelscatterdataproxy.cpp, line 879, as _ZN33QItemModelScatterDataProxyPrivateD2Ev
inline QItemModelScatterDataProxyPrivate::~QItemModelScatterDataProxyPrivate()
{
    delete m_itemModelHandler;
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 10, as _ZN24AbstractItemModelHandlerC2EP7QObject
inline AbstractItemModelHandler::AbstractItemModelHandler(QObject *parent)
    : QObject(parent)
    , resolvePending(0)
    , m_fullReset(true)
{
    m_resolveTimer.setSingleShot(true);
    QObject::connect(&m_resolveTimer,
                     &QTimer::timeout,
                     this,
                     &AbstractItemModelHandler::handlePendingResolve);
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 22, as _ZN24AbstractItemModelHandlerD2Ev
inline AbstractItemModelHandler::~AbstractItemModelHandler() {}

//  from ../qtgraphs/src/graphs3d/data/qabstractdataproxy.cpp, line 89, as _ZN25QAbstractDataProxyPrivate9setSeriesEP17QAbstract3DSeries
inline void QAbstractDataProxyPrivate::setSeries(QAbstract3DSeries *series)
{
    Q_Q(QAbstractDataProxy);
    q->setParent(series);
    m_series = series;
}

//  from ../qtgraphs/src/graphs3d/data/qabstractdataproxy.cpp, line 82, as _ZN25QAbstractDataProxyPrivateC2EN18QAbstractDataProxy8DataTypeE
inline QAbstractDataProxyPrivate::QAbstractDataProxyPrivate(QAbstractDataProxy::DataType type)
    : m_type(type)
    , m_series(0)
{}

//  from ../qtgraphs/src/graphs3d/data/qabstractdataproxy.cpp, line 87, as _ZN25QAbstractDataProxyPrivateD2Ev
inline QAbstractDataProxyPrivate::~QAbstractDataProxyPrivate() {}
//  -----------------------------------------------------------------------

//  A QItemModelScatterDataProxyPrivate that Python can take functions over in. Every QItemModelScatterDataProxyPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQItemModelScatterDataProxyPrivateCall0)(const void *, QAbstract3DSeries *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQItemModelScatterDataProxyPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQItemModelScatterDataProxyPrivate : public QItemModelScatterDataProxyPrivate {
public:
  using QItemModelScatterDataProxyPrivate::QItemModelScatterDataProxyPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN25QAbstractDataProxyPrivate9setSeriesEP17QAbstract3DSeries")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QScatterDataProxyPrivate::setSeries(QAbstract3DSeries *series)
  void setSeries(QAbstract3DSeries *series) override {
    if (taken[0]) {
      int handled = 0;
      CuteQItemModelScatterDataProxyPrivateCall0 call = reinterpret_cast<CuteQItemModelScatterDataProxyPrivateCall0>(taken[0]);
      call(this, series, &handled);
      if (handled) return;
    }
    QScatterDataProxyPrivate::setSeries(series);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQItemModelScatterDataProxyPrivateCall1 call = reinterpret_cast<CuteQItemModelScatterDataProxyPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QItemModelScatterDataProxy *QItemModelScatterDataProxyPrivate::q_func()
extern "C" Q_DECL_EXPORT
QItemModelScatterDataProxy *ritual_ZN33QItemModelScatterDataProxyPrivate6q_funcEv(
    QItemModelScatterDataProxyPrivate *self) {
  return self->q_func();
}

//  const QItemModelScatterDataProxy
//      *QItemModelScatterDataProxyPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QItemModelScatterDataProxy *ritual_ZNK33QItemModelScatterDataProxyPrivate6q_funcEv(
    const QItemModelScatterDataProxyPrivate *self) {
  return self->q_func();
}

//  QItemModelScatterDataProxyPrivate::~QItemModelScatterDataProxyPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QItemModelScatterDataProxyPrivateD1Ev(
    QItemModelScatterDataProxyPrivate *self) {
  delete self;
}

//  a Python function taken by a CuteQItemModelScatterDataProxyPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QItemModelScatterDataProxyPrivate(
    QItemModelScatterDataProxyPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQItemModelScatterDataProxyPrivate *>(self)->take(key, call);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtCore/qstring.h>
#include <QtCore/qregularexpression.h>

//  reads the data member ScatterItemModelHandler *
//      QItemModelScatterDataProxyPrivate::m_itemModelHandler
extern "C" Q_DECL_EXPORT
ScatterItemModelHandler *ritual_get_33QItemModelScatterDataProxyPrivate18m_itemModelHandler(
    QItemModelScatterDataProxyPrivate *self) {
  return self->m_itemModelHandler;
}

//  writes the data member ScatterItemModelHandler *
//      QItemModelScatterDataProxyPrivate::m_itemModelHandler
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate18m_itemModelHandler(
    QItemModelScatterDataProxyPrivate *self,
    ScatterItemModelHandler *value) {
  self->m_itemModelHandler = value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_xPosRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate10m_xPosRole(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_xPosRole);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_xPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate10m_xPosRole(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_xPosRole = *value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_yPosRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate10m_yPosRole(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_yPosRole);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_yPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate10m_yPosRole(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_yPosRole = *value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_zPosRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate10m_zPosRole(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_zPosRole);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_zPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate10m_zPosRole(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_zPosRole = *value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_rotationRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate14m_rotationRole(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_rotationRole);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_rotationRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate14m_rotationRole(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_rotationRole = *value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_scaleRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate11m_scaleRole(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_scaleRole);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_scaleRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate11m_scaleRole(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_scaleRole = *value;
}

//  reads the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_xPosRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelScatterDataProxyPrivate17m_xPosRolePattern(
    QItemModelScatterDataProxyPrivate *self) {
  return &self->m_xPosRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_xPosRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate17m_xPosRolePattern(
    QItemModelScatterDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_xPosRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_yPosRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelScatterDataProxyPrivate17m_yPosRolePattern(
    QItemModelScatterDataProxyPrivate *self) {
  return &self->m_yPosRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_yPosRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate17m_yPosRolePattern(
    QItemModelScatterDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_yPosRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_zPosRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelScatterDataProxyPrivate17m_zPosRolePattern(
    QItemModelScatterDataProxyPrivate *self) {
  return &self->m_zPosRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_zPosRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate17m_zPosRolePattern(
    QItemModelScatterDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_zPosRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_rotationRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelScatterDataProxyPrivate21m_rotationRolePattern(
    QItemModelScatterDataProxyPrivate *self) {
  return &self->m_rotationRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_rotationRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate21m_rotationRolePattern(
    QItemModelScatterDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_rotationRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_scaleRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelScatterDataProxyPrivate18m_scaleRolePattern(
    QItemModelScatterDataProxyPrivate *self) {
  return &self->m_scaleRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelScatterDataProxyPrivate::m_scaleRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate18m_scaleRolePattern(
    QItemModelScatterDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_scaleRolePattern = *value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_xPosRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate17m_xPosRoleReplace(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_xPosRoleReplace);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_xPosRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate17m_xPosRoleReplace(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_xPosRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_yPosRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate17m_yPosRoleReplace(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_yPosRoleReplace);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_yPosRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate17m_yPosRoleReplace(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_yPosRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_zPosRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate17m_zPosRoleReplace(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_zPosRoleReplace);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_zPosRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate17m_zPosRoleReplace(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_zPosRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_rotationRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate21m_rotationRoleReplace(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_rotationRoleReplace);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_rotationRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate21m_rotationRoleReplace(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_rotationRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelScatterDataProxyPrivate::m_scaleRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelScatterDataProxyPrivate18m_scaleRoleReplace(
    QItemModelScatterDataProxyPrivate *self) {
  return new QString(self->m_scaleRoleReplace);
}

//  writes the data member QString
//      QItemModelScatterDataProxyPrivate::m_scaleRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelScatterDataProxyPrivate18m_scaleRoleReplace(
    QItemModelScatterDataProxyPrivate *self,
    const QString *value) {
  self->m_scaleRoleReplace = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  the QMetaType of QItemModelScatterDataProxyPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QItemModelScatterDataProxyPrivate() {
  return new QMetaType(QMetaType::fromType<QItemModelScatterDataProxyPrivate>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
