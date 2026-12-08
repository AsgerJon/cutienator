//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qitemmodelsurfacedataproxy_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qitemmodelsurfacedataproxy.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qitemmodelsurfacedataproxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qsurface3dseries_p.h>
#include <QtGraphs/private/surfaceitemmodelhandler_p.h>
#include <QtGraphs/private/qabstract3daxis_p.h>
#include <QtGraphs/private/qsurface3dseries_p.h>
#include <QtGraphs/private/qsurfacedataproxy_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#include <QtGraphs/private/qitemmodelsurfacedataproxy_p.h>
#include <QtGraphs/private/surfaceitemmodelhandler_p.h>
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

//  from ../qtgraphs/src/graphs3d/data/surfaceitemmodelhandler.cpp, line 25, as _ZN23SurfaceItemModelHandlerC1EP26QItemModelSurfaceDataProxyP7QObject
inline SurfaceItemModelHandler::SurfaceItemModelHandler(QItemModelSurfaceDataProxy *proxy, QObject *parent)
    : AbstractItemModelHandler(parent)
    , m_proxy(proxy)
    , m_proxyArray(0)
    , m_xPosRole(noRoleIndex)
    , m_yPosRole(noRoleIndex)
    , m_zPosRole(noRoleIndex)
    , m_haveXPosPattern(false)
    , m_haveYPosPattern(false)
    , m_haveZPosPattern(false)
{}

//  from ../qtgraphs/src/graphs3d/data/qsurfacedataproxy.cpp, line 652, as _ZN24QSurfaceDataProxyPrivate9setSeriesEP17QAbstract3DSeries
inline void QSurfaceDataProxyPrivate::setSeries(QAbstract3DSeries *series)
{
    Q_Q(QSurfaceDataProxy);
    QAbstractDataProxyPrivate::setSeries(series);
    QSurface3DSeries *surfaceSeries = static_cast<QSurface3DSeries *>(series);
    emit q->seriesChanged(surfaceSeries);
}

//  from ../qtgraphs/src/graphs3d/data/qsurfacedataproxy.cpp, line 414, as _ZN24QSurfaceDataProxyPrivateC2Ev
inline QSurfaceDataProxyPrivate::QSurfaceDataProxyPrivate()
    : QAbstractDataProxyPrivate(QAbstractDataProxy::DataType::Surface)
{}

//  from ../qtgraphs/src/graphs3d/data/qsurfacedataproxy.cpp, line 418, as _ZN24QSurfaceDataProxyPrivateD2Ev
inline QSurfaceDataProxyPrivate::~QSurfaceDataProxyPrivate() {}

//  from ../qtgraphs/src/graphs3d/data/qitemmodelsurfacedataproxy.cpp, line 1294, as _ZN33QItemModelSurfaceDataProxyPrivateD2Ev
inline QItemModelSurfaceDataProxyPrivate::~QItemModelSurfaceDataProxyPrivate()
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

//  A QItemModelSurfaceDataProxyPrivate that Python can take functions over in. Every QItemModelSurfaceDataProxyPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQItemModelSurfaceDataProxyPrivateCall0)(const void *, QAbstract3DSeries *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQItemModelSurfaceDataProxyPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQItemModelSurfaceDataProxyPrivate : public QItemModelSurfaceDataProxyPrivate {
public:
  using QItemModelSurfaceDataProxyPrivate::QItemModelSurfaceDataProxyPrivate;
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

  //  void QSurfaceDataProxyPrivate::setSeries(QAbstract3DSeries *series)
  void setSeries(QAbstract3DSeries *series) override {
    if (taken[0]) {
      int handled = 0;
      CuteQItemModelSurfaceDataProxyPrivateCall0 call = reinterpret_cast<CuteQItemModelSurfaceDataProxyPrivateCall0>(taken[0]);
      call(this, series, &handled);
      if (handled) return;
    }
    QSurfaceDataProxyPrivate::setSeries(series);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQItemModelSurfaceDataProxyPrivateCall1 call = reinterpret_cast<CuteQItemModelSurfaceDataProxyPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QItemModelSurfaceDataProxy *QItemModelSurfaceDataProxyPrivate::q_func()
extern "C" Q_DECL_EXPORT
QItemModelSurfaceDataProxy *ritual_ZN33QItemModelSurfaceDataProxyPrivate6q_funcEv(
    QItemModelSurfaceDataProxyPrivate *self) {
  return self->q_func();
}

//  const QItemModelSurfaceDataProxy
//      *QItemModelSurfaceDataProxyPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QItemModelSurfaceDataProxy *ritual_ZNK33QItemModelSurfaceDataProxyPrivate6q_funcEv(
    const QItemModelSurfaceDataProxyPrivate *self) {
  return self->q_func();
}

//  QItemModelSurfaceDataProxyPrivate::~QItemModelSurfaceDataProxyPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QItemModelSurfaceDataProxyPrivateD1Ev(
    QItemModelSurfaceDataProxyPrivate *self) {
  delete self;
}

//  a Python function taken by a CuteQItemModelSurfaceDataProxyPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QItemModelSurfaceDataProxyPrivate(
    QItemModelSurfaceDataProxyPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQItemModelSurfaceDataProxyPrivate *>(self)->take(key, call);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtCore/qstring.h>
#include <QtCore/qregularexpression.h>
#include <QtCore/qlist.h>

//  reads the data member SurfaceItemModelHandler *
//      QItemModelSurfaceDataProxyPrivate::m_itemModelHandler
extern "C" Q_DECL_EXPORT
SurfaceItemModelHandler *ritual_get_33QItemModelSurfaceDataProxyPrivate18m_itemModelHandler(
    QItemModelSurfaceDataProxyPrivate *self) {
  return self->m_itemModelHandler;
}

//  writes the data member SurfaceItemModelHandler *
//      QItemModelSurfaceDataProxyPrivate::m_itemModelHandler
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate18m_itemModelHandler(
    QItemModelSurfaceDataProxyPrivate *self,
    SurfaceItemModelHandler *value) {
  self->m_itemModelHandler = value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_rowRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate9m_rowRole(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_rowRole);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_rowRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate9m_rowRole(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_rowRole = *value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_columnRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate12m_columnRole(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_columnRole);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_columnRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate12m_columnRole(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_columnRole = *value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_xPosRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate10m_xPosRole(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_xPosRole);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_xPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate10m_xPosRole(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_xPosRole = *value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_yPosRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate10m_yPosRole(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_yPosRole);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_yPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate10m_yPosRole(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_yPosRole = *value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_zPosRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate10m_zPosRole(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_zPosRole);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_zPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate10m_zPosRole(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_zPosRole = *value;
}

//  reads the data member QStringList
//      QItemModelSurfaceDataProxyPrivate::m_rowCategories
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_33QItemModelSurfaceDataProxyPrivate15m_rowCategories(
    QItemModelSurfaceDataProxyPrivate *self) {
  return &self->m_rowCategories;
}

//  writes the data member QStringList
//      QItemModelSurfaceDataProxyPrivate::m_rowCategories
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate15m_rowCategories(
    QItemModelSurfaceDataProxyPrivate *self,
    const QList<QString> *value) {
  self->m_rowCategories = *value;
}

//  reads the data member QStringList
//      QItemModelSurfaceDataProxyPrivate::m_columnCategories
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_33QItemModelSurfaceDataProxyPrivate18m_columnCategories(
    QItemModelSurfaceDataProxyPrivate *self) {
  return &self->m_columnCategories;
}

//  writes the data member QStringList
//      QItemModelSurfaceDataProxyPrivate::m_columnCategories
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate18m_columnCategories(
    QItemModelSurfaceDataProxyPrivate *self,
    const QList<QString> *value) {
  self->m_columnCategories = *value;
}

//  reads the data member bool
//      QItemModelSurfaceDataProxyPrivate::m_useModelCategories
extern "C" Q_DECL_EXPORT
bool ritual_get_33QItemModelSurfaceDataProxyPrivate20m_useModelCategories(
    QItemModelSurfaceDataProxyPrivate *self) {
  return self->m_useModelCategories;
}

//  writes the data member bool
//      QItemModelSurfaceDataProxyPrivate::m_useModelCategories
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate20m_useModelCategories(
    QItemModelSurfaceDataProxyPrivate *self,
    bool value) {
  self->m_useModelCategories = value;
}

//  reads the data member bool
//      QItemModelSurfaceDataProxyPrivate::m_autoRowCategories
extern "C" Q_DECL_EXPORT
bool ritual_get_33QItemModelSurfaceDataProxyPrivate19m_autoRowCategories(
    QItemModelSurfaceDataProxyPrivate *self) {
  return self->m_autoRowCategories;
}

//  writes the data member bool
//      QItemModelSurfaceDataProxyPrivate::m_autoRowCategories
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate19m_autoRowCategories(
    QItemModelSurfaceDataProxyPrivate *self,
    bool value) {
  self->m_autoRowCategories = value;
}

//  reads the data member bool
//      QItemModelSurfaceDataProxyPrivate::m_autoColumnCategories
extern "C" Q_DECL_EXPORT
bool ritual_get_33QItemModelSurfaceDataProxyPrivate22m_autoColumnCategories(
    QItemModelSurfaceDataProxyPrivate *self) {
  return self->m_autoColumnCategories;
}

//  writes the data member bool
//      QItemModelSurfaceDataProxyPrivate::m_autoColumnCategories
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate22m_autoColumnCategories(
    QItemModelSurfaceDataProxyPrivate *self,
    bool value) {
  self->m_autoColumnCategories = value;
}

//  reads the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_rowRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelSurfaceDataProxyPrivate16m_rowRolePattern(
    QItemModelSurfaceDataProxyPrivate *self) {
  return &self->m_rowRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_rowRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate16m_rowRolePattern(
    QItemModelSurfaceDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_rowRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_columnRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelSurfaceDataProxyPrivate19m_columnRolePattern(
    QItemModelSurfaceDataProxyPrivate *self) {
  return &self->m_columnRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_columnRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate19m_columnRolePattern(
    QItemModelSurfaceDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_columnRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_xPosRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelSurfaceDataProxyPrivate17m_xPosRolePattern(
    QItemModelSurfaceDataProxyPrivate *self) {
  return &self->m_xPosRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_xPosRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate17m_xPosRolePattern(
    QItemModelSurfaceDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_xPosRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_yPosRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelSurfaceDataProxyPrivate17m_yPosRolePattern(
    QItemModelSurfaceDataProxyPrivate *self) {
  return &self->m_yPosRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_yPosRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate17m_yPosRolePattern(
    QItemModelSurfaceDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_yPosRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_zPosRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_33QItemModelSurfaceDataProxyPrivate17m_zPosRolePattern(
    QItemModelSurfaceDataProxyPrivate *self) {
  return &self->m_zPosRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelSurfaceDataProxyPrivate::m_zPosRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate17m_zPosRolePattern(
    QItemModelSurfaceDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_zPosRolePattern = *value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_rowRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate16m_rowRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_rowRoleReplace);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_rowRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate16m_rowRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_rowRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_columnRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate19m_columnRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_columnRoleReplace);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_columnRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate19m_columnRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_columnRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_xPosRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate17m_xPosRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_xPosRoleReplace);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_xPosRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate17m_xPosRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_xPosRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_yPosRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate17m_yPosRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_yPosRoleReplace);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_yPosRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate17m_yPosRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_yPosRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_zPosRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QItemModelSurfaceDataProxyPrivate17m_zPosRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self) {
  return new QString(self->m_zPosRoleReplace);
}

//  writes the data member QString
//      QItemModelSurfaceDataProxyPrivate::m_zPosRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate17m_zPosRoleReplace(
    QItemModelSurfaceDataProxyPrivate *self,
    const QString *value) {
  self->m_zPosRoleReplace = *value;
}

//  reads the data member QItemModelSurfaceDataProxy::MultiMatchBehavior
//      QItemModelSurfaceDataProxyPrivate::m_multiMatchBehavior
extern "C" Q_DECL_EXPORT
QItemModelSurfaceDataProxy::MultiMatchBehavior ritual_get_33QItemModelSurfaceDataProxyPrivate20m_multiMatchBehavior(
    QItemModelSurfaceDataProxyPrivate *self) {
  return self->m_multiMatchBehavior;
}

//  writes the data member QItemModelSurfaceDataProxy::MultiMatchBehavior
//      QItemModelSurfaceDataProxyPrivate::m_multiMatchBehavior
extern "C" Q_DECL_EXPORT
void ritual_set_33QItemModelSurfaceDataProxyPrivate20m_multiMatchBehavior(
    QItemModelSurfaceDataProxyPrivate *self,
    QItemModelSurfaceDataProxy::MultiMatchBehavior value) {
  self->m_multiMatchBehavior = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  the QMetaType of QItemModelSurfaceDataProxyPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QItemModelSurfaceDataProxyPrivate() {
  return new QMetaType(QMetaType::fromType<QItemModelSurfaceDataProxyPrivate>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
